---
name: narrative-timeline
description: Generate production-grade interactive multi-track crossover story timelines and character dossiers (HTML) for novels, films, and TV series based on SOP V3.0. Use when the user wants to visualize complex plotlines, multi-perspective storylines, chronological vs narrative order (Fabula vs Syuzhet), character relationship arcs, or create interactive timeline artifacts for literature, cinema, or drama.
---

# Narrative Timeline (SOP V3.0)

Generate high-density, interactive multi-track crossover timeline applications and character dossiers for literature, cinema, and episodic drama based on SOP V3.0 narratology principles.

## Core Architecture: Four-Phase Pipeline

```
[Raw Text / Web Corpus] ──► [Phase 0: Map-Reduce / Web Grounding] ──► [plot_ledger.md (Canonical Fact)]
                                                                               │
[Interactive HTML App]  ◄── [Phase 3: View Layer] ◄── [Phase 2: LOD & Curves] ◄── [Phase 1: Narrative Topology]
```

### Phase 0: Grounding & Canonical Plot Ledger
Before drawing any timeline, prevent hallucinations by establishing a verified `plot_ledger.md`:
* **Path A (User provides text >15k words)**: Split text by chapter/scene into chunks (8k-20k words). Fan out to parallel workers using the extractor prompt in [prompts.md](references/prompts.md#prompt-1-narrative-beat-extractor-path-a-long-text-chunking), then reduce into `plot_ledger.md`.
* **Path B (Title only / incomplete material)**: Execute 3-tier web search (episode synopses, official chronologies, character wikis) using [prompts.md](references/prompts.md#prompt-2-chronology-grounding-researcher-path-b-web-search--verification).
* Deliverable: `plot_ledger.md` adhering to [sop_v3_0.md](references/sop_v3_0.md#04-phase-0-唯一标准交付物中间态结构化剧情账本plot_ledgermd).

### Phase 1: Narrative Topology & Track Modeling
Select one of 4 narrative topologies (see [topology_guide.md](references/topology_guide.md)):
* **Type A (Dual-Helix)**: 1~2 tracks (A-plot external mission + B-plot internal belief). For road movies, survival, monologues.
* **Type B (Orthogonal A/B/C)**: 3~5 tracks (Macro environment, Core conflict, Micro psychology). For family epics, drama.
* **Type C (Git-Polyphony)**: 5~15+ tracks with Git lifecycle (`spawnTracks`, `mergeTracks`, `terminateTracks`). For multi-POV war epics.
* **Type D (Layered Spacetime)**: 3~6 tracks partitioned by era or dream level (e.g. 1997 / 1998 / 2016). For non-linear mystery or time travel.

### Phase 2: Three-Level LOD & Intersection Rules
* **LOD 1 (Singularity)**: Act climaxes, paradigm shifts. Highlighted pulsing ring.
* **LOD 2 (Kernel)**: Sequence turning points with irreversible value charge shifts (`+ ➔ -`). Standard ring.
* **LOD 3 (Satellite)**: Character nuance, setup clues, famous dialogue. Subtle dot.
* **Intersections**: Use S-shaped Bezier curves when 2+ tracks meet at an event. Anchor to `hostTrack` by maximum irreversible consequence.

### Phase 3: Interactive View Layer & UI/UX Standards
* **Zero Clutter**: Display only a clean capsule `shortTitle` (strictly 6-10 Chinese characters) beside each node.
* **Dual Chronology**: Support one-click toggling between `fabula` (objective physical order) and `syuzhet` (narrative presentation order).
* **Hover Preview & Click Pin**: Hover opens floating popover without DOM re-renders; click pins the card.
* **Trajectory Tracking**: Selecting any character renders an animated golden dashed Bezier spline connecting all their scenes.
* **Sub-Canvas Pagination**: When total beats > 45, top Era Tabs automatically activate to support seamless switching between macro epic overview and high-density per-volume sub-canvases.

---

## Bundled Scaffolding CLI & Tools

The skill provides ready-to-use Python CLI tools in `scripts/`:

### 1. Initialize a Project Scaffold
```bash
python scripts/timeline_cli.py init --title "作品名称" --topology orthogonal --out-dir ./my_timeline
```
Generates `story_data.json` and a boilerplate `plot_ledger.md`.

### 2. Import Markdown Ledger
Convert a completed `plot_ledger.md` into structured JSON:
```bash
python scripts/timeline_cli.py import-ledger --ledger ./plot_ledger.md --out ./story_data.json
```

### 3. Add or Modify Elements via CLI
```bash
# Add Track
python scripts/timeline_cli.py add-track --data story_data.json --id 0 --name "主线推进" --color "#e5a93c" --icon "🏛️"

# Add Character
python scripts/timeline_cli.py add-character --data story_data.json --id char_01 --name "主角" --faction "核心阵营" --arc "起点 (+) ➔ 终点 (++)" --bio "生平描述"

# Add Node
python scripts/timeline_cli.py add-node --data story_data.json --id n01 --fabula 1 --syuzhet 1 --era 0 --time-label "Ch.01" --lod 1 --host-track 0 --tracks 0,1 --short-title "危机爆发决裂" --title "完整标题" --summary "详细梗概" --characters "char_01"
```

### 4. Validate Dataset Compliance
```bash
python scripts/timeline_cli.py validate --data story_data.json
```

### 5. Build Standalone HTML Application
```bash
python scripts/timeline_cli.py build --data story_data.json --output ./timeline.html
```
Compiles a zero-dependency, self-contained interactive HTML visualization.

---

## Reference Guides

* **[SOP V3.0 Specification](references/sop_v3_0.md)**: Full theoretical foundation and protocol details.
* **[Dataset Schema V3.0](references/schema_v3.md)**: TypeScript definitions, JSON Schema constraints, and examples.
* **[Topology & Git Lifecycle](references/topology_guide.md)**: Deep dive into the 4 topology types and branch rules.
* **[Multi-Agent Prompts](references/prompts.md)**: Ready-to-invoke system prompts for extraction, research, and auditing.
