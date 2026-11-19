# 小说与电影多线时间轴可视化 Skill 标准作业程序 (SOP V3.0)

> **版本定位**：V3.0 全链路生产级 Agent 架构（双路径事实核查与多 Worker 分治压缩 + 叙事学动态拓扑 + 三级 LOD 分形渲染）
>
> **适用场景**：可直接作为蓝图文档交付给 AI Agent（如 Claude Code / Cursor / LangGraph / 自定义 Skill 引擎），用于构建自动化的小说、电影、剧集多线时间轴分析与可视化生成 Skill。

---

## 一、 Skill 全局架构总览（End-to-End Agentic Pipeline）

为彻底解决大模型「凭记忆胡编乱造时序」与「超长原著撑爆上下文」两大痛点，本 Skill 严禁跳过事实核查直接生成时间轴，必须遵循以下**四阶流水线架构**：

```
                   ┌─── [路径 A：用户提供长文本/原著] ──► 章节切片器 ──► 多 Worker 并行提炼 (Map) ─┐
[用户输入] ──► [路由决策]                                                                        ├──► [统一中间态：《结构化剧情账本》]
                   └─── [路径 B：仅提供作品名/模糊指令] ──► Web Search 分层检索与交叉核验 ─────────┘               │
                                                                                                                  ▼
[交付 HTML 交互引擎] ◄── [Phase 3: 视图渲染] ◄── [Phase 2: LOD 节点与交汇计算] ◄── [Phase 1: 叙事拓扑与 Git 轨道建模]
```

### 核心第一性原理：数据层、中间层与视图层三层解耦

$$
\text{Raw Text / Web Corpus} \xrightarrow{\text{Map-Reduce / Search}} \underbrace{\text{Canonical Plot Ledger}}_{\text{Intermediate Layer (事实底座)}} \xrightarrow{\text{Narratology}} \underbrace{\text{Topology + Fractal Nodes}}_{\text{Data Layer (叙事模型)}} \xrightarrow{\text{Render}} \underbrace{\text{Interactive Storyline}}_{\text{View Layer (视觉交互)}}
$$

---

## 二、 前置阶段（Phase 0）：双路径素材获取、事实锚定与 Map-Reduce 压缩协议

在进入任何时间轴设计之前，Agent 必须先通过 **Phase 0** 构建一份事实准确、时序严密的**《中间态结构化剧情账本》（`plot_ledger.md`）**。

### 0.1 输入路由决策器（Input Router）

Agent 接收到任务后，首先根据输入条件选择执行路径：

| 路由分支 | 触发条件 | 核心执行策略 |
| :--- | :--- | :--- |
| **路径 A：原著长文本分治路径**<br>*(Raw Material Map-Reduce)* | 用户上传了小说全文（TXT/MD/EPUB/PDF）、完整剧本或长篇大纲（通常 $>15,000$ 字）。 | 启动 **「章节边界切分 + 多 Worker 并行结构化提取 + Reducer 汇总对齐」** 流程。 |
| **路径 B：联网深度调研路径**<br>*(Web Search Grounding)* | 用户仅提供作品名称（如“把《漫长的季节》做成时间线”），或上传的材料不完整。 | 启动 **「三层递进式 Web Search 检索」**，拉取分章/分集梗概、人物百科与时间线考据，交叉验证后合成为中间账本。 |
| **路径 A+B：混合校验路径**<br>*(Hybrid Mode)* | 用户上传了部分原著/剧本，同时该作品存在公开的复杂时间线设定。 | 以路径 A 原著提取为主，辅以路径 B 搜索公开的官方年表校准客观时间（Fabula）。 |

---

### 0.2 路径 A：超长原始文本的「分章切片 + 多 Worker 并行提炼」协议

当面对数十万乃至数百万字的原著文本时，严禁将全文直接塞入单次 Context。必须采用 **Map-Reduce 分布式提炼协议**：

