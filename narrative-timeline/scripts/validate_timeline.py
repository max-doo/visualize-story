#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Narrative Timeline Dataset Validator (SOP V3.0 Specification)
Validates dataset JSON files against structural and narratological constraints.
"""

import sys
import json
from pathlib import Path

VALID_TOPOLOGIES = {'dual-helix', 'orthogonal', 'git-polyphony', 'layered-spacetime'}
VALID_CHRONOLOGIES = {'fabula', 'syuzhet'}

def validate_dataset(data):
    """
    Validates the dataset dictionary against SOP V3.0 Schema.
    Returns: (is_valid: bool, errors: list, warnings: list)
    """
    errors = []
    warnings = []

    if not isinstance(data, dict):
        return False, ["Root dataset must be a JSON object."], []

    # 1. Root Required Fields
    for field in ['id', 'title', 'tracks', 'eras', 'nodes', 'characters']:
        if field not in data:
            errors.append(f"Missing required root field: '{field}'")

    if errors:
        return False, errors, warnings

    topology = data.get('topologyType', 'orthogonal')
    if topology not in VALID_TOPOLOGIES:
        errors.append(f"Invalid topologyType: '{topology}'. Allowed: {VALID_TOPOLOGIES}")

    chronology = data.get('defaultChronology', 'fabula')
    if chronology not in VALID_CHRONOLOGIES:
        errors.append(f"Invalid defaultChronology: '{chronology}'. Allowed: {VALID_CHRONOLOGIES}")

    # 2. Tracks Validation
    tracks = data.get('tracks', [])
    if not isinstance(tracks, list) or len(tracks) == 0:
        errors.append("'tracks' must be a non-empty array.")
    track_ids = set()
    for idx, t in enumerate(tracks):
        if not isinstance(t, dict):
            errors.append(f"Track at index {idx} must be an object.")
            continue
        tid = t.get('id')
        if tid is None:
            errors.append(f"Track at index {idx} missing 'id'.")
        elif tid in track_ids:
            errors.append(f"Duplicate track id: {tid}")
        else:
            track_ids.add(tid)
        if not t.get('name'):
            errors.append(f"Track {tid} missing 'name'.")

    # 3. Eras Validation
    eras = data.get('eras', [])
    if not isinstance(eras, list) or len(eras) == 0:
        errors.append("'eras' must be a non-empty array.")
    for idx, era in enumerate(eras):
        if not isinstance(era, dict):
            errors.append(f"Era at index {idx} must be an object.")
            continue
        if not era.get('name'):
            errors.append(f"Era at index {idx} missing 'name'.")
        if not era.get('roman'):
            warnings.append(f"Era at index {idx} missing 'roman' numeral.")

    # 4. Characters Validation
    characters = data.get('characters', {})
    if not isinstance(characters, dict) or len(characters) == 0:
        errors.append("'characters' must be a non-empty dictionary/map of character objects.")
    char_ids = set()
    for cid, c in characters.items():
        if not isinstance(c, dict):
            errors.append(f"Character '{cid}' must be an object.")
            continue
        char_ids.add(cid)
        if not c.get('name'):
            errors.append(f"Character '{cid}' missing 'name'.")
        if not c.get('arc'):
            warnings.append(f"Character '{cid}' ({c.get('name')}) recommended to have 'arc' (McKee arc formula).")
        if not c.get('bio'):
            warnings.append(f"Character '{cid}' missing 'bio'.")

    # 5. Nodes Validation
    nodes = data.get('nodes', [])
    if not isinstance(nodes, list) or len(nodes) == 0:
        errors.append("'nodes' must be a non-empty array.")

    node_ids = set()
    fabula_orders = set()
    syuzhet_orders = set()

    for idx, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"Node at index {idx} must be an object.")
            continue
        nid = node.get('id')
        if not nid:
            errors.append(f"Node at index {idx} missing 'id'.")
        elif nid in node_ids:
            errors.append(f"Duplicate node id: '{nid}'")
        else:
            node_ids.add(nid)

        # fabulaOrder & syuzhetOrder
        fo = node.get('fabulaOrder')
        so = node.get('syuzhetOrder')
        if fo is None:
            errors.append(f"Node '{nid}' missing 'fabulaOrder'.")
        else:
            if fo in fabula_orders:
                warnings.append(f"Node '{nid}' shares identical fabulaOrder ({fo}) with another node.")
            fabula_orders.add(fo)
        if so is None:
            errors.append(f"Node '{nid}' missing 'syuzhetOrder'.")
        else:
            if so in syuzhet_orders:
                warnings.append(f"Node '{nid}' shares identical syuzhetOrder ({so}) with another node.")
            syuzhet_orders.add(so)

        # eraIndex
        ei = node.get('eraIndex')
        if ei is None or not (0 <= ei < len(eras)):
            errors.append(f"Node '{nid}' has invalid eraIndex: {ei} (total eras: {len(eras)})")

        # LOD
        lod = node.get('lod')
        if lod not in {1, 2, 3}:
            errors.append(f"Node '{nid}' invalid lod: {lod}. Must be 1 (Singularity), 2 (Kernel), or 3 (Satellite).")

        # hostTrack and tracks
        ht = node.get('hostTrack')
        ntracks = node.get('tracks', [])
        if ht is None or ht not in track_ids:
            errors.append(f"Node '{nid}' hostTrack {ht} does not exist in tracks: {list(track_ids)}")
        if not isinstance(ntracks, list) or len(ntracks) == 0:
            errors.append(f"Node '{nid}' tracks must be a non-empty list of track IDs.")
        else:
            for tid in ntracks:
                if tid not in track_ids:
                    errors.append(f"Node '{nid}' refers to non-existent track: {tid}")
            if ht not in ntracks:
                errors.append(f"Node '{nid}' hostTrack {ht} must be included in its participating tracks {ntracks}")

        # Titles
        st = node.get('shortTitle', '')
        if not st:
            errors.append(f"Node '{nid}' missing 'shortTitle'.")
        else:
            # SOP V3.0 recommends 6-10 characters for canvas capsule clarity
            if len(st) < 4 or len(st) > 16:
                warnings.append(f"Node '{nid}' shortTitle ('{st}', len={len(st)}) deviates from recommended 6-10 chars.")

        if not node.get('title'):
            errors.append(f"Node '{nid}' missing 'title'.")

        if not node.get('summary'):
            errors.append(f"Node '{nid}' missing 'summary'.")

        # Characters check
        nchars = node.get('characters', [])
        if not isinstance(nchars, list):
            errors.append(f"Node '{nid}' 'characters' must be a list of character IDs.")
        else:
            for cid in nchars:
                if cid not in char_ids:
                    warnings.append(f"Node '{nid}' refers to character '{cid}' not registered in characters dict.")

        # Git lifecycle checks
        for st in node.get('spawnTracks', []):
            if st.get('trackId') not in track_ids:
                errors.append(f"Node '{nid}' spawnTracks references invalid trackId: {st.get('trackId')}")
        for mt in node.get('mergeTracks', []):
            if mt.get('trackId') not in track_ids:
                errors.append(f"Node '{nid}' mergeTracks references invalid trackId: {mt.get('trackId')}")
        for tt in node.get('terminateTracks', []):
            if tt.get('trackId') not in track_ids:
                errors.append(f"Node '{nid}' terminateTracks references invalid trackId: {tt.get('trackId')}")

    # 6. Structural & Narratological Health Audit (SOP V3.0)
    total_nodes = len(nodes)
    
    # 6.1 Character Participation & Arc Continuity
    referenced_chars = set()
    for n in nodes:
        referenced_chars.update(n.get('characters', []))
    orphaned_chars = [cid for cid in char_ids if cid not in referenced_chars]
    if orphaned_chars:
        warnings.append(
            f"Character participation warning: Registered character(s) never appear in any timeline beat: {orphaned_chars}. "
            f"Consider associating them with relevant scenes or removing unused entries."
        )

    # 6.2 LOD Dramatic Distribution
    l1_count = sum(1 for n in nodes if n.get('lod') == 1)
    l2_count = sum(1 for n in nodes if n.get('lod') == 2)
    l3_count = sum(1 for n in nodes if n.get('lod') == 3)

    if l1_count == 0:
        warnings.append("No LOD 1 (Act Climax / Singularity) nodes found. At least 1-3 macro climaxes recommended.")
    elif total_nodes > 10 and l1_count / total_nodes > 0.40:
        warnings.append(
            f"High proportion of LOD 1 climaxes ({l1_count}/{total_nodes} = {l1_count/total_nodes:.0%}). "
            f"Per McKee's story principles, reserving LOD 1 for pivotal act climaxes preserves dramatic impact."
        )

    if l2_count == 0:
        warnings.append("No LOD 2 (Sequence Kernel) nodes found. Sequence kernels form the backbone of causal progression.")

    # 6.3 Adaptive Density Heuristic (Non-Dogmatic Advisory)
    # Replaces arbitrary hard numbers with a contextual causal continuity prompt
    if len(eras) >= 3 and total_nodes / len(eras) < 4:
        warnings.append(
            f"[Structural Notice] Low average beat density ({total_nodes/len(eras):.1f} beats/era across {len(eras)} eras). "
            f"Please verify Causal Continuity: ensure critical sequence turning points (Kernels) were not over-compressed. "
            f"(If the work is an ultra-concise short film or minimalist monologue, this notice may be safely ignored.)"
        )

    is_valid = len(errors) == 0
    return is_valid, errors, warnings

def validate_file(file_path):
    path = Path(file_path)
    if not path.exists():
        return False, [f"File not found: {file_path}"], []
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        return False, [f"JSON parsing error: {e}"], []

    return validate_dataset(data)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python validate_timeline.py <dataset.json>")
        sys.exit(1)

    file_path = sys.argv[1]
    is_valid, errors, warnings = validate_file(file_path)

    print(f"\n🔍 Validating {file_path} against SOP V3.0...")
    if warnings:
        print(f"\n⚠️  {len(warnings)} Warnings:")
        for w in warnings:
            print(f"  - {w}")

    if not is_valid:
        print(f"\n❌ Validation FAILED with {len(errors)} errors:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    else:
        with open(file_path, 'r', encoding='utf-8') as f:
            d = json.load(f)
        total = len(d.get('nodes', []))
        l1 = sum(1 for n in d.get('nodes', []) if n.get('lod') == 1)
        l2 = sum(1 for n in d.get('nodes', []) if n.get('lod') == 2)
        l3 = sum(1 for n in d.get('nodes', []) if n.get('lod') == 3)
        print(f"\n✅ Dataset successfully validated against SOP V3.0!")
        print(f"   📊 Narrative Structure Metrics:")
        print(f"      • Beats:      {total} nodes ({len(d.get('eras', []))} eras, avg {total/max(1, len(d.get('eras', []))):.1f} nodes/era)")
        print(f"      • LOD Health: L1 Climax={l1} ({l1/max(1,total):.0%}) | L2 Kernel={l2} ({l2/max(1,total):.0%}) | L3 Scene={l3} ({l3/max(1,total):.0%})")
        print(f"      • Entities:   {len(d.get('characters', {}))} registered | {len(d.get('tracks', []))} tracks")
        if total > 45:
            print(f"      • Pagination: Sub-Canvas Pagination active (Total > 45 nodes)")
        sys.exit(0)
