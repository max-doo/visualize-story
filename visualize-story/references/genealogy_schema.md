# 人物关系图谱数据契约（V3.3）

本文档定义 `story_data.json` 中 `genealogy` 命名空间的字段、校验边界，以及 Python 离线编译器写入 `genealogy.layout` 的只读几何契约。V3.3 在 V3.2 家族谱系的基础上增加 `network` 通用关系模式；旧数据不需要迁移。前端只消费 `layout`，不得自行推算或写死任何卡片坐标。

---

## 一、命名空间

`genealogy` 与既有 `characters`、`nodes`、`chapters` 并列，不覆盖任何原生字段。`characters` 仍是全局人物花名册；谱系专用字段一律放入 `genealogy`。

```json
{
  "characters": { "aureliano_col": { "id": "aureliano_col", "name": "奥雷里亚诺·布恩迪亚上校" } },
  "genealogy": {
    "version": "3.3",
    "mode": "kinship",
    "dualTrackSystem": "buendia",
    "generations": [{ "index": 0, "label": "超验先知与亡灵" }],
    "unions": {},
    "metanarrativeEdges": [],
    "twinLinks": [],
    "characterOverrides": {},
    "disambiguationHub": [],
    "layout": {}
  }
}
```

| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| `version` | string | `"3.2"` 或 `"3.3"`；新数据写 `"3.3"` |
| `mode` | string | `kinship`（家族谱系，缺省）或 `network`（通用人物关系） |
| `dualTrackSystem` | string | 双轨原型体系名，如 `"buendia"`；无则用 `"custom"` |
| `generations` | array | 纵向分层刻度，`index` 从 0 开始；`kinship` 中表示代际，`network` 中表示阵营/时代/组织层 |
| `bands` | array | `generations` 的通用别名；network 数据可直接写 `bands`，编译器会补出内部 `generations` |
| `bandLabel` | string | 分层量词，`kinship` 用「代」，`network` 常用「层」 |
| `bandBadgePrefix` | string | 卡片徽章前缀，`kinship` 用 `G`，`network` 常用 `L` |
| `unions` | object | 结合实体字典，键与 `id` 一致 |
| `metanarrativeEdges` | array | 元叙事超边（预言、宿命回环、亡灵羁绊） |
| `twinLinks` | array | 双胞胎反讽连接，仅用于同一代相邻卡片 |
| `characterOverrides` | object | 谱系专用人物覆盖字段，键为 `characters` 中的 id |
| `disambiguationHub` | array | 同名人物消歧分组 |
| `layout` | object | 编译器输出，见第四节；手工编辑的数据文件不应包含该字段 |
| `trackLabels` | object | 原型键到展示短标签的映射；network 用它定义任意阵营/职能标签 |
| `trackColors` | object | 原型键到卡片色调的映射；缺省回退到内置色调 |
| `natureLabels` | object | 关系类型到展示文案的映射 |
| `natureGlyphs` | object | 关系类型到关系节点符号的映射 |
| `natureTones` | object | 关系类型到视觉语气的映射：`alliance` / `conflict` / `influence` / `neutral` |
| `legend` | array | network 图例项；每项含 `label`、`color`、`glyph`、`dash` |
| `genZeroLabel` | string | 第 0 代的展示名称，缺省为「序代」 |
| `uiLabels` | object | 人物名片的可覆盖文案，见第三节末尾 |
| `storylineUrl` | string | 谱系页返回故事线的相对地址；缺省自动指向同目录 `<slug>_storyline.html` |
| `workbenchUrl` | string | 故事线页进入谱系工作台的相对地址；通常由构建器自动推导，无需填写 |

### 1.1 两种模式

`kinship` 保持 V3.2 的家庭语义：`generations` 表示代际，`unions.spouses` 是两位亲代，`unions.children` 是共同子女，人物需要 `microParents` 与双轨原型。它适用于《百年孤独》《红楼梦》等以血缘和婚姻为主轴的家族史。

`network` 把同一套离线布局引擎用于任意人物关系：`bands` 表示阵营、时代、组织或叙事圈层，`unions` 表示任意两个实体之间的一段关系，`nature` 是关系类型而不是婚姻类型，`children` 固定为空数组。人物只需要 `generation`、`apparentTrack` 与展示字段，`gender`、`microParents`、`soulTrack` 均为可选。人物名片仍在 network 模式显示关系网格，但分组文案改为「关系」，并在每个名字后标注关系类型。

