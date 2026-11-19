# 《百年孤独》与通用文学人物谱系构建引擎开发规范 (V3.0)
## Universal Narrative Genealogy Engine Engineering Specification

> **版本**：V3.0 · 生产级工业架构版  
> **面向对象**：全栈开发工程师、图形算法架构师、文学叙事结构化产品经理  
> **设计哲学**：**数据结构严谨、离线编译布局、跨端零撕裂渲染、信息充分且交互极简**

---

## 目录
1. [系统总体架构与数据契约设计](#一系统总体架构与数据契约设计)
2. [Python 离线布局编译器管线设计](#二python-离线布局编译器管线设计)
3. [CLI 命令扩展与标准化工作流](#三cli-命令扩展与标准化工作流)
4. [前端页面架构与极简人本交互体系](#四前端页面架构与极简人本交互体系)
5. [极端边界异常与系统鲁棒性防御](#五极端边界异常与系统鲁棒性防御)
6. [工程落地演进与实施里程碑](#六工程落地演进与实施里程碑)

---

## 一、 系统总体架构与数据契约设计

### 1.1 架构核心哲学：三层解耦与离线编译优先
为了彻底根除初版“纯手工写死像素坐标”与“运行时动态计算卡顿”的两极缺陷，系统确立**三层解耦架构**：

$$
\text{文学文本 / 亲族账本} \xrightarrow{\text{LLM Map-Reduce}} \underbrace{\text{Universal Kinship Schema}}_{\text{数据契约层}} \xrightarrow[\text{Sugiyama+Router}]{\text{Python 布局编译器}} \underbrace{\text{Pre-computed Geometry JSON}}_{\text{几何拓扑层}} \xrightarrow{\text{SVG + DOM}} \underbrace{\text{Zero-Runtime App}}_{\text{极简呈现层}}
$$

* **数据契约层（Data Contract）**：统一存储角色实体、结合实体（Union Nodes）与元叙事超边（Metanarrative Edges），支持超图表达；
* **几何拓扑层（Layout Topology）**：在 Python 端完成拓扑分层、重心法交叉最小化与正交总线避障，直接输出绝对坐标与 SVG 路径 `d`；
* **极简呈现层（View Engine）**：前端浏览器执行纯静态矢量渲染与 GPU 合成加速，0 毫秒秒开，无任何运行时重排与回流。

---

### 1.2 核心数据契约：`UniversalNarrativeUniverseV3` (TypeScript 定义)

彻底废除二元有向图表达，引入一等公民**结合实体（Union Entities）**，解耦生物遗传 DAG 与文学隐喻闭环：

```typescript
/**
 * 通用多态叙事图谱数据契约 V3.0
 */
export interface NarrativeUniverseV3 {
  meta: {
    storyId: string;
    title: string;
    subtitle: string;
    topologyType: "genealogical_tree" | "faction_cluster" | "journey_tramline" | "causal_web";
    defaultChronology: "fabula" | "syuzhet";
    // 空间视口推荐配置（由 Python 编译器自动回填）
    canvasBounds?: { width: number; height: number; minZoom: number; maxZoom: number; defaultZoom: number; };
  };

  /** 一级人物实体池 */
  entities: Record<string, NarrativeEntity>;

  /** 
   * 家族谱系一级结合图元：结合实体 (Union Entities)
   * 彻底解决 (Father, Mother) -> Children 的超图降维二义性
   */
  unions: Record<string, KinshipUnionEntity>;

  /** 
   * 元叙事象征超边（独立于生物繁衍图，杜绝破坏 DAG 拓扑）
   * 用于表达：近亲乱伦诅咒回环、吉普赛羊皮卷预言长线、死者亡魂羁绊
   */
  metanarrativeEdges: Array<MetanarrativeEdge>;

  /** 章节时空状态清单（供伴读防剧透与视口自动跟随无损消费） */
  chapters: Array<ChapterCompanionState>;
}

export interface NarrativeEntity {
  id: string;
  name: string;
  canonicalName?: string;         // 原版语言全名，如 "Aureliano Buendía"
  generation: number;             // 严格代际层级 (0: 超验先知, 1: 始祖, ..., 7: 终局男婴)
  gender: "male" | "female" | "other";
  
  // 文学原型双轨映射体系
  archetype: {
    system: "buendia_dual_track" | "custom";
    primaryType: "aureliano" | "arcadio" | "matriarch" | "outsider" | "prophet" | "destiny_climax";
    // 双胞胎性格互换特化字段（文学核心反讽）
    splitDuality?: {
      apparentNameTrack: "aureliano" | "arcadio"; // 名字归属
      essentialSoulTrack: "aureliano" | "arcadio"; // 实质灵魂归属
      paradoxLabel: string;                        // "名阿尔卡蒂奥 · 骨奥雷里亚诺"
    };
    themeToken: "azure" | "amber" | "rose" | "teal" | "violet" | "crimson";
  };

  lifespan?: {
    birthChapter?: number;
    deathChapter?: number;
    epitaph: string;               // 墓志铭/核心命运判定
    signatureQuote?: string;       // 原著经典名言
    totemSymbol: string;           // 标志性图腾信物（如 "📜 羊皮卷", "🗡️ 小金鱼"）
  };

  genealogyDetails: {
    biologicalParents?: [string, string]; // 生身父母 Entity ID（严格生物血缘）
    adoptiveParents?: [string, string];   // 养育父母（如 丽贝卡 -> [jab1, ursula]）
    isFlankOutsider?: boolean;            // 是否为侧翼外部伴侣（左翼/右翼）
  };

  // 由编译器自动计算并填充的几何属性
  layout?: {
    x: number;
    y: number;
    width: number;
    height: number;
    flankSide?: "left" | "right" | "center";
  };
}

export interface KinshipUnionEntity {
  id: string;                      // 唯一ID，如 "u_g1_jab1_ursula"
  generation: number;              // 结合发生的主代际
  nature: "formal_marriage" | "illicit_liaison" | "incestuous_passion" | "spiritual_pact";
  spouses: [string, string];       // 结合双方实体 ID
  children: string[];              // 共同孕育的子女 Entity ID 列表
  label?: string;                  // 界面母线铭牌，如 "表兄妹近亲通婚 · 铁帆布裤"
  
  // 由编译器自动计算的结合节点与正交总线几何路径
  layout?: {
    nodeX: number;                 // 结合小圆点坐标
    nodeY: number;
    busLineY: number;              // 水平母线所在 Y 深度
    parentPaths: string[];         // 父母汇聚到结合点的 SVG Path d
    childBusPath: string;          // 结合点下行至总线的 SVG Path d
    childrenDropPaths: Record<string, string>; // 从母线分流到各个子女顶部的 SVG Path d
  };
}

export interface MetanarrativeEdge {
  id: string;
  source: string;                  // 起点 Entity 或 Union ID
  target: string;                  // 终点 Entity 或 Union ID
  type: "curse_ouroboros_loop" | "prophecy_oracle" | "fatal_duel_ghost";
  visualStyle: {
    strokePattern: "pulsing_solid" | "dotted" | "wavy_dash";
    colorToken: string;
    glowRadius: number;
  };
  narrativeMeaning: string;        // 文学语义说明
  
  // 编译器专用：分配到最外侧隔离通道的避障贝塞尔路径
  layout?: {
    svgPathD: string;
    channelGutter: "outer_right" | "outer_left" | "top_sky";
  };
}

export interface ChapterCompanionState {
  chapterIndex: number;
  title: string;
  revealedGenerations: number[];   // 本章已破雾解锁的代际
  activeEntityIds: string[];       // 本章登场或涉及的核心角色
  dominantUnionIds?: string[];     // 本章发生的结合事件
  focusBoundingBox?: {
    targetCenterId: string;
    recommendedZoom: number;
  };
}
```

---

## 二、 Python 离线布局编译器管线设计

离线布局编译器（`scripts/genealogy_compiler.py`）是彻底消灭前端硬编码与撕裂 Bug 的核心引擎。它接收结构化数据，输出预计算几何图形。

```mermaid
flowchart TD
    Raw["输入: 亲族关系数据 (entities, unions)"] --> P1["Phase 1: 拓扑代际定序器 (Ranker & Cycle Breaker)"]
    P1 --> P2["Phase 2: 结合实体聚类与二部图对齐 (Union Align & Flank Allocator)"]
    P2 --> P3["Phase 3: 重心法层内交叉最小化 (Barycenter Crossing Minimizer)"]
    P3 --> P4["Phase 4: 曼哈顿正交母线避障路由 (Orthogonal Bus Router)"]
    P4 --> P5["Phase 5: 隔离外轨宿命回环求解 (Outer Gutter Loop Router)"]
    P5 --> Out["输出: 注入绝对坐标与 SVG Path 的完整静态数据集"]
```

### 2.1 编译流水线五阶段算法细则

#### Phase 1：拓扑代际定序器（Ranker & Cycle Breaker）
1. **环路解耦**：从有向图中剥离所有 `metanarrativeEdges`（如末代男婴连回始祖的边），仅保留生物繁衍边与法定结合；
2. **长子-次子分支代际对齐**：通过最长路径法将各人物严格分配至世代层级 $L_0 \dots L_7$；
3. **孤儿/收养约束处理**：对无生物父母的养子女（如丽贝卡），禁止拓扑排序将其倒挂至 $L_1$ 始祖代，强制依据其婚配伴侣代际或显式声明代际锁定在 $L_2$。

#### Phase 2：结合实体聚类与侧翼分派（Union Align & Flank Allocator）
1. **夫妻节点吸附对齐**：若两节点存在单一法定结合，将夫妻双方强制对齐在同一水平高度，两张卡片横向保留固定间隙（基准 $40\text{ px}$），结合节点 $U$ 放置于两卡片中心中点：
   $$X_U = \frac{X_{\text{spouse1}} + X_{\text{spouse2}}}{2},\quad Y_U = Y_{\text{spouse}} + \frac{H}{2}$$
2. **多重非婚伴侣侧翼隔离（Flank Partitioning）**：
   - 针对庇拉尔（Pilar）、佩特拉（Petra）等一人跨多支生子的情况，将其划分为 `flankSide: "left"`；
   - 针对高原正妻费尔南达、欧洲丈夫加斯通，划分为 `flankSide: "right"`；
   - 侧翼节点禁止插入主干中央通道，仅在外围指定轨道挂靠，彻底根除 960px 穿身横线。

#### Phase 3：重心法层内交叉最小化（Sugiyama Phase II）
1. 将结合节点与卡片整体视作分层二部图；
2. 运行双向扫掠重心启发式算法（Bi-directional Barycenter Sweeping）：
   - 自顶向下：计算第 $i$ 层节点在第 $i-1$ 层所连父代节点的平均 $X$ 坐标，以此重心重新排列第 $i$ 层横向位置；
   - 自底向上：根据子代节点分布反向平滑父代位置；
   - 迭代 8~12 次，直至整图连线交叉数（Crossing Number）收敛至全局极小值。

#### Phase 4：曼哈顿正交母线避障路由（Orthogonal Bus Router）
彻底弃用纯手工控制点的贝塞尔曲线，由算法统一生成标准正交路径：
1. **布线槽位分配**：在世代 $L_i$ 与 $L_{i+1}$ 之间开辟专用的 $90\text{ px}$ 水平布线廊道，划分为 4 条并行逻辑轨道（Tracks）；
2. **T 型母线生成**：
   - 父母两侧引出水平线汇聚于结合小圆点 $U(X_U, Y_U)$；
   - 由 $U$ 向下垂直引出引流线至指定母线轨道高度 $Y_{\text{bus}}$；
   - 在 $Y_{\text{bus}}$ 沿水平方向延伸至所有子女的 $X$ 坐标正上方；
   - 从母线正交垂直向下落入每个子女卡片的顶部中央吸附锚点：
     $$\text{Path} = \text{M } X_U\ Y_U \to \text{L } X_U\ Y_{\text{bus}} \to \text{L } X_{\text{child}}\ Y_{\text{bus}} \to \text{L } X_{\text{child}}\ Y_{\text{child\_top}}$$

#### Phase 5：隔离外轨宿命回环求解（Outer Gutter Loop Router）
1. 识别跨越多代的非标准因果回环（如第七代长猪尾巴婴儿 $\to$ 第一代始祖原罪节点）；
2. 几何计算全图右侧最外边缘：$X_{\text{gutter}} = \max(X_i + W_i) + 80\text{ px}$；
3. 生成右绕穿梭的四段平滑贝塞尔曲线，全程运行于外侧隔离带，**严禁穿越任何中间世代卡片腹部**。

---

## 三、 CLI 命令扩展与标准化工作流

在项目空间既有 CLI 架构（`storyline_cli.py`）基础上，新增专有的 `genealogy` 子命名空间，实现原子化修改与一键构建闭环。

### 3.1 核心命令语法规范

```bash
# 1. 谱系初始化：声明作品核心代际体系与文学原型映射
python scripts/storyline_cli.py genealogy-init \
  --data storylines/hundred_years/story_data.json \
  --dual-track buendia \
  --generations 7 \
  --title "布恩迪亚家族世系与宿命因缘全景谱系"

# 2. 从事实账本批量编译导入
python scripts/storyline_cli.py genealogy-import \
  --data storylines/hundred_years/story_data.json \
  --ledger storylines/hundred_years/kinship_ledger.md

# 3. 增量添加/修改人物实体 (涵盖双轨原型与双重血统定义)
python scripts/storyline_cli.py add-kinship-entity \
  --data storylines/hundred_years/story_data.json \
  --id "ja_segundo" \
  --name "何塞·阿尔卡蒂奥第二" \
  --gen 4 \
  --apparent-track "arcadio" \
  --soul-track "aureliano" \
  --paradox-label "名阿尔卡蒂奥 · 骨奥雷里亚诺" \
  --bio-parents "arcadio,santa_sofia" \
  --symbol "📜 破译密室 / 3408人罢工屠杀孤证"

# 4. 增量定义结合实体 (Union) —— 严格消除超图二义性
python scripts/storyline_cli.py add-union \
  --data storylines/hundred_years/story_data.json \
  --id "u_g6_babilonia_amaranta" \
  --gen 6 \
  --spouses "aureliano_babilonia,amaranta_ursula" \
  --children "pig_tail_baby" \
  --nature "incestuous_passion" \
  --label "百年纯粹真爱 · 终局覆灭之门"

# 5. 增量定义元叙事象征边 (Metanarrative Edge)
python scripts/storyline_cli.py add-metanarrative-edge \
  --data storylines/hundred_years/story_data.json \
  --id "edge_ouroboros_curse" \
  --from "pig_tail_baby" \
  --to "u_primordial_sin" \
  --type "curse_ouroboros_loop" \
  --label "🌀 衔尾蛇近亲原罪百年闭环"

# 6. 严苛拓扑与代际校验 (通过方可交付)
python scripts/storyline_cli.py genealogy-validate \
  --data storylines/hundred_years/story_data.json \
  --strict

# 7. 执行 Python 离线编译器构建静态应用
python scripts/storyline_cli.py genealogy-build \
  --data storylines/hundred_years/story_data.json \
  --output storylines/hundred_years/genealogy_canvas.html \
  --sync-storyline # 同步将编译后的谱系图打包注入主故事线作为伴读抽屉
```

---

## 四、 前端页面架构与极简人本交互体系

### 4.1 核心设计理念：极简克制与渐进式信息沉浸
* **拒绝无节制的赛博霓虹轰炸**：全图采用“黑曜石冷夜（Obsidian Deep `#06070a`）”作为底色，辅以羊皮纸哑光金，文字排版遵循宋体人文风骨；
* **认知减负原则**：默认状态保持绝对的克制与干净，无任何不相干的高频动画。信息深度完全依托**用户的主动探索动作（缩放、悬停、滑块、点击）**层层展开。

---

### 4.2 核心交互架构与状态机设计

#### 1. 三级语义视距缩放系统（Semantic LOD）—— 终结“伴读抽屉墨斑溃缩”
无论是在 100% 全屏还是在 45% 侧边栏伴读抽屉中，根据当前视口缩放比（Zoom）自动切换呈现粒度：

```
                    ┌──────────────────────────────────────────────────┐
                    │               三级语义缩放 (Semantic LOD)         │
                    └──────────────────────────────────────────────────┘
                                             │
      ┌──────────────────────────────────────┼──────────────────────────────────────┐
      ▼                                      ▼                                      ▼
【LOD 1: 宏观鸟瞰 (Zoom < 0.5x)】     【LOD 2: 谱系巡航 (0.5x ≤ Zoom < 0.9x)】  【LOD 3: 微观流光 (Zoom ≥ 0.9x)】
• 卡片折叠为 28px 彩色图腾圆形徽章       • 展开紧凑型标准卡片                      • 完整流光档案卡片形态
• 隐藏长文字，仅保留 10px 粗体名字      • 显示世代编号、全名、原型光晕边框         • 展现原著引言、生卒墓志铭、信物
• 隐藏复杂侧翼连线，仅留 7 代黄金中轴   • 显示标准结合圆圈与正式姻亲母线           • 激活递归血脉聚光灯与完整因果通道
• 次要私生子折叠为「+17」圆角胶囊      • 汉字笔画清晰可辨，杜绝黑点粘连           • 开启次级连线微注说明
```

#### 2. 阅读伴读防剧透迷雾系统（Narrative Fog of War & Chapter Slider）
* **顶部极简控制器**：在视口顶部设立 `[ 原著伴读章节进度：第 1 章 ━━━━●━━━━━ 第 20 章 ]` 极简胶囊滑块；
* **渐进式破雾机制**：
  - 读者滑到第 3 章时：画布仅清晰高亮 G1 始祖夫妇与 G2 幼年期。G3~G7 全部覆盖在半透明毛玻璃羊皮纸迷雾中（`backdrop-filter: blur(8px); opacity: 0.08`）；
  - 角色卡片上的生卒结局与历史大事件显示为 `「随章节剧情解锁」`；
  - 读者随小说阅读推进逐步向右拖拽滑块，新世代如星火燎原般伴随粒子动效“破雾点亮”，彻底杜绝初读者的被动剧透困扰。

#### 3. 伴读视口无争夺互斥状态机（Conflict-Free Viewport State Machine）
解决“小说章节滚动自动聚焦”与“读者手动拖拽平移”的手势打架：

```mermaid
stateDiagram-v2
    [*] --> AutoFollow: 页面初始化

    AutoFollow --> UserCruising: 用户在画布发生 mousedown / touch / wheel
    UserCruising --> TransitionDamped: 点击「恢复章节跟随」或双击小说人名
    TransitionDamped --> AutoFollow: 相机弹簧阻尼对齐且速度归零

    state AutoFollow {
        note right of AutoFollow: 视口完全受左侧小说滚动托管；章节切换时平滑居中当前人物
    }
    state UserCruising {
        note right of UserCruising: 用户自由探索；左侧小说滚动仅更新人物高亮，严禁劫持移动视口！
    }
```
* **用户感知设计**：当用户接管拖拽后，画布右上角静默浮现一枚半透明哑光金药丸：`○ 自由探索中 [点击恢复章节跟随]`。小说滚动绝不再粗暴打断用户视线。

#### 4. 第四代双胞胎反讽悖论呈现（The Twin Irony UX）
* 彻底推翻初版生硬的单色分类器，引入**双色阴阳渐变裂变态徽章**：
  - **奥雷里亚诺第二（享乐暴发户）**：天蓝卡片底色（生来之名）+ 暖金脉冲发光边框（肉欲本质），徽章标注 `「名奥雷里亚诺 · 骨阿尔卡蒂奥」`；
  - **何塞·阿尔卡蒂奥第二（密室学者）**：暖金卡片底色（生来之名）+ 天蓝清醒深思边框（智识本质），徽章标注 `「名阿尔卡蒂奥 · 骨奥雷里亚诺」`；
  - 两张卡片之间架设一道优雅的莫比乌斯交叉双向线，悬浮提示：`“童年换名游戏 · 错葬棺木定格”`。

#### 5. 符号学解耦的终局回环与羊皮卷之锚
* 彻底消除从末代婴儿直插乌尔苏拉的 1500px 穿身飞线；
* 由婴儿引出的猩红流光进入右侧专用隔离通道，分流注入两大崇高文学锚点：
  1. 向上闭合注入 G1 始祖夫妇结合点上方的 **「创世表兄妹近亲原罪元节点」**（象征百年生死轮回与猪尾巴恐惧终局应验）；
  2. 向上注入梅尔基亚德斯先知卡片右侧的 **「羊皮卷预言之锚」**（标注：*“家族的第一个人被捆在树上，最后一个人正被蚂蚁吃掉”*）。

#### 6. 色盲友好型多模态冗余编码（WCAG 2.1 AA A11y）
* 色彩拉开安全色相差：外遇线采用薄荷青 `#2dd4bf`，乱伦宿命采用暖红 `#f43f5e`，在红绿色盲滤镜下明度差异超 40%；
* **全量几何冗余编码（Redundant Geometric Encoding）**：
  - 直系血亲：实线 + 实体圆点端点；
  - 明媒正娶：横向双实线 + `⚭` 双环图腾；
  - 私通外遇：波浪虚线 + `💔` 折裂图腾；
  - 宿命回环：双层荧光实线 + `⚡` 闪电图腾；
  - 先知启示：稀疏方块点线 + `📜` 羊皮卷图腾。
  色弱或灰度模式下，读者仅凭几何纹理即可 100% 无歧义识别因缘属性。

#### 7. 侧滑全息微缩档案抽屉（Panoptic Dossier Drawer）
* 点击任一人物卡片或结合圆圈，右侧平滑滑出 380px 高保真黑曜石玻璃抽屉（Drawer）；
* 抽屉内部集成：
  - 原版西语全名与生卒年代；
  - 核心亲族快链（点击父/母/配偶/子女标签，视口平滑缓动瞬移至目标卡片并高亮）；
  - 马尔克斯原著经典金句引文；
  - 随当前章节进度动态解锁的生平纪事（无剧透）。

---

### 4.3 渲染工程防断裂与性能调优关键代码契约

#### 1. 动态锚点物理隔离（彻底根除连线撕裂 Bug）
将卡片的**定位包围盒**与**内部内容微动盒**分层，确保连线吸附的几何外框绝对静止：

```html
<!-- 卡片 DOM 结构契约 -->
<div class="char-anchor-box absolute" style="left: 730px; top: 180px; width: 205px; height: 82px;" data-id="jab1">
  <!-- 锚点永远固定在 (730, 180) 的端口上，SVG 路径绝对钉在此处！ -->
  <div class="card-inner w-full h-full p-3 rounded-lg border border-white/10 transition-transform duration-200 ease-out hover:-translate-y-1">
    <!-- 仅 inner 层产生 -4px 位移动效，外部锚点毫厘不差，彻底消灭撕裂！ -->
    <div class="card-content">...</div>
  </div>
</div>
```

#### 2. rAF 节流控制与消灭强制回流（Zero Layout Thrashing）
```javascript
class ViewportEngine {
  constructor(container, viewport) {
    this.container = container;
    this.viewport = viewport;
    this.state = { x: 0, y: 0, zoom: 0.85, isDragging: false };
    this.ticking = false;
    
    // 缓存视口几何尺寸，严禁在拖拽事件循环中读取 clientWidth/clientHeight！
    this.cachedVpRect = { w: viewport.clientWidth, h: viewport.clientHeight };
    new ResizeObserver(entries => {
      this.cachedVpRect.w = entries[0].contentRect.width;
      this.cachedVpRect.h = entries[0].contentRect.height;
    }).observe(viewport);
  }

  requestTick() {
    if (!this.ticking) {
      requestAnimationFrame(() => {
        this.render();
        this.ticking = false;
      });
      this.ticking = true;
    }
  }

  render() {
    // 启用 translate3d 激活独立 GPU Compositor Layer
    this.container.style.transform = 
      `translate3d(${this.state.x}px, ${this.state.y}px, 0) scale(${this.state.zoom})`;
    this.syncMiniMapFast();
  }
}
```

#### 3. 精确血脉聚光灯算法（AND 门拓扑链路过滤）
```javascript
function highlightLineageNetwork(focusCharId, relationsAdjacency) {
  // 1. 严格递归收集祖先集合与直系后代集合
  const ancestors = getStrictLineage(focusCharId, 'parents', relationsAdjacency);
  const descendants = getStrictLineage(focusCharId, 'children', relationsAdjacency);
  const activeNodes = new Set([focusCharId, ...ancestors, ...descendants]);

  // 2. 边的高亮必须满足两端均在链路中的因果 AND 门，彻底消灭半截悬空虚线！
  document.querySelectorAll('.link-path').forEach(path => {
    const fromId = path.dataset.from;
    const toId = path.dataset.to;
    const edgeType = path.dataset.type;

    let isHighlighted = false;
    if (edgeType === 'bloodline' || edgeType === 'formal_marriage') {
      isHighlighted = activeNodes.has(fromId) && activeNodes.has(toId);
    } else if (edgeType === 'metanarrative_loop') {
      // 宿命回环仅在聚焦于始祖或末代男婴时显现
      isHighlighted = (focusCharId === 'pig_tail_baby' || focusCharId === 'jab1');
    }

    path.classList.toggle('highlighted', isHighlighted);
    path.classList.toggle('dimmed', !isHighlighted);
  });
}
```

---

## 五、 极端边界异常与系统鲁棒性防御

| 极端场景 | 潜在系统崩溃点 | 架构级防御与容错方案 |
| :--- | :--- | :--- |
| **收养/弃儿血缘不明** | 缺少父母导致分层拓扑排序将其当成第一代始祖置顶。 | 设立 `adoptiveParents` 与 `declaredGen` 字段；分层算法优先以显式代际或配偶代际锁定层级，连接线使用带「收养」图腾的黄色点虚线。 |
| **死者阴魂不散与多重化身** | 同一人物在不同时空多次死而复生（如梅尔基亚德斯参与第四代研究）。 | 区分「本体实体（Ontology Entity）」与「时空化身实例（Avatar Instance）」；在 Tier 0 设立先知本体，在第四代设立半透明灵体镜像卡，共享同一数据 ID。 |
| **百人超大规模家族史诗** | 如《红楼梦》贾府数百人交错，全屏视口爆炸，连线彻底糊死。 | 激活 LOD 1 宗族房派胶囊（Branch Capsule）；以“宁国公支系 / 荣国公支系 / 金陵王家”为胶囊单元进行折叠，点击胶囊平滑展开内部子图。 |
| **不可靠叙述与野史传闻** | 原著存在多处生父争议（如丽贝卡身世、双胞胎互换疑云）。 | 在 `relationships` 中引入 `credibility: "canonical" \| "disputed" \| "alleged"` 标注，争议连线渲染为双色交替虚线，点击提示文学考证说明。 |

---

## 六、 工程落地演进与实施里程碑

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       【三阶段落地演进路线图】                                │
└─────────────────────────────────────────────────────────────────────────────┘
  阶段一：数据契约与离线编译器开发 (Day 1~2)
  ├── 1. 固化 Universal Narrative Universe V3.0 TypeScript / JSON Schema
  ├── 2. 实现 Python 离线编译器 scripts/genealogy_compiler.py (Sugiyama + Router)
  └── 3. 编写严苛数据校验器 scripts/validate_genealogy.py

  阶段二：CLI 命令扩展与主链打通 (Day 3~4)
  ├── 1. 扩展 scripts/storyline_cli.py，集成 genealogy-* 系列命令
  ├── 2. 重构 build_template_file.py，彻底废黜 idx % 4，引入 V3 动态模板引擎
  └── 3. 打通 storylines/<name>/story_data.json 的伴读组件自动挂载

  阶段三：高保真前端极简人本交互交付 (Day 5)
  ├── 1. 实现三级语义缩放 (Semantic LOD) 解决 600px 伴读视口汉字墨斑
  ├── 2. 注入章节迷雾滑块 (Fog of War) 与互斥伴读状态机 (Anti-Hijacking)
  ├── 3. 修复第四代双胞胎反讽徽章与物理锚点撕裂 Bug
  └── 4. 跑通《百年孤独》全量端到端验证并交付生产级单文件 HTML 应用
```

本规范文档作为 `VisualizeStory` 引擎演进至 V3.0 的唯一标准架构设计依据。
