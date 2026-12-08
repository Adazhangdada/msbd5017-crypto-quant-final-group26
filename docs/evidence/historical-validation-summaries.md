# Historical validation summaries

These are retained historical observations extracted from the pre-cleanup handover documents at commit `9523b7e403f22925cb885d1e0dbc56f91ad534db`. They are not new executions, independent validation of the cleanup, or replacements for original logs. Original document bytes remain in `backup-before-cleanup`.

## Earlier workbench and delivery validation

完整本地历史包括：三案例 Argo 重跑/730 笔核对、Windows Go 测试、单次导入/分析/交付、Record #13 真实登记与只读审核、篡改及缺失实验、双语和历史管理验证。

已实际演示：原 ZIP＋Proof、不提供手动摘要，168 笔/1765 日与链上核验通过；无 Proof 显示未登记；只改成交文件则文件失败/复算阻断；同步更新文件和清单后文件自洽但复算和原 Proof 绑定失败；错配 Proof 失败。前置失败未查询 RPC，不能称为 RPC 查询失败。

## Record 0 handover validation

- 独立精简目录安装 Bun 锁定依赖、编译和 TypeScript 类型检查通过。
- Python 共 107 项通过。初次执行继承了不完整的 Git 临时配置环境，清理仅测试进程的 GIT_CONFIG 环境变量后完整重测通过，未修改 Git 配置文件或业务规则。
- 合约/TypeScript 实际 20 项通过（8 Solidity＋12 Mocha）、1 项因未带入私有原 ZIP 明确跳过；Hardhat 汇总数字 21 含跳过项，不能写成 21 全通过。模拟链不是 Chainlab 交易。
- 网站 15 项既有低层检查、13 组当前交付规则检查通过；23 组真实 Chrome 检查通过，新网实际只读查询 MATCH，注入故障和 mock RPC 明确区分。三种场景、下载、六页面与移动端均检查。
- 精简目录实际接收审核 audit-8bc3afbbaa33422e8dcb6588e66c7617：仅从授权 ZIP 解压材料与新 Proof 输入，重新导入/复算；文件、元数据、诊断、复算及链均 pass，168 成交/1765 日 NAV，freshness=current、errors=[]、来源仍 unknown/unverified。没有发送者 Run/Analysis 库，也不执行包内程序。
- 上述完整 ZIP 只用于本地授权测试，未加入本分支。原旧 #13 和新 #0 Proof、两份可信配置、原 ZIP 和 Manifest 哈希与先前保护快照一致。旧三案例包和 #12 冻结来源在网站导出时逐字节校验通过。
- 本轮无真实上链交易、无再次公网部署。真实 RPC 成功只代表检查当时的观察，不保证未来端点不会重置。

没有另一台电脑安装验收；Python 使用本机已有数值环境，Node 依赖在精简目录独立安装。本机隔离检查不等于跨电脑验收。