两种模式共享 `characters` 花名册、`layout` 几何契约、同名消歧、元叙事边与故事线入口；区别只在字段解释与前端缺省文案。`genealogy` 是历史命名空间，工作台文件仍以 `_genealogy.html` 结尾，面向读者统一称「人物关系图谱」。

---

## 二、结合实体 `unions`

结合实体是一等公民，取代 `(father, mother) -> children` 的二元表达。每段结合只出现一次，子女只挂在结合实体上。

```json
{
  "id": "u_g1_jab1_ursula",
  "generation": 1,
  "nature": "formal_marriage",
  "spouses": ["jab1", "ursula"],
  "children": ["ja2", "aureliano_col", "amaranta"],
  "label": "表兄妹近亲通婚 · 猪尾巴恐惧",
  "credibility": "canonical"
}
```

network 模式把同一实体用作关系边：

```json
{
  "id": "u_cheng_xin_yun_tianming",
  "generation": 2,
  "nature": "devotion",
  "spouses": ["cheng_xin", "yun_tianming"],
  "children": [],
  "label": "阶梯计划孤脑",
  "credibility": "canonical"
}
```

| 字段 | 必填 | 说明 |
| :--- | :--- | :--- |
| `id` | 是 | 唯一 ID，建议 `u_g<代>_<角色A>_<角色B>` |
| `generation` | 是 | 关系所在分层；跨层关系取两端人物较高的层 |
| `nature` | 是 | `kinship` 模式限婚姻/私通/乱伦/灵性契约/收养；`network` 模式为任意非空关系类型 |
| `spouses` | 是 | 恰好两个人物 id；顺序决定默认左右关系（西文习惯男方在左） |
| `children` | 是 | `kinship` 的子女 id 数组；`network` 固定为空数组 |
| `label` | 否 | 关系铭牌，如「童妻早逝」「黑暗森林威慑对峙」；保持 4~14 字 |
| `credibility` | 否 | `canonical` / `disputed` / `alleged`，缺省为 `canonical` |

约束：

1. `spouses` 中每个 id 必须存在于 `characters`，且两者不能相同。
2. `children` 中每个 id 必须存在于 `characters`，且不能是两位配偶之一。
3. 同一人物可以参与多个结合，但同一 `(spouses, children)` 不得重复登记。
4. `nature = formal_marriage` 且双方同代时，编译器会把两人视作相邻卡组；`illicit_liaison` / `incestuous_passion` 不强制相邻。

network 关系没有亲子推导：`spouses` 只是关系两端，编译器不会把其中一方放进另一方的「父母/子女」分区。关系卡片的分组文案统一为「关系」，并按 `natureLabels` 显示每段关系的类型。

---

## 三、人物覆盖 `characterOverrides`

```json
{
  "aureliano_col": {
    "generation": 2,
    "gender": "male",
    "birthOrder": 2,
    "microParents": { "father": "始祖JAB", "mother": "乌尔苏拉" },
    "apparentTrack": "aureliano",
    "soulTrack": "aureliano",
    "flankSide": "center",
    "totemSymbol": "小金鱼与三米白粉笔圈",
    "epitaph": "发动32场内战均告失败 · 晚年沉静制作小金鱼",
    "signatureQuote": "多年以后，面对行刑队……"
  }
}
```

| 字段 | 必填 | 说明 |
| :--- | :--- | :--- |
| `generation` | 是 | 显式分层；`kinship` 中 0 为超验层、1 为始祖代，`network` 中对应 `bands.index` |
| `gender` | kinship 必填 | `male` / `female` / `other`；network 可省略 |
| `birthOrder` | 否 | 同代排序，越小越靠左；缺省按花名册顺序 |
| `microParents` | kinship 必填 | 卡片底行微缩标签，只能放 `<父: 短名> · <母: 短名>`，不得放全名；network 省略 |
| `apparentTrack` | 是 | 名字归属原型；`kinship` 取六类内置原型，`network` 取 `trackLabels` 中定义的任意键 |
| `soulTrack` | kinship 必填 | 实质灵魂原型；与 `apparentTrack` 不同时渲染阴阳分裂徽章；network 可省略 |
| `flankSide` | 否 | `left` / `right` / `center`，侧翼人物不进入主干中央通道 |
| `totemSymbol` | 是 | 信物短句，不含 emoji 前缀 |
| `epitaph` | 是 | 墓志铭式命运判定 |
| `signatureQuote` | 否 | 原著金句，Popover 中展示 |