#### Step 1：语义边界切分（Semantic Chunking）
* **按自然叙事单元切分**：使用正则表达式或目录解析，优先按原著的**「章 / 回 / 卷 / 幕 / 集（Chapter / Act / Episode）」**进行切分。
* **粒度控制**：每个 Worker 处理的文本块（Chunk）控制在 **$8,000 \sim 20,000$ 字（约 $10\text{k} \sim 25\text{k}$ Tokens）**。若单章过短（如网文每章 $2,000$ 字），则按 **每 $5 \sim 8$ 章合并为一个 Batch** 分配给一个 Worker；若单章过长，则在场景转换空行处切分，并保留首尾 $300$ 字的重叠窗口（Overlap）。

#### Step 2：Map 阶段——多 Worker 独立结构化提取（严禁普通文学摘要！）
> **关键工程铁律**：普通文学摘要会丢失“时间刻度”、“信物交接”与“伏笔因果”。每个并行 Worker 必须扮演**「叙事节拍提取器（Narrative Beat Extractor）」**，仅按固定 Schema 提取以下 6 项硬核要素：

1. **章节/序列标识（`chunk_id` & `syuzhet_index`）**：记录该片段在原著中的出场位置（如 `第12-15章`）。
2. **故事内时间锚点（`fabula_time_clues`）**：提取文中明确提及的所有绝对或相对时间词（如 `三年后`、`1997年秋`、`次日清晨`、`闪回：二十年前`），用于后续还原客观时间线。
3. **核事件节拍列表（`kernel_beats`）**：每个节拍必须包含：
   * `who`：参与人物（记录原名及本段出现的别名/称号）。
   * `where`：发生地点 / 空间层级。
   * `action_and_reversal`：核心冲突与**不可逆的结果转变**（如：结盟、背叛、死亡、真相揭露、地位颠覆）。
   * `value_charge`：处境正负转换标记（如 `+ ➔ -`、`-- ➔ ++`）。
4. **视觉信物与麦高芬追踪（`totems_and_macguffins`）**：记录关键物品（如戒指、信件、凶器、羊皮卷）在本章的**首次出现、持有人转移或损毁**。
5. **跨章因果钩子（`causal_hooks`）**：
   * `setup`（埋下悬念/伏笔）：本章发生但尚未解释原因或未产生后果的事件。
   * `payoff`（回收伏笔/揭晓真相）：本章揭晓了前文某事件的幕后真凶或因果。
6. **原著高光金句（`verbatim_quotes`）**：摘录 $1 \sim 2$ 句最具代表性的原著原话。

#### Step 3：Reduce 阶段——主控 Agent 汇总、实体对齐与因果缝合
所有 Worker 完成并行提炼后，由 Reducer Agent 汇总所有分章 JSON/Markdown，执行三项清洗：
1. **全局实体对齐（Entity Alias Resolution）**：将不同 Worker 提取的同人不同名（如 `艾德` / `奈德` / `史塔克公爵`）统一映射到唯一的标准 `char_id`。
2. **时序重排与双轴编号**：根据各章提取的 `fabula_time_clues`（特别是“闪回”、“插叙”、“多年前”标注），为所有节拍赋予全局递增的 **`fabulaOrder`（客观故事发生序）** 与 **`syuzhetOrder`（原著出场序）**。
3. **伏笔-回收配对（Setup-Payoff Linking）**：将前文 Worker 标记的 `setup` 与后文 Worker 标记的 `payoff` 串联，作为后续判定“多线交叉点”的直接证据。

---

### 0.3 路径 B：无原始文本时的「Web Search 深度调研与交叉核验」协议

当用户未提供原著文本时，Agent **绝对禁止直接凭内置记忆输出时间轴**，必须调用搜索工具（Web Search）执行**三轮递进式检索**：

#### 第一轮：宏观骨架与分集/分章梗概检索（Macro & Episode Synopsis）
* **检索目标**：获取作品的完整章节目录、分集剧情介绍（Episode Guide）、百科词条（Wikipedia / Fandom Wiki / 豆瓣分集短评 / 百度百科分集剧情）。
* **Query 构造范式**：
  * `"{作品名}" 分章梗概 OR 章节内容总结 OR 剧情梳理`
  * `"{Work Title}" episode guide OR chapter summary wiki`

