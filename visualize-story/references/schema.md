# 叙事故事线数据集契约（SOP V3.1）

本文档定义叙事故事线可视化与解读引擎所需的 TypeScript 接口、JSON Schema 契约与硬性完整性约束，对应 SOP V3.1。

---

## 目录

- [一、 TypeScript 接口定义](#一-typescript-接口定义)
  - [1.1 顶层数据集接口（`NarrativeStorylineDatasetV3`）](#11-顶层数据集接口narrativestorylinedatasetv3)
  - [1.2 轨道与纪元（`NarrativeTrack`、`NarrativeEra`）](#12-轨道与纪元narrativetracknarrativeera)
  - [1.3 叙事事件节点（`NarrativeNode`）](#13-叙事事件节点narrativenode)
  - [1.4 人物档案（`CharacterDossier`）](#14-人物档案characterdossier)
  - [1.5 章节流与微缩散文（`NarrativeChapter`）](#15-章节流与微缩散文narrativechapter)
  - [1.6 全书深度解读智库（`BookInterpretationDossier`）](#16-全书深度解读智库bookinterpretationdossier)
- [二、 硬性约束与校验规则](#二-硬性约束与校验规则)
- [三、 结构健康度与密度质量规则](#三-结构健康度与密度质量规则)
- [四、 CLI 与程序化校验](#四-cli-与程序化校验)

---

## 一、 TypeScript 接口定义

### 1.1 顶层数据集接口（`NarrativeStorylineDatasetV3`）

```typescript
export interface NarrativeStorylineDatasetV3 {
  /** 项目唯一标识（如 'shawshank'、'three_body'、'long_season'） */
  id: string;

  /** 作品展示标题（如 '《肖申克的救赎》'） */
  title: string;

  /** 可选副标题或译名 */
  subtitle?: string;

  /** 页面背景预设；省略时使用 cosmic */
  background?: NarrativeBackground;

  /** 叙事拓扑架构分类 */
  topologyType: 'dual-helix' | 'orthogonal' | 'git-polyphony' | 'layered-spacetime';

  /** 默认激活的时间轴视图：'fabula'（故事客观时间）或 'syuzhet'（叙事呈现顺序） */
  defaultChronology: 'fabula' | 'syuzhet';

  /** 叙事纵向轨道数组 */
  tracks: NarrativeTrack[];

  /** 左侧纵向纪元尺的宏观纪元 / 大幕数组 */
  eras: NarrativeEra[];

  /** 叙事事件节拍数组 */
  nodes: NarrativeNode[];

  /** 人物与核心信物 / 麦高芬（MacGuffin）字典 */
  characters: Record<string, CharacterDossier>;

  /**
   * SOP V3.1：逐章故事梗概与微缩散文叙事流
   */
  chapters?: NarrativeChapter[];

  /**
   * SOP V3.1：全书全景解读智库（DIMENSION-5）
   */
  bookDossier?: BookInterpretationDossier;
}
```

背景预设由构建层统一提供，故事数据只选择预设键，不承载颜色、着色器或粒子参数：

```typescript
export interface NarrativeBackground {
  /** 预设键：cosmic | noir | redemption | legend */
  preset: 'cosmic' | 'noir' | 'redemption' | 'legend';
}
```

| 预设键 | 视觉语言 | 适用故事类型 |
| :--- | :--- | :--- |
| `cosmic` | 冷黑深空、冰蓝流体星云、升腾量子星尘 | 科幻、宇宙、科技危机 |
| `noir` | 钢青暮色、铁轨暗金余辉、碎雪烟尘 | 时代悬疑、工业城镇、旧案追索 |
| `redemption` | 风暴暗蓝、破晓蔚蓝、逆流雨汽 | 监狱、逆境、救赎与重生 |
| `legend` | 深赤残阳、青铜熔金、古战尘埃 | 英雄史诗、神话、家族传奇 |

### 1.2 轨道与纪元（`NarrativeTrack`、`NarrativeEra`）

```typescript
export interface NarrativeTrack {
  id: number;           // 从 0 开始的唯一整数标识
  name: string;         // 简洁轨道名（严格 4~6 个汉字）
  icon: string;         // SVG 图标标识，如 'landmark'、'sword'；构建时兼容旧版 emoji 并自动转换
  color: string;        // 轨道主色的十六进制值（如 '#e5a93c'）
  badge?: string;       // Tailwind CSS 类名
  x?: number;           // 画布水平像素坐标（省略时自动计算）
}

export interface NarrativeEra {
  roman: string;        // 罗马数字（'Ⅰ'、'Ⅱ'、'Ⅲ'……）
  name: string;         // 纪元名（4~8 个字符）
  sub: string;          // 章节范围或时间跨度说明（如 'Ch. 01–03'）
  synopsis?: string;    // 分卷/大幕梗概（200~300 字），Summary LOD 2 直接渲染；来自账本纪元块的「分卷梗概」
}
```

### 1.3 叙事事件节点（`NarrativeNode`）

```typescript
export interface NarrativeHook {
  hookId: string;         // 伏笔唯一 ID（如 "hk_ch01_01"）
  type: 'setup' | 'payoff'; // 埋下悬念，或回收伏笔
  relatedHookId?: string; // payoff 指向的 setup 钩子 ID
  targetChapterId?: string;
  targetNodeId?: string;
  description: string;    // 伏笔内容简述
}

export interface NarrativeNode {
  id: string;           // 节点唯一标识（如 'n01'、'beat_12'）
  fabulaOrder: number;  // 故事内部客观发生顺序（1、2、3……）
  syuzhetOrder: number; // 原著叙事呈现顺序（1、2、3……）
  eraIndex: number;     // 在 eras 数组中的下标（从 0 开始）
  timeLabel: string;    // 时间锚点标签（如 '1947年春'、'第 1 天 09:00'）
  lod: 1 | 2 | 3;       // 1 = 幕高潮奇点，2 = 序列核事件，3 = 场景细节节拍

  hostTrack: number;    // 节点圆点实际锚定的轨道 ID
  tracks: number[];     // 所有参与轨道 ID 数组（用于汇聚曲线）

  // 可选的分支生命周期属性（用于 git-polyphony 拓扑）
  spawnTracks?: Array<{ trackId: number; fromTrack: number; label?: string }>;
  mergeTracks?: Array<{ trackId: number; intoTrack: number; label?: string }>;
  terminateTracks?: Array<{ trackId: number; label?: string }>;

  shortTitle: string;   // 单行胶囊短标题（严格 6~10 个汉字）
  title: string;        // 浮窗中显示的完整标题（12~35 个字符）
  valueCharge: string;  // 可选价值极性变化（如 '+ -> -'、'-- -> ++'）；无明确翻转时用 '0 -> 0'
  totem?: string;       // 视觉信物或麦高芬（MacGuffin）
  totemIcon?: string;   // 可选内置图标名（如 key/gem/scroll/flame/sword/clock）
  summary: string;      // 因果剧情概述（60~150 字）
  quote?: string;       // 原著对白或金句的逐字摘录
  characters: string[]; // 参与人物 ID 列表
  hooks?: NarrativeHook[]; // 账本 Beat 行解析出的伏笔钩子；add-chapter 据此并入 chapter.hooks
  chapterId?: string;   // SOP V3.1：指向 NarrativeChapter.id 的强双向关联
}
```

### 1.4 人物档案（`CharacterDossier`）

```typescript
export interface CharacterDossier {
  id: string;           // 唯一人物 ID，与 node.characters 中的条目对应
  name: string;         // 标准全名
  en?: string;          // 原名、罗马音或别名
  faction: string;      // 阵营 / 身份归属（如 '探寻者 / 主线'）
  arc: string;          // 角色弧光或状态变化；可使用 '起点 (+) -> 转折 (--) -> 终点 (++)'
  totem: string;        // 象征性信物
  totemIcon?: string;   // 可选内置图标名；优先于按信物文字推断
  tags: string[];       // 2~4 个命运标签
  quote?: string;       // 代表性金句
  bio: string;          // 生平概述及其对故事的因果作用
  relations?: Record<'parents'|'partners'|'children'|'others'|string, string[]>; // 关系类别到人物 ID 数组的映射；界面统一显示中文关系名称
}
```

### 1.5 章节流与微缩散文（`NarrativeChapter`）

```typescript
export interface NarrativeChapter {
  /** 章节唯一标识，如 "ch_01" */
  id: string;

  /** 宏观分卷或大幕归类（如 "Vol.01 地球往事"、"Act Ⅰ 绝望高墙"） */
  volumeOrAct?: string;

  /** 原著中的绝对物理顺序（从 1 开始） */
  chapterIndex: number;

  /** 章节标题 */
  title: string;

  /** 复合时空锚标 */
  chronotopes: Array<{
    timeSpan: string;        // 故事客观时间跨度（如 "1947年春"、"闪回: 1935年"）
    spatialAnchor: string;   // 物理空间（如 "肖申克采光操场"）
    focalization: string;    // 叙事聚焦 / 视点（如 "第一人称内聚焦 · 瑞德"）
  }>;

  /**
   * 连续的微缩叙事散文（200~350 个汉字）
   * 连贯的叙事流，贴合文本自身结构，不含显式条目化标签
   */
  proseStory: string;

  /** 可选价值极性变化（如 "+ -> -"、"-- -> ++"）；无明确翻转时用 "0 -> 0" */
  valueChargeShift: string;

  /** 本章激活的规范母题（参见 bookDossier.dialecticalThemes） */
  activeThemes: string[];

  /** 标志性对白或金句 */
  keyQuote?: string;

  /** 结构化的因果伏笔钩子 */
  hooks: NarrativeHook[];

  /** 锚定到本章的故事线节点 ID */
  nodeIds: string[];
}
```

### 1.6 全书深度解读智库（`BookInterpretationDossier`）

```typescript
export interface BookInterpretationDossier {
  /** 1. 麦基控制观念公式：[价值极性] + [主导成因] */
  controllingIdea: {
    statement: string;      // 正式的控制观念论断
    coreValue: string;      // 核心辩证价值对（如 "自由意志 vs 体制异化"）
    causeMechanism: string; // 决定性的驱动因果机制
  };

  /** 2. 全书 500 字宏观梗概（Summary LOD 1） */
  masterSynopsis: string;

  /** 3. 二元对抗母题矩阵（LitCharts 风格追踪表） */
  dialecticalThemes: Array<{
    id: string;             // 母题唯一 ID（如 "theme_freedom"）
    name: string;           // 母题名（严格 4~6 个字符）
    thesis: string;         // 正题立场
    antithesis: string;     // 反题立场
    color: string;          // 用于标签与视觉强调的十六进制颜色
  }>;

  /** 4. 时代场域与创作前构（保罗·利科 Mimesis 1） */
  historicalContext: string;

  /** 5. 叙事诗学与结构（Mimesis 2 与罗兰·巴特 S/Z 叙事代码） */
  narrativePoetics: {
    structureRationale: string;  // 所选拓扑的建筑学式理由
    perspectiveAndVoice: string; // 叙述者聚焦与可靠性
    symbolicNetwork: Array<{
      totem: string;             // 信物 / 麦高芬名称
      totemIcon?: string;        // 可选内置图标名
      literalMeaning: string;    // 情节层面的字面呈现
      symbolicMeaning: string;   // 深层隐喻指向
    }>;
  };

  /** 6. 人物星系与深层心理（弗莱与麦基） */
  archetypalConstellation: string;

  /** 7. 当代回响与阐释重构（保罗·利科 Mimesis 3） */
  contemporaryValue: string;

  /** 8. 读者导引手册与避坑提示 */
  readingGuide: {
    targetAudience: string;
    keyPitfallsToAvoid: string[];
    recommendedReadingPacing: string;
  };
}
```

---

## 二、 硬性约束与校验规则

1. **胶囊短标题**：`shortTitle` 必须精炼（建议 6~10 个汉字），确保画布零拥挤。
2. **宿主轨道归属**：`hostTrack` 必须是 `tracks` 数组中的元素。
3. **人物完整性**：`node.characters` 中的每个 ID 都必须在 `characters` 中存在。
4. **双时间轴索引**：`fabulaOrder` 与 `syuzhetOrder` 都必须是正整数。
5. **LOD 分层**：
   - `LOD 1`：影响整个故事格局的幕高潮或全局转折点。
   - `LOD 2`：产生持久状态变化的序列核事件。
   - `LOD 3`：场景细节节拍、人物高光或麦高芬发现。
6. **章节完整性（SOP V3.1）**：
   - `chapter.nodeIds` 中的每个 ID 都必须存在于 `nodes`。
   - `chapter.chapterIndex` 必须为正整数且唯一。
   - `chapter.proseStory` 必须是连续的叙事散文（建议 200~350 个汉字），不得含条目化标签。
   - `chapter.activeThemes` 中的每个母题 ID 都必须存在于 `bookDossier.dialecticalThemes`。
   - `chapter.hooks` 中每个 `payoff` 钩子的 `relatedHookId` 应指向此前埋设的 `setup` 钩子。
    - 账本 Beat 的 `因果钩子` 行解析为 `node.hooks`；`add-chapter --nodes` 以所传节点的钩子重建 `chapter.hooks`，不传 `--nodes` 时保留原值，显式传 `--hooks` 时以该参数全量覆盖。
    - 纪元块的 `分卷梗概` 解析为 `era.synopsis`；缺失时模板 LOD 2 退回按 `volumeOrAct` 分组的散文拼贴。
7. **全书解读智库（SOP V3.1）**：
   - `controllingIdea` 必须提供 `statement`、`coreValue`、`causeMechanism` 三个子字段。
   - `masterSynopsis` 提供约 500 字的全书梗概，供 Summary LOD 1 使用。
   - `dialecticalThemes` 至少包含 2 组正题 / 反题对偶，且颜色为合法的十六进制值。
8. **背景预设**：
   - `background` 可省略；省略时构建使用 `cosmic`。
   - 若提供 `background`，必须包含合法的 `preset` 键，不接受任意自定义颜色或故事专属主题名。

---

## 三、 结构健康度与密度质量规则

1. **因果连续性**：主要转折点必须构成不间断的因果链，不得跳过关键的社会技术或人物转变环节。
2. **人物弧光完整性**：所有登记人物都须参与故事线（出现在 `node.characters` 中），关键主人公需呈现完整的转变弧光。
3. **粒度自适应**：
   - 短篇（单部电影，90~150 分钟）：12~20 个节点。
   - 中篇（剧集，8~24 集）：20~35 个节点。
   - 长篇（多卷史诗，50 万字以上）：每卷 15~25 个节点，全书 50~80 个以上节点。
4. **子画布分页**：数据集超过 45 个节点时，视图层自动启用顶部的卷 / 纪元切换标签（`era-tabs-bar`），支持全书宏观鸟瞰与分卷高密子画布之间的无缝切换。

---

## 四、 CLI 与程序化校验

校验规则由 `scripts/validate_storyline.py` 确定性实现，通过以下命令执行：

```bash
python <skill-dir>/scripts/storyline_cli.py validate --strict --data story_data.json
```