约束：

1. `microParents.father` / `mother` 是展示文本，不是 id；`father`、`mother`、`微缩父母` 合计建议不超过 18 个汉字或 26 个西文字符。
2. `aureliano`、`arcadio` 原型的明暗组合只允许双胞胎组使用；普通人物两者应相同。
3. 同一代中 `birthOrder` 允许重复，编译器以花名册顺序稳定裁决。
4. `flankSide` 只影响同代横向槽位，不改变血缘关系。

network 覆盖示例：

```json
{
  "luo_ji": {
    "generation": 1,
    "gender": "male",
    "birthOrder": 1,
    "apparentTrack": "wallfacer",
    "totemSymbol": "绝命手枪与守墓工兵铲",
    "epitaph": "孤胆执剑五十四年"
  }
}
```

人物名片复用故事线页的角色档案布局：顶部为阵营与生平，随后是姓名、拉丁名、象征物、原句、人物生平与关系网格。正文取自 `characters` 中已有的 `name`、`spanish` / `en`、`lifespan`、`tags`、`bio`、`quote`、`symbol` 与 `relations`，以及第三节的覆盖字段。`genealogy.uiLabels` 可覆盖名片分区文案，缺省值如下：

```json
{
  "pageTitle": "人物关系图谱",
  "pageSubtitle": "人物关系 · 阵营联结 · 命运交织",
  "documentTitleSuffix": "人物关系与命运网络",
  "graphTitle": "人物关系与命运网络，共{characters}位人物、{relations}段关系",
  "emptyText": "暂无可展示的人物关系",
  "navLabel": "关系图谱",
  "entryTitle": "打开人物关系图谱",
  "dashboardCta": "图谱",
  "fallbackModalTitle": "人物关系图谱 · 全景矩阵",
  "symbol": "象征",
  "lifespan": "生平",
  "bio": "简介",
  "parents": "父母",
  "siblings": "手足",
  "spouses": "伴侣",
  "children": "子女",
  "others": "关联",
  "unionParties": "关系双方",
  "noEpitaph": "命运尚未落笔。",
  "personCard": "人物名片",
  "unionCard": "关系名片",
  "closeCard": "关闭名片",
  "bioSection": "人物生平与宿命结局",
  "relationsSection": "核心关系与纽带",
  "focusAction": "在关系中高亮"
}
```

模板只渲染实际存在的数据：没有 `bio` 就不出现「简介」，没有关系就不出现空分区，没有 `microParents` 就不出现父母微缩行。`graphTitle` 支持 `{characters}` 与 `{relations}` 占位符。`pageTitle`、`pageSubtitle`、`documentTitleSuffix`、`navLabel`、`entryTitle`、`dashboardCta` 与 `fallbackModalTitle` 让同一模板服务不同作品；缺省值按 `mode` 回退。

---

## 四、别名消歧 `disambiguationHub`

```json
{
  "groupName": "奥雷里亚诺",
  "members": [
    { "id": "aureliano_col", "label": "① 上校 (G2)", "summary": "发动32场起义" }
  ]
}
```

约束：

1. `members[].id` 必须存在；每组至少 2 人。
2. 顶栏胶囊数量、顺序完全由该数组驱动，前端不得写死组名或成员。

---

## 五、元叙事与双胞胎连接

```json
{
  "id": "edge_ouroboros_curse",
  "source": "pig_tail_baby",
  "target": "u_g1_jab1_ursula",
  "type": "curse_ouroboros_loop",
  "label": "衔尾蛇近亲原罪百年闭环",
  "narrativeMeaning": "百年预言应验，末代被蚂蚁吃掉。",
  "visualStyle": { "strokePattern": "pulsing_solid", "colorToken": "crimson", "glowRadius": 6 }
}
```

| 字段 | 说明 |
| :--- | :--- |
| `source` / `target` | 人物 id 或结合实体 id |
| `type` | `curse_ouroboros_loop` / `prophecy_oracle` / `fatal_duel_ghost` |
| `visualStyle.strokePattern` | `pulsing_solid` / `dotted` / `wavy_dash` |

