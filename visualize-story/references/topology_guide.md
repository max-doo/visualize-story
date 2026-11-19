# Narrative Topology Architecture & Git Lifecycle Guide (SOP V3.1)

This guide provides deep technical specifications for the 4 narrative topologies, Git-branch dynamic lifecycle modeling, and multi-track intersection algorithms used in the Narrative Storyline engine based on SOP V3.1.

---

## 目录 (Table of Contents)

- [1. The 4 Narrative Topology Models](#1-the-4-narrative-topology-models)
  - [Type A: Dual-Helix (单核/双螺旋拓扑)](#type-a-dual-helix-单核双螺旋拓扑)
  - [Type B: Orthogonal A/B/C Plot (正交主副线拓扑)](#type-b-orthogonal-abc-plot-正交主副线拓扑)
  - [Type C: Git-Polyphony (复调群像与动态分支拓扑)](#type-c-git-polyphony-复调群像与动态分支拓扑)
  - [Type D: Layered Spacetime (多层时空/嵌套拓扑)](#type-d-layered-spacetime-多层时空嵌套拓扑)
- [2. Git-Branch Dynamic Track Lifecycle (解决超多轨道排布难题)](#2-git-branch-dynamic-track-lifecycle-解决超多轨道排布难题)
  - [2.1 Lifecycle State Machine: Spawn, Merge, Terminate](#21-lifecycle-state-machine-spawn-merge-terminate)
  - [2.2 Canvas Coordinate & SVG Truncation Rules](#22-canvas-coordinate--svg-truncation-rules)
- [3. Intersecting Nodes & `hostTrack` Selection Priority Algorithm](#3-intersecting-nodes--hosttrack-selection-priority-algorithm)
- [4. JSON Configuration Syntax & Examples](#4-json-configuration-syntax--examples)

---

## 1. The 4 Narrative Topology Models

### Type A: Dual-Helix (单核/双螺旋拓扑)
* **Target Works**: Character-driven monologues, road movies, intimate survival/escape stories.
  * *Examples*: 《肖申克的救赎》《老人与海》《1917》《荒野猎人》
* **Recommended Tracks**: 1 ~ 2 Tracks
  * `Track 0 (A-Plot)`: External physical action / survival / mission progression line.
  * `Track 1 (B-Plot)`: Internal belief / psychological transformation / core relationship line.
* **Canvas Feature**: Clean, parallel twin tracks that periodically twist together at core epiphany moments (McKee Value Charge shift).

### Type B: Orthogonal A/B/C Plot (正交主副线拓扑)
* **Target Works**: Family epics, multi-generational chronicles, classic feature films.
  * *Examples*: 《百年孤独》《教父》《霸王别姬》《大话西游》
* **Recommended Tracks**: 3 ~ 5 Tracks
  * `Track 0`: Macro-environmental / historical / town destiny track.
  * `Track 1`: Core causal / family curse / political conflict track.
  * `Track 2`: Adversarial battle / power struggle track.
  * `Track 3`: Micro-human desire / psychological loneliness / forbidden romance track.
* **Canvas Feature**: High-density crossover curves showing macro events triggering micro human tragedies.

### Type C: Git-Polyphony (复调群像分流拓扑)
* **Target Works**: Multi-POV fantasy epics, military chronicles, multi-strand crime narratives.
  * *Examples*: 《权力的游戏》《三国演义》《水浒传》《三体》《低俗小说》
* **Recommended Tracks**: 5 ~ 15+ Tracks (dynamically active on screen $\le 6$).
* **Canvas Feature**: Sub-factions branch off and collapse; tracks do not all extend from beginning to end.
* **🚫 User-Facing Labeling Rule (产物呈现铁律)**:
  虽然内部数据结构与算法使用 `git-polyphony` 作为技术标识符，但在**所有前端展示、页面标题、Tagline、解读手记及报告等交付物中，必须严格转译为正统叙事学术语「复调群像分流拓扑」，严禁向读者输出任何包含 “Git” 的技术词汇**。

### Type D: Layered Spacetime (多层时空/嵌套拓扑)
* **Target Works**: Time travel, non-linear multi-era mysteries, nested dream levels, parallel dimensions.
  * *Examples*: 《漫长的季节》《盗梦空间》《信条》《暗黑》《瞬息全宇宙》
* **Recommended Tracks**: 3 ~ 6 Tracks (divided by era or dimension)
  * `Track 0`: Past / origin era (e.g. 1997年桦钢余晖线).
  * `Track 1`: Turning point era (e.g. 1998年碎尸惨剧线).
  * `Track 2`: Present / revelation era (e.g. 2016年老年追凶线).
* **Canvas Feature**: Cross-track curves represent clues spanning across decades or cross-dimensional kicks.

---

## 2. Git-Branch Dynamic Track Lifecycle (解决超多轨道排布难题)

When dealing with large ensemble narratives (Type C, total tracks $>5$), drawing every track continuously from top to bottom creates visual clutter. The Git-branch lifecycle allows tracks to spawn, merge, or terminate dynamically:

```
[Git-Branch Dynamic Lifecycle Diagram]

主轨 A (史塔克)  ●━━━━━━━●━━━━━━━┳━━━━━━━●━━━━━━━━━━━━━━━┳━━━━━━━●
                                 ┃ (分叉 Spawn)          ┃ (合流 Merge)
分支 B (罗柏军)                  ┗━━━●━━━●━━━✕ (覆灭)     ┃
                                                         ┃
分支 C (守夜人)  ●━━━━━━━●━━━━━━━●━━━━━━━●━━━━━━━━━━━━━━━┛
```

### 2.1 Lifecycle State Machine: Spawn, Merge, Terminate

1. **分叉诞生 (`spawnTracks`)**:
   - A sub-faction or independent force branches off from a mother track at a specific event.
   - *Example*: Robb Stark declaring independence after Ned Stark's execution.
   - *Rendering Rule*: The branch track line does NOT render above this node. An S-curve branches out from the host node to the child track coordinate.

2. **合流并轨 (`mergeTracks`)**:
   - Two independent tracks merge into a unified force.
   - *Example*: Jon Snow's Night's Watch joining Stark forces in the Battle of the Bastards; Liangshan outlaws merging at Chapter 71.
   - *Rendering Rule*: The child track converges into the parent track and stops independent drawing downstream.

3. **中途覆灭 (`terminateTracks`)**:
   - A faction is wiped out or a protagonist is killed.
   - *Example*: The Red Wedding terminates the Northern army line; Vincent Vega being shot in Pulp Fiction.
   - *Rendering Rule*: Draws an explicit `✕ 覆灭` termination badge below the node and halts track line rendering further down, reclaiming canvas whitespace.

### 2.2 Canvas Coordinate & SVG Truncation Rules

* Each track $i$ possesses a fixed horizontal pixel coordinate $X_i$.
* Top boundary $Y_{\text{start}}$: If `spawnTracks` is defined, $Y_{\text{start}} = Y_{\text{spawn\_node}}$, otherwise $0$.
* Bottom boundary $Y_{\text{end}}$: If `terminateTracks` is defined, $Y_{\text{end}} = Y_{\text{terminate\_node}}$, otherwise canvas total height.
* Tracks outside their active $[Y_{\text{start}}, Y_{\text{end}}]$ span are suppressed from rendering.

---

## 3. Intersecting Nodes & `hostTrack` Selection Priority Algorithm

When a narrative event involves multiple tracks ($T = \{t_1, t_2, \dots, t_k\}$), the node circle is physically anchored to a single `hostTrack` on the canvas column $X_{\text{host}}$. Non-host tracks curve into this circle using cubic Bezier curves (`C` path commands).

`hostTrack` is deterministically resolved using this priority order:

1. **Lifecycle Transition Priority (最高优先级)**:
   - If the node triggers `terminateTracks` (extinction) or `spawnTracks` (birth), anchor on the track undergoing the lifecycle change or its parent track.
2. **Maximum Value Reversal Priority (最大处境转折优先)**:
   - Compare the McKee value shift of all participating factions.
   - Select the track that suffers the most immediate, severe, and irreversible consequence (e.g. death, betrayal, decisive victory).
3. **Primary Action Track Priority (主线基准优先)**:
   - Default to the lower-index protagonist track ($t_0 < t_1$).

---

## 4. JSON Configuration Syntax & Examples

In `nodes` array within `story_data.json`:

### 4.1 Branch Spawn Example (`spawnTracks`)

```json
{
  "id": "n_robb_king",
  "fabulaOrder": 12,
  "syuzhetOrder": 14,
  "eraIndex": 0,
  "timeLabel": "纪元Ⅰ · 298 AC",
  "lod": 1,
  "hostTrack": 0,
  "tracks": [0, 1],
  "spawnTracks": [
    {
      "trackId": 1,
      "fromTrack": 0,
      "label": "北境独立军分支诞生"
    }
  ],
  "shortTitle": "罗柏起兵称王",
  "title": "罗柏·史塔克被拥立为北境之王举兵南下",
  "valueCharge": "+ ➔ ++",
  "totem": "冰原狼旗帜",
  "summary": "奈德在君临受刑后，北境封臣拥立罗柏为北境之王，正式开启南征独立战争。",
  "characters": ["char_robb", "char_catelyn"]
}
```

### 4.2 Track Termination Example (`terminateTracks`)

```json
{
  "id": "n_red_wedding",
  "fabulaOrder": 28,
  "syuzhetOrder": 30,
  "eraIndex": 1,
  "timeLabel": "纪元Ⅱ · 299 AC",
  "lod": 1,
  "hostTrack": 1,
  "tracks": [0, 1, 2],
  "terminateTracks": [
    {
      "trackId": 1,
      "label": "北境军覆灭"
    }
  ],
  "shortTitle": "孪河城血色婚礼",
  "title": "孪河城血色婚礼：罗柏惨遭背叛身亡，北境主力全军覆没",
  "valueCharge": "++ ➔ --",
  "totem": "卡史塔克匕首",
  "summary": "佛雷家族与波顿家族在婚宴上突然发动叛变，罗柏与凯特琳遇害，北境独立军事线彻底终结。",
  "characters": ["char_robb", "char_catelyn", "char_walder_frey", "char_roose_bolton"]
}
```
