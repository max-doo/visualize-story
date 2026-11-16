# Narrative Topology Architecture & Git Lifecycle Guide

This guide explains the 4 narrative topologies and Git-branch dynamic lifecycle modeling defined in SOP V3.0.

---

## 1. The 4 Narrative Topology Models

### Type A: Dual-Helix (单核/双螺旋拓扑)
* **Target Works**: Character-driven monologues, road movies, intimate survival/escape stories.
  * Examples: 《肖申克的救赎》《老人与海》《1917》《荒野猎人》
* **Recommended Tracks**: 1 ~ 2 Tracks
  * `Track 0 (A-Plot)`: External physical action / survival / mission progression line.
  * `Track 1 (B-Plot)`: Internal belief / psychological transformation / core relationship line.
* **Canvas Feature**: Clean, parallel twin tracks that periodically twist together at core epiphany moments.

### Type B: Orthogonal A/B/C Plot (正交主副线拓扑)
* **Target Works**: Family epics, multi-generational chronicles, classic feature films.
  * Examples: 《百年孤独》《教父》《霸王别姬》《大话西游》
* **Recommended Tracks**: 3 ~ 5 Tracks
  * `Track 0`: Macro-environmental / historical / town destiny track.
  * `Track 1`: Core causal / family curse / political conflict track.
  * `Track 2`: Adversarial battle / power struggle track.
  * `Track 3`: Micro-human desire / psychological loneliness / forbidden romance track.
* **Canvas Feature**: High-density crossover curves showing macro events triggering micro human tragedies.

### Type C: Git-Polyphony (复调群像与动态分支拓扑)
* **Target Works**: Multi-POV fantasy epics, military chronicles, multi-strand crime narratives.
  * Examples: 《权力的游戏》《三国演义》《水浒传》《三体》《低俗小说》
* **Recommended Tracks**: 5 ~ 15+ Tracks (dynamically active on screen $\le 6$).
* **Git Lifecycle Rules**:
  * **Spawn (`spawnTracks`)**: A sub-faction or independent army branches off from a mother track at a specific event. (e.g. Robb Stark declaring independence after Ned's execution).
  * **Merge (`mergeTracks`)**: Two independent tracks merge into a unified force (e.g. Jon Snow's Night's Watch joining Stark forces in Battle of the Bastards).
  * **Terminate (`terminateTracks`)**: A faction is wiped out or a protagonist killed (e.g. The Red Wedding terminates the Northern army line). Draws `✕ 覆灭` and halts downward track drawing.

### Type D: Layered Spacetime (多层时空/嵌套拓扑)
* **Target Works**: Time travel, non-linear multi-era mysteries, nested dream levels, parallel dimensions.
  * Examples: 《漫长的季节》《盗梦空间》《信条》《暗黑》《瞬息全宇宙》
* **Recommended Tracks**: 3 ~ 6 Tracks (divided by era or dimension)
  * `Track 0`: Past / origin era (e.g. 1997年桦钢余晖线).
  * `Track 1`: Turning point era (e.g. 1998年碎尸惨剧线).
  * `Track 2`: Present / revelation era (e.g. 2016年老年追凶线).
* **Canvas Feature**: Cross-track curves represent clues spanning across decades or cross-dimensional kicks.

---

## 2. Dynamic Lifecycle Configuration in JSON

In `nodes.json`, specify lifecycle changes on the relevant node:

```json
{
  "id": "n_robb_king",
  "title": "罗柏·史塔克被拥立为北境之王并举兵南下",
  "hostTrack": 1,
  "tracks": [0, 1],
  "spawnTracks": [
    {
      "trackId": 1,
      "fromTrack": 0,
      "label": "北境独立军分支"
    }
  ]
}
```

```json
{
  "id": "n_red_wedding",
  "title": "孪河城血色婚礼：罗柏惨遭背叛身亡，北境军团灭",
  "hostTrack": 1,
  "tracks": [0, 1, 2],
  "terminateTracks": [
    {
      "trackId": 1,
      "label": "北境军线覆灭"
    }
  ]
}
```
