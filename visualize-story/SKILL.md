---
name: visualize-story
description: Generates interactive multi-track storyline web applications (HTML) for novels, films, and TV series. Use when the user wants to visualize complex plotlines, multi-perspective storylines, chronological vs. narrative orders, character arcs, or chapter-by-chapter reading guides. Do not use for simple plot summaries, single-chapter factual Q&A, or short text reviews.
---

# Narrative Storyline & Panoptic Dossier Engine (SOP V3.1)

Generate high-density, interactive multi-track crossover storyline applications, chapter companion synopses, and whole-book panoptic interpretation dossiers for literature, cinema, and episodic drama based on SOP V3.1 narratology and literary criticism principles.

## Core Architecture: Five-Phase Pipeline

```
[Raw Text / Web Corpus]
          │
          ▼
┌─────────────────────────────────────────────────────────────────┐
│ Phase -1: 全局宏观意向蓝图先行提取 (Macro Blueprint Extraction) │
│  • 提炼全书核心控制观念 (McKee Controlling Idea 公式)            │
│  • 固化 3~5 个标准二元对抗母题字典 (Dialectical Theme Registry) │
│  • 确定全书宏观分卷 / 大幕划分 (Volume / Act Structure)          │
│  ➜ 参考: references/prompts.md (Prompt 0) & references/sop.md   │
└─────────────────────────────────────────────────────────────────┘
          │ (下发宏观意图与母题字典，消除递归长文本误差传递)
          ▼
┌─────────────────────────────────────────────────────────────────┐
│ Phase 0: 双轨 Chain-of-Density 分章并行提取 + Reducer Agent     │
│  • Stage A: 提取时空锚标、核节拍、信物、伏笔ID (Setup/Payoff)   │
│  • Stage B: 基于 Stage A 事实高密润色 200~350 字微缩因果散文    │
│  • Reducer: 全局实体对齐 + 伏笔闭环校验 + 图文语义一致性自检    │
│  ➜ 参考: references/prompts.md (Prompt 1-A/B/C) & sop.md        │
└─────────────────────────────────────────────────────────────────┘
          │ (产出标准《结构化剧情账本》与 story_data.json)
          ▼
┌─────────────────────────────────────────────────────────────────┐
│ Phase 1 & 2: 叙事拓扑建模 (4大拓扑) + 三级 LOD 分形节点筛选     │
│  • 四大拓扑: 双螺旋 (1-2轨) / 正交主副线 (3-5轨) /              │
│    复调群像分流 (5-15轨) / 多层嵌套 (3-6轨)                      │
│  • 三级分形: L1 幕高潮奇点 / L2 序列核事件 / L3 细节卫星事件    │
│  ➜ 参考: references/topology_guide.md & references/schema.md    │
└─────────────────────────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────────┐
│ Phase 3: 三态人本交互前端引擎 (Tri-Modal Standalone HTML)        │
│  • 伴读侧边栏: Summary LOD 1/2/3 认知变焦 + 散文/透析双模切换     │
│  • 全景智库: DIMENSION-5 (时代前构/控制观念/形式诗学/星系/回响) │
│  • 创作者透视: 麦基全书价值振荡波形 + 跨章伏笔张力弦            │
│  • 双向动态飞渡: 节点 ➔ 伴读散文 / 章节 ➔ 画布贝塞尔居中脉冲   │
│  • 全局联动防剧透渐进遮罩: 画布暗化 + 伴读毛玻璃锁 + 终局折叠   │
│  • 严格去工程化呈现: 前端界面与研读手记严禁出现内部开发词汇     │
│  ➜ 构建: python scripts/storyline_cli.py build                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🚫 Zero Internal Technical Jargon in Artifacts (产物去工程化与语境纯洁性红线规约)

本 Skill 输出的故事线图谱、伴读散文与全景深度解读智库，面向的是**文学研究者、影视编剧、原著读者及大众用户**。任何向读者泄露底层技术术语（Tech Jargon Leakage）的行为均属于严重语境穿帮。

所有 Agent 在生成产物、撰写研读手记与构建 UI 时，必须严格遵循以下**语义隔离准则**：

1. **绝对禁令（Negative Constraint）**：
   - **严禁**在交付的 HTML 界面（标题、副标 Tagline、悬停卡片、工具栏按钮）、全书研读手记（`structureRationale` 等形式诗学文本）、章节微缩散文、人物卡片及审计报告中出现：
     - 软件版本控制与工程类比词：如 `Git`、`Git分支`、`代码`、`算法`、`数据结构`、`AST`；
     - 未经文学转译的底层字段名：如 `spawnTracks`、`mergeTracks`、`terminateTracks`、`LOD 1/2/3`、`JSON` 等。
2. **规范文学/叙事学语义映射表**：
   | 底层工程/代码标识符 | 对外交付产物中的规范学术称谓 | 严禁出现的内部技术术语 |
   | :--- | :--- | :--- |
   | `git-polyphony` | **复调群像分流拓扑** / **群像复调拓扑** | ❌ Git复调分支、Git分支复调叙事 |
   | Dynamic track lifecycle | **群像阵营生灭机制** / **多线分流与合流** | ❌ Git生命周期、分支状态机 |
   | `spawnTracks` | **支线分流** / **新势力独立** / **视角诞生** | ❌ 分支Spawn、派生轨道 |
   | `mergeTracks` | **多线并轨** / **阵营合流** / **聚义会师** | ❌ 分支Merge、轨道合并 |
   | `terminateTracks` | **阵营覆灭** / **中途湮灭** / **命运终局** | ❌ 分支Terminate、轨道终止 |
   | `LOD 1 / 2 / 3` | **全书全局奇点** / **序列主干核心** / **微观细节高光** | ❌ LOD级别、分辨率层级 |
3. **审计一票否决权**：
   质量审计员（Auditor）执行审计时，若在面向用户的文本中发现 `Git` 等内部开发术语，直接判定为合规失败并强制重写修正。

---

## Subagent Dispatch & Context Guardrail Protocol (子代理派发与防上下文膨胀契约)

为防止长文本与高频检索导致主会话发生**上下文腐蚀（Context Rotting）与注意力稀释（Attention Dilution）**，执行本 Skill 时必须严格遵守以下强制调度准则：

### 1. 强制派发决策树 (Dispatch Trigger Decision Tree)
* **场景 A：超长原著长文本处理（路径 A）**
  - **触发阈值**：原著文本总量 $> 15,000$ 字，或章节数 $> 5$ 章。
  - **🚫 核心禁令 (Negative Constraint)**：**严禁在主会话中直接读取原著全文或逐章在主会话中进行循环抽取**。
  - **强制动作**：主 Agent 必须调用子代理工具（如 `invoke_subagent` 或 `run_workflow`/swarm）将分批切片派发给独立的 Worker 处理。
* **场景 B：全网考据与分集剧情深度调研（路径 B）**
  - **触发条件**：用户未提供完整文本，需进行多轮检索与交叉核验。
  - **🚫 核心禁令**：**严禁主会话直接进行数十次连续搜索和网页大段抓取**。
  - **强制动作**：必须派发独立的 `research` 角色子代理（加载 `references/prompts.md#prompt-3`），由其在独立沙箱中完成事实核验后形成考据底座。
