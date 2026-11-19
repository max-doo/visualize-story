# 小说与电影多线时间轴可视化与全景解读标准作业程序 (SOP V3.1)

> **版本定位**：SOP V3.1 全链路生产级 Agent 架构（Phase -1 宏观蓝图先行注入 + 双轨 Chain-of-Density 分章提取 + DIMENSION-5 全书全景解读 + 三级自适应 Summary LOD 章节流光伴读 + 剧作学波形与伏笔张力仪表盘 + 全局联动防剧透遮罩）。
>
> **适用场景**：作为标准工作流规范交付给 AI Agent，用于构建自动化的小说、电影、剧集多线时间轴分析、章节流光伴读与全书全景解读可视化应用。

---

## 目录 (Table of Contents)

- [一、 Skill 全局架构总览（End-to-End Agentic Pipeline）](#一-skill-全局架构总览end-to-end-agentic-pipeline)
- [二、 理论底座：叙事学与剧作论的工程化映射](#二-理论底座叙事学与剧作论的工程化映射)
- [三、 前置先导阶段（Phase -1）：全局宏观意向蓝图提取 (Macro Blueprint Extraction)](#三-前置先导阶段phase--1全局宏观意向蓝图提取-macro-blueprint-extraction)
- [四、 结构化事实底座提炼（Phase 0）：双轨切片、事实锚定与 Map-Reduce 压缩协议](#四-结构化事实底座提炼phase-0双轨切片事实锚定与-map-reduce-压缩协议)
- [五、 叙事拓扑建模（Phase 1）：四大拓扑选型与复调群像分流决策](#五-叙事拓扑建模phase-1四大拓扑选型与复调群像分流决策)
- [六、 节点筛选与交汇判定（Phase 2）：三级分形 LOD 架构与交汇判定算法](#六-节点筛选与交汇判定phase-2三级分形-lod-架构与交汇判定算法)
- [七、 章节伴读体系与 Summary LOD 自适应变焦 (SOP V3.1)](#七-章节伴读体系与-summary-lod-自适应变焦-sop-v31)
- [八、 全书全景深度解读（DIMENSION-5）方法论体系 (SOP V3.1)](#八-全书全景深度解读dimension-5方法论体系-sop-v31)
- [九、 剧作学波形与伏笔张力仪表盘 (SOP V3.1)](#九-剧作学波形与伏笔张力仪表盘-sop-v31)
- [十、 全局联动防剧透遮罩机制 (Anti-Spoiler Protection)](#十-全局联动防剧透遮罩机制-anti-spoiler-protection)
- [十一、 前端可视化与交互设计规范（UI/UX 设计铁律）](#十一-前端可视化与交互设计规范uiux-设计铁律)
- [十二、 数据契约与校验规范指引 (Data Contract Specification)](#十二-数据契约与校验规范指引-data-contract-specification)
- [十三、 Multi-Agent 系统提示词套件指引 (Prompts Suite)](#十三-multi-agent-系统提示词套件指引-prompts-suite)
- [十四、 子代理派发与上下文防爆协议 (Subagent Dispatch & Context Guardrail Protocol)](#十四-子代理派发与上下文防爆协议-subagent-dispatch--context-guardrail-protocol)

---

## 一、 Skill 全局架构总览（End-to-End Agentic Pipeline）

为彻底解决大模型「凭记忆胡编乱造时序」、「超长原著层级摘要复合误差放大（Compounding Error Propagation）」以及「单次抽取引发严苛格式与优美散文注意力竞争（Attention Dilution）」三大痛点，本 Skill 严格遵循以下**五阶流水线架构**：

```
                    [输入：原著长文本 / 模糊作品名]
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ Phase -1: 全局宏观意向蓝图提取 (Macro Blueprint Extraction)      │
│  • 提炼全书核心控制观念 (McKee Controlling Idea 公式)            │
│  • 固化 3~5 个标准二元对抗母题字典 (Dialectical Theme Registry) │
│  • 确定全书宏观分卷 / 大幕划分 (Volume / Act Structure)          │
└─────────────────────────────────────────────────────────────────┘
                                 │
                 ┌───────────────┴───────────────┐
                 │ 下发全局母题字典与宏观时序约束  │
                 ▼                               ▼
┌─────────────────────────────────┐   ┌─────────────────────────────────┐
│ Worker 1 (Ch.01 - 05)           │   │ Worker N (Ch.X - Y)             │
│ [Stage A: 事实抽取]             │   │ [Stage A: 事实抽取]             │
│  提取：时空锚标、核节拍、信物、   │   │  提取：时空锚标、核节拍、信物、   │
│  伏笔ID (Setup/Payoff)          │   │  伏笔ID (Setup/Payoff)          │
│ [Stage B: 因果散文密度压缩]     │   │ [Stage B: 因果散文密度压缩]     │
│  严格基于 Stage A 事实，注入     │   │  严格基于 Stage A 事实，注入     │
│  母题标签，生成 200~350字散文   │   │  母题标签，生成 200~350字散文   │
│  ➜ 必须将结果写入磁盘 chunks/   │   │  ➜ 必须将结果写入磁盘 chunks/   │
└─────────────────────────────────┘   └─────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ Reducer Agent: 全局实体对齐 + 伏笔跨章闭环校验 + 语义一致性审计  │
│  • 语义自检：检查散文情绪与 valueChargeShift 标记是否一致       │
│  • 伏笔闭环：核对 setup.hookId 与 payoff.relatedHookId 跨章连线 │
└─────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ Phase 1-3: 叙事拓扑建模 ➔ 渲染交付三态全景 HTML 交互引擎        │
│  • 章节流光伴读抽屉 (三级变焦 Summary LOD + 沉浸散文/结构透析) │
│  • 全书全景解读智库 (DIMENSION-5 五维深度透析)                  │
│  • 创作者剧作仪表盘 (麦基全书价值振荡波形 + 跨章伏笔张力弦)     │
│  • 全局联动防剧透遮罩 (渐进式解锁与暗化虚焦)                   │
└─────────────────────────────────────────────────────────────────┘
```

### 核心第一性原理：数据层与呈现层的彻底解耦

$$
\text{Raw Text / Web Corpus} \xrightarrow[\text{先导宏观意图 + 两段式提取}]{\text{Phase -1 \& 0}} \underbrace{\text{Canonical Plot Ledger + Chapters + Dossier}}_{\text{Intermediate \& Data Layer (因果结构化底座)}} \xrightarrow[\text{LOD变焦 + 双模排版}]{\text{Phase 1-3}} \underbrace{\text{Tri-Modal View Engine}}_{\text{View Layer (人本文学流光交互)}}
$$

---

## 二、 理论底座：叙事学与剧作论的工程化映射

基于 Phase 0 产出的事实账本，Agent 进入叙事建模阶段。所有的「分轨、选点、连线」规则均建立在四大经典叙事学与电影剧作理论之上：

| 时间轴工程问题 | 叙事学 / 剧作论理论来源 | 核心概念定义 | 转化为 Skill 的工程判定标准 |
| :--- | :--- | :--- | :--- |
| **1. 节点去留**<br>*(选什么事件上主轴)* | **罗兰·巴特 (Roland Barthes)**<br>《叙事结构分析导论》<br>**查特曼 (Seymour Chatman)** | **核事件 (Kernels)**<br>vs.<br>**卫星事件 (Satellites)** | **因果断裂测试**：如果删掉该事件，后续主线剧情是否无法成立？<br>• **核事件 (Kernels)**：开启或关闭叙事分支的抉择/转折点 $\rightarrow$ **入选为主轴节点（L1/L2）**。<br>• **卫星事件 (Satellites)**：渲染气氛、丰满人设的细节 $\rightarrow$ **折叠为 L3 微距节点或收入人物卡**。 |
| **2. 节点权重**<br>*(哪些是重大转折)* | **罗伯特·麦基 (Robert McKee)**<br>《故事》(Story) | **价值负荷正负转换**<br>*(Value Charge Reversal)*<br>**不可逆点** | **价值极性翻转测试**：事件前后，人物或阵营的核心处境是否发生正负颠倒（如：生$\leftrightarrow$死、自由$\leftrightarrow$奴役、信任$\leftrightarrow$背叛）且无法撤回？幅度越大，节点层级越高。 |
| **3. 轨道划分**<br>*(怎么分故事线)* | **好莱坞剧作 A/B/C Plot 理论**<br>**巴赫金 (Mikhail Bakhtin)**<br>《陀思妥耶夫斯基诗学问题》 | **主副线正交结构**<br>vs.<br>**复调群像 (Polyphony)** | • **单核主角作品**：按 **A线（外显任务）+ B线（内在主题/情感）+ C线（社会环境/副线）** 划分。<br>• **复调群像作品**：按独立运作的**视角人物群（POV）或权力阵营**划分，并赋予轨道动态生灭周期。 |
| **4. 时空双轴**<br>*(如何处理倒叙/插叙)* | **俄国形式主义 (托马舍夫斯基)**<br>**热奈特 (Gérard Genette)**<br>《叙事话语》 | **本事/故事时序 (Fabula)**<br>vs.<br>**情节/叙事时序 (Syuzhet)** | 每个节点同时携带两个排序索引：`fabulaOrder`（物理时间的先后顺序）与 `syuzhetOrder`（原著章节/镜头出场的先后顺序），支持前端一键切换。 |

---

## 三、 前置先导阶段（Phase -1）：全局宏观意向蓝图提取 (Macro Blueprint Extraction)

为消除自下而上层级摘要产生的误差雪崩（Compounding Error Propagation），在各章节 Worker 启动抽取前，主控 Agent 必须依据全书序言、目录、大纲或权威资料，先行提炼并固化全书的**《宏观意向蓝图》（Macro Blueprint）**，向下游各分章提取器下发先验语义约束：

### 1.1 核心控制观念提取（McKee Controlling Idea 公式）
严格按罗伯特·麦基故事学公式进行形式化提炼：
$$
\text{Controlling Idea} = \text{终极价值极性 (Value Charge)} + \text{主导实现因果 (Dominant Cause)}
$$
* **核心价值对**：明确全书最终胜出的一方与沦陷的一方（如 `自由意志与精神希望 vs 极权官僚与体制化冷漠`）；
* **因果驱动机制**：说明最终导致该价值胜出的核心动力（如 `通过二十年如一日的地质锤隐忍挖掘与精神超越`）。

### 1.2 固化 3~5 个标准二元对抗母题字典（Canonical Dialectical Theme Registry）
为避免各章节 Worker 主题标签词汇发散、各说各话，主控 Agent 预先固化全书母题字典：
* 每个母题定义：`id`（如 `theme_freedom`）、`name`（4-6字，如 `自由与救赎`）、`thesis`（正题立场）、`antithesis`（反题立场）、`color`（主题 HEX 色彩）；
* Worker 在抽取章节时，`activeThemes` 必须严格引用该字典中的合法 ID。

### 1.3 宏观分卷与大幕划分（Volume / Act Hierarchy）
建立作品的宏观层级划分（如《三体》三部曲或多幕结构），为后续 Summary LOD 2 的中观篇章变焦提供骨架。

*(执行 Prompt 详见 [prompts.md#prompt-0-phase--1-macro-blueprint-extractor](prompts.md#prompt-0-phase--1-macro-blueprint-extractor))*

---

## 四、 结构化事实底座提炼（Phase 0）：双轨切片、事实锚定与 Map-Reduce 压缩协议

在进入任何时间轴设计之前，Agent 必须先通过 **Phase 0** 构建一份事实准确、时序严密的**《中间态结构化剧情账本》（`plot_ledger.md`）**。

### 0.1 输入路由决策器（Input Router）

| 路由分支 | 触发条件 | 核心执行策略 |
| :--- | :--- | :--- |
| **路径 A：原著长文本分治路径**<br>*(Raw Material Map-Reduce)* | 用户上传了小说全文（TXT/MD/EPUB/PDF）、完整剧本或长篇大纲（通常 $>15,000$ 字）。 | 启动 **「章节边界切分 + 多 Worker 并行结构化提取 + Reducer 汇总对齐」** 流程。 |
| **路径 B：联网深度调研路径**<br>*(Web Search Grounding)* | 用户仅提供作品名称（如“把《漫长的季节》做成时间线”），或上传的材料不完整。 | 启动 **「三层递进式 Web Search 检索」**，拉取分章/分集梗概、人物百科与时间线考据，交叉验证后合成为中间账本。 |
| **路径 A+B：混合校验路径**<br>*(Hybrid Mode)* | 用户上传了部分原著/剧本，同时该作品存在公开的复杂时间线设定。 | 以路径 A 原著提取为主，辅以路径 B 搜索公开的官方年表校准客观时间（Fabula）。 |

---

### 0.2 路径 A：超长原始文本的「分章切片 + 多 Worker 并行提炼」协议

> [!WARNING]
> **主会话行为硬性禁令 (Negative Constraint)**：
> 当原著文本总量 $> 15,000$ 字或章节数 $> 5$ 章时，**严禁在主会话中直接读取原著全文或逐章在主会话中进行循环抽取**！
> 主控 Agent **必须**根据 [第十四章子代理派发协议](#十四-子代理派发与上下文防爆协议-subagent-dispatch--context-guardrail-protocol) 调用子代理（如 `invoke_subagent` 或 `run_workflow`），将文本切片并行派发给独立的 Worker 处理。所有 Worker 的抽取成果必须写入本地磁盘文件（`scratch/chunks/chunk_{id}.json`），严禁在对话流中直接传递原始长文本。

#### Step 1：语义边界切分（Semantic Chunking）
* **按自然叙事单元切分**：优先按原著的**「章 / 回 / 卷 / 幕 / 集（Chapter / Act / Episode）」**切分。
* **粒度控制**：每个 Worker 处理的文本块（Chunk）控制在 **$8,000 \sim 20,000$ 字（约 $10\text{k} \sim 25\text{k}$ Tokens）**。若单章过短，按 **每 $5 \sim 8$ 章合并为一个 Batch**；若单章过长，在场景转换空行处切分并保留 $300$ 字重叠窗口。

#### Step 2：Map 阶段——双轨 Chain-of-Density 抽取
* **Stage A（客观事实提炼 · Prompt 1-A）**：仅提取时空锚标（`chronotopes`）、核节拍（`kernel_beats`）、信物转移与跨章伏笔契约（`hooks`）。
* **Stage B（文学散文润色 · Prompt 1-B）**：基于 Stage A 事实，生成 200~350 汉字的自然叙事散文（`proseStory`），严禁破坏语流的显式标签。
* **写入磁盘**：输出保存至 `scratch/chunks/chunk_{chunk_id}.json`。

#### Step 3：Reduce 阶段——Reducer Agent 全局对齐与审计（Prompt 1-C）
1. **全局实体对齐（Entity Alias Resolution）**：统一映射角色 ID，消除同人异名。
2. **时序重排与双轴编号**：生成严格递增的 `fabulaOrder` 与 `syuzhetOrder`。
3. **伏笔跨章闭环校验（Hook Linkage Guardrail）**：强校验 `payoff.relatedHookId` 与对应 `setup.hookId` 的跨章连线。
4. **图文语义一致性自检（Semantic Consistency Guardrail）**：核对各章散文情感倾向与 `valueChargeShift` 标签是否一致。
5. **双向索引挂载（Bidirectional Indexing）**：为 `chapter.nodeIds` 建立底层事件节点强索引，并反向补齐 `node.chapterId`。

---

### 0.3 路径 B：无原始文本时的「Web Search 深度调研与交叉核验」协议

> [!WARNING]
> **主会话行为硬性禁令 (Negative Constraint)**：
> 当执行多轮全网检索、维基百科查证及分集梗概核验时，**严禁在主会话中直接进行大几十次连续搜索和网页抓取**！
> 主控 Agent **必须**派发独立的 `research` 角色子代理（加载 [prompts.md#prompt-3](prompts.md#prompt-3-chronology-grounding-researcher-path-b-web-search--verification)），在独立沙箱中完成事实核验并将考据成果写入磁盘（`scratch/grounding_dossier.md`）交付，避免主会话被海量搜索抓取噪音污染。

1. **第一轮：宏观骨架与分集/分章梗概检索**：搜索作品完整章节目录、分集剧情与百科词条。
2. **第二轮：客观故事线与多线交织考据检索**：专门搜索考证过的“故事内部客观年表（Chronological Storyline）”，区分 Fabula 与 Syuzhet。
3. **第三轮：人物关系网、关键转折点与经典台词补全**：核实人物生卒、同名区分、信物转移与高光台词。

---

### 0.4 Phase 0 标准交付物：《中间态结构化剧情账本》（`plot_ledger.md`）

Phase 0 交付标准 Markdown 格式账本，包含：
1. **全局人物与信物对齐注册表 (Entity Registry)**；
2. **按篇章/纪元划分的核事件流水账 (Chronological & Narrative Beat Sheet)**。

---

## 五、 叙事拓扑建模（Phase 1）：四大拓扑选型与复调群像分流决策

根据题材特征诊断拓扑形态，从以下 **4 种叙事拓扑模型** 中匹配最契合的一种：

| 拓扑类型 | 适用题材与代表作 | 推荐总轨道数 | 轨道划分维度 |
| :--- | :--- | :--- | :--- |
| **Type A：单核/双螺旋拓扑**<br>*(Dual-Helix)* | 独角戏、公路片、极简短篇<br>《肖申克的救赎》《老人与海》《1917》 | **1 ~ 2 条** | • **Track 0 (A-Plot)**：外在生存/行动推进线<br>• **Track 1 (B-Plot)**：内在信念/精神救赎线 |
| **Type B：正交主副线拓扑**<br>*(Orthogonal A/B/C)* | 家族史诗、商业电影、时代小说<br>《百年孤独》《教父》《霸王别姬》 | **3 ~ 5 条** | • **宏观环境轨**（时代兴衰）<br>• **核心冲突轨**（家族宿命/政治）<br>• **微观人性轨**（情欲/隐秘执念） |
| **Type C：复调群像分流拓扑**<br>*(Ensemble Polyphony)* | 多POV奇幻史诗、历史群像<br>《权力的游戏》《三国演义》《水浒传》《三体》 | **5 ~ 15+ 条**<br>*(同屏活跃 $\le 6$ 条)* | 按**独立阵营 / 地域势力 / 核心 POV** 划分，并启用**动态分支生命周期（分流诞生 / 合流归一 / 中途湮灭）**。 |
| **Type D：多层时空/嵌套拓扑**<br>*(Layered Spacetime)* | 科幻穿越、多重梦境、平行宇宙<br>《漫长的季节》《盗梦空间》《信条》《暗黑》 | **3 ~ 6 条** | 按**空间层级 / 梦境深度 / 时代纪元**划分，节点交汇代表跨时空干涉。 |

> **🚫 产物去工程化与语境隔离红线 (Zero Technical Jargon Redline)**：
> 1. **严禁在产物中暴露内部工程词**：时间线图谱面向的是最终读者、文学学者与影视创作者。底层的 `git-polyphony`、`spawnTracks`、`mergeTracks` 等为内部代码与 Schema 标识符。
> 2. **面向读者的文学语义映射规范**：
>    - 在所有 HTML 页面、标题副标（Tagline）、全书解读智库（`structureRationale`）、章节微缩散文及 UI 文本中，**严禁出现 “Git”、“Git分支”、“工程算法” 等软件开发用语**。
>    - 对外展示一律统一规范映射为正统叙事学术语：`git-polyphony` 统一展示为 **“复调群像分流拓扑”**；生命周期统一表述为 **“群像动态生灭”**、**“势力分流诞生”**、**“多线合流归一”** 与 **“中途湮灭覆灭”**。
>
> **深入技术指南**：关于轨道动态生命周期（`spawnTracks`、`mergeTracks`、`terminateTracks`）的底层坐标计算与 JSON 配置范式，请参阅专门技术文档 **[Topology Architecture & Dynamic Track Lifecycle Guide](topology_guide.md)**。

---

## 六、 节点筛选与交汇判定（Phase 2）：三级分形 LOD 架构与交汇判定算法

### 6.1 三级分形 LOD（Level of Detail）架构

| 层级 | 剧作理论对应 | 判定标准 | 数量规模 | 视觉渲染策略 |
| :--- | :--- | :--- | :--- | :--- |
| **L1：奇点级**<br>*(Act Climax)* | **幕高潮 / 全局奇点** | 彻底改写全书格局、引发轨道分叉或覆灭的全局转折点。 | 每个纪元 $2 \sim 4$ 个<br>（全书 $6 \sim 15$ 个） | 大号双层高亮圆环 + 脉冲光晕；永久置顶显示。 |
| **L2：核事件级**<br>*(Sequence Kernel)* | **序列转折点** | 单条或两条轨道上不可逆的因果转折点，构成主干骨架。 | 单卷/单季 $15 \sim 30$ 个 | 标准发光圆环；标准视图（L1+L2）下默认展开。 |
| **L3：卫星级**<br>*(Scene Beat)* | **场景名场面 / 伏笔细节** | 人物高光时刻、关键信物登场、草蛇灰线伏笔细节。 | 按需扩展，不设硬上限 | 小号精致圆点；仅在全景模式或单人轨迹追踪时浮现。 |

> **分卷切片协议（Sub-Canvas Pagination）**：若数据集中包含超过 $45$ 个 L1+L2 节点，应用顶栏必须生成「纪元/卷切换器（Era Tabs）」，支持全书宏观鸟瞰与分卷高密子画布无缝切换。

### 6.2 多线交叉汇聚（Intersection）的 4 大判定机制

两条或多条轨道汇聚到同一节点时，必须满足以下 **4 种叙事交汇机制** 之一：
1. **机制 A：跨轨因果引爆（Causal Interference）**：轨道 $i$ 的事件直接成为轨道 $j$ 状态逆转的外部导火索。
2. **机制 B：多阵营正面碰撞（Multi-Faction Collision）**：属于不同轨道的核心人物在同地发生决战、审判或会盟。
3. **机制 C：麦高芬信物或核心人物跨轨跃迁（Cross-Track Migration）**：推动剧情的核心道具或人物发生轨道转移。
4. **机制 D：戏剧反讽与平行蒙太奇对位（Dramatic Counterpoint）**：表面独立的轨道在同一时刻形成强烈的主题共振或镜像反差。

### 6.3 宿主轨道归属算法（`hostTrack` Selection Rule）
交汇节点在画布上只能锚定在一条主列坐标 `hostTrack` 上：
1. **终结/分叉优先**：若触发了轨道的 `terminateTracks`（覆灭）或 `spawnTracks`（诞生），优先落在发生生命周期变更的轨道上；
2. **最大价值负荷优先**：选择承受最直接、最惨烈不可逆处境转折的轨道作为 `hostTrack`。

---

## 七、 章节伴读体系与 Summary LOD 自适应变焦 (SOP V3.1)

### 7.1 三级认知变焦机制（Summary LOD）
* **Summary LOD 1（宏观鸟瞰 · 2分钟）**：全书 500 字终极梗概 + 麦基控制观念一句话公式，建立全局心智坐标；
* **Summary LOD 2（中观篇章 · 5分钟）**：分卷（Volume）或大幕（Act）级流变梗概（每卷 200~300 字），展示大幕起承转合与阵营消长；
* **Summary LOD 3（微观章节 · 按需精读）**：逐章 200~350 字流光因果散文 + 双向飞渡联动。

### 7.2 沉浸散文 vs 结构透析双模引擎
* **📖 沉浸故事散文（默认）**：经典书籍流式排版，专注叙事流动感，微标下沉，阅读体验连贯自然；
* **🔬 结构透析透视（选配）**：展开专业仪表盘、麦基极性跃迁指示器（如 `+ ➔ -`）、跨章伏笔卡片与底层挂载节点。

---

## 八、 全书全景深度解读（DIMENSION-5）方法论体系 (SOP V3.1)

依托五大文学批评与剧作学理论底座：
1. **Dim 1：时代场域与创作前构 (Context & Genesis)** —— 保罗·利科 Mimesis 1 与新历史主义；
2. **Dim 2：终极冲突与控制观念 (Controlling Idea & Themes)** —— 麦基故事学公式与 LitCharts 风格二元母题矩阵；
3. **Dim 3：叙事构形与形式诗学 (Poetics & Structure)** —— 热奈特叙事学、罗兰·巴特 S/Z 叙事代码与信物象征网络；
4. **Dim 4：人物星系与心理深渊 (Character Constellation)** —— 弗莱原型批评与悲剧缺陷（Hamartia）；
5. **Dim 5：当代回响与阅读指南 (Refiguration & Field Guide)** —— 保罗·利科 Mimesis 3 与专业阅读避坑建议。

---

## 九、 剧作学波形与伏笔张力仪表盘 (SOP V3.1)

* **麦基全书价值振荡波形 (Value Curve)**：将各章节 `valueChargeShift` 量化为曲线（$+2$ 极乐/大胜, $+1$ 进展, $0$ 平台, $-1$ 挫折, $-2$ 绝望/灾难），动态绘制高潮与低谷律动；
* **跨章节伏笔张力弦 (Setup-Payoff Chords)**：以半透明贝塞尔弧线跨章连接 `setup.hookId` 与 `payoff.relatedHookId`，直观透析悬念跨度。

---

## 十、 全局联动防剧透遮罩机制 (Anti-Spoiler Protection)

设定阅读进度至第 N 章：
1. **伴读抽屉**：第 $N+1$ 章及之后的卡片施加毛玻璃渐进锁（支持手动一键解锁）；
2. **主画布**：第 $N+1$ 章之后的所有节点与连线进入暗化虚焦状态（`.spoiler-masked`）；
3. **全书解读**：终局结局剖析与控制观念自动折叠保护。

---

## 十一、 前端可视化与交互设计规范（UI/UX 设计铁律）

1. **画布零冗余原则（Zero Visual Clutter）**：
   - 画布节点旁**仅显示一个单行胶囊短标题（`shortTitle`，严格控制在 $6 \sim 10$ 个汉字）**。
   - 严禁堆砌长段落；所有详尽信息全部收纳进悬停/点击浮窗（Popover）。
2. **S 型三次贝塞尔曲线连线算法**：平滑偏转汇入圆心，并在离开节点后平滑回归原轨道。
3. **Hover 预览与 Click 锁定无闪烁交互**：禁止在交互时通过 `innerHTML` 全量刷新 DOM，必须通过原地更新 CSS Class 与 SVG 属性保持平滑。
4. **单人/信物生命轨迹追踪**：高亮金色流动虚线（Animated Dashed Bezier Curve），无关节点半透明暗化。
5. **100% 离线自包含**：单 HTML 文件零外部 CDN 依赖，必须能在完全离线状态下正常交互与渲染。

---

## 十二、 数据契约与校验规范指引 (Data Contract Specification)

为保持系统内部严格的单一事实来源（SSOT），所有与 TypeScript 接口、JSON Schema、字段强制约束及健康度评分相关的规范，均收拢于专门契约文档中：

👉 **请统一参阅：[Narrative Storyline Dataset Schema (schema.md)](schema.md)**

该契约文档定义了：
- `NarrativeStorylineDatasetV3` 顶层数据结构；
- `NarrativeTrack`、`NarrativeEra`、`NarrativeNode`、`CharacterDossier`；
- `NarrativeChapter`（SOP V3.1 伴读章节流）；
- `BookInterpretationDossier`（SOP V3.1 DIMENSION-5 智库）；
- 7 项硬性校验约束与 4 项数据密度质量守则。

---

## 十三、 Multi-Agent 系统提示词套件指引 (Prompts Suite)

在实际执行流水线任务时，不同子 Agent 的系统提示词严格解耦维护于专门提示词仓库中：

👉 **请统一参阅：[Multi-Agent Prompts Suite (prompts.md)](prompts.md)**

提示词模块与本 SOP 流程映射如下：
- **Phase -1（宏观意向蓝图）** $\rightarrow$ [Prompt 0: Macro Blueprint Extractor](prompts.md#prompt-0-phase--1-macro-blueprint-extractor)
- **Phase 0-A（客观事实抽取）** $\rightarrow$ [Prompt 1-A: Fact & Beat Extractor](prompts.md#prompt-1-a-phase-0-a-fact--beat-extractor)
- **Phase 0-B（文学散文润色）** $\rightarrow$ [Prompt 1-B: Density Prose Synthesizer](prompts.md#prompt-1-b-phase-0-b-density-prose-synthesizer)
- **Phase 0-C（全局对齐审计）** $\rightarrow$ [Prompt 1-C: Reducer Agent](prompts.md#prompt-1-c-phase-0-c-reducer-agent--semantic-guardrail)
- **全景解读智库生成** $\rightarrow$ [Prompt 2: DIMENSION-5 Synthesizer](prompts.md#prompt-2-whole-book-interpretation-dossier-synthesizer)
- **路径 B 外部联网考据** $\rightarrow$ [Prompt 3: Chronology Grounding Researcher](prompts.md#prompt-3-chronology-grounding-researcher-path-b-web-search--verification)
- **故事线与三态应用构建** $\rightarrow$ [Prompt 4: Topology Architect & Storyline Builder](prompts.md#prompt-4-topology-architect--storyline-builder-phases-1-3)
- **全链路质量工程审计** $\rightarrow$ [Prompt 5: Quality & Integrity Auditor](prompts.md#prompt-5-quality--integrity-auditor-sop-v31-compliance-auditor)

---

## 十四、 子代理派发与上下文防爆协议 (Subagent Dispatch & Context Guardrail Protocol)

为了确保 AI Agent 在执行长篇文学与复杂影视故事线任务时不发生**上下文腐蚀（Context Rotting）**与**执行退化**，必须执行以下强制调度规约：

### 14.1 任务分工与会话权责矩阵

| 任务流水线阶段 | 执行宿主 (Host) | 工具形态 / 调用方式 | 职责定义与隔离原因 |
| :--- | :---: | :---: | :--- |
| **Phase -1: 宏观意向蓝图提取** | **主会话 (Main Session)** | 主模型直接生成 | 耗费 Token 少（< 1k），提炼核心控制观念与 3~5 个母题字典，作为全局根约束常驻主会话。 |
| **Phase 0 (路径 A): 分章事实抽取与微缩散文** | **独立 Worker 子代理**<br>*(强制派发)* | `invoke_subagent` / `run_workflow` / `swarm` | **严禁在主会话处理！** 面对 $>1.5$ 万字原著，必须按每 $5 \sim 8$ 章切片派发给独立的 Worker 并行提取，结果持久化为磁盘 JSON 文件。 |
| **Phase 0 (路径 B): 外部深度考据与调研** | **独立 Research 子代理**<br>*(强制派发)* | `invoke_subagent` (Role: `research`) | **严禁在主会话连续搜索！** 将数十次 Web Search、分集剧情抓取与网页解析封印在独立沙箱中，输出精炼账本至磁盘。 |
| **Phase 0-C: Reducer 全局对齐与封印** | **主会话 或 独立 Reducer** | 读取磁盘 `chunks/` 汇总 | 仅读取磁盘中提取完成的结构化片段，执行轻量实体映射、伏笔闭环校验与反向索引补全。 |
| **Phase 1~3: 校验与 HTML 渲染交付** | **主会话 (Main Session)** | 命令行直接执行 Python CLI 工具 | 直接调用 `storyline_cli.py validate` 与 `storyline_cli.py build`，确定性生成单文件 HTML，不耗费 LLM 生成 Token。 |
| **Phase 5: 规范与全量质量审计** | **独立 Auditor 子代理**<br>*(推荐派发)* | `invoke_subagent` (Prompt 5) | 由独立无记忆干扰的 Auditor 对产物进行盲审，输出合规性报告，杜绝主模型“自产自评”的虚假自信。 |

### 14.2 物理落盘交付协议 (File-based Handover Protocol)

各代理之间传递中间态数据必须**基于本地文件系统（File-based Handover）**，禁止在会话消息通道内搬运大规模原始文本：

```
[Main Session / Controller]
       │
       ├─► 派发 Phase 0 Worker 1 ──► 写入磁盘: scratch/chunks/chunk_01.json
       ├─► 派发 Phase 0 Worker 2 ──► 写入磁盘: scratch/chunks/chunk_02.json
       ├─► 派发 Phase 0 Worker N ──► 写入磁盘: scratch/chunks/chunk_0N.json
       │
       ▼ (等待所有后台子任务就绪)
[Reducer / Controller]
       │
       ├─► 仅读取 scratch/chunks/*.json
       ├─► 整合生成: story_data.json & plot_ledger.md
       │
       ▼
[CLI Builder Engine]
       ├─► 编译产出: storylines/<storyname>/<storyname>_storyline.html
       └─► 自动同步大盘: storylines/index.html
```

1. **子代理只写盘、不贴长文**：子代理完成切片提取或调研后，通过文件读写工具将数据持久化到本地路径，返回给主会话的消息仅包含摘要、状态与写入文件的绝对路径。
2. **输出目录与归档规范**：
   - 统一输出根目录：`storylines/`
   - 各故事独立故事线应用：`storylines/<storyname>/<storyname>_storyline.html`
   - 故事线全局首页大盘：`storylines/index.html` (全景图谱卡片与速览详情抽屉)
   - 提取切片：`storylines/{project}/chunks/chunk_{chunk_id}.json` 或 `scratch/chunks/`
   - 考据底座：`storylines/{project}/grounding_dossier.md`
   - 审计报告：`storylines/{project}/audit_report.md`
