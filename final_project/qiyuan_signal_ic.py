"""Read-only time-series signal diagnostics; writes only a new research directory.

python final_project/qiyuan_signal_ic.py --output build/qiyuan-ic-20261208
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

from independent_replay import indicator_values

ROOT = Path(__file__).resolve().parents[1]
HORIZONS = (1, 5, 20)
CASES = (("ma60", "ma", 60), ("ema20", "ema", 20), ("williams14", "williams", 14))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def correlation(x, y):
    if len(x) < 3 or np.std(x) == 0 or np.std(y) == 0:
        return None
    return float(spearmanr(x, y).statistic)


def block_interval(x, y, length, repetitions, seed):
    """Percentile moving-block bootstrap of paired observations; rerank each draw."""
    n = len(x)
    length = min(length, n)
    rng = np.random.default_rng(seed)
    starts = rng.integers(0, n - length + 1, size=(repetitions, math.ceil(n / length)))
    indices = (starts[:, :, None] + np.arange(length)).reshape(repetitions, -1)[:, :n]
    a = rankdata(x[indices], axis=1)
    b = rankdata(y[indices], axis=1)
    a -= a.mean(axis=1, keepdims=True)
    b -= b.mean(axis=1, keepdims=True)
    estimates = (a * b).sum(axis=1) / np.sqrt((a*a).sum(axis=1) * (b*b).sum(axis=1))
    return [float(v) for v in np.quantile(estimates, [.025, .975])]


def run(output, repetitions=500):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    price = ROOT / "final_project/input/btc_eth_daily.parquet"
    reference = ROOT / "final_project/independent_replay.py"
    protected = {p: sha(p) for p in [price, reference] + list((ROOT / "final_project/cases").rglob("*")) if p.is_file()}
    data = pd.read_parquet(price)
    if data.duplicated(["time", "symbol"]).any():
        raise ValueError("duplicate market bars")
    rows, observations, yearly, quintiles = [], [], [], []
    for symbol in ("BTCUSDT", "ETHUSDT"):
        frame = data.loc[data.symbol == symbol].sort_values("time").reset_index(drop=True)
        if not frame.time.diff().dropna().eq(pd.Timedelta(days=1)).all():
            raise ValueError("missing or non-daily observations")
        scores = {}
        for case, kind, period in CASES:
            values = indicator_values(frame, kind, period)
            scores[case] = (-values / 100 if kind == "williams" else frame.close.to_numpy() / values - 1)
        labels = {h: frame.open.shift(-(h+1)) / frame.open.shift(-1) - 1 for h in HORIZONS}
        # Common 60-bar warmup and common availability for the longest label.
        valid = np.arange(len(frame)) >= 59
        for s in scores.values():
            valid &= np.isfinite(s)
        for s in labels.values():
            valid &= np.isfinite(s.to_numpy())
        for case, _, _ in CASES:
            x = scores[case][valid]
            dates = frame.time[valid]
            for h in HORIZONS:
                y = labels[h].to_numpy()[valid]
                base = dict(case=case, symbol=symbol, horizon_days=h, n=len(x),
                            start=str(dates.iloc[0].date()), end=str(dates.iloc[-1].date()))
                ci = {str(l): block_interval(x, y, l, repetitions, 20261208 + h*100 + len(rows)) for l in (30, 60)}
                rolling = [correlation(x[i-125:i+1], y[i-125:i+1]) for i in range(125, len(x), 21)]
                rolling = [v for v in rolling if v is not None]
                rows.append(dict(base, pearson_ic=float(np.corrcoef(x,y)[0,1]),
                                 rank_ic=correlation(x,y), block_bootstrap_95=ci,
                                 rolling_126_every_21_positive_fraction=float(np.mean(np.array(rolling)>0))))
                for year in sorted(dates.dt.year.unique()):
                    keep = (dates.dt.year == year).to_numpy()
                    yearly.append(dict(base, year=int(year), n=int(keep.sum()), rank_ic=correlation(x[keep],y[keep])))
                bins = pd.qcut(pd.Series(x), 5, labels=False, duplicates="drop").to_numpy()
                for q in sorted(np.unique(bins)):
                    keep = bins == q
                    quintiles.append(dict(base, quintile=int(q)+1, n=int(keep.sum()), mean_forward_return=float(y[keep].mean())))
                obs = pd.DataFrame(dict(day=dates.dt.strftime("%Y-%m-%d").to_numpy(), case=case,
                                        symbol=symbol, horizon_days=h, score=x, forward_return=y))
                observations.append(obs)
    pd.concat(observations, ignore_index=True).to_csv(output/"observations.csv", index=False, float_format="%.17g")
    pd.DataFrame([{k:v for k,v in r.items() if k!='block_bootstrap_95'} | {
        f"ci{l}_{side}":r['block_bootstrap_95'][str(l)][j]
        for l in (30,60) for j,side in enumerate(('lower','upper'))} for r in rows]).to_csv(output/"ic_summary.csv",index=False)
    pd.DataFrame(yearly).to_csv(output/"annual_ic.csv",index=False)
    pd.DataFrame(quintiles).to_csv(output/"quintiles.csv",index=False)
    result = dict(method=dict(type="Per-asset time-series signal IC, not cross-sectional IC",
        score=dict(ma60="close / MA60 - 1",ema20="close / current-Argo-EMA20 - 1",williams14="-WilliamsR14 / 100"),
        target="open[t+1+h] / open[t+1] - 1; t-close signal, next-open entry, h-day hold",
        horizons=list(HORIZONS),common_warmup=60,common_dates="All cases and horizons per asset",
        bootstrap=dict(method="paired moving blocks, rerank each replicate, percentile 95% interval",lengths=[30,60],repetitions=repetitions,seed=20261208),
        interpretation="Exploratory seen-sample gross-price signal diagnostic; 18 related comparisons, no multiplicity-adjusted discovery; overlaps and serial dependence remain; bootstrap intervals descriptive under block/stationarity assumptions; not a portfolio simulation"),
        sources={"market_sha256":sha(price),"reference_sha256":sha(reference),"script_sha256":sha(Path(__file__))},results=rows)
    (output/"signal_ic.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    assert all(sha(p)==digest for p,digest in protected.items()), "Protected research input changed"
    (output/"integrity.json").write_text(json.dumps({"checked_files":len(protected),"unchanged":True},indent=2),encoding="utf-8")
    print(pd.DataFrame(rows)[['case','symbol','horizon_days','n','rank_ic','pearson_ic']].to_string(index=False))


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--bootstrap',type=int,default=500)
    args=parser.parse_args()
    if args.bootstrap < 100:
        raise ValueError("Use at least 100 bootstrap draws")
    run(args.output,args.bootstrap)