* **豁免条件 (Exemption)**：
  - 仅当输入文本 $< 15,000$ 字（如单部电影梗概、短剧大纲或已结构化的事实底座）时，才允许在主会话中直接单线程完成全流程。

### 2. 物理落盘交付协议 (File-based Handover Protocol)
* **禁止聊天流直接传输大文本**：子代理严禁在对话消息中直接贴出数千字提取结果或大段长文本。
* **磁盘交付路径规范**：
  - 各分章 Worker 必须将结构化结果写入磁盘：`scratch/chunks/chunk_{chunk_id}.json`。
  - 考据 Researcher 必须将调研成果写入磁盘：`scratch/grounding_dossier.md`。
* **主会话轻量收拢**：主会话仅作为编排者与裁决者，仅读取落盘后的 JSON 账本文件，驱动 Reducer 与 Python CLI 工具链。

### 3. 会话职责划分矩阵 (Main vs Subagent Responsibility Matrix)

| 阶段 / 任务 | 独立子代理 (Subagent) | 主会话 (Main Session) | 职责边界与依据 |
| :--- | :---: | :---: | :--- |
| **Phase -1: 宏观蓝图提炼** | ❌ | ✅ | McKee 控制观念与母题字典，消耗 Token 极少，作为全局基底保留在主会话。 |
| **Phase 0-A/B: 分章事实抽取与散文** | ✅ **强制派发 Worker** | ❌ 严禁处理长文 | 多 Worker 并行切片，产物落盘至 `chunks/`，彻底隔绝原著海量文本。 |
| **Phase 0: 外部深度考据检索** | ✅ **强制派发 Researcher** | ❌ 严禁高频检索 | 将大几十次网页搜索与抓取噪音封印在独立沙箱中。 |
| **Phase 0-C: Reducer 全局对齐** | 可选 (超大体量时) | ✅ 默认在主会话 | 读取已落盘的 `chunks/`，进行轻量级实体统一与伏笔校验。 |
| **Phase 1~3: 数据校验与 HTML 构建** | ❌ | ✅ **主会话调用 CLI** | 本地运行 `storyline_cli.py validate` / `build`，毫秒级确定性执行。 |
| **Phase 5: 规范与完整度审计** | ✅ **推荐派发 Auditor** | ❌ 避免自产自评局限 | 独立 Auditor 拥有无偏见的干净视角，对照 SOP V3.1 严格打分。 |

