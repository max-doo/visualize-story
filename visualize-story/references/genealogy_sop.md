# 人物谱系子工作流 SOP（V3.3）

本 SOP 说明 `visualize-story` 内部的人物谱系子工作流如何调度派发、分流、准备数据、导入账本、编译布局、构建工作台并完成验收。验收依据是 `narrative_genealogy_design_spec.md`（V3.2）与 `genealogy_pipeline_and_hydration_spec.md`（V3.3），数据字段以 `genealogy_schema.md` 为准。谱系数据统一放在 `storylines/<story_id>/story_data.json` 的 `genealogy` 命名空间，人物基础资料仍由同文件的 `characters` 花名册提供。

## 〇、调度架构与 Fork-Join 双流并行 (Fork-Join Pipeline)

在模式 B 与模式 C 中，废除原“故事线编译完成后串行生成谱系”的时序死锁，确立以 **Phase 0-C（Reducer 事实账本封印）** 为分水岭的 **Fork-Join 双流并行**架构：

1. **调度时机与输入边界**：
   - 主控在 Phase 0-C 封印 `plot_ledger.md` 后，立即派发独立子代理 **Genealogy Worker（Role: `Genealogy Worker`，采用 Prompt 2-G）**；
   - 输入仅限 `{scratch_root}/plot_ledger.md` 与 `{scratch_root}/macro_blueprint.json`，严禁加载长文本原文。
2. **Fork-Join 并行与构建期统一水合**：
   - **Fork 分支**：分支 A（Phase 1~3 叙事拓扑师）负责物理画布、LOD 节点与伴读散文；分支 B（Phase 0-G Genealogy Worker）专职推演代际、结合实体 `unions`、信物与墓志铭，产出 `kinship_ledger.md`；
   - **Join 聚合与统一水合**：构建期统一调用 `data_hydrator.py`（`hydrate_and_normalize_characters`），将 `genealogy.unions` 作为唯一主数据源，自动衍生并覆盖写入 `characters[id].relations`（包含 `parents`、`partners`、`children`、`siblings`），并自动抹平 `totemSymbol` / `signatureQuote` / `epitaph` 命名差异，从根本上杜绝故事线（`template.html`）与谱系（`genealogy_template.html`）的人物卡片数据割裂。

## 一、模式分流：A / B / C

先判断任务是否需要谱系，不要给所有故事默认挂载谱系资产。

| 模式 | 适用场景 | 数据与产物 | 不做什么 |
| :--- | :--- | :--- | :--- |
| A · 纯多轨故事线 | 常规小说、电影、剧集的时序叙事，没有明确的家族血脉诉求 | 只维护 `tracks`、`nodes`、`chapters` 等既有字段，输出故事线 HTML | 不创建 `genealogy`，不加载谱系参考，不生成谱系工作台 |
| B · 纯人物谱系工作台 | 用户明确要家谱、族谱、人物关系图或代际血脉 | 维护 `characters` 与 `genealogy`，输出独立谱系 HTML | 不强行补写情节节拍、章节伴读与故事线轨道 |
| C · 叙事双翼全案 | 家族史与情节线同等重要，且人物原型能映射当前契约的作品 | 同一份 `story_data.json` 同时维护故事线与谱系，输出两个工作台 | 不把《百年孤独》原型硬套给不兼容的作品；需要时先扩展契约 |

判定规则：用户只问“故事怎么发展”走 A；只问“谁是谁的后代、谁和谁结合”走 B；既要时间线又要家族关系走 C。模式确定后再读取本 SOP 与 `genealogy_schema.md`，模式 A 不加载这些参考。

### 模式选择：kinship / network

`genealogy.mode` 决定图谱采用家族语义还是通用关系语义，缺省为 `kinship`。它影响人物字段的解释和入口文案，不改变前端读取 `genealogy.layout` 的方式；两种模式都通过 `genealogy.uiLabels` 控制故事线入口与回退弹窗的显示文字。

`kinship` 适用于家族史、族谱和代际血脉故事。人物使用 `characterOverrides.generation`、`microParents`、`apparentTrack` 与 `soulTrack`，结合实体用 `spouses` 表示两位亲代、用 `children` 挂接子女；`twinLinks`、同名消歧和元叙事边沿用现有规则。《百年孤独》《红楼梦》一类家族巨著应选择该模式。

`network` 适用于人物、阵营、组织、师徒、盟友、敌对、债务等非家族关系。`bands` 用作横向分组，例如阵营、时代或叙事层；每个人物仍在 `characterOverrides` 中登记分组与展示字段。每一段关系仍登记为一个 `unions` 实体，`spouses` 表示发生关系的两个端点，`nature` 填关系类型（如 `ally`、`rival`、`mentor`），`children` 固定为空数组，`label` 用一句短语说明关系性质。network 不根据父母或代际推导生育关系，也不要求 `microParents` 表达血缘。

