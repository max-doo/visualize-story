# 《百年孤独》与通用文学人物谱系设计架构规范 (V3.2)
## Universal Narrative Genealogy Architecture, Sub-workflow & Robust Engineering Specification

> **版本**：V3.2 · 红队漏洞加固与生产级防御演进版  
> **归属工程**：`VisualizeStory` 统一多轨叙事可视化引擎（作为 `visualize-story` 核心子工作流）  
> **面向对象**：系统架构师、全栈开发团队、算法工程师、文学叙事结构化产品经理  
> **设计哲学**：**双图解耦、离线编译布局、同源子工作流、独立全景工作台、极致短路径交互、信息充分且极简、物理环境强防御**

---

## 目录
1. [系统总体定位：作为 `visualize-story` 核心子工作流](#一-系统总体定位作为-visualize-story-核心子工作流)
2. [资产拓扑与数据契约加固（消灭数据脑裂与漂移）](#二-资产拓扑与数据契约加固消灭数据脑裂与漂移)
3. [Python 离线布局编译器管线与算法死角防御](#三-python-离线布局编译器管线与算法死角防御)
4. [CLI 命令扩展与标准化工作流](#四-cli-命令扩展与标准化工作流)
5. [离线物理沙箱防御：跨标签通信与零外部 CDN 依赖](#五-离线物理沙箱防御跨标签通信与零外部-cdn-依赖)
6. [触屏自适应与原位气泡智能防截断体系](#六-触屏自适应与原位气泡智能防截断体系)
7. [文学真实性、长文本弹性与数据驱动同名消歧](#七-文学真实性长文本弹性与数据驱动同名消歧)
8. [前端图形管线防撕裂、非缩放描边与视网膜重对齐](#八-前端图形管线防撕裂非缩放描边与视网膜重对齐)
9. [色盲友好无障碍设计（WCAG 2.1 AA 双重冗余编码）](#九-色盲友好无障碍设计wcag-21-aa-双重冗余编码)
10. [演进落地路线图与八大质量验收红线](#十-演进落地路线图与八大质量验收红线)

---

## 一、 系统总体定位：作为 `visualize-story` 核心子工作流

### 1.1 子工作流（Sub-workflow）架构优势
人物谱系构建能力作为 `visualize-story` Skill 内部的**核心子工作流**进行闭环建设：
* **用户心智统一**：统一通过 `visualize-story` 入口调用，无需记忆多个 Skill；
* **数据资产唯一源**：共享 `storylines/<story_id>/story_data.json`；
* **按需挂载零冗余**：谱系 SOP 与 Prompt 存放于 `visualize-story/references/genealogy_sop.md`，常规时序故事（如《三体》）执行时完全不加载谱系参考，上下文零污染；
* **三大模式动态分流**：
  - **模式 A（纯多轨故事线）**：默认模式，适用于常规小说/电影；
  - **模式 B（纯人物谱系工作台）**：显式族谱诉求时激活，跳过情节节拍，直取人物血脉拓扑；
  - **模式 C（叙事双翼全案）**：面向《百年孤独》《红楼梦》等家族巨著，同时并行编译故事线与谱系工作台。

### 1.2 通用关系图谱模式

人物关系工作台不只服务血缘家族，也需要承载三国阵营、武侠门派、职场组织、科幻舰队等任意人物关系。`genealogy.mode` 因此区分两种语义：`kinship` 表示家族谱系，是旧行为与缺省值；`network` 表示通用人物关系图谱。两种模式共享 `characters` 花名册、离线 `layout` 与单文件工作台，但人物字段和关系实体的解释不同。

`kinship` 模式保留代际、父母、子女与双胞胎语义。人物通过 `characterOverrides.generation`、`microParents`、`apparentTrack`、`soulTrack` 描述血脉位置与双轨性格；`unions` 的 `spouses` 是两位亲代，`children` 是共同子女，`nature` 使用婚姻、私通、乱伦、灵性契约或收养等家庭关系枚举。家族同名消歧、`twinLinks` 与宿命回环仍按现有契约工作。

`network` 模式把图谱从“生育树”扩展为“关系网”。`bands` 描述阵营、时代、组织或叙事层等横向分组，人物通过 `characterOverrides` 归入相应分组并保留展示信息。每一段关系仍登记为一个 `unions` 实体：`spouses` 是关系两端的两个实体 id，`nature` 表示关系类型（例如盟友、敌对、师徒、债务、效忠），`children` 固定为空数组，`label` 用短语说明关系性质。network 不根据 `spouses` 或代际推导亲子关系，也不强制填写 `microParents`；只有存在真实血缘时，才使用 kinship 字段补充。

为保持旧资产、CLI 命令与文件路径兼容，数据仍写入 `genealogy` 命名空间，工作台文件仍以 `_genealogy.html` 命名；这是历史命名的兼容层，不代表所有图谱都是家族谱系。面向读者时统一使用“人物关系图谱”。故事线入口与回退弹窗由 `genealogy.uiLabels` 控制：`navLabel` 是入口按钮文案，`entryTitle` 是按钮的 `title` 与无障碍标签，`fallbackModalTitle` 是没有独立工作台时的弹窗标题。未提供时前端按 `mode` 回退到“关系谱系/打开人物谱系工作台”或“关系图谱/打开人物关系图谱”。

---

## 二、 资产拓扑与数据契约加固（消灭数据脑裂与漂移）

### 2.1 命名空间封装：杜绝顶层属性冲突
为彻底消除 `story_data.json` 原生字段与谱系字段的冲突，所有谱系独占拓扑数据统一隔离封装在 `genealogy` 命名空间下。`characters` 依然作为全局唯一的基础人物花名册：

```json
{
  "id": "hundred_years",
  "title": "百年孤独",
  "tracks": [ ... ],
  "eras": [ ... ],
  "nodes": [ ... ],
  "characters": {
    "aureliano_col": {
      "id": "aureliano_col",
      "name": "奥雷里亚诺·布恩迪亚上校",
      "en": "Colonel Aureliano Buendía",
      "faction": "自由派反抗军",
      "arc": "内战统帅 → 炼金工坊",
      "color": "#38bdf8"
    }
  },
  "genealogy": {
    "version": "3.2",
    "dualTrackSystem": "buendia",
    "unions": {
      "u_g2_col_remedios": {
        "id": "u_g2_col_remedios",
        "generation": 2,
        "nature": "formal_marriage",
        "spouses": ["aureliano_col", "remedios_moscote"],
        "children": [],
        "label": "童妻早逝"
      }
    },
    "metanarrativeEdges": [ ... ],
    "characterOverrides": {
      "aureliano_col": {
        "generation": 2,
        "microParents": { "father": "始祖JAB", "mother": "乌尔苏拉" },
        "apparentTrack": "aureliano",
        "soulTrack": "aureliano",
        "totemSymbol": "🗡️ 炼金小金鱼",
        "epitaph": "发动32场内战均告失败 · 晚年沉静制作小金鱼",
        "signatureQuote": "多年以后，面对行刑队，奥雷里亚诺·布恩迪亚上校将会回想起父亲带他去见识冰块的那个遥远的下午。"
      }
    },
    "disambiguationHub": [
      {
        "groupName": "奥雷里亚诺",
        "members": [
          { "id": "aureliano_col", "label": "① 上校 (G2)", "summary": "发动32场起义" },
          { "id": "aureliano_second", "label": "④ 享乐大亨 (G4)", "summary": "牲畜暴增狂欢" },
          { "id": "aureliano_babilonia", "label": "⑤ 密室学者 (G6)", "summary": "羊皮卷终局破译" },
          { "id": "pig_tail_baby", "label": "⑥ 猪尾巴男婴 (G7)", "summary": "百年终局被蚂蚁吃掉" }
        ]
      }
    ]
  }
}
```

### 2.2 数据水合适配器（Data Hydrator Adapter）
在 Python 离线编译器和前端运行时，统一通过适配器将 `characters[id]` 与 `genealogy.characterOverrides[id]` 聚合为完整的 `NarrativeEntity`，确保基础字段永不脱节、修改一处全量生效。

---

## 三、 Python 离线布局编译器管线与算法死角防御

针对 Sugiyama 算法在真实文学极端拓扑下的 3 大崩溃死角，实施工程级防御加固：

```mermaid
flowchart TD
    Raw["输入: 纯净亲族数据 (characters, unions)"] --> P1["Phase 1: 拓扑定序器 (Ranker) + 孤儿代际锚定"]
    P1 --> P2["Phase 2: 结合聚类 (Bipartite) + 侧翼槽位隔离"]
    P2 --> P3["Phase 3: 重心法扫掠 + 【防御 1: 同胞虚拟引力锚点 (防孤叶漂移)】"]
    P3 --> P4["Phase 4: 正交母线路由 + 【防御 2: 区间图着色多轨避让 (防母线重叠)】"]
    P4 --> P5["Phase 5: 隔离外轨走廊 + 【防御 3: 跨代长边虚拟路由节点 (防穿刺卡片)】"]
    P5 --> Out["输出: 注入绝对坐标 (x,y,w,h) 与 SVG 几何路径的零运行时数据集"]
```

### 3.1 算法三大漏洞针对性防御方案

#### 防御 1：无出度叶子节点的同胞虚拟引力锚点（解决阿玛兰妲/俏姑娘边缘漂移）
* **机理**：自底向上扫掠时，对出度为 0 的终局叶子节点（如阿玛兰妲、俏姑娘、17个私生子），由于 $|Children(v)| == 0$，传统算法会使其失去引力并被同代节点挤压至几千像素外的边缘。
* **补丁算法**：
  $$\text{TargetPos}(v) = \begin{cases}
  \frac{\sum_{s \in \text{Siblings}(v)} \text{pos}(s)}{|\text{Siblings}(v)|}, & \text{若存在具有出度的同胞} \\
  \text{ParentMidX} + \text{StaticOffset}(v), & \text{若同胞均绝嗣（锚定于父母中心）}
  \end{cases}$$
  在自底向上迭代中强制为其赋予同胞引力，并施加位置阻尼锁定（Position Freezing），确保阿玛兰妲永远紧挨其兄长排列。

#### 防御 2：多伴侣母线区间图着色多轨避让（解决双胞胎/佩特拉/费尔南达共线死锁）
* **机理**：第四代双胞胎同时涉入情妇佩特拉，同时奥雷里亚诺第二迎娶正妻费尔南达。两条水平母线若分配在同一 $Y$ 轴坐标，将发生恶性重叠。
* **补丁算法**：
  在 $90\text{ px}$ 的世代间隙内划分 4 条离散的垂直走线微子轨（Sub-tracks：$Y_0+25\text{px}, Y_0+45\text{px}, Y_0+65\text{px}, Y_0+85\text{px}$）。
  运行**区间图着色算法（Interval Graph Coloring）**：检查所有水平母线在 $X$ 轴上的投影区间 $[X_{\min}, X_{\max}]$，只要区间存在重叠，强制将其分配至不同的垂直子轨；下探垂直走线遇到水平线时自动渲染半径为 $4\text{ px}$ 的正交跳线微弧，彻底杜绝共线混淆。

#### 防御 3：跨代结合虚拟路由节点（解决阿玛兰妲·乌尔苏拉与巴比伦穿身）
* **机理**：G5（姨）与 G6（外甥）跨代结合，若从 G5 直插 G6，连线会腰斩第 6 代其他人物卡片。
* **补丁算法**：
  在第 6 代层级中，在目标卡片之间的空隙安全插入**不可见的虚拟路由节点（Dummy Routing Node）**，将长跨度线拆解为正交的分段折线，全程运行在卡片安全空隙通道中。

---

## 四、 CLI 命令扩展与标准化工作流

统一在 `visualize-story/scripts/storyline_cli.py` 下提供健壮的子命令：

```bash
# 1. 增量初始化谱系子模块
python visualize-story/scripts/storyline_cli.py genealogy-init \
  --data storylines/hundred_years/story_data.json \
  --dual-track buendia --generations 7

# 2. 从亲族事实账本导入并执行严格拓扑校验
python visualize-story/scripts/storyline_cli.py genealogy-import \
  --data storylines/hundred_years/story_data.json \
  --ledger storylines/hundred_years/kinship_ledger.md

# 3. 运行含边缘防御加固的 Python 离线编译器
python visualize-story/scripts/storyline_cli.py genealogy-compile \
  --data storylines/hundred_years/story_data.json

# 4. 构建输出独立单文件工作台 (带零外部依赖内联)
python visualize-story/scripts/storyline_cli.py genealogy-build \
  --data storylines/hundred_years/story_data.json \
  --output storylines/hundred_years/hundred_years_genealogy.html

# 5. 双翼全案一键构建 (同时生成故事线与谱系工作台，同步刷新大厅)
python visualize-story/scripts/storyline_cli.py build --strict \
  --data storylines/hundred_years/story_data.json --with-genealogy
```

---

## 五、 离线物理沙箱防御：跨标签通信与零外部 CDN 依赖

### 5.1 `file://` 本地协议沙箱下跨标签通信自适应适配器（`NarrativeSyncBus`）
解决本地双击运行时 Chromium Opaque Origin 消息静默丢弃与 Safari `SecurityError` 崩溃：

```javascript
class NarrativeSyncBus {
  constructor(channelName = 'macondo_narrative_sync') {
    this.channelName = channelName;
    this.listeners = [];
    this.mode = 'none'; // 'broadcast' | 'opener' | 'storage' | 'none'
    this.initSafeChannel();
  }

  initSafeChannel() {
    // 1. 安全探测 BroadcastChannel（避免 Safari SecurityError 抛错阻断后续 JS）
    if (typeof window.BroadcastChannel !== 'undefined' && window.origin !== 'null') {
      try {
        this.bc = new BroadcastChannel(this.channelName);
        this.bc.onmessage = (e) => this.dispatch(e.data);
        this.mode = 'broadcast';
        return;
      } catch (err) {
        console.warn('[SyncBus] BroadcastChannel disabled by sandbox, fallback to opener/storage.');
      }
    }

    // 2. 降级模式 A: window.opener (适用于从故事线通过 target="_blank" 弹出的谱系窗口)
    if (window.opener && !window.opener.closed) {
      window.addEventListener('message', (e) => this.dispatch(e.data));
      this.mode = 'opener';
      return;
    }

    // 3. 降级模式 B: localStorage 事件降级 (捕捉 file:// 下的异常)
    try {
      window.addEventListener('storage', (e) => {
        if (e.key === `__sync_${this.channelName}` && e.newValue) {
          try { this.dispatch(JSON.parse(e.newValue)); } catch (_) {}
        }
      });
      this.mode = 'storage';
    } catch (_) {
      this.mode = 'none';
    }
  }

  post(msg) {
    if (this.mode === 'broadcast' && this.bc) {
      this.bc.postMessage(msg);
    } else if (this.mode === 'opener' && window.opener) {
      window.opener.postMessage(msg, '*');
    } else if (this.mode === 'storage') {
      try {
        localStorage.setItem(`__sync_${this.channelName}`, JSON.stringify({ ...msg, _t: Date.now() }));
      } catch (_) {}
    }
  }

  dispatch(data) {
    this.listeners.forEach(cb => cb(data));
  }
}
```

### 5.2 零外部 CDN 运行时自包含打包规范（消除离线白屏与裸 HTML）
* **严禁运行时加载**：输出的单文件 `hundred_years_genealogy.html` 严禁包含 `<script src="https://cdn.tailwindcss.com"></script>` 与外部 Google Fonts；
* **CSS 预编译内联**：在构建脚本中，将所需的黑曜石极简配色与排版指令全部预编译为纯 CSS，以内联 `<style>` 标签完整注入页面内部；
* **本地原生字体回退栈**：
  ```css
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Noto Serif SC", "Songti SC", serif;
  ```
  保证在飞机断网、内网沙箱等绝对无网环境下双击即开，零外网请求，一秒呈现典藏质感。

---

## 六、 触屏自适应与原位气泡智能防截断体系

### 6.1 触屏二段式交互分流（Pointer-Adaptive Interaction）
针对 iPad、手机等触屏设备无 `hover` 事件的物理现实，实施精细化输入分流：

```javascript
// 判定设备是否为粗糙触控输入
const isTouchDevice = window.matchMedia('(pointer: coarse)').matches;

function handleCardInteraction(event, charId) {
  if (isTouchDevice) {
    // 触屏设备分步交互：
    if (state.activeSpotlightId !== charId) {
      // 触控第 1 击：激活直系血亲高亮，并让该卡片微浮
      highlightLineageNetwork(charId);
      state.activeSpotlightId = charId;
      event.stopPropagation();
    } else {
      // 触控第 2 击（在已高亮卡片上再次轻点）：呼出原位气泡名片
      toggleInSituPopover(event, charId);
    }
  } else {
    // 桌面鼠标环境：点击直接呼出气泡名片（Hover 原地高亮由 onmouseenter 处理）
    toggleInSituPopover(event, charId);
  }
}
```

### 6.2 原位 Popover 智能视口避障与自动翻转算法（Auto-Flip Collision Guard）
解决屏幕边缘卡片呼出名片被浏览器视口直接切断截断的 Bug：

```javascript
function positionInSituPopover(anchorCardEl, popoverEl) {
  const pad = 12;
  const popW = 280, popH = 160;
  const vpH = window.innerHeight, vpW = window.innerWidth;
  const rect = anchorCardEl.getBoundingClientRect();

  // 1. 垂直避障：下方空间不足且上方空间宽裕时，自动翻转至卡片顶部
  const isOverflowBottom = (rect.bottom + popH + pad > vpH);
  const canFitTop = (rect.top - popH - pad > 0);
  const top = (isOverflowBottom && canFitTop) 
    ? (rect.top - popH - 8) 
    : (rect.bottom + 8);

  // 2. 水平避障：防止右侧或左侧溢出可视边界
  let left = rect.left + (rect.width - popW) / 2;
  left = Math.max(pad, Math.min(left, vpW - popW - pad));

  popoverEl.style.transform = `translate3d(${left}px, ${top}px, 0)`;
}
```

### 6.3 完备的手势引擎与 `touch-action: none`
画布容器配置 `touch-action: none`，前端脚本完整监听 `touchstart`、`touchmove`、`touchend`，实现：
- 单指拖拽平移；
- 双指捏合缩放（Pinch-to-zoom），并以双指中心点作为几何缩放锚点，触屏操作与桌面滚轮体验完全对齐。

---

## 七、 文学真实性、长文本弹性与数据驱动同名消歧

### 7.1 卡片底行长文本弹性与微缩标签（消除溢出截断）
* **痛点**：全名（如西语 `José Arcadio Buendía`）过长会导致卡片底行折行崩溃或截断母亲信息；
* **规范契约**：卡片底行仅印制由 Python 编译器自动生成的**微缩缩略标签（Micro Parents）**，严禁印制全名：
  - 中文模式：`父: 始祖JAB · 母: 乌尔苏拉`、`父: 上校 · 母: 庇拉尔`（严格限制在 140px 以内）；
  - 西文模式：`P: J.A. Buendía · M: Úrsula`；
  - 完整全名与生卒年代统一收纳在原位 Popover 名片中展开。

### 7.2 数据驱动的同名消歧速查面板（消除代码硬编码）
顶栏同名消歧面板由 Python 离线编译器动态聚合生成，杜绝在前端模板中写死“奥雷里亚诺”，真正通用适配《红楼梦》（宝玉/甄宝玉）、《冰火》（伊耿）：

```javascript
// 前端根据 story_data.json 中的 disambiguationHub 动态渲染顶栏胶囊
function renderDisambiguationBar(hubData) {
  if (!hubData || hubData.length === 0) return '';
  return `
    <div class="relative group">
      <button class="flex items-center gap-1.5 px-2.5 py-1 rounded-md bg-white/5 border border-white/10 text-xs text-amber-200/80 hover:bg-white/10">
        <span>🔍 同名消歧速查</span>
        <svg class="w-3 h-3 opacity-60" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path d="M19 9l-7 7-7-7"/></svg>
      </button>
      <div class="hidden group-hover:flex absolute left-0 top-full pt-1.5 z-50 flex-col gap-1 w-64 bg-[#0a0d14]/95 border border-white/15 p-2 rounded-xl shadow-2xl backdrop-blur-md">
        ${hubData.map(group => `
          <div class="text-[10px] text-slate-400 font-bold border-b border-white/5 pb-1 mb-1">${group.groupName}系谱直达</div>
          ${group.members.map(m => `
            <div onclick="focusCharacterNode('${m.id}')" class="px-2 py-1.5 rounded-lg hover:bg-amber-500/15 cursor-pointer text-xs text-slate-200 flex justify-between items-center">
              <span>${m.label}</span>
              <span class="text-[9px] text-slate-400 truncate max-w-[120px]">${m.summary}</span>
            </div>
          `).join('')}
        `).join('')}
      </div>
    </div>
  `;
}
```

---

## 八、 前端图形管线防撕裂、非缩放描边与视网膜重对齐

### 8.1 动态锚点物理分层（彻底根除连线撕裂脱臼）
```html
<!-- 卡片外部锚点容器绝对固定 -->
<div class="char-anchor-box absolute" style="left: 730px; top: 180px; width: 205px; height: 76px;" data-id="jab1">
  <!-- 锚点永远钉在 (730, 180) 端口，SVG 连线端点绝对对其 -->
  <div class="card-inner w-full h-full p-2.5 rounded-lg border border-amber-500/40 bg-[#0e121b] transition-transform duration-200 ease-out hover:-translate-y-1">
    <!-- hover 上浮仅在内部 content 发生，外部连线端点纹丝不动，彻底消除撕裂缝隙！ -->
    <div class="card-content">...</div>
  </div>
</div>
```

### 8.2 非缩放描边与防抖高清重栅格化（消除高倍放大模糊）
1. **SVG 非缩放描边**：所有正交连接线强制附加 `vector-effect="non-scaling-stroke"`，无论画布放大至何等倍率，线条始终保持 1.5px~2.5px 锐利物理粗细，不失真模糊；
2. **Debounced 视网膜对齐重绘**：
   在手势缩放期间使用 GPU 硬件合成层加速维持 60fps；缩放停止 150ms 且 `zoom >= 1.25x` 时，自动触发一次静态高清重采样，瞬间恢复 Retina 级矢量字体刀刻锐度。

---

## 九、 色盲友好无障碍设计（WCAG 2.1 AA 双重冗余编码）

* **色彩安全边界**：私通外遇线采用薄荷青 `#2dd4bf`，乱伦宿命采用暖红 `#f43f5e`，红绿色盲明度差异超 40%；
* **全量几何冗余编码（Redundant Geometric Encoding）**：
  - 直系血亲：实线 + 实体圆点；
  - 明媒正娶：横向双实线 + `⚭` 双环图腾；
  - 私通外遇：波浪虚线 + `💔` 折裂图腾；
  - 宿命回环：双层荧光实线 + `⚡` 闪电图腾；
  - 先知启示：稀疏方块点线 + `📜` 羊皮卷图腾。
  全灰度模式下，读者仅凭几何线条节奏与图腾端点即可 100% 辨识因缘关系。

---

## 十、 演进落地路线图与八大质量验收红线

### 10.1 三阶段实施计划
1. **阶段一：数据契约固化与编译器防御算法落地（Day 1~2）**
   - 编写 `visualize-story/references/genealogy_sop.md` 与 `genealogy_schema.md`；
   - 编写 `visualize-story/scripts/genealogy_compiler.py`，实现同胞引力锚点、多轨母线着色与虚拟跨代节点算法；
   - 编写 `visualize-story/scripts/validate_genealogy.py` 严格校验器。
2. **阶段二：CLI 命令扩展与三模式打通（Day 3~4）**
   - 扩充 `storyline_cli.py`：新增 `genealogy-*` 系列命令与 `--with-genealogy` 双翼全案构建参数；
   - 升级 `storylines/manifest.json` 与 `build_dashboard.py`，实现总览大厅自动点亮双胶囊直达。
3. **阶段三：独立全景工作台极简交互与物理沙箱交付（Day 5）**
   - 部署 `NarrativeSyncBus` 容错总线与零 CDN 本地纯静态打包；
   - 部署触屏二段交互与智能防截断 Popover；
   - 交付生产级 `storylines/hundred_years/hundred_years_genealogy.html` 单文件独立应用。

### 10.2 八大质量验收红线
* [ ] **红线 1**：全图所有卡片与 SVG 连线坐标必须由 Python 离线编译器自动生成，**严禁在前端代码中人工指定 X/Y 像素**；
* [ ] **红线 2**：在双击本地文件（`file://`）环境下，**控制台零 SecurityError 报错**，跨标签通信优雅降级，功能完全自闭环可用；
* [ ] **红线 3**：在完全无网络连接环境下双击打开，**页面样式 100% 正常，严禁依赖运行时外部 CDN 脚本或远程字体**；
* [ ] **红线 4**：在任意缩放比下拖拽平移，帧率恒定在 55~60fps，**控制台零 Forced Reflow 警告**；
* [ ] **红线 5**：卡片悬停上浮时，**SVG 连线端点与卡片外框零脱臼、零撕裂**；
* [ ] **红线 6**：在屏幕底边与右侧边缘触发原位名片时，**自动智能翻转避障，名片内容零截断、零溢出**；
* [ ] **红线 7**：在触屏模式下，**轻触第 1 下高亮血脉，轻触第 2 下展开名片，手势逻辑清晰互不冲突**；
* [ ] **红线 8**：第四代双胞胎必须呈现阴阳分裂双色徽章，同名消歧胶囊必须由数据动态驱动，严禁前端硬编码。