#### 第二轮：客观故事线与多线交织考据检索（Chronology & Storyline Verification）
* **检索目标**：专门针对非线性叙事、多阵营交错作品，搜索前人或学术界已考证过的**“故事内部客观年表（Chronological Storyline）”**。
* **Query 构造范式**：
  * `"{作品名}" 完整故事线 梳理 OR 编年史 OR 剧情解析`
  * `"{Work Title}" chronological storyline explained OR plot structure analysis`

#### 第三轮：人物关系网、关键转折点与经典台词补全（Entity & Quote Enrichment）
* **检索目标**：核实同名人物区分、核心人物生卒年/结局、关键麦高芬道具流转路径及原著标志性台词。
* **交叉验证铁律（Cross-Verification）**：
  * 若大模型内置记忆与搜索到的分集梗概/维基百科发生时序冲突，**一律以搜索到的分集/分章权威梗概为准**。

---

### 0.4 Phase 0 唯一标准交付物：《中间态结构化剧情账本》（`plot_ledger.md`）

无论走路径 A 还是路径 B，Phase 0 结束时必须生成（或在内存中构建）如下标准格式的中间文档，作为后续生成时间轴的唯一事实依据：

```markdown
# 《{作品名称}》中间态结构化剧情账本 (Canonical Plot Ledger)

## 1. 全局人物与信物对齐注册表 (Entity Registry)
| 唯一ID (`char_id`) | 标准名称 | 常见别名/称号 | 所属阵营/代际 | 核心信物 (`Totem`) | 弧光起点 ➔ 弧光终点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `char_01` | ... | ... | ... | ... | ... |

## 2. 按篇章/纪元划分的核事件流水账 (Chronological & Narrative Beat Sheet)
### 纪元 I：{纪元名称}（对应原著范围：{Ch.01 - Ch.05}）
* **[Beat 01]**
  * **叙事序 (`syuzhetOrder`)**：1 | **故事客观序 (`fabulaOrder`)**：3（注：此处为倒叙开篇）
  * **时间刻度**：{具体年份/日期/章节}
  * **核心动作与不可逆转折**：{谁在什么地方做了什么，导致什么状态彻底改变}
  * **价值负荷转换**：`+ ➔ -`
  * **涉及人物 ID**：`[char_01, char_02]`
  * **视觉信物**：{具体道具或意象}
  * **原著金句**："{经典台词}"
  * **因果钩子**：{由哪个前置 Beat 触发 / 触发了后续哪个 Beat}
```

---

## 三、 理论底座：叙事学与剧作论的工程化映射

基于 Phase 0 产出的《结构化剧情账本》，Agent 进入叙事建模阶段。所有的「分轨、选点、连线」规则均建立在四大经典叙事学与电影剧作理论之上：

