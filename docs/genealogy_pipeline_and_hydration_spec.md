# 叙事谱系独立 Worker 调度、Fork-Join 流水线与人物卡片统一水合规范 (V3.3)
## Genealogy Worker Dispatch, Fork-Join Pipeline & Unified Character Dossier Hydration Specification

> **版本**：V3.3 · 架构对齐与全链路防矛盾生产演进版  
> **归属工程**：`VisualizeStory` 统一多轨叙事可视化引擎（`visualize-story` Skill 核心架构）  
> **面向对象**：系统架构师、全栈开发团队、算法工程师、流水线开发 Worker 与 QA 审计 Worker  
> **核心目标**：
> 1. **分工合理**：确立独立 `GenealogyWorker`（Prompt 2-G），以 Phase 0-C 结构化事实为输入，专职推演全局亲族/人际图谱；
> 2. **时序合理**：废除“故事线 HTML 交付后再跑谱系”的死锁设计，确立以 Phase 0-C 事实账本封印为分水岭的 **Fork-Join 双流并行**架构；
> 3. **产物对应与绝对防矛盾**：确立构建期统一数据水合器（`hydrate_and_normalize_characters`），以 `genealogy.unions` 为唯一真相动态衍生 `characters[id].relations`，彻底抹平故事线（`template.html`）与谱系（`genealogy_template.html`）的人物卡片数据割裂。

---