---

## 核心功能与呈现模块

### 1. 章节流光伴读（Chapter Companion & Summary LOD）
* **三级自适应认知变焦**：
  - **Summary LOD 1（宏观鸟瞰 · 2分钟）**：500 字全书终极梗概 + 麦基控制观念一句话公式。
  - **Summary LOD 2（中观篇章 · 5分钟）**：分卷（Volume）或大幕（Act）流变导航，展示大幕起承转合与阵营消长。
  - **Summary LOD 3（微观章节 · 按需精读）**：单章 200~350 字微缩散文，自然承载三幕因果，禁止机械标签。
* **双模阅读引擎**：
  - **📖 沉浸故事散文模式（默认）**：雅致流式书籍排版，微标下沉，阅读体验连续自然。
  - **🔬 结构透析模式（选配）**：展开麦基价值跃迁指示器（如 `+ ➔ -`）、跨章伏笔卡片与底层挂载节点。

### 2. 全书全景深度解读（DIMENSION-5 Panoptic Dossier）
依托五大文学批评学与剧作学理论底座：
* **Dim 1：时代场域与创作前构 (Context & Genesis)** —— 保罗·利科 Mimesis 1 与新历史主义批评。
* **Dim 2：终极冲突与控制观念 (Controlling Idea & Themes)** —— 麦基故事学公式与 LitCharts 风格二元母题矩阵。
* **Dim 3：叙事构形与形式诗学 (Poetics & Structure)** —— 热奈特叙事学、罗兰·巴特 S/Z 叙事代码与信物象征网络。
* **Dim 4：人物星系与心理深渊 (Character Constellation)** —— 弗莱原型批评、悲剧缺陷（Hamartia）与命运弧光。
* **Dim 5：当代回响与阅读指南 (Refiguration & Field Guide)** —— 保罗·利科 Mimesis 3 与专业阅读避坑建议。

### 3. 创作者透视仪表盘（Dramatic Analytics Dashboard）
* **麦基全书价值振荡波形（Value Curve）**：量化全书章节极性流动（$+2$ 极乐/大胜, $+1$ 进展, $0$ 平台, $-1$ 挫折, $-2$ 绝望/灾难），动态绘制高潮与低谷律动。
* **跨章伏笔张力弦（Foreshadowing Tension Chords）**：以半透明贝塞尔弧线跨章连接 `setup.hookId` 与 `payoff.relatedHookId`，直观透析悬念跨度。
* **交互透析与飞渡**：悬停触发高密度 Tooltip，点击瞬时双向飞渡居中定位对应节点与章节伴读卡片。