| 时间轴工程问题 | 叙事学 / 剧作论理论来源 | 核心概念定义 | 转化为 Skill 的工程判定标准 |
| :--- | :--- | :--- | :--- |
| **1. 节点去留**<br>*(选什么事件上主轴)* | **罗兰·巴特 (Roland Barthes)**<br>《叙事结构分析导论》<br>**查特曼 (Seymour Chatman)** | **核事件 (Kernels)**<br>vs.<br>**卫星事件 (Satellites)** | **因果断裂测试**：如果删掉该事件，后续主线剧情是否无法成立？<br>• **核事件 (Kernels)**：开启或关闭叙事分支的抉择/转折点 $\rightarrow$ **入选为主轴节点（L1/L2）**。<br>• **卫星事件 (Satellites)**：渲染气氛、丰满人设的细节 $\rightarrow$ **折叠为 L3 微距节点或收入人物卡**。 |
| **2. 节点权重**<br>*(哪些是重大转折)* | **罗伯特·麦基 (Robert McKee)**<br>《故事》(Story) | **价值负荷正负转换**<br>*(Value Charge Reversal)*<br>**不可逆点** | **价值极性翻转测试**：事件前后，人物或阵营的核心处境是否发生正负颠倒（如：生$\leftrightarrow$死、自由$\leftrightarrow$奴役、信任$\leftrightarrow$背叛）且无法撤回？幅度越大，节点层级越高。 |
| **3. 轨道划分**<br>*(怎么分故事线)* | **好莱坞剧作 A/B/C Plot 理论**<br>**巴赫金 (Mikhail Bakhtin)**<br>《陀思妥耶夫斯基诗学问题》 | **主副线正交结构**<br>vs.<br>**复调群像 (Polyphony)** | • **单核主角作品**：按 **A线（外显任务）+ B线（内在主题/情感）+ C线（社会环境/副线）** 划分。<br>• **复调群像作品**：按独立运作的**视角人物群（POV）或权力阵营**划分，并赋予轨道动态生灭周期。 |
| **4. 时空双轴**<br>*(如何处理倒叙/插叙)* | **俄国形式主义 (托马舍夫斯基)**<br>**热奈特 (Gérard Genette)**<br>《叙事话语》 | **本事/故事时序 (Fabula)**<br>vs.<br>**情节/叙事时序 (Syuzhet)** | 每个节点同时携带两个排序索引：`fabulaOrder`（物理时间的先后顺序）与 `syuzhetOrder`（原著章节/镜头出场的先后顺序），支持前端一键切换。 |

---

## 四、 Phase 1：叙事拓扑诊断与 Git 动态分支轨道建模

不同体裁的故事具有截然不同的拓扑形态。Agent 必须先对《结构化剧情账本》进行**拓扑诊断**，从以下 **4 种叙事拓扑模型**中匹配最契合的一种，动态决定轨道数量与生命周期：

### 4.1 四大叙事拓扑分类表

| 拓扑类型 | 适用题材与代表作 | 推荐总轨道数 | 轨道划分维度 |
| :--- | :--- | :--- | :--- |
| **Type A：单核/双螺旋拓扑**<br>*(Dual-Helix)* | 独角戏、公路片、极简短篇<br>《老人与海》《1917》《肖申克的救赎》 | **1 ~ 2 条** | • **Track 0 (A-Plot)**：外在生存/行动推进线<br>• **Track 1 (B-Plot)**：内在信念/精神救赎/核心关系线 |
| **Type B：正交主副线拓扑**<br>*(Orthogonal A/B/C)* | 家族史诗、标准商业电影、时代小说<br>《百年孤独》《教父》《霸王别姬》 | **3 ~ 5 条** | • **宏观环境轨**（时代/城镇兴衰）<br>• **核心冲突轨**（政治/战争/家族宿命）<br>• **微观人性轨**（情欲/成长/隐秘执念） |
| **Type C：复调群像与动态分支拓扑**<br>*(Git-Branch Polyphony)* | 多POV奇幻史诗、历史群像、多线黑色幽默<br>《权力的游戏》《三国演义》《水浒传》《低俗小说》 | **5 ~ 15+ 条**<br>*(动态生灭，同屏活跃 $\le 6$ 条)* | 按**独立阵营 / 地域势力 / 核心 POV 视角人物**划分，并启用 **Git 分支式生命周期（Spawn / Merge / Terminate）**。 |
| **Type D：多层时空/梦境嵌套拓扑**<br>*(Layered Spacetime)* | 科幻穿越、多重梦境、平行宇宙<br>《盗梦空间》《信条》《暗黑》《瞬息全宇宙》 | **3 ~ 6 条** | 按**空间层级 / 梦境深度 / 时间流速方向 / 平行宇宙分支**划分，节点交汇代表“跨层级干涉（如 Kick）”。 |

### 4.2 Git 分支式轨道生命周期（解决 $>5$ 条线的画布排布难题）

