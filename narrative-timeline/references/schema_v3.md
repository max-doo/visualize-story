# Narrative Timeline Dataset Schema (V3.0)

This document defines the TypeScript and JSON Schema contract required for the Narrative Timeline visualization engine.

---

## 1. TypeScript Interface Definition

```typescript
export interface NarrativeTimelineDatasetV3 {
  /** Unique identifier for the dataset project (e.g. 'shawshank', 'long_season') */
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
}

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
}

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

---

## 3. Structural Health & Density Quality Rules

1. **Causal Continuity**: Primary turning points must form an unbroken causal chain. Avoid skipping intermediate socio-technical or character transformations.
2. **Character Arc Integrity**: All registered characters must participate in the timeline (`node.characters`), with key protagonists demonstrating complete transformation arcs.
3. **Adaptive Granularity**:
   - Short form (single movie, 90-150 min): 12-20 nodes.
   - Medium form (drama series, 8-24 episodes): 20-35 nodes.
   - Long form (multi-volume epic, >500k words): 15-25 nodes per volume, 50-80+ nodes total.
4. **Sub-Canvas Pagination**: When dataset contains > 45 nodes, the view layer automatically activates top Volume/Era Tabs (`era-tabs-bar`) allowing seamless toggling between the macro overview and high-density per-volume sub-canvases.
