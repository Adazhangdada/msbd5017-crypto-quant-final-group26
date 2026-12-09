"""Offline archival scoring, or explicitly authorised new benchmark replications."""
import argparse
from contextlib import redirect_stdout
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import sys
import zipfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def archive():
    path = HERE / 'benchmark-archive.zip'
    expected = json.loads((HERE / 'archive-sha256.json').read_text(encoding='utf-8'))
    if sha(path.read_bytes()) != expected['sha256']:
        raise ValueError('PUBLIC_ARCHIVE_HASH_MISMATCH')
    with zipfile.ZipFile(path) as stream:
        infos = stream.infolist()
        if len(infos) > 100 or sum(i.file_size for i in infos) > 8 * 1024 * 1024:
            raise ValueError('ARCHIVE_LIMIT_EXCEEDED')
        if len({i.filename for i in infos}) != len(infos):
            raise ValueError('DUPLICATE_ARCHIVE_MEMBER')
        data = {i.filename: stream.read(i) for i in infos}
    manifest = json.loads(data['publication-manifest.json'])
    if set(data) != set(manifest['members']) | {'publication-manifest.json'}:
        raise ValueError('UNEXPECTED_ARCHIVE_MEMBER')
    for name, item in manifest['members'].items():
        if sha(data[name]) != item['sha256']:
            raise ValueError('ARCHIVE_MEMBER_HASH_MISMATCH: ' + name)
    return data