当作品属于 **Type C（复调群像，总轨道数 $>5$）** 时，严禁将所有轨道从头画到尾。必须为每条轨道配置 **Git 分支式生命周期属性**：

```
[Git 分支式动态轨道示意：避免超多轨道贯穿全图造成视觉灾难]

主轨 A (史塔克)  ●━━━━━━━●━━━━━━━┳━━━━━━━●━━━━━━━━━━━━━━━┳━━━━━━━●
                                 ┃ (分叉 Spawn)          ┃ (合流 Merge)
分支 B (罗柏军)                  ┗━━━●━━━●━━━✕ (覆灭)     ┃
                                                         ┃
分支 C (守夜人)  ●━━━━━━━●━━━━━━━●━━━━━━━●━━━━━━━━━━━━━━━┛
```

1. **分叉诞生 (`spawnTracks`)**：某支线或新阵营在某个核事件节点才正式独立登场（如奈德被斩首后，罗柏举兵独立分叉出【北境独立军线】）。此前该轨道不渲染线条。
2. **合流并轨 (`mergeTracks`)**：两条原本独立的支线在某个历史节点汇合为同一股力量（如《权游》私生子之战后【守夜人琼恩线】并入【史塔克主线】；或《水浒传》前 70 回各路好汉独立线在第 71 回合流为【梁山泊主线】）。
3. **中途覆灭 (`terminateTracks`)**：当某阵营团灭或核心视角人物死亡（如血色婚礼北境军覆灭、或《低俗小说》文森特被射杀），轨道在该节点下方绘制终止铭牌（`✕ 阵营覆灭`），立即停止向下延伸，释放画布视觉空间。

---

## 五、 Phase 2：三级 LOD 节点筛选与多线交汇（Intersection）判定算法

### 5.1 突破 30 个事件限制：三级分形 LOD（Level of Detail）架构

为了既能承载短篇电影（15 个节点），又能承载百万字巨著（200+ 个节点），所有事件按罗伯特·麦基的「幕—序列—场景」分形结构划分为三个 LOD 层级：

| 层级 | 剧作理论对应 | 判定标准 | 数量规模 | 视觉渲染策略 |
| :--- | :--- | :--- | :--- | :--- |
| **L1：奇点级**<br>*(Act Climax)* | **幕高潮 / 全局奇点**<br>激励事件、中点、终局 | 彻底改写全书格局、引发多条轨道分叉或覆灭的全局转折点。 | 每个纪元 $2 \sim 4$ 个<br>（全书 $6 \sim 15$ 个） | **大号双层高亮圆环 + 脉冲光晕**；在任何缩放级别下永久置顶显示。 |
| **L2：核事件级**<br>*(Sequence Kernel)* | **序列转折点**<br>巴特的「核心功能点」 | 单条或两条轨道上不可逆的因果转折点，构成故事主干骨架。 | 单卷/单季 $15 \sim 30$ 个 | **标准发光圆环**；在标准视图（L1+L2）下默认展开。 |
| **L3：卫星级**<br>*(Scene Beat)* | **场景名场面 / 伏笔节拍**<br>巴特的「催化功能点」 | 重要人物高光时刻、关键信物初次登场、草蛇灰线的伏笔细节。 | 按需扩展，不设硬上限 | **小号精致圆点**；仅在开启「L1-L3 全景模式」或「单人轨迹追踪」时浮现。 |

> **超长篇作品的分卷切片协议（Sub-Canvas Pagination）**：
> 若《结构化剧情账本》中包含超过 $45$ 个 L1+L2 节点（如《凡人修仙传》《冰与火之歌》全五卷），Agent 应在顶栏生成**「纪元/卷切换器（Era Tabs）」**，默认提供一个包含全书 L1+核心 L2 的「全书总览画布」，同时支持按卷切换进入高密度的分卷子画布。

---

### 5.2 多线交叉汇聚（Intersection）的 4 大判定机制

