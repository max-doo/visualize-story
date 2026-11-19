# Narrative Storyline Dataset Schema (SOP V3.1)

This document defines the TypeScript interfaces, JSON Schema contracts, and hard integrity constraints required for the Narrative Storyline visualization and interpretation engine based on SOP V3.1.

---

## 目录 (Table of Contents)

- [1. TypeScript Interface Definition](#1-typescript-interface-definition)
  - [1.1 Root Dataset Interface (`NarrativeStorylineDatasetV3`)](#11-root-dataset-interface-narrativestorylinedatasetv3)
  - [1.2 Tracks & Eras (`NarrativeTrack`, `NarrativeEra`)](#12-tracks--eras-narrativetrack-narrativeera)
  - [1.3 Narrative Event Nodes (`NarrativeNode`)](#13-narrative-event-nodes-narrativenode)
  - [1.4 Character Dossiers (`CharacterDossier`)](#14-character-dossiers-characterdossier)
  - [1.5 Chapter Stream & Micro-Prose (`NarrativeChapter`)](#15-chapter-stream--micro-prose-narrativechapter)
  - [1.6 DIMENSION-5 Whole-Book Dossier (`BookInterpretationDossier`)](#16-dimension-5-whole-book-dossier-bookinterpretationdossier)
- [2. Hard Constraints & Validation Rules](#2-hard-constraints--validation-rules)
- [3. Structural Health & Density Quality Rules](#3-structural-health--density-quality-rules)
- [4. CLI & Programmatic Validation](#4-cli--programmatic-validation)

---

## 1. TypeScript Interface Definition

### 1.1 Root Dataset Interface (`NarrativeStorylineDatasetV3`)

```typescript
export interface NarrativeStorylineDatasetV3 {
  /** Unique project identifier (e.g. 'shawshank', 'three_body', 'long_season') */
  id: string;

  /** Display title of the work (e.g. '《肖申克的救赎》') */
  title: string;

  /** Optional subtitle or translation */
  subtitle?: string;

  /** Narrative topology architecture classification */
  topologyType: 'dual-helix' | 'orthogonal' | 'git-polyphony' | 'layered-spacetime';

  /** Default active chronology view: 'fabula' (objective time) or 'syuzhet' (narrative order) */
  defaultChronology: 'fabula' | 'syuzhet';

  /** Array of narrative vertical tracks */
  tracks: NarrativeTrack[];

  /** Array of macro eras / acts for the left vertical ruler */
  eras: NarrativeEra[];

  /** Array of narrative event beats */
  nodes: NarrativeNode[];

  /** Dictionary of characters and key totems/MacGuffins */
  characters: Record<string, CharacterDossier>;

  /** 
   * SOP V3.1: Chapter-by-chapter story synopses and micro-prose narrative stream
   */
  chapters?: NarrativeChapter[];

  /**
   * SOP V3.1: Whole-book panoptic interpretation dossier (DIMENSION-5)
   */
  bookDossier?: BookInterpretationDossier;
}
```

### 1.2 Tracks & Eras (`NarrativeTrack`, `NarrativeEra`)

```typescript
export interface NarrativeTrack {
  id: number;           // Unique 0-based integer ID
  name: string;         // Concise track name (strictly 4-6 Chinese characters)
  icon: string;         // Visual emoji icon (e.g. '🏛️', '⚔️', '🌹')
  color: string;        // Primary track color in HEX (e.g. '#e5a93c')
  badge?: string;       // Tailwind CSS class string
  x?: number;           // Horizontal canvas pixel coordinate (auto-computed if omitted)
}

export interface NarrativeEra {
  roman: string;        // Roman numeral ('Ⅰ', 'Ⅱ', 'Ⅲ'...)
  name: string;         // Era name (4-8 characters)
  sub: string;          // Chapter range or time span caption (e.g. 'Ch. 01–03')
}
```

### 1.3 Narrative Event Nodes (`NarrativeNode`)

```typescript
export interface NarrativeNode {
  id: string;           // Unique node ID (e.g. 'n01', 'beat_12')
  fabulaOrder: number;  // Objective physical story chronology (1, 2, 3...)
  syuzhetOrder: number; // Narrative presentation order in original work (1, 2, 3...)
  eraIndex: number;     // Index into the 'eras' array (0-based)
  timeLabel: string;    // Time anchor label (e.g. '1947年春', 'Day 1 · 09:00 AM')
  lod: 1 | 2 | 3;       // 1 = Act Climax, 2 = Sequence Kernel, 3 = Scene Beat

  hostTrack: number;    // ID of the track where the node circle is physically anchored
  tracks: number[];     // Array of all participating track IDs (for convergence curves)

  // Optional Git-lifecycle attributes (used in 'git-polyphony' topologies)
  spawnTracks?: Array<{ trackId: number; fromTrack: number; label?: string }>;
  mergeTracks?: Array<{ trackId: number; intoTrack: number; label?: string }>;
  terminateTracks?: Array<{ trackId: number; label?: string }>;

  shortTitle: string;   // Clean single-line capsule short title (strictly 6-10 Chinese characters)
  title: string;        // Full title shown in popover (12-35 characters)
  valueCharge: string;  // McKee value charge polarity shift (e.g. '+ ➔ -', '-- ➔ ++')
  totem?: string;       // Visual totem or MacGuffin
  summary: string;      // Causal plot summary (60-150 words)
  quote?: string;       // Verbatim classic dialogue or quote
  characters: string[]; // List of participating character IDs
  chapterId?: string;   // SOP V3.1: Strong bidirectional link to NarrativeChapter.id
}
```

### 1.4 Character Dossiers (`CharacterDossier`)

```typescript
export interface CharacterDossier {
  id: string;           // Unique character ID matching node.characters entries
  name: string;         // Standard full name
  en?: string;          // Original name, pinyin, or alias
  faction: string;      // Faction / role alignment (e.g. '探寻者 / 主线')
  arc: string;          // McKee arc formula: '起点 (+) ➔ 转折 (--) ➔ 终点 (++)'
  totem: string;        // Symbolic totem
  tags: string[];       // 2-4 destiny tags
  quote?: string;       // Classic iconic quote
  bio: string;          // Biographical overview and causal impact on the story
  relations?: string[]; // Array of related character IDs
}
```

### 1.5 Chapter Stream & Micro-Prose (`NarrativeChapter`)

```typescript
export interface NarrativeChapter {
  /** Unique chapter identifier, e.g. "ch_01" */
  id: string;

  /** Macro volume or act classifier (e.g. "Vol.01 地球往事", "Act Ⅰ 绝望高墙") */
  volumeOrAct?: string;

  /** Absolute physical sequence order in original work (1-based) */
  chapterIndex: number;

  /** Chapter title */
  title: string;

  /** Composite chronotope anchors */
  chronotopes: Array<{
    timeSpan: string;        // Objective story time span (e.g. "1947年春", "闪回: 1935年")
    spatialAnchor: string;   // Physical space (e.g. "肖申克采光操场")
    focalization: string;    // Narrative focalization / POV (e.g. "第一人称内聚焦 · 瑞德")
  }>;

  /** 
   * Continuous narrative micro-prose (200~350 Chinese characters)
   * Natural three-act causal flow without explicit bullet tags
   */
  proseStory: string;

  /** McKee value charge polarity shift (e.g. "+ ➔ -", "-- ➔ ++") */
  valueChargeShift: string;

  /** Active canonical themes activated in this chapter (ref bookDossier.dialecticalThemes) */
  activeThemes: string[];

  /** Iconic signature dialogue or quote */
  keyQuote?: string;

  /** Structured causal foreshadowing hooks */
  hooks: Array<{
    hookId: string;                     // Unique hook ID (e.g. "hk_ch01_01")
    type: 'setup' | 'payoff';           // Plant suspense or resolve foreshadowing
    relatedHookId?: string;             // Linked setup/payoff hookId
    targetChapterId?: string;           // Target chapter ID
    targetNodeId?: string;              // Target storyline node ID
    description: string;                // Concise hook summary
  }>;

  /** Storyline node IDs anchored to this chapter */
  nodeIds: string[];
}
```

### 1.6 DIMENSION-5 Whole-Book Dossier (`BookInterpretationDossier`)

```typescript
export interface BookInterpretationDossier {
  /** 1. McKee Controlling Idea formula: [Value Polarity] + [Dominant Cause] */
  controllingIdea: {
    statement: string;      // Formal controlling idea statement
    coreValue: string;      // Core dialectical value pair (e.g. "自由意志 vs 体制异化")
    causeMechanism: string; // Decisive driving causal mechanism
  };

  /** 2. Whole-book 500-word macro synopsis (Summary LOD 1) */
  masterSynopsis: string;

  /** 3. Dialectical Theme Matrix (LitCharts style tracker) */
  dialecticalThemes: Array<{
    id: string;             // Unique theme ID (e.g. "theme_freedom")
    name: string;           // Theme name (strictly 4-6 chars)
    thesis: string;         // Thesis argument position
    antithesis: string;     // Antithesis counter-argument position
    color: string;          // HEX color for tags and visual highlights
  }>;

  /** 4. Historical Context & Genesis (Paul Ricoeur Mimesis 1) */
  historicalContext: string;

  /** 5. Narrative Poetics & Structure (Mimesis 2 & Barthes S/Z codes) */
  narrativePoetics: {
    structureRationale: string;  // Architectural justification for chosen topology
    perspectiveAndVoice: string; // Narrator focalization and reliability
    symbolicNetwork: Array<{
      totem: string;             // Totem / MacGuffin name
      literalMeaning: string;    // Literal plot manifestation
      symbolicMeaning: string;   // Deep metaphorical implication
    }>;
  };

  /** 6. Character Constellation & Deep Psychology (Frye & McKee) */
  archetypalConstellation: string;

  /** 7. Contemporary Echoes & Refiguration (Paul Ricoeur Mimesis 3) */
  contemporaryValue: string;

  /** 8. Reader Field Guide & Cautions */
  readingGuide: {
    targetAudience: string;
    keyPitfallsToAvoid: string[];
    recommendedReadingPacing: string;
  };
}
```

---

## 2. Hard Constraints & Validation Rules

1. **Capsule Short Title**: `shortTitle` must be concise (recommended 6-10 Chinese characters) to ensure zero canvas clutter.
2. **Host Track Inclusion**: `hostTrack` must be an element of the `tracks` array.
3. **Character Integrity**: Every ID in `node.characters` must exist as a key in `characters`.
4. **Dual Chronology Indexes**: Both `fabulaOrder` and `syuzhetOrder` must be positive integers.
5. **LOD Stratification**:
   - `LOD 1`: Major act climaxes or turning points affecting the entire story landscape.
   - `LOD 2`: Sequence kernels where irreversible conflict changes occur.
   - `LOD 3`: Subtle scene beats, character high notes, or MacGuffin discoveries.
6. **Chapter Integrity (SOP V3.1)**:
   - Every ID in `chapter.nodeIds` must exist in `nodes`.
   - `chapter.chapterIndex` must be positive and unique.
   - `chapter.proseStory` must be continuous narrative prose (recommended 200~350 Chinese characters) without bullet-point tags.
   - Every theme ID in `chapter.activeThemes` must exist in `bookDossier.dialecticalThemes`.
   - In `chapter.hooks`, each `payoff` hook's `relatedHookId` should reference a previously planted `setup` hook.
7. **Book Interpretation Dossier (SOP V3.1)**:
   - `controllingIdea` must supply all three subfields: `statement`, `coreValue`, `causeMechanism`.
   - `masterSynopsis` provides the ~500-character whole-book synopsis for Summary LOD 1.
   - `dialecticalThemes` must include at least 2 pairs of thesis vs antithesis with valid HEX colors.

---

## 3. Structural Health & Density Quality Rules

1. **Causal Continuity**: Primary turning points must form an unbroken causal chain. Avoid skipping intermediate socio-technical or character transformations.
2. **Character Arc Integrity**: All registered characters must participate in the storyline (`node.characters`), with key protagonists demonstrating complete transformation arcs.
3. **Adaptive Granularity**:
   - Short form (single movie, 90-150 min): 12-20 nodes.
   - Medium form (drama series, 8-24 episodes): 20-35 nodes.
   - Long form (multi-volume epic, >500k words): 15-25 nodes per volume, 50-80+ nodes total.
4. **Sub-Canvas Pagination**: When dataset contains > 45 nodes, the view layer automatically activates top Volume/Era Tabs (`era-tabs-bar`) allowing seamless toggling between the macro overview and high-density per-volume sub-canvases.

---

## 4. CLI & Programmatic Validation

Validation rules are deterministically implemented in `scripts/validate_storyline.py` and executed via:

```bash
python <skill-dir>/scripts/storyline_cli.py validate --strict --data story_data.json
```