### 4. 全局联动防剧透渐进遮罩（Anti-Spoiler Progressive Reveal Mask）
* 设定阅读进度至第 N 章：
  1. 主画布上第 $N+1$ 章之后的事件节点自动暗化虚焦（`.spoiler-masked`）；
  2. 伴读侧边栏后续章节施加毛玻璃渐进锁（可手动一键解锁）；
  3. 全书全景解读终局分析与核心控制观念自动折叠保护。

---

## Bundled Scaffolding CLI & Tools

The skill provides ready-to-use Python CLI tools in `scripts/`:

### 1. Initialize a Project Scaffold
```bash
python scripts/storyline_cli.py init --title "作品名称" --topology orthogonal --id my_story --out-dir storylines/my_story
```
Generates `story_data.json` and a boilerplate `plot_ledger.md` under `storylines/my_story/`.

### 2. Add or Update Chapters (SOP V3.1)
```bash
python scripts/storyline_cli.py add-chapter \
  --data story_data.json \
  --id ch_01 \
  --index 1 \
  --title "第一章标题" \
  --volume "第一卷·风暴降临" \
  --time-span "1947年春" \
  --spatial-anchor "核心场景" \
  --focalization "第一人称" \
  --prose "连续优美的微缩叙事散文，字数200-350字，起承转合因果分明。" \
  --value-shift "+ ➔ -" \
  --themes "theme_freedom,theme_survival" \
  --nodes "n01,n02" \
  --quote "原著标志性台词"
```

### 3. Set Whole-Book Panoptic Dossier (SOP V3.1)
```bash
# Load complete dossier from JSON
python scripts/storyline_cli.py set-dossier --data story_data.json --from-json dossier.json

# Or set core controlling idea fields
python scripts/storyline_cli.py set-dossier \
  --data story_data.json \
  --controlling-idea "核心价值在决胜动因的驱动下最终胜出" \
  --core-value "自由意志 vs 体制异化" \
  --cause-mechanism "经年累月的坚忍信念与严密行动" \
  --master-synopsis "全书500字宏观总览梗概..."
```

### 4. Add or Modify Nodes with Chapter Links
```bash
python scripts/storyline_cli.py add-node \
  --data story_data.json \
  --id n01 \
  --fabula 1 \
  --syuzhet 1 \
  --era 0 \
  --time-label "Ch.01" \
  --lod 1 \
  --host-track 0 \
  --tracks 0,1 \
  --chapter-id ch_01 \
  --short-title "危机爆发决裂" \
  --title "完整事件标题" \
  --summary "详细因果梗概" \
  --characters "char_01"
```

### 5. Validate Dataset Compliance (SOP V3.1)
```bash
python scripts/storyline_cli.py validate --data story_data.json
```
Performs structural, causal, chapter integrity, hook closure, and DIMENSION-5 schema validation.

### 6. Build Standalone HTML Application & Sync Dashboard
```bash
python scripts/storyline_cli.py build --data storylines/my_story/story_data.json --output storylines/my_story/my_story_storyline.html
```
Compiles a zero-dependency, self-contained interactive HTML visualization application (`storylines/<storyname>/<storyname>_storyline.html`) with Tri-Modal views, and automatically synchronizes the root homepage dashboard at `storylines/index.html`.

### 7. Refresh Storylines Homepage Dashboard
```bash
python scripts/storyline_cli.py dashboard --dir storylines/
```
Scans all story directories under `storylines/`, extracts structured metadata, and regenerates the unified standalone homepage dashboard (`storylines/index.html`).

---

## Reference Guides

* **[SOP V3.1 Specification](references/sop.md)**: Full theoretical foundation, Phase -1 to Phase 3 protocols, and quality standards.
* **[Dataset Schema V3.1](references/schema.md)**: TypeScript definitions and JSON Schema constraints for `NarrativeChapter`, `BookInterpretationDossier`, and bidirectional indexing.
* **[Topology & Dynamic Track Lifecycle](references/topology_guide.md)**: Deep dive into the 4 topology types, dynamic track branching rules, and SVG coordinate calculations.
* **[Multi-Agent Prompts Suite](references/prompts.md)**: Ready-to-invoke system prompts for Phase -1 Macro Blueprint, Phase 0 Chain-of-Density extraction, and Reducer auditing.