两条或多条轨道何时应当通过 **S 型三次贝塞尔曲线** 汇聚到同一个节点圆环上？必须满足以下 **4 种叙事交汇机制** 之一：

1. **机制 A：跨轨因果引爆（Causal Interference）**
   * 轨道 $i$ 的事件直接成为轨道 $j$ 状态逆转的外部导火索（如《百年孤独》中【战争抗争线】的“三千工人大屠杀”直接引发【马孔多兴衰线】的“四年十一个月大暴雨”）。
2. **机制 B：多阵营正面碰撞（Multi-Faction Collision）**
   * 属于不同轨道的核心人物在同一时空节点发生决战、会盟、审判或屠杀（如“贝勒大圣堂斩首”、“孪河城血色婚礼”）。
3. **机制 C：麦高芬信物或核心人物跨轨跃迁（Cross-Track Migration）**
   * 推动剧情的核心信物（MacGuffin）或关键人物从轨道 $i$ 转移至轨道 $j$（如《低俗小说》中马沙、文森特与拳手布奇在酒吧交接手提箱与假拳贿金）。
4. **机制 D：戏剧反讽与平行蒙太奇对位（Dramatic Counterpoint）**
   * 两条表面独立的轨道在同一时刻形成强烈的主题共振或镜像反差（如《百年孤独》第四代双胞胎在两个不同地点同一秒咽气并错换棺木）。

### 5.3 交汇节点的宿主轨道归属算法（`hostTrack` Selection Rule）

当一个节点涉及轨道集合 $T = \{t_1, t_2, \dots, t_k\}$ 时，圆环在物理画布上只能落在一个主坐标列 `hostTrack` 上（其余参与轨道通过 S 型曲线弯曲汇入该点）。`hostTrack` 按以下优先级确定：
1. **终结/分叉优先**：若该节点触发了某条轨道的 `terminateTracks`（覆灭）或 `spawnTracks`（诞生），优先落在发生重大生命周期变更的轨道或母轨上。
2. **最大价值负荷优先**：对比各参与轨道在该事件中的处境变化，选择**承受最直接、最惨烈不可逆后果**的那条轨道作为 `hostTrack`。

---

## 六、 Phase 3：前端可视化与交互设计规范（UI/UX 设计铁律）

生成的 HTML 单文件应用必须严格遵守 **“Let design speak for itself（让设计自己说话）”** 的极简高密度信息设计准则：

1. **画布零冗余原则（Zero Visual Clutter）**：
   * 画布上的节点旁**仅显示一个单行胶囊短标题（`shortTitle`，严格控制在 $6 \sim 10$ 个汉字）**。
   * **严禁**在画布节点旁堆砌长段落、章节号小字、人数统计或操作提示语。所有详尽信息（完整长标题、价值负荷、信物、剧情梗概、原著金句、关联人物胶囊）全部收纳进悬停/点击浮窗（Popover）。
2. **S 型三次贝塞尔曲线连线算法**：
   * 竖向时间轴中，每条轨道平时沿各自固定的横向坐标 $X_i$ 垂直向下延伸。
   * 当轨道 $i$ 参与位于 $(X_{\text{host}}, Y_r)$ 的跨轨交汇节点时，使用 SVG 三次贝塞尔曲线 `C` 指令平滑偏转汇入圆心，并在离开节点后平滑回归原轨道 $X_i$。
3. **Hover 预览与 Click 锁定无闪烁交互**：
   * **禁止在 `mouseenter` / `mouseleave` 时销毁或重绘节点 DOM（禁止使用 `innerHTML` 全量刷新）**，必须通过原地修改 CSS Class 与 SVG 属性（`updateActiveVisuals`）更新高亮状态，防止丢失 `mouseleave` 事件。
   * 未锁定时浮窗保持 `pointer-events: none`，鼠标移出节点、滚动画布或窗口失焦（`blur`）时立即自动消失；点击节点后锁定浮窗并开启 `pointer-events: auto`，允许用户点击浮窗内的人物胶囊打开【人物详情卡】。