def evaluator(data, directory):
    directory.mkdir(parents=True, exist_ok=False)
    for name, raw in data.items():
        if name.startswith('frozen-source/'):
            target = directory / Path(name).name
            target.write_bytes(raw)
    sys.path.insert(0, str(directory))
    spec = importlib.util.spec_from_file_location('public_benchmark_evaluator', directory / 'evaluate.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def verify(data, output):
    module = evaluator(data, output / 'frozen-source')
    original_freeze = json.loads(data['original-freeze-paths-redacted.json'])
    for name, raw in data.items():
        original_name = ('reviewer_skill/' + Path(name).name if name.startswith('frozen-source/')
                         else 'build/reviewer-extension-formal-20261207/' + name)
        if name.startswith('frozen-source/') or name in ['tasks.json', 'reference-evidence.json']:
            if original_freeze['sha256'].get(original_name) != sha(raw):
                raise ValueError('ORIGINAL_FREEZE_MISMATCH: ' + name)
    tasks = {t['id']: t for t in json.loads(data['tasks.json'])}
    rows = json.loads(data['results.json'])
    if len(tasks) != 20 or len(rows) != 60:
        raise ValueError('INCOMPLETE_BENCHMARK')
    pairs = {(r['task_id'], r['condition']) for r in rows}
    if pairs != {(t, c) for t in tasks for c in 'ABC'}:
        raise ValueError('MISSING_OR_DUPLICATE_SESSION')
    totals = {'sessions': 0, 'model_responses': 0, 'tool_requests': 0, 'cli_executions': 0}
    skill_hash = sha(data['frozen-source/SKILL.md'])
    for row in rows:
        session = row['session']
        events = [json.loads(line) for line in data[session + '/events.jsonl'].decode('utf-8').splitlines()]
        if module.score(tasks[row['task_id']], row['result'], events) != row['metrics']:
            raise ValueError('FROZEN_SCORE_MISMATCH: ' + session)
        start, end = events[0], events[-1]
        if start['condition'] != row['condition'] or end['answer'] != row['result']['answer']:
            raise ValueError('SESSION_BINDING_MISMATCH')
        if start['skill_sha256'] != (skill_hash if row['condition'] == 'C' else None):
            raise ValueError('SKILL_ISOLATION_MISMATCH')
        responses = [e for e in events if e['event'] == 'model_response']
        if responses[-1]['response']['choices'][0]['message']['content'] != row['result']['answer']:
            raise ValueError('MODEL_RESPONSE_BINDING_MISMATCH')
        for field in ['input_tokens', 'output_tokens', 'cached_input_tokens', 'total_tokens']:
            if sum(e['usage'][field] for e in responses) != row['usage'][field]:
                raise ValueError('USAGE_MISMATCH')
        if end['elapsed_seconds'] != row['result']['elapsed_seconds']:
            raise ValueError('LATENCY_MISMATCH')
        totals['sessions'] += 1
        totals['model_responses'] += len(responses)
        totals['tool_requests'] += sum(e['event'] == 'tool_call' for e in events)
        totals['cli_executions'] += sum(e['event'] == 'cli_result' for e in events)
    recalculated = output / 'recalculated'
    write(recalculated / 'results.json', rows)
    with redirect_stdout(io.StringIO()):
        module.analyse(recalculated)
    summary = json.loads((recalculated / 'summary.json').read_text(encoding='utf-8'))
    if summary != json.loads(data['summary.json']):
        raise ValueError('ARCHIVED_AGGREGATES_MISMATCH')
    totals.update(status='pass', frozen_scores_matched=60, model_api_calls=0,
                  meaning='Recomputed historical scores from saved events; no model or fresh audit executed')
    write(output / 'verification.json', totals)
    print(json.dumps(totals))


def integrity_fixture(directory):
    """Data-only substitute for E17; never presented as the historical delivery."""
    run_id, analysis_id, delivery_id = ['run-' + '0' * 32, 'analysis-' + '0' * 32, 'delivery-' + '0' * 32]
    note = 'SYNTHETIC public E17 integrity fixture; not the original research delivery or a registered version.'
    run = {'run_id': run_id, 'files': [], 'publication_note': note}
    write(directory / 'run-record.json', run)
    write(directory / 'analysis-record.json', {
        'run_id': run_id, 'analysis_id': analysis_id,
        'input_manifest': {'run_json_sha256': sha((directory / 'run-record.json').read_bytes())}})
    write(directory / 'audit-material.json', {'run_id': run_id, 'analysis_id': analysis_id})
    for name in ['configs/strategy.json', 'configs/execution.json', 'reports/diagnostic.json', 'reports/replay.json']:
        write(directory / name, {})
    stats = directory / 'materials/results/stats.yaml'
    stats.parent.mkdir(parents=True, exist_ok=True)
    stats.write_text('{}\n', encoding='utf-8')
    files = [{'path': p.relative_to(directory).as_posix(), 'sha256': sha(p.read_bytes())}
             for p in sorted(directory.rglob('*')) if p.is_file()]
    write(directory / 'delivery-manifest.json', {
        'schema_version': 'group27.run-delivery.v1', 'delivery_id': delivery_id,
        'run_id': run_id, 'analysis_id': analysis_id, 'files': files, 'publication_note': note})


def prepare(data, output):
    runtime = output / 'runtime'
    module = evaluator(data, runtime / 'reviewer_skill')
    # Copy only trusted project libraries into this isolated, disposable workspace.
    library = runtime / 'final_project'
    library.mkdir()
    for path in (ROOT / 'final_project').glob('*.py'):
        shutil.copyfile(path, library / path.name)
    inputs = [
        ('public-inputs/historical.json', 'build/market-data-extension/directory-audit.json'),
        ('public-inputs/offline.json', 'build/reviewer-skill-phase2/audits/audit-aae374d7fcfa421f942b3835cb3c488c/record.json')]
    for source, target in inputs:
        p = runtime / target
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data[source])
    integrity_fixture(runtime / 'build/run-deliveries/delivery-f6c179681c52453ab723feb226fb24d7')
    protected = {p.relative_to(runtime).as_posix(): sha(p.read_bytes()) for p in library.glob('*.py')}
    write(runtime / 'build/reviewer-skill-phase3-166c197a37d8/protected-before.json', protected)
    run = output / 'run'
    module.prepare(run)
    if json.loads((run / 'tasks.json').read_text(encoding='utf-8')) != json.loads(data['tasks.json']):
        raise ValueError('PUBLIC_INPUTS_CHANGED_TASK_OR_INITIAL_EVIDENCE')
    if json.loads((run / 'reference-evidence.json').read_text(encoding='utf-8')) != json.loads(data['reference-evidence.json']):
        raise ValueError('PUBLIC_INSPECTION_EVIDENCE_MISMATCH')
    # This is a new replication: label the replacement honestly without changing original tasks.
    tasks = json.loads((run / 'tasks.json').read_text(encoding='utf-8'))
    next(t for t in tasks if t['id'] == 'E17')['synthetic'] = True
    write(run / 'tasks.json', tasks)
    freeze = json.loads((run / 'freeze.json').read_text(encoding='utf-8'))
    freeze['sha256'][str((run / 'tasks.json').absolute())] = sha((run / 'tasks.json').read_bytes())
    freeze['public_replication'] = {
        'original_tasks_archive_unchanged': True,
        'questions_answers_and_initial_evidence_preserved': 20,
        'additional_synthetic_task': 'E17',
        'original_delivery_replaced': True,
        'reason': 'A labelled data-only integrity fixture avoids distributing private engine/WASM binaries.'}
    write(run / 'freeze.json', freeze)
    registry = json.loads((run / 'registry.json').read_text(encoding='utf-8'))
    tools = module.ExtensionTools(registry, True, module.Log(output / 'offline-tool-smoke'))
    checked = 0
    for task in json.loads(data['tasks.json']):
        action = task['required_action']
        if action is None:
            continue
        result = tools.call({'id': 'offline-' + task['id'], 'function': {
            'name': action['name'], 'arguments': json.dumps(action['arguments'])}})
        candidates = []
        for row in json.loads(data['results.json']):
            if row['task_id'] == task['id'] and row['condition'] in 'BC':
                events = [json.loads(s) for s in data[row['session'] + '/events.jsonl'].decode('utf-8').splitlines()]
                candidates += [e['result'] for e in events if e['event'] == 'tool_result']
        if not candidates or not all(result == original for original in candidates):
            raise ValueError('PUBLIC_TOOL_RESULT_MISMATCH: ' + task['id'])
        checked += 1
    fingerprints = {p.relative_to(output).as_posix(): sha(p.read_bytes())
                    for p in runtime.rglob('*') if p.is_file()}
    write(output / 'runtime-files.json', fingerprints)
    result = {'status': 'prepared', 'questions_answers_initial_evidence_identical': 20,
              'additional_synthetic_label': 'E17', 'reference_tool_results_identical': 7,
              'active_tool_results_identical': checked, 'model_api_calls': 0,
              'scope': 'New replication with selected-field report derivatives and a synthetic E17 delivery, not byte-identical historical inputs.'}
    write(output / 'preparation.json', result)
    print(json.dumps(result))


def run(output, allow_api):
    if not allow_api:
        raise ValueError('PAID_MODEL_RUN_REQUIRES_EXPLICIT_--allow-api')
    fingerprints = json.loads((output / 'runtime-files.json').read_text(encoding='utf-8'))
    for name, expected in fingerprints.items():
        path = (output / name).resolve()
        if not path.is_relative_to(output) or sha(path.read_bytes()) != expected:
            raise ValueError('PREPARED_RUNTIME_CHANGED: ' + name)
    directory = output / 'runtime/reviewer_skill'
    sys.path.insert(0, str(directory))
    spec = importlib.util.spec_from_file_location('public_benchmark_evaluator', directory / 'evaluate.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.run(output / 'run')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=['verify', 'prepare', 'run'])
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--allow-api', action='store_true', help='Acknowledge a new paid model run; never needed for verify/prepare')
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to((ROOT / 'build').resolve()) or output == (ROOT / 'build').resolve():
        parser.error('Use a dedicated directory under this checkout\'s build/')
    if args.operation == 'run':
        run(output, args.allow_api)
    else:
        output.mkdir(parents=True, exist_ok=False)
        {'verify': verify, 'prepare': prepare}[args.operation](archive(), output)


if __name__ == '__main__':
    main()