```json
{ "id": "twin_g4", "a": "ja_segundo", "b": "aureliano_second", "label": "童年换名游戏 · 错葬棺木" }
```

`twinLinks` 仅允许同代、@ 相邻排列的两张卡片；编译器会生成一条莫比乌斯弧线。

---

## 六、编译器输出 `layout`

`layout` 由 `genealogy_compiler.py` 全量生成，重新编译时整体替换。前端读取后不得二次计算节点坐标、连线路径或母线轨道。

```json
{
  "version": "3.2",
  "mode": "kinship",
  "bandLabel": "代",
  "bandBadgePrefix": "G",
  "canvas": { "width": 1920, "height": 1460, "minZoom": 0.3, "maxZoom": 2.2, "defaultZoom": 0.82 },
  "generations": [
    { "index": 0, "label": "超验先知与亡灵", "y": 60, "height": 110 }
  ],
  "nodes": {
    "jab1": {
      "x": 700, "y": 220, "w": 205, "h": 82,
      "generation": 1, "flankSide": "center", "cardTone": "#f59e0b"
    }
  },
  "unions": {
    "u_g1_jab1_ursula": {
      "nodeX": 915, "nodeY": 261, "busY": 355, "subTrack": 0,
      "spousePaths": [
        { "id": "jab1", "pathD": "M 905 261 L 915 261" }
      ],
      "busPath": "M 915 261 L 915 355 L 1280 355",
      "dropPaths": {
        "ja2": "M 470 355 L 470 390"
      },
      "labelPos": { "x": 940, "y": 348 }
    }
  },
  "metanarrativeEdges": {
    "edge_ouroboros_curse": {
      "pathD": "M 1540 700 L 1770 700 L 1770 261 L 915 261",
      "channel": "outer_right",
      "labelPos": { "x": 1770, "y": 480 }
    }
  },
  "twinLinks": {
    "twin_g4": { "pathD": "M 760 900 C 790 860 810 940 840 900", "labelPos": { "x": 800, "y": 870 } }
  },
  "jumps": [{ "x": 470, "y": 365, "r": 4 }],
  "stats": {
    "cardOverlaps": 0,
    "busOverlaps": 0,
    "unresolvedLeafDrift": 0,
    "crossGenerationRoutes": 1,
    "crossings": 12
  }
}
```

几何约束：

1. `nodes[id]` 覆盖全部 `characterOverrides` 条目；`x/y` 为卡片左上角，`w/h` 为正数。
2. 同一代任意两张卡片矩形不相交，水平或垂直净距不小于 24px。
3. `unions[id]` 覆盖全部 `unions` 条目；`subTrack` 为 0~3，且同一代间隙内任意两条 `busPath` 的水平区间不得在同一 `busY` 重叠。
4. `spousePaths`、`busPath`、`dropPaths`、`metanarrativeEdges[].pathD`、`twinLinks[].pathD` 均是完整 SVG `d` 字符串，只允许 `M/L/A/Q` 命令。
5. `dropPaths` 的终点必须等于子女卡片顶部中心 `(x + w/2, y)`；`spousePaths` 的起点/终点必须落在人物卡片边缘或结合节点上。
6. `metanarrativeEdges` 只允许走 `outer_right` / `outer_left` / `top_sky` 隔离通道，不得穿越任何卡片矩形。
7. `canvas` 必须包住全部卡片、母线与外轨通道，外加不小于 60px 边距。

---

## 七、校验与构建命令

```bash
python visualize-story/scripts/storyline_cli.py genealogy-compile --data storylines/hundred_years/story_data.json
python visualize-story/scripts/storyline_cli.py genealogy-validate --data storylines/hundred_years/story_data.json --strict
python visualize-story/scripts/storyline_cli.py genealogy-build --data storylines/hundred_years/story_data.json --output storylines/hundred_years/hundred_years_genealogy.html
python visualize-story/scripts/storyline_cli.py build --strict --data storylines/hundred_years/story_data.json --with-genealogy
```

`genealogy-validate --strict` 是交付门槛，至少覆盖：引用完整性、代际连续性、收养/孤儿代际锚定、卡片重叠、母线重叠、路径越界、路径穿卡、同名消歧引用、双胞胎双轨字段。