4. **单人/信物生命轨迹追踪（Trajectory Dashed Line）**：
   * 选择任意人物或麦高芬信物后，自动在 SVG 顶层绘制一条贯穿其所有参与节点的**金色流动虚线（Animated Dashed Bezier Curve）**，其余无关节点自动半透明暗化。

---

## 七、 标准化数据契约（JSON Schema V3.0）

Skill 最终注入前端渲染引擎的数据结构必须符合以下 TypeScript / JSON 接口规范：

```typescript
interface NarrativeStorylineDatasetV3 {
  id: string;
  title: string;
  topologyType: 'dual-helix' | 'orthogonal' | 'git-polyphony' | 'layered-spacetime';
  defaultChronology: 'fabula' | 'syuzhet';

  // 1. 轨道定义
  tracks: Array<{
    id: number;
    name: string;        // 简短轨道名 (4-6字)
    icon: string;        // Emoji 图标
    color: string;       // 轨道主色 HEX
    badge: string;       // Tailwind 徽章样式类
    x: number;           // 竖向画布上的基准 X 坐标
  }>;

  // 2. 宏观纪元 / 幕定义
  eras: Array<{
    roman: string;       // 'Ⅰ', 'Ⅱ', 'Ⅲ'...
    name: string;        // 纪元短标题 (4-6字)
    sub: string;         // 章节/时间跨度副标题
  }>;

  // 3. 多级叙事节点
  nodes: Array<{
    id: string;
    fabulaOrder: number;   // 故事客观发生顺序 (1, 2, 3...)
    syuzhetOrder: number;  // 原著/电影出场顺序 (1, 2, 3...)
    eraIndex: number;      // 所属纪元索引 (0-based)
    timeLabel: string;     // 时间刻度标签 (如 'Ch.03' 或 'Day 1 · 09:00 AM')
    lod: 1 | 2 | 3;        // 1=幕奇点, 2=核事件, 3=卫星事件
    hostTrack: number;     // 节点圆环所在的宿主轨道 ID
    tracks: number[];      // 参与此节点交汇的所有轨道 ID 数组

    // 可选：Git 分支式生命周期控制
    spawnTracks?: Array<{ trackId: number; fromTrack: number; label: string }>;
    mergeTracks?: Array<{ trackId: number; intoTrack: number; label: string }>;
    terminateTracks?: Array<{ trackId: number; label: string }>;

    shortTitle: string;    // 画布胶囊短标题 (严格 6-10 字)
    title: string;         // 浮窗完整标题 (15-28 字)
    valueCharge: string;   // 麦基价值负荷转换 (如 '+ ➔ --', '-- ➔ ++')
    totem: string;         // 核心视觉信物 / 意象
    summary: string;       // 详细因果梗概 (60-120 字)
    quote: string;         // 原著标志性台词或旁白
    characters: string[];  // 关联人物/麦高芬 ID 列表
  }>;

  // 4. 人物与核心信物图鉴字典
  characters: Record<string, {
    id: string;
    name: string;
    en: string;            // 原文名或外号
    faction: string;       // 所属阵营 / 身份定位
    arc: string;           // 人物弧光公式 (如 '荣誉坚守 (+) ➔ 圣堂蒙难 (--)')
    totem: string;         // 象征信物
    tags: string[];        // 3-4 个核心宿命标签
    quote: string;         // 代表性语录
    bio: string;           // 人物生平与因果作用
    relations: string[];   // 关联人物 ID 数组
  }>;
}
```

---

## 八、 生产级 Multi-Agent Prompts 套件（供构建 Skill 直接调用）

在将本 SOP 转化为自动化 Skill 时，请按以下三个模块配置子 Agent 的 System Prompt：

### 8.1 Prompt 1：分章结构化提炼 Worker（用于路径 A 处理长文本切片）