## 目录
1. [系统总体架构与 Fork-Join 流水线](#一-系统总体架构与-fork-join-流水线)
2. [角色权责矩阵与单一事实源（SSOT）红线](#二-角色权责矩阵与单一事实源ssot红线)
3. [Genealogy Worker 规范契约（Prompt 2-G）](#三-genealogy-worker-规范契约prompt-2-g)
4. [人物卡片共用与构建期统一水合引擎设计](#四-人物卡片共用与构建期统一水合引擎设计)
5. [前端模板改造与双端联动交互规范](#五-前端模板改造与双端联动交互规范)
6. [CLI 工具链与自动化构建更新](#六-cli-工具链与自动化构建更新)
7. [研发实施任务分解与验收门槛](#七-研发实施任务分解与验收门槛)

---

## 一、 系统总体架构与 Fork-Join 流水线

### 1.1 核心设计哲学：消除时序死锁与脑裂震荡
在模式 C（叙事双翼全案，如《百年孤独》《红楼梦》）中，原设想“在故事线交付之后再串行生成谱系”存在三大工程死锁：
1. **导航链接断裂**：故事线页面构建时需根据兄弟文件 `<id>_genealogy.html` 是否存在来点亮导航入口；若故事线先行生成，入口将默认置灰或降级；
2. **人物卡片数据污染**：若故事线先行编译，其页面内的人物弹窗只能读取未补充谱系字段（如双轨性格、墓志铭、亲属网）的残缺档案；
3. **流水线回滚震荡**：谱系生成完成后，系统被迫回头重新编译故事线，导致双向重复构建。

**真理分水岭**：谱系推演的核心事实依据是“谁是谁的父母夫妻、属于哪一代、有什么关键羁绊”。这些硬核事实在 **Phase 0-C（Reducer 事实账本封印）** 结束后已经 100% 确定，根本不需要等待故事线选择 4 轨还是 5 轨、三次贝塞尔连线怎么算、伴读散文怎么润色。

因此，系统确立基于 Phase 0-C 的 **Fork-Join 双流并行架构**：

```mermaid
flowchart TD
    Raw["输入：原著长文本 / 影视作品名"] --> P_Minus1["Phase -1: 宏观意向蓝图提取 (Macro Blueprint)\n• 控制观念 (Controlling Idea 公式)\n• 3~5个标准母题字典\n• 宏观分卷骨架"]
    
    P_Minus1 --> P0_Extract["Phase 0: 结构化抽取\n• 路径 A: 分章切片 Worker 并行提取 (Stage A 事实 + Stage B 散文)\n• 路径 B: 独立 Research 子代理深度调研"]
    
    P0_Extract --> P0_Reduce["【分水岭里程碑】Phase 0-C: Reducer 全局对齐与事实底座封印\n• 实体统一与消歧，固化基础 characters 花名册\n• 伏笔闭环连线 (setup/payoff)\n• 封印唯一的《剧情事实账本》plot_ledger.md\n• 落盘: story_data.json (骨架态)"]

    %% 分水岭：Fork 双流并行
    P0_Reduce ==>|FORK 并行分支 A| P1_Storyline["故事线拓扑与叙事建模 (Narrative Worker)\n• 拓扑选型 (双螺旋/正交/复调/分层)\n• 节点 LOD 判定 (L1/L2/L3) 与三次贝塞尔交汇\n• 逐章流光伴读散文回挂 (add-chapter)\n• DIMENSION-5 五维深度解读智库 (set-dossier)"]
    
    P0_Reduce ==>|FORK 并行分支 B| P_Genealogy["【独立】叙事谱系与人际拓扑建模 (Genealogy Worker)\n• 摄入: plot_ledger.md + macro_blueprint.json\n• 推演: 代际连续性 (G0~GN) 与阵营分组\n• 构建: 一等公民结合实体 unions (婚姻/私通/收养/关系)\n• 提炼: 墓志铭 epitaph、信物 totemSymbol、金句 signatureQuote\n• 解析: 元叙事宿命回环与同名消歧 disambiguationHub\n• 产出: kinship_ledger.md 机器快照\n• 增量实体追加: 经合法协议向 characters 追加孤儿/外姓节点"]

    %% 汇聚点：Join 聚合与水合
    P1_Storyline ==>|JOIN| Build_Stage["【构建期水合引擎】Build Hydrator Engine\n1. 关系衍生: 从 unions 自动计算并覆盖写入 characters[id].relations\n2. 字段对齐: 自动抹平 totemSymbol/signatureQuote/epitaph 命名差异\n3. 谱系离线编译: genealogy-compile 运行 Sugiyama 布局算法 (绝对坐标落盘)\n4. 严格一致性校验: validate --strict & genealogy-validate --strict"]
    
    P_Genealogy ==>|JOIN| Build_Stage

    Build_Stage --> Build_Storyline["CLI build: 编译故事线页面\n• 注入水合后人物档案\n• 自动挂接谱系入口链接\n• 产出: storylines/<id>/<id>_storyline.html"]
    
    Build_Stage --> Build_Genealogy["CLI genealogy-build: 编译谱系工作台\n• 注入水合后人物档案与 layout\n• 产出: storylines/<id>/<id>_genealogy.html"]

    Build_Storyline --> Sync_Dash["自动同步根大厅\n• 更新 storylines/index.html 双子卡片与速览抽屉"]
    Build_Genealogy --> Sync_Dash

    style P0_Reduce fill:#1e293b,stroke:#f59e0b,stroke-width:3px,color:#fff
    style Build_Stage fill:#0f172a,stroke:#10b981,stroke-width:3px,color:#fff
```

---

## 二、 角色权责矩阵与单一事实源（SSOT）红线

必须严格划定各参与角色对数据资产的所有权，坚决消灭数据脑裂：

| 数据资产模块 | 唯一法定产出者 (SSOT) | 权责定义与边界红线 |
| :--- | :---: | :--- |
| **基础人物花名册 (`characters`)** | **Phase 0-C Reducer** | 拥有全局唯一 ID（`id`）、规范全名（`name`）、外文/别名（`en`/`spanish`）、阵营（`faction`）、生平概述（`bio`）的定稿权。 |
| **关系一等公民 (`unions`)** | **Genealogy Worker** | **唯一合法的关系事实源**！定义 `spouses`、`children`、`nature`、`label`、`credibility`。**严禁人工或 Reducer 另外手写维护 `characters.relations`**！ |
| **谱系人物覆盖 (`characterOverrides`)** | **Genealogy Worker** | 负责补充：`generation`、`gender`、`apparentTrack`、`soulTrack`、`totemSymbol`、`epitaph`、`signatureQuote`、`microParents`。 |
| **超验边与同名消歧 (`metanarrativeEdges` / `disambiguationHub`)** | **Genealogy Worker** | 负责宿命回环、先知预言、亡灵羁绊以及同名主干人物的分辨矩阵。 |
| **轨道、节点与伴读散文 (`tracks`, `nodes`, `chapters`)** | **Phase 1~3 叙事拓扑师** | 负责故事线物理画布排布、LOD 划分、三次贝塞尔交汇、伴读散文与五维智库（`bookDossier`）。 |

### 2.1 增量谱系实体的“合法追加协议”（Entity Append Protocol）
* **场景**：Genealogy Worker 推演家谱时，若遇到剧情事件中未登场但谱系必需的角色（如未具名母亲、早逝童妻、无情节节点的联姻纽带）；
* **规则**：允许 Genealogy Worker 在输出 `kinship_ledger.md` 时附带 `supplemental_characters`，为新增角色赋予唯一 ID 并写入基础资料，由 CLI 执行 `add-character` 增量追加至 `characters`，**严禁篡改既有角色的 ID 与核心属性**。

---

## 三、 Genealogy Worker 规范契约（Prompt 2-G）

固化在 `visualize-story/references/prompts.md` 中：

```markdown
# Prompt 2-G（Phase 0-G）：叙事谱系与人际拓扑架构师 (Genealogy Worker)

> **执行宿主**：独立子代理（Role: `Genealogy Worker`），由主控在 Phase 0-C 封印后派发执行。
> **上下文输入边界**：
> 1. `{scratch_root}/plot_ledger.md`（重点消费 `## 1. 全局人物与信物对齐注册表` 与分章事件流中的因果羁绊）
> 2. `{scratch_root}/macro_blueprint.json`（掌握全书控制观念与世代跨度）
> 3. 严禁加载分章长文本，严禁加载未清洗的原著！

## 你的职责
你负责基于已确证的剧情事实底座，推演全书的宏观人际/亲族拓扑结构，产出标准《亲族事实账本》（`kinship_ledger.md`）：
1. **代际划分与分组（Generations & Bands）**：确立代际 0~N 的连续性（0 留给超验先知/亡魂，1 为始祖代）；
2. **构建一等公民结合实体（Unions Pool）**：为每一对结合/核心关系建立 `unions` 实体，声明 `spouses`、`children`、`nature`、`label` 与 `credibility`；
3. **提炼人物谱系覆写档案（Character Overrides）**：为每个谱系登场人物提炼 `totemSymbol`（标志信物）、`signatureQuote`（经典原著金句）、`epitaph`（精准命运墓志铭/判定）、`microParents`（极简父母短名）；
4. **同名消歧与元叙事超边（Disambiguation & Metanarrative Edges）**：提炼同名主干人物的分辨卡片，连接跨代宿命回环与预言超边。

## 交付产物契约
输出必须保存至本地文件：`storylines/{story_id}/kinship_ledger.md`，并在文件末尾提供唯一的 `## 机器可读快照`（带合法 JSON 快照代码块）。
```

---

## 四、 人物卡片共用与构建期统一水合引擎设计

### 4.1 核心冲突深度剖析
审查源码发现的双端渲染冲突：
1. **关系网源头分裂**：故事线 [`template.html`](file:///d:/Project/VisualizeStory/visualize-story/assets/template.html) 读取静态字段 `c.relations`；谱系 [`genealogy_template.html`](file:///d:/Project/VisualizeStory/visualize-story/assets/genealogy_template.html) 读取动态图 `unions`。若只维护 `unions`，故事线弹窗将显示“无特殊关联记载”；
2. **字段别名分裂**：
   - 信物：谱系写 `totemSymbol`，故事线读 `c.symbol` / `c.totem`；
   - 金句：谱系写 `signatureQuote`，故事线读 `c.quote`；
   - 命运：谱系写 `epitaph`，故事线读 `c.lifespan` / `c.arc`。

### 4.2 统一水合引擎算法实现（`data_hydrator.py`）
新建 `visualize-story/scripts/data_hydrator.py`，并在 `build_storyline.py`、`build_genealogy.py` 与 `storyline_cli.py` 的构建前置阶段强制执行：

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unified Character Dossier & Relationship Hydrator
Ensures 100% data consistency between Storyline and Genealogy character cards.
"""

def hydrate_and_normalize_characters(dataset: dict) -> dict:
    characters = dataset.setdefault("characters", {})
    genealogy = dataset.get("genealogy") or {}
    overrides = genealogy.get("characterOverrides", {})
    unions = genealogy.get("unions", {})

    # 1. 关系网唯一真理投影：从 unions 自动衍生 characters[id].relations
    if unions:
        unions_by_spouse = {}
        unions_by_child = {}
        for u in unions.values():
            for s in u.get("spouses", []):
                unions_by_spouse.setdefault(s, []).append(u)
            for c in u.get("children", []):
                unions_by_child.setdefault(c, []).append(u)

        for char_id, char_data in characters.items():
            parents = set()
            spouses = set()
            children = set()
            siblings = set()

            for u in unions_by_child.get(char_id, []):
                for s in u.get("spouses", []):
                    parents.add(s)
                for c in u.get("children", []):
                    if c != char_id:
                        siblings.add(c)

            for u in unions_by_spouse.get(char_id, []):
                for s in u.get("spouses", []):
                    if s != char_id:
                        spouses.add(s)
                for c in u.get("children", []):
                    children.add(c)

            char_data["relations"] = {
                "parents": sorted(list(parents)),
                "partners": sorted(list(spouses)),
                "children": sorted(list(children)),
                "siblings": sorted(list(siblings)),
                "others": [x for x in char_data.get("relations", {}).get("others", [])
                           if x not in (parents | spouses | children | siblings)]
            }

    # 2. 字段规范化合并：消除命名差异
    for char_id, char_data in characters.items():
        cov = overrides.get(char_id, {})

        # 信物统一
        totem = cov.get("totemSymbol") or char_data.get("totem") or char_data.get("symbol") or ""
        char_data["totem"] = char_data["symbol"] = totem
        char_data["totemSymbol"] = totem

        # 金句统一
        quote = cov.get("signatureQuote") or char_data.get("quote") or char_data.get("signatureQuote") or ""
        char_data["quote"] = char_data["signatureQuote"] = quote

        # 命运/墓志铭统一
        epitaph = cov.get("epitaph") or char_data.get("lifespan") or char_data.get("arc") or char_data.get("epitaph") or ""
        char_data["lifespan"] = char_data["arc"] = char_data["epitaph"] = epitaph

        # 代际徽章补充
        if "generation" in cov and not char_data.get("faction"):
            gen_idx = cov["generation"]
            char_data["faction"] = f"第 {gen_idx} 代" if gen_idx > 0 else "序代 / 超验"

    return dataset
```

---

## 五、 前端模板改造与双端联动交互规范

### 5.1 故事线模板（`template.html`）改造
1. **关系芯片升级**：在 `openCharacterModal` 中增加对 `relations.siblings`（兄弟姐妹）的展示支持；
2. **直达谱系联动按钮**：在人物弹窗底部，若检测到本故事存在谱系工作台，渲染直达胶囊：
   ```html
   <a href="./<story_id>_genealogy.html?focus=<char_id>" class="text-xs px-3 py-1.5 rounded-lg border border-gold/40 text-gold hover:bg-gold/15 transition flex items-center gap-1.5">
     <span>⚡ 在人物关系谱系中查看此人族谱与羁绊</span>
   </a>
   ```

### 5.2 谱系模板（`genealogy_template.html`）改造
* 完全消费经 `hydrate_and_normalize_characters` 水合后的人格对象，确保在两端点击同一个人，文字、信物、金句、亲属 100% 毫无二致。

---

## 六、 CLI 工具链与自动化构建更新

在 `visualize-story/scripts/storyline_cli.py` 中：
1. **构建主入口强制水合**：无论是执行 `build` 还是 `build --with-genealogy`，在读入 `dataset` 后立即执行 `hydrate_and_normalize_characters(dataset)`；
2. **`genealogy-build` 同样接入水合**：确保单独更新谱系时人物卡片依然保持水合形态。

---

## 七、 研发实施任务分解与验收门槛

### 7.1 开发任务分工表（Developer Worker 责任区）
* [ ] **Task 1**：创建 `visualize-story/scripts/data_hydrator.py`，实现 `hydrate_and_normalize_characters`；
* [ ] **Task 2**：在 `build_storyline.py`、`build_genealogy.py`、`storyline_cli.py` 中集成水合逻辑；
* [ ] **Task 3**：改造 `visualize-story/assets/template.html` 人物弹窗（支持 siblings，支持跳转谱系）；
* [ ] **Task 4**：在 `visualize-story/references/prompts.md` 中增加 `Prompt 2-G（Genealogy Worker）`；
* [ ] **Task 5**：在 `visualize-story/references/sop.md` §14 矩阵中登记 Phase 0-G 并阐明 Fork-Join 架构；
* [ ] **Task 6**：同步更新 `C:\Users\DMX\.gemini\config\skills\visualize-story\` 对应资产。

### 7.2 验收门槛（Auditor Worker 检验项）
1. **单元测试与回归**：对已有数据集（`hundred_years`, `three_body`, `shawshank`, `long_season`）执行构建，无报错，HTML 零破坏；
2. **数据一致性验证**：断言水合后 `characters[id].relations` 完整包含 `unions` 中的亲属与兄弟姐妹；
3. **卡片零矛盾验证**：比对同一角色在故事线与谱系中的信物、金句、生平，完全一致；
4. **规范审计**：文档与代码命名完全符合 SOP V3.1 与 V3.3 水合规范。
