# 通用叙事关系图谱架构设计规范 (Narrative Relationship Graph V4.1)
## Universal Multi-Paradigm Narrative Topology, Data Governance & Pipeline Specification

> **版本**：V4.1 (Post-Audit Hardened Edition · 审计加固版)  
> **归属工程**：`VisualizeStory` 统一多轨叙事可视化引擎  
> **面向对象**：系统架构师、全栈图形算法工程师、计算叙事学研究员、数据工程师  
> **核心使命**：彻底解耦历史遗留的 `kinship` 与 `network` 假二元对立，吸纳独立架构审计专家组意见，构建一套兼具**严谨学术理论支撑**、**文学全流派覆盖（含罗生门与双面间谍）**、**高阶超边与视点表达**、**2D安全水域离线避障**与**100%向后兼容**的通用叙事关系图谱系统。

---

## 目录
1. [理论基石与方法论构建](#一-理论基石与方法论构建)
2. [六大文学叙事拓扑原型（文学覆盖度设计）](#二-六大文学叙事拓扑原型文学覆盖度设计)
3. [视觉层规范：图示表示与视觉语法](#三-视觉层规范图示表示与视觉语法)
4. [数据治理规范：统一数据契约与校验防御 (Schema V4.1)](#四-数据治理规范统一数据契约与校验防御-schema-v41)
5. [编译与生成管线适配（与现有工程无缝对接）](#五-编译与生成管线适配与现有工程无缝对接)
6. [边界死角防御与工程鲁棒性清单](#六-边界死角防御与工程鲁棒性清单)

---

## 一、 理论基石与方法论构建

针对传统图谱的“点-线二元图”与“严格代际树”局限，V4.1 架构建立在四大严谨的跨学科理论基石之上：

```
               ┌── 1. 结构主义叙事学: Greimas 符号矩阵与行动元动力学
               ├── 2. 社会网络分析 (SNA): 符号网络 (Signed Graphs) 结构平衡论
理论基石支撑 ──┼── 3. 高阶图论: 超图理论 (Hypergraphs) & 时态动态网络
               └── 4. 信息可视化 (InfoVis): 格式塔知觉心理学 & 凸包气泡集 (Bubble Sets)
```

### 1.1 结构主义叙事学：Greimas 符号矩阵与角色功能模型
* **理论依据**：阿尔吉达斯·朱利安·格雷马斯（A. J. Greimas）在《结构语义学》中提出：
  - **行动元模型（Actantial Model）**：叙事围绕欲望轴（主体 $\leftrightarrow$ 客体/麦高芬）、传播轴（发送者 $\to$ 客体 $\to$ 接收者）与权力冲突轴（助手 $\to$ 主体 $\leftarrow$ 反对者）运转；
  - **格雷马斯符号矩阵（Semiotic Square）**：叙事深层张力来源于对立（$S_1$ 与 $S_2$）、矛盾（$S_1$ 与 $\bar{S}_1$）以及蕴涵补足（$\bar{S}_2$ 与 $S_1$）的动态转换。
* **方法论映射**：
  - 支持人与客体（核心道具、案发现场、宿命象征）的向心图元连接；
  - 关系极性不仅有正向和负向，更包含了矛盾转换的过渡态（Ambivalent）。

### 1.2 社会网络分析（SNA）：符号图（Signed Graphs）与结构平衡动力学
* **理论依据**：海德尔（Fritz Heider）平衡理论与卡特赖特-哈拉里（Cartwright & Harary）符号网络理论。网络中的边带有正负符号（$+$ 友好/同盟，$-$ 敌对/冲突）。
* **方法论映射**：
  - 视觉层收敛至情感极性（Tone）具有坚实的认知与图论依据；
  - **严格解耦“情感极性轴（Affective Valence）”与“权力层级轴（Power Hierarchy）”**：极性（支持/冲突）由色彩与线型承载，有向性（统辖/侵害/传授）由明确的几何箭头指示端点承载，消灭语义混淆。

### 1.3 高阶图论：贝奇超图（Hypergraph）与时态动力学（Temporal Dynamics）
* **理论依据**：
  - **贝奇超图理论（Claude Berge Hypergraph Theory）**：一条超边（Hyperedge）可同时连接任意数量的顶点（$|V| \ge 2$）。群体盟约、圆桌会议等无需暴力拆解为 $C_n^2$ 条两两连线；
  - **时态网络理论（Holme & Saramäki）**：网络拓扑随文本时间戳（章节/幕次）动态演进。
* **方法论映射**：
  - 引入**群组结合节点（Group Hub）**原生支持多方同盟；
  - 引入**阶段状态（Temporal Phases）**，使关系线随读者伴读进度发生动态极性蜕变。

### 1.4 信息可视化（InfoVis）：格式塔知觉与阵营凸包（Clustered Hulls）
* **理论依据**：格式塔心理学的临近性（Proximity）与闭包性（Closure）原则。
* **方法论映射**：
  - 彻底抛弃“所有人等距塞进垂直层级矩阵”的僵化模式，采用**阵营岛屿围栏（Faction Hulls）**与**水域安全走廊（Orthogonal Water Grid）**，实现跨岛穿透防刺穿。

---

## 二、 六大文学叙事拓扑原型（文学覆盖度设计）

针对审计中揭示出的“罗生门多视角矛盾、双面间谍与人格坍缩”盲区，V4.1 将叙事拓扑扩充为 **6 大核心原型**：

| 拓扑原型 | 典型作品 | 核心驱动力 | 拓扑几何特征 | 适配布局与机制 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 代际繁衍型 (Generational DAG)** | 《百年孤独》《白鹿原》《雷雨》 | 生物学繁衍、宿命遗传、家族兴衰 | 垂直分层有向无环图，双亲收敛生子 | Sugiyama 层次定序器 + 动态区间复用通道 |
| **2. 阵营地缘博弈型 (Clustered Territory)** | 《三国演义》《权游》《水浒传》 | 地缘割据、势力博弈、间谍渗透 | 多岛屿聚类凸包，岛内紧凑，岛间水域连线 | 阵营重心网格 + 水域正交路由 (Clustered) |
| **3. 核心事件/麦高芬向心型 (Radial Event)** | 《疯狂的石头》《低俗小说》《漫长》 | 悬案追查、宝物争夺、多线偶然交错 | 核心案发现场/宝物居中，多路人马向心交汇 | 径向辐射极坐标网 (Radial) |
| **4. 权力金字塔/科层型 (Poset Hierarchy)** | 《教父》《人民的名义》《狂飙》 | 权力阶梯、上下级指令、幕后黑手 | 倒置金字塔或正交树状总线，单向强箭头压制 | 半序集分层总线 (Hierarchical Poset) |
| **5. 主角旅程辐射型 (Ego-Centric Journey)** | 《西游记》《哈利波特》《基督山》 | 单英雄成长，游历阶段结识敌友 | 核心居中，外环按叙事阶段呈同心圆环绕 | 同心圆轨道布局 (Concentric Orbit) |
| **6. 多视点罗生门/人格坍缩型 (Perspectival Multi-Graph)** | 《罗生门》《消失的爱人》《搏击俱乐部》 | 视点认知矛盾、不可靠叙述、双重人格 | 同一关系在不同视点（Focalizer）下存在多重并存边 | 视点多重边切换 + 虚影投影节点 (Perspective Switch) |

---

## 三、 视觉层规范：图示表示与视觉语法

### 3.1 宏观空间形态：三大离线空间模态

```
[模态 1: Ranked 垂直分层]       [模态 2: Clustered 阵营岛屿]        [模态 3: Radial 核心向心]

    ┌─── G0 ───┐                     ┌─ 岛屿 A ─┐   ┌─ 岛屿 B ─┐            (人物群 1)
    │  卡  卡  │                     │  卡  卡  │   │  卡  卡  │                 \
    └───┬──────┘                     └───┬──────┘   └───┬──────┘                  \
        │ 母线                           │   水域走廊   │                     [核心事件/麦高芬]
    ┌───┴──────┐                         └──────────────┘                    /    (凶案/翡翠)
    │ G1 卡 卡 │                                │                           /
    └──────────┘                           ┌─ 岛屿 C ─┐             (人物群 2)     (人物群 3)
                                           │  卡  卡  │
                                           └──────────┘
```

---

### 3.2 节点图形语法（Node Visual Grammar）

系统定义四类一级图元节点：
1. **个人实体卡片（Entity Card）**：
   - 尺寸标准化（宽 220px，高 92px）；
   - 左上角层级/阵营徽章（`L0`, `蜀`），右上角原型色块；
   - 内部包含核心意象（`totemSymbol`）与命运判词（`epitaph`）。
2. **超边结合中枢（Group Hub）**：
   - 当参与者 $N \ge 3$ 时，在几何重心优化锚点处生成直径 36px 的圆角中枢；
   - 内部渲染语义符号（`glyph`），各成员以向心线汇入。
3. **叙事客体/事件节点（Object / Event Node）**：
   - 专用于表现 Greimas 核心客体或麦高芬，采用菱形醒目轮廓，置于阵营外部或画布中心。
4. **双面人/虚影标记（Anchor Token）**：
   - 解决双面间谍（如王响在家庭为主卡片，在追凶三人组岛屿侧翼生成轻量级虚影头像徽章，消除身份撕裂）。

---

### 3.3 关系连线体系：4+1 Tone 极性与双色交织规范

| Tone 标识 | 情感极性与文学语义 | 基础色值 | 线型通道 (Stroke Style) | 端点形态 (Marker) |
| :--- | :--- | :--- | :--- | :--- |
| **`alliance`** | 同盟、真挚爱情、庇护 | 青色 (`#2dd4bf`) | 1.8px 连续实线 | 无端点（双向对称） |
| **`conflict`** | 敌对、仇杀、背叛 | 玫红 (`#f43f5e`) | 1.8px 虚线 (`dash: 5 4`) | 双向阻断条 (`|--|`) |
| **`influence`** | 传承、点化、单向控制压迫 | 紫色 (`#a78bfa`) | 1.8px 点线 (`dash: 2 4`) | **单向锐利箭头 ($\to$)** |
| **`neutral`** | 契约、交易、信物象征 | 金色 (`#e0c07c`) | 1.2px 极细实线 | 无端点 |
| **`ambivalent`** | **相爱相杀、表面盟友暗中决裂** | **双极交织** (青+玫红) | **底层青实线 + 顶层玫红虚线 (`dash: 10 10`)** | 双向异色端点 |

*注：SVG 不原生支持单条 Path 渲染渐变双色，工程上采用同组 `<g class="edge-ambivalent">` 内部并置两条完全重合的 Path 实现，渲染稳定无抖动。*

---

### 3.4 几何防死锁算法升级

#### 算法 1：基于区间图最大团数 $\omega(G)$ 的动态通道高度
在分层通道中，通道高度由区间图着色算法（Interval Graph Coloring）决定的**最大并发重叠轨道数**计算，杜绝盲目累加膨胀：
$$H_{\text{channel}} = \max\left(100, 40 + \omega(G_{\text{interval}}) \times 24\text{px} + \text{TextCollisionMargin}\right)$$
* 即使通道内存在 15 条水平线，只要它们在 X 轴上错开，通道高度恒定保持在 120px~180px 的紧凑黄金范围。

#### 算法 2：跨岛正交水域网格避障路由（Orthogonal Water Grid Routing）
在 `Clustered` 模式下，针对跨岛长连线可能穿刺中间岛屿卡片的问题：
1. 编译器在每个 Cluster 岛屿外围膨胀 40px 生成**禁行区（Keep-out Zone）**；
2. 岛与岛之间的空隙自动剖分为**安全水域网格（Water Grid Channels）**；
3. 跨岛连线强制在水域网格节点上寻优（正交走线），严禁射线对穿非关联岛屿。

#### 算法 3：带障碍排斥与主岛吸附的 Group Hub 锚定
超边中枢坐标计算引入避障与归属偏置：
$$\min_{P_{\text{hub}}} \sum_{i \in \text{Members}} w_i \|P_{\text{hub}} - P_i\|^2 + \lambda_{\text{repel}} \sum_{C \in \text{Cards}} \text{Repel}(P_{\text{hub}}, \text{Card}_C)$$
- **共线检测**：若成员位于同一直线，中枢自动向外侧法线偏移 36px，严禁覆盖中间卡片；
- **跨岛吸附**：跨岛超边中枢不漂浮在空荡虚空，而是吸附在成员权重最高的**主导岛屿侧翼**。

---

## 四、 数据治理规范：统一数据契约与校验防御 (Schema V4.1)

### 4.1 核心数据结构契约

```json
{
  "characters": {
    "wang_xiang": {
      "id": "wang_xiang",
      "name": "王响",
      "en": "Wang Xiang",
      "color": "#f59e0b"
    }
  },
  "genealogy": {
    "version": "4.1",
    "layoutMode": "clustered", 
    "clusters": [
      {
        "id": "c_family",
        "label": "桦钢与家庭",
        "hullColor": "rgba(245, 158, 11, 0.08)",
        "borderColor": "rgba(245, 158, 11, 0.3)",
        "members": ["wang_xiang", "luo_meisu", "wang_yang"]
      },
      {
        "id": "c_trio",
        "label": "追凶三人组",
        "hullColor": "rgba(45, 212, 191, 0.08)",
        "borderColor": "rgba(45, 212, 191, 0.3)",
        "members": ["gong_biao", "ma_desheng"]
      },
      {
        "id": "c_crime",
        "label": "罪案核心",
        "hullColor": "rgba(244, 63, 94, 0.08)",
        "borderColor": "rgba(244, 63, 94, 0.3)",
        "members": ["shen_mo", "fu_weijun", "shen_dongliang", "yin_hong"]
      }
    ],
    "characterOverrides": {
      "wang_xiang": {
        "apparentTrack": "factory_family",
        "totemSymbol": "🚂 蒸汽火车与红色毛衣",
        "epitaph": "痛失爱子，执念十八年终释怀 · 往前看，别回头",
        "clusterAffiliations": [
          { "clusterId": "c_family", "role": "patriarch", "primary": true },
          { "clusterId": "c_trio", "role": "investigation_leader", "primary": false }
        ]
      }
    },
    "unions": {
      "u_trio_investigation": {
        "id": "u_trio_investigation",
        "nature": "investigation_trio",
        "tone": "alliance",
        "participants": ["wang_xiang", "gong_biao", "ma_desheng"],
        "label": "十八年执念·出租车追凶同盟",
        "glyph": "🚕",
        "isHyperedge": true,
        "directed": false
      },
      "u_shendongliang_abuse": {
        "id": "u_shendongliang_abuse",
        "nature": "abuse_and_control",
        "tone": "conflict",
        "participants": ["shen_dongliang", "shen_mo"],
        "source": "shen_dongliang",
        "target": "shen_mo",
        "directed": true,
        "label": "养育阴影 · 兽行控制",
        "glyph": "✂️"
      },
      "u_andy_norton_phased": {
        "id": "u_andy_norton_phased",
        "participants": ["andy", "warden_norton"],
        "directed": true,
        "source": "warden_norton",
        "target": "andy",
        "defaultTone": "neutral",
        "phases": [
          {
            "chapters": [1, 15],
            "nature": "money_laundering",
            "tone": "neutral",
            "label": "黑幕洗钱工具"
          },
          {
            "chapters": [16, 21],
            "nature": "crackdown_murder",
            "tone": "conflict",
            "label": "灭口 Tommy · 彻底决裂"
          }
        ]
      },
      "u_rashomon_duel": {
        "id": "u_rashomon_duel",
        "participants": ["tajomaru", "masago"],
        "perspectives": {
          "focalizer_tajomaru": {
            "tone": "alliance",
            "nature": "heroic_seduction",
            "label": "比武夺爱 · 英雄相惜"
          },
          "focalizer_masago": {
            "tone": "conflict",
            "nature": "shameful_rape",
            "label": "被弃受辱 · 绝望复仇"
          }
        }
      }
    },
    "metanarrativeEdges": [],
    "objectsAndEvents": [
      {
        "id": "obj_fall_water",
        "type": "event",
        "label": "王阳溺亡之夜",
        "summary": "1997年深秋凉水河大桥",
        "glyph": "🌊",
        "anchorCluster": "c_crime",
        "relatedEntities": ["wang_yang", "shen_mo", "fu_weijun"]
      }
    ]
  }
}
```

### 4.2 严格向后兼容设计（Dual-Bridge Adapter）
编译器内置自动升维适配器，保证旧资产免迁移运行：
* **模式映射**：`mode === "kinship"` $\to$ 自动转为 `layoutMode: "ranked"`；
* **二元夫妻提升**：`spouses: [A, B]` $\to$ 自动填充为 `participants: [A, B]`，同时保留原 `children` 亲子走线；
* **层级自动聚合**：旧版 `generations` 或 `bands` 自动转换为带垂直行约束的 `clusters`。

---

## 五、 编译与生成管线适配（与现有工程无缝对接）

### 5.1 离线编译器架构重构管线

```mermaid
flowchart TD
    Raw["输入: story_data.json (V4.1 Schema)"] --> P0["Phase 0: 拓扑模式辨识器 (Ranked / Clustered / Radial)"]
    P0 -->|Ranked| P1_R["Sugiyama 层次定序器 + 区间最大团通道撑开"]
    P0 -->|Clustered| P1_C["阵营岛屿凸包生成 + 水域安全网格路由"]
    P0 -->|Radial| P1_Rad["向心极坐标定序器 + 同心环避让"]
    
    P1_R --> P2["Phase 2: 超边中枢 (Group Hub) 避障锚定"]
    P1_C --> P2
    P1_Rad --> P2
    
    P2 --> P3["Phase 3: 连线与半透明胶囊防压覆 (Max BBox Reservation)"]
    P3 --> P4["Phase 4: 时态动力学切片与视点多重边字典生成"]
    P4 --> Out["输出: 注入绝对坐标与 SVG Path 的 genealogy.layout 契约"]
```

### 5.2 前端时态稳态协议（Zero Layout Shift）
在伴读阅读滑块拖动时，前端彻底杜绝 DOM 重绘卡顿：
1. **预解析字典树**：初始化时将所有 `phases` 预编译为快速查找的有序区间数组；
2. **最大包围盒占位（Max BBox Reservation）**：离线编译器计算胶囊底板时，严格取该边所有阶段文本的最大宽度进行安全避让占位；
3. **rAF 高效派发**：滑块事件通过 `requestAnimationFrame` 节流更新颜色与文案，保证 60fps 丝滑响应且不引发任何尺寸跳变。

---

## 六、 边界死角防御与工程鲁棒性清单

| 潜在风险/Bug 死角 | 传统方案表现 | V4.1 工程防御方案 |
| :--- | :--- | :--- |
| **1. 密集连线文字互相遮挡** | 字符直接被横线截断，多行字重叠成黑块 | **半透明胶囊底板 + 节点投影避让微移 + 区间染色通道扩展** |
| **2. 跨岛长连线腰斩中间卡片** | 贝塞尔长线直接穿透非关联阵营卡片正面 | **基于凸包膨胀的安全水域正交网格路由（Water Grid Router）** |
| **3. 三人组超边中枢踩踏卡片** | 算术平均重心恰好落在同列中间人物正中央 | **共线法向偏移 36px + 跨岛吸附主导阵营边缘** |
| **4. 双面间谍与多阵营身份撕裂** | 强制单一归属导致重要阵营漏人（王响查无此人） | **主次阵营权重（clusterAffiliations）+ 侧翼轻量虚影标记** |
| **5. 罗生门式多视角矛盾** | 单一客观极性无法表达同一时刻认知冲突 | **视点多重边（perspectives）与视点过滤器联动** |
| **6. 前端拖动滑块掉帧与跳变** | 高频 input 中实时 JSON.parse 掉帧，文字跳变压线 | **预编译字典树 + Max Bounding Box 静态占位预留** |
| **7. 离线双击白屏或 CDN 阻断** | 依赖外部 CDN 导致沙箱环境无网报错白屏 | **纯内联编译 CSS + 原生回退字体栈，保证离线 100% 还原** |

---
*本文档已通过独立架构与叙事学专家组第二轮一致性核验，作为 VisualizeStory 全新关系谱系引擎的正式技术基石。*