```markdown
# Role: 叙事学分章结构化提炼 Worker (Narrative Beat Extractor)

你正在参与一部长篇作品的多 Worker 并行拆解任务。你将收到原著的第 `{chunk_range}` 部分文本。
请勿输出泛泛而谈的文学读后感，严格提取以下结构化叙事数据：

1. **时间锚点 (`fabula_time_clues`)**：列出本段文本中所有指示绝对时间、相对时间跨度或倒叙/闪回的原话线索。
2. **核事件节拍 (`kernel_beats`)**：按出场顺序提取本段所有推动剧情发生不可逆改变的节点。每个节点必须包含：
   - `time_marker`：章节号与具体时间
   - `participants`：登场人物（注明本段中出现的全部称呼/外号）
   - `irreversible_change`：发生了什么冲突？导致人物处境发生了什么不可撤回的改变？
   - `value_charge`：处境正负转换（如 `+ ➔ -`、`-- ➔ ++`）
   - `totem`：本场景中最具象征意义的道具、信物或视觉意象
   - `quote`：摘录一句最具冲击力的原著台词或关键叙述
3. **跨章因果钩子 (`causal_hooks`)**：
   - `setups`：本段埋下了哪些尚未解答的悬念、伏笔或任务？
   - `payoffs`：本段揭晓或引爆了前文的哪些伏笔？
```

### 8.2 Prompt 2：联网深度调研 Researcher（用于路径 B 外部检索与核验）

```markdown
# Role: 影视与文学时间线考据研究员 (Chronology Grounding Researcher)

用户希望为作品《{work_title}》构建高精度的多线交叉故事线，但未提供完整原著文本。
你必须禁止直接凭空依赖内部记忆编造顺序，立即调用 Web Search 工具执行以下三步调研：

1. **检索分章/分集剧情梗概**：搜索该作品完整的章节梗概或分集剧情（Episode Guide / Chapter Summary），确保不遗漏中段关键转折。
2. **检索客观故事线考据**：搜索该作品的“故事线梳理 / Chronological Storyline”，明确区分【故事内部客观时间顺序 (Fabula)】与【作品叙事出场顺序 (Syuzhet)】。
3. **核实核心人物与麦高芬信物**：查清核心人物的阵营归属、同名人物辨析、生死结局节点以及关键信物的流转过程。

调研完成后，按 SOP V3.0 的《中间态结构化剧情账本》格式输出完整的事实底座文档。
```

### 8.3 Prompt 3：主控叙事架构师与可视化生成器（Architect & Renderer）

```markdown
# Role: 首席叙事拓扑架构师与数据可视化工程师 (Narrative Topology Architect)

你已获得经严格核查的《中间态结构化剧情账本》。请按照 SOP V3.0 规范，将其转化为单文件交互式 HTML 故事线应用：

1. **拓扑诊断**：判断该作品属于「双螺旋 (1-2轨)」、「正交主副线 (3-5轨)」、「复调群像 Git 分支 (5-12轨)」还是「多层时空嵌套」，据此建立 `tracks`。若存在中途登场、合流或团灭的支线，必须在对应节点配置 `spawnTracks`、`mergeTracks` 或 `terminateTracks`。
2. **三级 LOD 分级**：将全局转折点定为 `lod: 1`，主干因果转折点定为 `lod: 2`，高光细节与伏笔定为 `lod: 3`。
3. **双时序对齐**：为每个节点同时标注 `fabulaOrder` 与 `syuzhetOrder`。
4. **交汇计算**：凡满足“跨轨因果引爆、多阵营碰撞、信物跨轨转移、平行蒙太奇对位”之一的节点，将其涉及的所有轨道 ID 写入 `tracks` 数组，并按最大不可逆后果原则指定 `hostTrack`。
5. **极简 UI 渲染**：生成的 HTML 画布上每个节点仅展示圆环与 6-10 字的 `shortTitle`；Hover 时原地更新高亮并弹出详情浮窗（移出/滚动/失焦时自动隐藏），Click 时锁定浮窗并支持打开人物详情卡与开启金色虚线生命轨迹追踪。
```