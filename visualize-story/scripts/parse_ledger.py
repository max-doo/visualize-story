#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Plot Ledger Parser (SOP V3.1 Specification)
Parses a Canonical Plot Ledger (plot_ledger.md) into a structured JSON dataset.
"""

import re
import sys
import json
from pathlib import Path

def parse_plot_ledger_markdown(markdown_text, base=None, topology_override=None):
    """
    Parses SOP V3.1 plot_ledger.md into NarrativeStorylineDatasetV3 structure.
    """
    lines = markdown_text.splitlines()

    # 1. Extract Title
    title = "未命名故事时间轴"
    title_match = re.search(r'#\s*《?([^》\n\r]+)》?.*中间态结构化剧情账本', markdown_text)
    if title_match:
        title = title_match.group(1).strip()
    else:
        # Fallback to first level-1 header
        first_h1 = re.search(r'^#\s+(.+)$', markdown_text, re.MULTILINE)
        if first_h1:
            title = first_h1.group(1).strip()

    # Topology: accept both '拓扑判定' / '叙事拓扑分类' keys and any of these value shapes:
    #   'git-polyphony'  /  'Type A 单核/双螺旋拓扑 (Dual-Helix)'  /  'Type D … (`layered-spacetime`)'  /  '双螺旋'
    _TOPO_ALIASES = {
        'dual-helix': 'dual-helix', '双螺旋': 'dual-helix', '单核': 'dual-helix',
        'orthogonal': 'orthogonal', '正交': 'orthogonal',
        'git-polyphony': 'git-polyphony', '复调': 'git-polyphony', '群像': 'git-polyphony',
        'layered-spacetime': 'layered-spacetime', '多层时空': 'layered-spacetime', '嵌套': 'layered-spacetime'
    }
    ledger_topology = None
    _topo_m = re.search(r'>\s*\*\*(?:拓扑判定|叙事拓扑分类)\*\*\s*[：:]\s*([^\n\r]+)', markdown_text)
    if _topo_m:
        seg = _topo_m.group(1).strip().lower()
        canon = re.search(r'`?([a-z]+-[a-z]+)`?', seg)  # e.g. `layered-spacetime` or (dual-helix)
        if canon and canon.group(1) in _TOPO_ALIASES:
            ledger_topology = canon.group(1)
        else:
            for kw, val in _TOPO_ALIASES.items():
                if kw in seg:
                    ledger_topology = val
                    break

    # 2. Extract Tracks (if Section 0 exists, else default orthogonal tracks)
    tracks = []
    tracks_match = re.search(r'##\s*0[.\s、]+叙事轨道设定([\s\S]*?)(?=##\s*1|$)', markdown_text)
    if tracks_match:
        table_lines = [l.strip() for l in tracks_match.group(1).splitlines() if '|' in l]
        for l in table_lines:
            if '轨道ID' in l or '---' in l: continue
            parts = [p.strip() for p in l.split('|')[1:-1]]
            if len(parts) >= 3:
                try:
                    tid = int(re.sub(r'[^0-9]', '', parts[0]))
                    tname = parts[1]
                    ticon = parts[2] if len(parts) > 2 else '📌'
                    tcolor = parts[3] if len(parts) > 3 and parts[3].startswith('#') else '#e5a93c'
                    tracks.append({'id': tid, 'name': tname, 'icon': ticon, 'color': tcolor})
                except Exception:
                    pass

    # Default tracks if none parsed
    if not tracks:
        tracks = [
          {'id': 0, 'name': '主线推进', 'icon': '🏛️', 'color': '#e5a93c'},
          {'id': 1, 'name': '心智信念', 'icon': '📜', 'color': '#a78bfa'},
          {'id': 2, 'name': '冲突对抗', 'icon': '⚔️', 'color': '#ef4444'},
          {'id': 3, 'name': '社会副线', 'icon': '🌹', 'color': '#10b981'}
        ]

    # 3. Extract Characters from Section 1 (Entity Registry Table)
    characters = {}
    sec1_match = re.search(r'##\s*1[.\s、]+全局人物与信物对齐注册表([\s\S]*?)(?=##\s*2|$)', markdown_text)
    if sec1_match:
        c_lines = [l.strip() for l in sec1_match.group(1).splitlines() if '|' in l]
        for l in c_lines:
            if '唯一ID' in l or '---' in l or not l.startswith('|'): continue
            parts = [p.strip() for p in l.split('|')[1:-1]]
            if len(parts) >= 2:
                cid = re.sub(r'[`\s]', '', parts[0])
                cname = parts[1]
                calias = parts[2] if len(parts) > 2 else ''
                cfaction = parts[3] if len(parts) > 3 else '主要阵营'
                ctotem = parts[4] if len(parts) > 4 else '核心信物'
                carc = parts[5] if len(parts) > 5 else ''
                cbio = parts[6] if len(parts) > 6 else f"{cname}，{cfaction}。"

                characters[cid] = {
                    'id': cid,
                    'name': cname,
                    'en': calias,
                    'faction': cfaction,
                    'arc': carc,
                    'totem': ctotem,
                    'tags': [cfaction] if cfaction else ['关键人物'],
                    'quote': '',
                    'bio': cbio,
                    'relations': []
                }

    # 4. Extract Eras and Beats from Section 2
    eras = []
    nodes = []

    sec2_match = re.search(r'##\s*2[.\s、]+按篇章/纪元划分的核事件流水账([\s\S]*$)', markdown_text)
    sec2_text = sec2_match.group(1) if sec2_match else markdown_text

    # Split by ### 纪元
    era_blocks = re.split(r'(?=###\s*纪元|\n###\s*[ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ0-9IVXLCDMivxlcdm]+)', sec2_text)

    global_node_idx = 1
    for block in era_blocks:
        block = block.strip()
        if not block: continue

        # Check if era header
        era_header = re.match(r'###\s*纪元\s*([ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ0-9IVXLCDMivxlcdm]+)[：:\s]+([^\n（(]+)(?:[（(]对应原著范围[：:\s]*([^）)]+)[）)])?', block)
        if era_header:
            roman = era_header.group(1).strip()
            name = era_header.group(2).strip()
            sub = era_header.group(3).strip() if era_header.group(3) else ''
            era_idx = len(eras)
            era_obj = {'roman': roman, 'name': name, 'sub': sub}
            syn_m = re.search(r'(?:分卷梗概|卷梗概)[*`\s]*[：:]\s*([^\n\r]+)', block)
            if syn_m:
                syn = re.sub(r'^[>*\s：:]+', '', syn_m.group(1))
                syn = re.sub(r'[*`]+$', '', syn).strip()
                if syn:
                    era_obj['synopsis'] = syn
            if 'synopsis' not in era_obj and base:
                prior = next((e for e in base.get('eras') or [] if e.get('roman') == roman), None)
                if prior and prior.get('synopsis'):
                    era_obj['synopsis'] = prior['synopsis']
            eras.append(era_obj)
        else:
            # Fallback era
            if not eras:
                if not ('[Beat' in block or '核心动作' in block or '不可逆转折' in block):
                    continue
                eras.append({'roman': 'Ⅰ', 'name': '主体纪元', 'sub': '全书范围'})
            era_idx = len(eras) - 1

        # Extract Beats within this Era block
        beat_blocks = re.split(r'(?=\*\s*\*\*\[Beat\s*\d+\]\*\*|\n\*\s*\[Beat\s*\d+\])', block)
        for b_raw in beat_blocks:
            b_text = b_raw.strip()
            if not ('[Beat' in b_text or '核心动作' in b_text or '不可逆转折' in b_text):
                continue

            # Parse Beat fields
            nid = f"n{global_node_idx}"
            time_label = f"Beat {global_node_idx}"
            syuzhet_order = global_node_idx
            fabula_order = global_node_idx
            action_desc = ""
            val_charge = "+ ➔ -"
            beat_chars = []
            totem = ""
            totem_icon = ""
            quote = ""
            lod = 2

            def clean_val(val):
                if not val: return ""
                v = val.strip()
                v = re.sub(r'^[*\s：:]+', '', v)
                v = re.sub(r'[*`]+$', '', v).strip()
                return v

            # syuzhet & fabula order
            order_m = re.search(r'叙事序[^\d]*(\d+)[^|]*故事客观序[^\d]*(\d+)', b_text)
            if order_m:
                syuzhet_order = int(order_m.group(1))
                fabula_order = int(order_m.group(2))
            else:
                # separate checks
                so_m = re.search(r'syuzhetOrder[^\d]*(\d+)', b_text, re.I)
                fo_m = re.search(r'fabulaOrder[^\d]*(\d+)', b_text, re.I)
                if so_m: syuzhet_order = int(so_m.group(1))
                if fo_m: fabula_order = int(fo_m.group(1))

            time_m = re.search(r'时间刻度[*`\s]*[：:]\s*([^\n\r]+)', b_text)
            if time_m:
                time_label = clean_val(time_m.group(1))

            act_m = re.search(r'核心动作[^*`\n\r：:]*[*`\s]*[：:]\s*([^\n\r]+)', b_text)
            if act_m:
                action_desc = clean_val(act_m.group(1))

            val_m = re.search(r'价值负荷转换[*`\s]*[：:]\s*([^\n\r]+)', b_text)
            if val_m:
                val_charge = re.sub(r'[`*]', '', val_m.group(1)).strip()

            char_m = re.search(r'涉及人物\s*ID[*`\s]*[：:]\s*`?\[([^\]]+)\]`?', b_text)
            if char_m:
                raw_cids = char_m.group(1).split(',')
                beat_chars = [re.sub(r'[`\s\'"]', '', c) for c in raw_cids if c.strip()]

            totem_m = re.search(r'视觉信物[*`\s]*[：:]\s*([^\n\r]+)', b_text)
            if totem_m:
                totem = clean_val(totem_m.group(1))

            totem_icon_m = re.search(r'视觉图标[*`\s]*[：:]\s*([a-z0-9-]+)', b_text, re.I)
            if totem_icon_m:
                totem_icon = clean_val(totem_icon_m.group(1)).lower()

            quote_m = re.search(r'原著金句[*`\s]*[：:]\s*["“\'「]?([^"”\'」\n\r]+)["”\'」]?', b_text)
            if quote_m:
                quote = clean_val(quote_m.group(1))

            hooks = []
            hook_line_m = re.search(r'因果钩子[*`\s]*[：:]\s*([^\n\r]+)', b_text)
            if hook_line_m:
                seen_hook_ids = set()
                for entry in re.split(r'[；;]', hook_line_m.group(1)):
                    hook_m = re.match(
                        r'\s*(setup|payoff)\s*[：:]?\s*`?([A-Za-z][\w\-]*)`?'
                        r'(?:\s*(?:->|→|➔)\s*`?([A-Za-z][\w\-]*)`?)?'
                        r'\s*[：:，,\-—]?\s*(.*)$',
                        entry, re.I)
                    if not hook_m:
                        continue
                    hook_id = hook_m.group(2).strip()
                    if hook_id in seen_hook_ids:
                        continue
                    seen_hook_ids.add(hook_id)
                    hook = {
                        'hookId': hook_id,
                        'type': hook_m.group(1).lower(),
                        'description': clean_val(hook_m.group(4)) or '伏笔钩子'
                    }
                    related_id = (hook_m.group(3) or '').strip()
                    if related_id:
                        hook['relatedHookId'] = related_id
                    hooks.append(hook)

            lod_m = re.search(r'LOD[*`\s]*[：:]\s*([123])', b_text, re.I)
            if lod_m:
                lod = int(lod_m.group(1))
            else:
                # Infer LOD 1 if major climax or value charge is dramatic like ++ ➔ --
                if '++' in val_charge and '--' in val_charge:
                    lod = 1

            # Titles
            full_title = action_desc[:38] if action_desc else f"转折节点 {global_node_idx}"
            # Short title: 6-10 Chinese characters
            short_title = re.sub(r'[，。！？、“”：；*`]', '', action_desc)[:8] if action_desc else f"事件节拍{global_node_idx:02d}"
            if len(short_title) < 6:
                short_title = (short_title + "关键转折点")[:8]

            # HostTrack & Tracks
            # 1. Check explicit track annotations in markdown
            explicit_host = None
            host_m = re.search(r'宿主轨道[*`\s]*[：:]\s*(\d+)', b_text)
            if host_m:
                explicit_host = int(host_m.group(1))

            explicit_tracks = None
            tracks_m = re.search(r'(?:参与轨道|涉及轨道|tracks)[*`\s]*[：:]\s*\[?([0-9,\s]+)\]?', b_text, re.I)
            if tracks_m:
                raw_ts = tracks_m.group(1).split(',')
                explicit_tracks = [int(t.strip()) for t in raw_ts if t.strip().isdigit()]

            if explicit_tracks:
                n_tracks = sorted(list(set(explicit_tracks)))
                host_track = explicit_host if explicit_host is not None and explicit_host in n_tracks else n_tracks[0]
            elif explicit_host is not None:
                host_track = explicit_host
                n_tracks = [host_track]
            else:
                # Map characters to tracks if characters have factions
                track_matches = []
                for cid in beat_chars:
                    c_info = characters.get(cid)
                    if c_info:
                        for t in tracks:
                            if t['name'] in c_info.get('faction', ''):
                                track_matches.append(t['id'])
                if track_matches:
                    n_tracks = sorted(list(set(track_matches)))
                    host_track = n_tracks[0]
                else:
                    host_track = (global_node_idx - 1) % len(tracks)
                    n_tracks = [host_track]

            # Optional Git Lifecycle Parsing from markdown
            node_data = {
                'id': nid,
                'fabulaOrder': fabula_order,
                'syuzhetOrder': syuzhet_order,
                'eraIndex': era_idx,
                'timeLabel': time_label,
                'lod': lod,
                'hostTrack': host_track,
                'tracks': n_tracks,
                'shortTitle': short_title,
                'title': full_title,
                'valueCharge': val_charge,
                'totem': totem or '经典信物',
                'summary': action_desc or '核心情节转折。',
                'quote': quote,
                'characters': beat_chars
            }
            if totem_icon:
                node_data['totemIcon'] = totem_icon
            if hooks:
                node_data['hooks'] = hooks

            spawn_m = re.search(r'(?:分支诞生|spawnTracks)[*`\s]*[：:]\s*(\d+)(?:[,\s]+母轨[：:\s]*(\d+))?(?:[,\s]+名称[：:\s]*([^\n\r]+))?', b_text)
            if spawn_m:
                st_id = int(spawn_m.group(1))
                st_from = int(spawn_m.group(2)) if spawn_m.group(2) else host_track
                st_lbl = clean_val(spawn_m.group(3)) if spawn_m.group(3) else '分支诞生'
                node_data['spawnTracks'] = [{'trackId': st_id, 'fromTrack': st_from, 'label': st_lbl}]

            term_m = re.search(r'(?:支线覆灭|terminateTracks|阵营覆灭)[*`\s]*[：:]\s*(\d+)(?:[,\s]+原因[：:\s]*([^\n\r]+))?', b_text)
            if term_m:
                tt_id = int(term_m.group(1))
                tt_lbl = clean_val(term_m.group(2)) if term_m.group(2) else '支线覆灭'
                node_data['terminateTracks'] = [{'trackId': tt_id, 'label': tt_lbl}]

            nodes.append(node_data)
            global_node_idx += 1

    base = base or {}
    if not eras:
        eras = base.get('eras') or [{'roman': 'Ⅰ', 'name': '全书篇章', 'sub': '全局汇总'}]

    dataset = {
        'id': base.get('id') or re.sub(r'[^a-zA-Z0-9_-]', '', title).lower() or 'storyline',
        'title': title,
        'topologyType': topology_override or ledger_topology or base.get('topologyType') or 'orthogonal',
        'defaultChronology': base.get('defaultChronology') or 'fabula',
        'tracks': tracks,
        'eras': eras,
        'nodes': nodes,
        'characters': characters
    }
    if base.get('subtitle'):
        dataset['subtitle'] = base['subtitle']
    if base.get('chapters'):
        dataset['chapters'] = base['chapters']
        nodes_by_id = {n['id']: n for n in nodes}
        for ch in base['chapters']:
            # Drop nodeIds that no longer exist after re-import (dangling refs fail validation).
            ch['nodeIds'] = [nid for nid in ch.get('nodeIds', []) if nid in nodes_by_id]
            for nid in ch.get('nodeIds', []):
                if nid in nodes_by_id:
                    nodes_by_id[nid]['chapterId'] = ch.get('id')
    if base.get('bookDossier'):
        dataset['bookDossier'] = base['bookDossier']

    return dataset

def main():
    if len(sys.argv) < 3:
        print("Usage: python parse_ledger.py <plot_ledger.md> <output.json>")
        sys.exit(1)

    ledger_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2])

    if not ledger_path.exists():
        print(f"❌ Error: Ledger file not found: {ledger_path}")
        sys.exit(1)

    with open(ledger_path, 'r', encoding='utf-8') as f:
        md_text = f.read()

    dataset = parse_plot_ledger_markdown(md_text)

    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(dataset, f, ensure_ascii=False, indent=2)

    print(f"✅ Successfully parsed {ledger_path} into {out_path}")
    print(f"   Nodes: {len(dataset['nodes'])}, Characters: {len(dataset['characters'])}, Eras: {len(dataset['eras'])}")

if __name__ == '__main__':
    main()