`genealogy` 是历史命名空间，为兼容旧数据和 CLI 保留；面向读者时统一称为“人物关系图谱”。同一份 `story_data.json` 的 `genealogy.mode` 与 `uiLabels.navLabel`、`uiLabels.entryTitle`、`uiLabels.fallbackModalTitle` 共同决定入口与回退弹窗文案，故事线模板不硬编码具体作品或人物名。

## 二、资产边界

| 文件 | 角色 | 编辑规则 |
| :--- | :--- | :--- |
| `storylines/<story_id>/story_data.json` | 运行时唯一数据源 | `characters` 是全局花名册；谱系字段只写入 `genealogy`，不得污染顶层字段 |
| `storylines/<story_id>/kinship_ledger.md` | 人工审校账本 | 用中文记录人物、结合、元叙事边、代际；末尾放一个机器可读 JSON 快照 |
| `visualize-story/references/genealogy_schema.md` | 字段契约 | 只读；字段增删必须先改契约 |
| `genealogy.layout` | 编译器输出 | 只由 `genealogy-compile` 生成，禁止手工写入或修改 `x`、`y`、`pathD` |

人工编辑以账本为主入口。`genealogy-import` 会提取账本末尾的 JSON 快照合并回 `story_data.json`，再执行契约校验。若因排障直接改了 JSON，必须把同一份 `genealogy` 回写到账本快照，避免账本与运行时数据分叉。

## 三、数据准备

### 3.1 人物花名册

先确认 `characters` 覆盖故事中的全部谱系人物，并为每个人保留稳定 id。已有 id 不得重命名，新增人物使用能表达身份的短 id，例如 `aureliano_col`、`ja_segundo`。原型或旧页面中的人物资料可以补全姓名、别名、信物与生平，但不得把原型里的像素坐标带进数据文件。

### 3.2 代际

`generation` 从 0 开始连续编号。0 留给先知、亡魂等超验层，1 是始祖代，此后按血缘逐代加一。跨代结合取双方中较高的代际；子女代际必须大于其父母结合实体的代际。无法确定父母的外姓配偶，按伴侣代际锚定，并在 `flankSide` 标为侧翼。

### 3.3 结合实体

每段生育、婚姻、私通、乱伦或收养关系登记为一个 `unions` 实体，不写成 `(父亲, 母亲) -> 子女` 的临时结构。

- `spouses` 恰好两人，顺序决定默认左右关系，通常男方在左。
- `children` 只挂一次；同一个子女不得出现在两个结合实体中。
- `nature` 使用契约枚举：`formal_marriage`、`illicit_liaison`、`incestuous_passion`、`spiritual_pact`、`adoptive`。
- `label` 是母线铭牌，保持 4~14 字，写关系特征而不是重复人名。
- 事实有争议时使用 `credibility: "disputed"`；只有传闻依据时使用 `"alleged"`。
- 养子女与亲生子女分开登记。若同一对配偶既有亲生子女又有养子女，可以建立两个结合实体，编译器允许该情况，校验器会提示确认。

### 3.4 人物覆盖

`characterOverrides` 覆盖全部需要出现在谱系图中的 `characters` id。每项至少包含：

- `generation`、`gender`、`birthOrder`。
- `microParents`：只放短名，卡片渲染为 `父: 短名 · 母: 乌尔苏拉`。合计控制在约 18 个汉字内，不得放全名。
- `apparentTrack` 与 `soulTrack`：`aureliano`、`arcadio`、`matriarch`、`outsider`、`prophet`、`destiny_climax`。
- `flankSide`：主干人物用 `center`，配偶、情人、先知、亡魂等用 `left` 或 `right`。
- `totemSymbol`、`epitaph`、`signatureQuote`：信物短句不带 emoji 前缀，墓志铭写命运判定，金句只放可靠原文或既有审校文案。

普通人物 `apparentTrack` 与 `soulTrack` 相同；只有双胞胎允许相反，用阴阳分裂徽章表达名字与灵魂的错位。

### 3.5 超验关系

`metanarrativeEdges` 的 `source`、`target` 可以是人物 id 或结合实体 id。类型限定为：

- `curse_ouroboros_loop`：宿命回环，例如末代猪尾男婴回到始祖近亲结合。
- `prophecy_oracle`：先知预言，例如末代与羊皮卷。
- `fatal_duel_ghost`：决斗亡魂，例如普鲁邓希奥与始祖。

每条边写清 `label` 与 `narrativeMeaning`，并给出 `visualStyle.strokePattern` 与 `colorToken`，供前端做几何冗余编码。

### 3.6 双胞胎与同名消歧

`twinLinks` 只连接同代、相邻排列的两张卡片，`label` 要写出反讽关系。`disambiguationHub` 按同名主干分组，每组至少两人，成员 id 必须存在；标签带序号与代际，摘要写最容易混淆的命运特征。

## 四、账本与导入

`kinship_ledger.md` 先写人类可读部分，再写机器快照。建议顺序：

