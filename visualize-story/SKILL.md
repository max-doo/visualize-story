---
name: visualize-story
description: Generates interactive multi-track storyline web applications (single-file HTML) for novels, films, and series, including chapter companion synopses and whole-book interpretation dossiers. Use when the user wants to visualize plotlines, multi-perspective storylines, fabula vs. syuzhet order, character arcs, or chapter-by-chapter reading guides, including Chinese requests using 故事线、时间轴、多线叙事、人物关系、章节伴读 or 剧情梳理. Do not use for simple plot summaries, single-chapter factual Q&A, or short text reviews.
---

# Visualize Story (SOP V3.1)

把一部作品（小说、电影、剧集）转成零依赖的单文件 HTML 交互图谱：多轨时间轴、章节伴读、全书智库与防剧透阅读进度。

## 产物契约

| 产物 | 作用 |
| :--- | :--- |
| `plot_ledger.md` | Phase 0 的事实账本，人工可读、可审校 |
| `story_data.json` | 单一事实源，所有视图由它驱动 |
| `<name>_storyline.html` | 最终交付的单文件应用，离线可用 |
| `storylines/index.html` | 作品总览页，`build` 默认同步 |

## 主流程

1. **Phase -1 宏观蓝图（主会话）**：提炼一句话控制观念、3~5 组二元母题、分卷或大幕结构；此后作为全局约束，不得逐章漂移。
2. **Phase 0 事实底座**：按「输入路由」选择处理方式，产出 `plot_ledger.md`，再用 `import-ledger` 转为 JSON。
3. **Phase 1 拓扑选型**：双螺旋（1~2 轨）、正交主副线（3~5 轨）、复调群像分流（5~15 轨，同屏活跃 ≤6）、多层嵌套（3~6 轨）。
4. **Phase 2 节点筛选**：L1 幕高潮奇点、L2 序列核事件、L3 细节卫星；交汇节点只归属一个 `hostTrack`。
5. **Phase 3 交付**：逐章补 200~350 字微缩散文，补 DIMENSION-5 智库，构建 HTML 并同步总览页。
6. **Phase 4 审计**：`validate --strict` 必须通过；交付前按 Prompt 5 独立复核，无子代理时逐项自查。

## 输入路由与子代理

- 原文超过 15,000 字或 5 章，或用户未给原文、需要外部考据时，不在主会话通读原文或连续检索。
- 派发前读 `references/sop.md` 第十四节，按其中的分工与落盘协议执行。
- 环境不支持子代理时，按每 5~8 章分块串行处理，每块先落盘再汇总，避免长文在主会话累积。

## 输出红线

面向读者的一切文本——界面、伴读散文、`structureRationale`、人物卡、审计报告——不得出现开发术语或代码字段名（如 `Git`、`代码`、`算法`、`JSON`、`spawnTracks`、`LOD 1/2/3`）。改用下表的叙事学术语；发现一处即判不合规，重写后再交付。

| 内部标识 | 对外称谓 |
| :--- | :--- |
| `git-polyphony` | 复调群像分流拓扑 / 群像复调拓扑 |
| Dynamic track lifecycle | 群像阵营生灭机制 / 多线分流与合流 |
| `spawnTracks` | 支线分流 / 新势力独立 / 视角诞生 |
| `mergeTracks` | 多线并轨 / 阵营合流 / 聚义会师 |
| `terminateTracks` | 阵营覆灭 / 中途湮灭 / 命运终局 |
| `LOD 1 / 2 / 3` | 全书全局奇点 / 序列主干核心 / 微观细节高光 |

## CLI 主链

在用户项目根目录执行；脚本路径指向本 Skill 的 `scripts/`，下文用 `<skill-dir>` 代替实际目录。数据与输出路径相对当前项目根目录。

CLI 已在脚本内切换 UTF-8 输出；若终端仍显示乱码，再设置 `PYTHONUTF8=1`（PowerShell: `$env:PYTHONUTF8='1'`）。以下命令均为单行，bash、zsh 与 PowerShell 可直接执行：

```bash
python <skill-dir>/scripts/storyline_cli.py init --title "作品名" --topology orthogonal --id my_story --out-dir storylines/my_story
python <skill-dir>/scripts/storyline_cli.py import-ledger --ledger storylines/my_story/plot_ledger.md --out storylines/my_story/story_data.json
python <skill-dir>/scripts/storyline_cli.py add-chapter --data storylines/my_story/story_data.json --id ch_01 --index 1 --title "第一章" --prose "200~350 字微缩因果散文" --value-shift "+ ➔ -" --nodes n1
python <skill-dir>/scripts/storyline_cli.py set-dossier --data storylines/my_story/story_data.json --from-json storylines/my_story/dossier.json
python <skill-dir>/scripts/storyline_cli.py validate --strict --data storylines/my_story/story_data.json
python <skill-dir>/scripts/storyline_cli.py build --strict --data storylines/my_story/story_data.json
```

`import-ledger` 重建轨道、人物与节点；拓扑取 `--topology` > 账本头部「拓扑判定」> 既有 JSON，项目 `id`、副标题、章节与智库在 `--out` 已存在时保留，纪元以账本为准。章节与智库需用 `add-chapter`、`set-dossier` 补齐。`add-chapter` 更新已有章节时，省略的可选参数保留原值，显式传空（如 `--nodes ""`）才清空。`validate --strict` 是交付门槛：缺章节或智库、引用不存在的人物或主题都会判失败；构建阶段用 `build --strict` 执行同一套校验。增量修改轨道、纪元、人物、节点用 `add-track`、`add-era`、`add-character`、`add-node`；完整参数见 `<子命令> --help`。`dashboard` 可单独重建总览页。

## 参考路由

| 文件 | 何时读 |
| :--- | :--- |
| `references/sop.md` | 需要理论依据、阶段细节、UI 规范或派发协议时 |
| `references/schema.md` | 手写或修改 JSON 字段、排查校验报错时 |
| `references/topology_guide.md` | 选型拿不准，或需要动态轨道生灭规则、交集判定与坐标算法时 |
| `references/prompts.md` | 执行对应阶段时取用：蓝图→0，分章抽取→1-A/1-B，汇总→1-C，智库→2，考据→3，建模构建→4，审计→5 |