1. 代际总表。
2. 人物基础身份表与双轨/墓志铭表。
3. 结合表，附“未登记为结合实体的关系”说明婚约、缺席人物、未具名母亲等情况。
4. 元叙事边表与双胞胎连接。
5. 同名消歧组。
6. `## 机器可读快照`，下方只放一个 ` ```json ` 代码块，内容是完整 `genealogy` 对象。

快照包含 `version`、`dualTrackSystem`、`trackLabels`、`genZeroLabel`、`generations`、`unions`、`metanarrativeEdges`、`twinLinks`、`characterOverrides`、`disambiguationHub`，不含 `layout`。账本正文可以解释取舍，快照必须与正文事实一致。

## 五、命令流水线

以下命令在仓库根目录执行，`<story>` 替换为实际数据路径。

```bash
# 1. 新故事初始化谱系命名空间（已有数据可跳过）
python visualize-story/scripts/storyline_cli.py genealogy-init \
  --data storylines/<story>/story_data.json --dual-track buendia --generations 7

# 2. 从账本快照导入并校验
python visualize-story/scripts/storyline_cli.py genealogy-import \
  --data storylines/<story>/story_data.json \
  --ledger storylines/<story>/kinship_ledger.md

# 3. 契约校验（此时不要求 layout）
python visualize-story/scripts/storyline_cli.py genealogy-validate \
  --data storylines/<story>/story_data.json

# 4. 离线编译布局，写入 genealogy.layout
python visualize-story/scripts/storyline_cli.py genealogy-compile \
  --data storylines/<story>/story_data.json

# 5. 严格校验，layout 必须存在且几何合法
python visualize-story/scripts/storyline_cli.py genealogy-validate \
  --data storylines/<story>/story_data.json --strict

# 6. 构建零外部依赖的单文件谱系工作台
python visualize-story/scripts/storyline_cli.py genealogy-build \
  --data storylines/<story>/story_data.json \
  --output storylines/<story>/<story>_genealogy.html
```

模式 C 还需要同时刷新故事线与谱系：

```bash
python visualize-story/scripts/storyline_cli.py build --strict \
  --data storylines/<story>/story_data.json --with-genealogy
```

执行前确认 `genealogy_compiler.py` 与 `build_genealogy.py` 已就位；缺少模块时先完成编译器与构建器，不要用前端手写坐标绕过。

## 六、验收

数据层至少确认：

- 所有 `unions.spouses`、`unions.children`、`characterOverrides`、`disambiguationHub.members`、`metanarrativeEdges.source/target` 都引用存在的 `characters` 或 `unions` id。
- 代际 0~7 连续，人物代际不小于 0，子女代际大于父母结合代际。
- 每个子女只挂在一个结合实体下；收养与亲生关系没有被混写。
- 双胞胎 `apparentTrack` 与 `soulTrack` 相反，且被 `twinLinks` 连接。
- 微缩父母不含全名，单行宽度不溢出；全局最小字号严格不得低于 12px（`--font-xs: 12px`），构建期静态自检自动拦截微缩字号违规。
- `story_data.json` 可解析，`genealogy` 中没有手工 `layout`。

几何与运行时层按 V3.2 的八条红线验收：布局全部由编译器生成；`file://` 下控制台无 `SecurityError`；断网打开样式完整且无外部 CDN；缩放拖拽保持 55~60fps；卡片悬停不撕裂连线；边缘名片自动翻转不截断；触屏第一击高亮、第二击展开；双胞胎双色徽章与同名消歧均由数据驱动。

## 七、常见故障

| 现象 | 原因 | 处理 |
| :--- | :--- | :--- |
| `No genealogy JSON snapshot found` | 账本没有 `## 机器可读快照`，或代码块不是可解析的 `genealogy` 对象 | 补一个 ` ```json ` 块，确保包含 `unions` 或 `characterOverrides` |
| `references unknown character id` | id 拼写错误，或人物尚未进入 `characters` | 统一 id 后重新导入；不要为凑数虚构人物 |
| `Child ... is listed under both` | 同一子女被挂到两个结合 | 只保留事实所属的结合；收养另建 `adoptive` 实体 |
| `generation ... is not declared` | 人物代际超出了 `generations` 表 | 补齐连续代际标签 |
| `genealogy.layout is missing` | 尚未编译就跑了 `--strict` | 先执行 `genealogy-compile` |
| `Spouses ... appear in multiple unions` | 同一对配偶有亲生与收养两个实体 | 确认属于有意拆分可保留；否则合并 |
| `genealogy_compiler` 导入失败 | 阶段一编译器尚未落地 | 先完成数据与契约校验，再补齐编译器，不要手写布局 |

## 八、最小交付清单

模式 B / C 完成时至少交付：更新后的 `story_data.json`（含完整 `genealogy`，不含手写 `layout`）、`kinship_ledger.md`（正文加单一 JSON 快照）、编译后的 `layout`、通过严格校验的记录，以及可在断网环境双击打开的谱系 HTML。模式 A 不产生这些资产。
