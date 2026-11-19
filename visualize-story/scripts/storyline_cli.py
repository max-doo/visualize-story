#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Storyline Scaffolding & Management CLI (SOP V3.1)
Unified command-line interface for creating, editing, validating, and building
narrative multi-track storyline visualization projects (with Chapter Companion & Panoptic Dossier).
"""

import sys
import json
import argparse
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

# Local module imports
from validate_storyline import validate_dataset, validate_file
from build_storyline import build_storyline_html
from parse_ledger import parse_plot_ledger_markdown
from background_presets import DEFAULT_BACKGROUND_PRESET, VALID_BACKGROUND_PRESETS

SCRIPT_DIR = Path(__file__).resolve().parent

def cmd_init(args):
    """Scaffolds a new narrative storyline project with template files."""
    story_id = args.id or "story_01"
    target_dir = args.out_dir or f"./storylines/{story_id}"
    out_dir = Path(target_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    title = args.title or "故事多线图鉴"
    topology = args.topology or "orthogonal"

    # Default tracks based on topology
    if topology == 'dual-helix':
        tracks = [
            {"id": 0, "name": "外在行动推进", "icon": "🏃", "color": "#e5a93c", "badge": "bg-amber-500/15 text-amber-300 border-amber-500/35"},
            {"id": 1, "name": "内在信念救赎", "icon": "🕊️", "color": "#a78bfa", "badge": "bg-violet-500/15 text-violet-300 border-violet-500/35"}
        ]
    elif topology == 'git-polyphony':
        tracks = [
            {"id": 0, "name": "主势力A线", "icon": "👑", "color": "#ef4444", "badge": "bg-red-500/15 text-red-300 border-red-500/35"},
            {"id": 1, "name": "独立军B线", "icon": "⚔️", "color": "#38bdf8", "badge": "bg-sky-500/15 text-sky-300 border-sky-500/35"},
            {"id": 2, "name": "守望者C线", "icon": "🛡️", "color": "#10b981", "badge": "bg-emerald-500/15 text-emerald-300 border-emerald-500/35"},
            {"id": 3, "name": "海外流亡D线", "icon": "🐉", "color": "#f59e0b", "badge": "bg-amber-500/15 text-amber-300 border-amber-500/35"},
            {"id": 4, "name": "暗谋密网E线", "icon": "🕷️", "color": "#a855f7", "badge": "bg-purple-500/15 text-purple-300 border-purple-500/35"}
        ]
    elif topology == 'layered-spacetime':
        tracks = [
            {"id": 0, "name": "第一时空 (过去)", "icon": "🕰️", "color": "#f59e0b", "badge": "bg-amber-500/15 text-amber-300 border-amber-500/35"},
            {"id": 1, "name": "第二时空 (转折)", "icon": "⚡", "color": "#ef4444", "badge": "bg-red-500/15 text-red-300 border-red-500/35"},
            {"id": 2, "name": "第三时空 (当下)", "icon": "🔍", "color": "#38bdf8", "badge": "bg-sky-500/15 text-sky-300 border-sky-500/35"}
        ]
    else:  # orthogonal default
        tracks = [
            {"id": 0, "name": "宏观环境史诗", "icon": "🏛️", "color": "#e5a93c", "badge": "bg-amber-500/15 text-amber-300 border-amber-500/35"},
            {"id": 1, "name": "核心因果宿命", "icon": "📜", "color": "#a78bfa", "badge": "bg-violet-500/15 text-violet-300 border-violet-500/35"},
            {"id": 2, "name": "对抗博弈战争", "icon": "⚔️", "color": "#ef4444", "badge": "bg-red-500/15 text-red-300 border-red-500/35"},
            {"id": 3, "name": "微观人性孤独", "icon": "🌹", "color": "#10b981", "badge": "bg-emerald-500/15 text-emerald-300 border-emerald-500/35"}
        ]

    dataset = {
        "id": args.id or "story_storyline",
        "title": title,
        "subtitle": args.subtitle or "竖向多轨交叉叙事图鉴",
        "topologyType": topology,
        "defaultChronology": "fabula",
        "background": {"preset": getattr(args, "background", None) or DEFAULT_BACKGROUND_PRESET},
        "tracks": tracks,
        "eras": [
            {"roman": "Ⅰ", "name": "初章纪元", "sub": "幕起篇"},
            {"roman": "Ⅱ", "name": "中坚博弈", "sub": "高潮篇"},
            {"roman": "Ⅲ", "name": "终局回响", "sub": "收官篇"}
        ],
        "nodes": [
            {
                "id": "n1",
                "fabulaOrder": 1,
                "syuzhetOrder": 1,
                "eraIndex": 0,
                "timeLabel": "第 1 章",
                "lod": 1,
                "hostTrack": 0,
                "tracks": [0, 1],
                "shortTitle": "故事开篇与宿命交织",
                "title": f"《{title}》序幕：重大契机与因果初显",
                "valueCharge": "+ ➔ -",
                "totem": "🗝️ 初始信物",
                "summary": "初始世界平衡被打破，核心人物登上历史舞台，埋下贯穿全剧的关键因果伏笔。",
                "quote": "“一切伟大事物的开端，往往都裹挟在看似微不足道的偶然之中。”",
                "characters": ["char_protagonist"]
            }
        ],
        "characters": {
            "char_protagonist": {
                "id": "char_protagonist",
                "name": "主角姓名",
                "en": "Protagonist",
                "faction": "核心阵营",
                "arc": "懵懂探索 (+) ➔ 历经磨难 (--) ➔ 觉醒重生 (++)",
                "totem": "🗝️ 核心象征",
                "tags": ["核心主角", "破局之匙"],
                "quote": "“我所坚守的，决不因风雨而动摇。”",
                "bio": "故事的主要视角人物，承担最核心的因果选择与价值转换。",
                "relations": []
            }
        }
    }

    # Write story_data.json
    data_file = out_dir / "story_data.json"
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(dataset, f, ensure_ascii=False, indent=2)

    # Write plot_ledger.md template
    ledger_file = out_dir / "plot_ledger.md"
    ledger_template = f"""# 《{title}》中间态结构化剧情账本 (Canonical Plot Ledger)

> 本文档由 SOP V3.1 脚手架自动生成。用于在生成可视化时间轴前沉淀客观事实与时序。
> **拓扑判定**：{topology}

## 0. 叙事轨道设定 (Tracks)
| 轨道ID | 轨道名称 | 图标 | 主题色彩HEX | 叙事维度说明 |
| :--- | :--- | :--- | :--- | :--- |
"""
    for t in tracks:
        ledger_template += f"| {t['id']} | {t['name']} | {t['icon']} | {t['color']} | {t['name']}相关剧情 |\n"

    ledger_template += f"""
## 1. 全局人物与信物对齐注册表 (Entity Registry)
| 唯一ID (`char_id`) | 标准名称 | 常见别名/称号 | 所属阵营/代际 | 核心信物 (`Totem`) | 弧光起点 ➔ 弧光终点 | 生平定位与因果作用 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `char_protagonist` | 主角姓名 | 称号/外号 | 核心阵营 | 🗝️ 初始信物 | 懵懂 (+) ➔ 觉醒 (++) | 故事核心视角与破局者。 |

## 2. 按篇章/纪元划分的核事件流水账 (Chronological & Narrative Beat Sheet)
### 纪元 Ⅰ：初章纪元（对应原著范围：Ch.01 - Ch.05）
> **分卷梗概**：本卷 200~300 字中观流变梗概，写清起承转合与阵营消长。
* **[Beat 01]**
  * **叙事序 (`syuzhetOrder`)**：1 | **故事客观序 (`fabulaOrder`)**：1
  * **时间刻度**：第 1 章
  * **核心动作与不可逆转折**：主角因冲突踏上旅程，旧生活格局彻底打破
  * **价值负荷转换**：`+ ➔ -`
  * **涉及人物 ID**：`[char_protagonist]`
  * **视觉信物**：🗝️ 初始信物
  * **原著金句**：“一切伟大事物的开端，往往都裹挟在看似微不足道的偶然之中。”
  * **因果钩子**：setup `hk_ch01_01` 主角踏上旅程时埋下的首个悬念
  * **LOD**：1
"""
    with open(ledger_file, "w", encoding="utf-8") as f:
        f.write(ledger_template)

    print(f"✨ Successfully initialized project at: {out_dir}")
    print(f"   📄 Structured JSON:    {data_file}")
    print(f"   📝 Markdown Ledger:    {ledger_file}")
    cli_path = SCRIPT_DIR / "storyline_cli.py"
    print(f"\nNext Steps:")
    print(f"   1. Edit {ledger_file.name} or {data_file.name}")
    print(f'   2. Validate: python "{cli_path}" validate --strict --data "{data_file}"')
    print(f'   3. Compile:  python "{cli_path}" build --strict --data "{data_file}" --output "{out_dir}/{story_id}_storyline.html"')
    print(f"      (Compiling will automatically synchronize the dashboard at storylines/index.html)")

def cmd_add_track(args):
    """Adds a new track to dataset JSON."""
    data_path = Path(args.data)
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    new_track = {
        "id": args.id,
        "name": args.name,
        "icon": args.icon or "📌",
        "color": args.color or "#e5a93c",
        "badge": f"bg-amber-500/15 text-amber-300 border-amber-500/35"
    }
    # Update or append
    existing = [i for i, t in enumerate(data.get("tracks", [])) if t["id"] == args.id]
    if existing:
        data["tracks"][existing[0]] = new_track
        print(f"Updated track {args.id}: {args.name}")
    else:
        data.setdefault("tracks", []).append(new_track)
        print(f"Added track {args.id}: {args.name}")

    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def cmd_add_era(args):
    """Adds an era to dataset JSON."""
    data_path = Path(args.data)
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    roman = args.roman or "Ⅰ"
    eras = data.setdefault("eras", [])
    existing = [i for i, era in enumerate(eras) if era.get("roman") == roman]
    if existing:
        era = eras[existing[0]]
        era["name"] = args.name
        if args.sub is not None:
            era["sub"] = args.sub
        if getattr(args, "synopsis", None):
            era["synopsis"] = args.synopsis
        print(f"Updated era: {roman} {era['name']}")
    else:
        new_era = {
            "roman": roman,
            "name": args.name,
            "sub": args.sub or ""
        }
        if getattr(args, "synopsis", None):
            new_era["synopsis"] = args.synopsis
        eras.append(new_era)
        print(f"Added era: {new_era['roman']} {new_era['name']}")
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def cmd_add_character(args):
    """Adds or updates a character in dataset JSON."""
    data_path = Path(args.data)
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    cid = args.id
    tags = [t.strip() for t in args.tags.split(",")] if args.tags else []
    rels = [r.strip() for r in args.relations.split(",")] if args.relations else []

    new_char = {
        "id": cid,
        "name": args.name,
        "en": args.en or "",
        "faction": args.faction or "主要阵营",
        "arc": args.arc or "起点 (+) ➔ 终点 (++)",
        "totem": args.totem or "象征信物",
        "tags": tags or [args.faction or "主要人物"],
        "quote": args.quote or "",
        "bio": args.bio or f"{args.name}生平简介。",
        "relations": rels
    }

    data.setdefault("characters", {})[cid] = new_char
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Saved character '{cid}': {args.name}")

def cmd_add_node(args):
    """Adds a node to dataset JSON."""
    data_path = Path(args.data)
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    tracks = [int(t.strip()) for t in args.tracks.split(",")]
    chars = [c.strip() for c in args.characters.split(",")] if args.characters else []

    # Strict capsule short title: 6-10 characters
    short_title = args.short_title
    if len(short_title) < 4:
        short_title = (short_title + "关键节点")[:8]

    new_node = {
        "id": args.id,
        "fabulaOrder": args.fabula,
        "syuzhetOrder": args.syuzhet,
        "eraIndex": args.era,
        "timeLabel": args.time_label,
        "lod": args.lod,
        "hostTrack": args.host_track,
        "tracks": tracks,
        "shortTitle": short_title,
        "title": args.title,
        "valueCharge": args.value_charge or "+ ➔ -",
        "totem": args.totem or "象征信物",
        "summary": args.summary,
        "quote": args.quote or "",
        "characters": chars
    }

    # Optional Git lifecycle
    if getattr(args, 'spawn_track', None) is not None:
        from_tr = getattr(args, 'spawn_from', None) if getattr(args, 'spawn_from', None) is not None else args.host_track
        lbl = getattr(args, 'spawn_label', '分支诞生') or '分支诞生'
        new_node['spawnTracks'] = [{'trackId': args.spawn_track, 'fromTrack': from_tr, 'label': lbl}]

    if getattr(args, 'merge_track', None) is not None:
        into_tr = getattr(args, 'merge_into', None) if getattr(args, 'merge_into', None) is not None else args.host_track
        lbl = getattr(args, 'merge_label', '并轨合流') or '并轨合流'
        new_node['mergeTracks'] = [{'trackId': args.merge_track, 'intoTrack': into_tr, 'label': lbl}]

    if getattr(args, 'terminate_track', None) is not None:
        lbl = getattr(args, 'terminate_label', '支线覆灭') or '支线覆灭'
        new_node['terminateTracks'] = [{'trackId': args.terminate_track, 'label': lbl}]

    # Chapter ID link & bidirectional sync (SOP V3.1)
    existing = [i for i, n in enumerate(data.get("nodes", [])) if n["id"] == args.id]
    existing_node = data["nodes"][existing[0]] if existing else {}
    target_cid = getattr(args, 'chapter_id', None) or existing_node.get("chapterId")
    if target_cid:
        new_node["chapterId"] = target_cid
        for ch in data.get("chapters", []):
            if ch.get("id") == target_cid:
                if args.id not in ch.setdefault("nodeIds", []):
                    ch["nodeIds"].append(args.id)
            elif ch.get("id") != target_cid and args.id in ch.get("nodeIds", []):
                ch["nodeIds"].remove(args.id)

    # Add or update
    if existing:
        data["nodes"][existing[0]] = new_node
        print(f"Updated node '{args.id}': {args.title}")
    else:
        data.setdefault("nodes", []).append(new_node)
        print(f"Added node '{args.id}': {args.title}")

    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def cmd_add_chapter(args):
    """Adds or updates a chapter in dataset JSON (SOP V3.1)."""
    data_path = Path(args.data)
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    cid = args.id
    chapters = data.setdefault("chapters", [])
    existing = [i for i, c in enumerate(chapters) if c.get("id") == cid]
    old = chapters[existing[0]] if existing else {}

    themes = old.get("activeThemes", []) if args.themes is None else [t.strip() for t in args.themes.split(",") if t.strip()]
    node_ids = old.get("nodeIds", []) if args.nodes is None else [n.strip() for n in args.nodes.split(",") if n.strip()]

    if args.time_span is None and args.spatial_anchor is None and args.focalization is None:
        chronotopes = old.get("chronotopes", [])
    else:
        old_chrono = old.get("chronotopes") or [{}]
        base_chrono = old_chrono[0]
        chronotopes = [{
            "timeSpan": base_chrono.get("timeSpan", "") if args.time_span is None else args.time_span,
            "spatialAnchor": base_chrono.get("spatialAnchor", "") if args.spatial_anchor is None else args.spatial_anchor,
            "focalization": base_chrono.get("focalization", "") if args.focalization is None else args.focalization
        }]

    existing_hooks = old.get("hooks", [])

    hooks = []
    if getattr(args, 'hooks', None):
        h_str = args.hooks.strip()
        if h_str.startswith("["):
            try:
                hooks = json.loads(h_str)
            except Exception:
                hooks = existing_hooks
        else:
            for item in h_str.split(","):
                parts = [p.strip() for p in item.split(":")]
                if len(parts) >= 2:
                    hk_dict = {
                        "hookId": parts[0],
                        "type": parts[1] if parts[1] in ("setup", "payoff") else "setup",
                        "description": parts[2] if len(parts) > 2 else "伏笔钩子"
                    }
                    if len(parts) > 3 and parts[3]:
                        hk_dict["relatedHookId"] = parts[3]
                    hooks.append(hk_dict)
    else:
        node_hooks = []
        for node in data.get("nodes", []):
            if node.get("id") in node_ids:
                node_hooks.extend(node.get("hooks") or [])
        hooks = node_hooks if args.nodes is not None else existing_hooks

    new_chapter = dict(old)
    new_chapter.update({
        "id": cid,
        "volumeOrAct": old.get("volumeOrAct", "") if args.volume is None else args.volume,
        "chapterIndex": args.index,
        "title": args.title,
        "chronotopes": chronotopes,
        "proseStory": args.prose,
        "valueChargeShift": old.get("valueChargeShift", "+ ➔ -") if args.value_shift is None else args.value_shift,
        "activeThemes": themes,
        "keyQuote": old.get("keyQuote", "") if args.quote is None else args.quote,
        "hooks": hooks,
        "nodeIds": node_ids
    })

    if existing:
        if args.nodes is not None:
            removed_nodes = set(old.get("nodeIds", [])) - set(node_ids)
            for node in data.get("nodes", []):
                if node.get("id") in removed_nodes and node.get("chapterId") == cid:
                    del node["chapterId"]
        chapters[existing[0]] = new_chapter
        print(f"Updated chapter '{cid}': {args.title}")
    else:
        chapters.append(new_chapter)
        print(f"Added chapter '{cid}': {args.title}")

    # Sync node.chapterId for referenced nodes
    for nid in node_ids:
        for node in data.get("nodes", []):
            if node.get("id") == nid:
                node["chapterId"] = cid

    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def cmd_set_dossier(args):
    """Sets or updates whole-book interpretation dossier in dataset JSON (SOP V3.1)."""
    data_path = Path(args.data)
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if args.from_json:
        with open(args.from_json, "r", encoding="utf-8") as jf:
            dossier_data = json.load(jf)
        data["bookDossier"] = dossier_data
        print(f"Loaded book dossier from {args.from_json}")
    else:
        dossier = data.setdefault("bookDossier", {})
        if args.controlling_idea:
            dossier.setdefault("controllingIdea", {})["statement"] = args.controlling_idea
        if args.core_value:
            dossier.setdefault("controllingIdea", {})["coreValue"] = args.core_value
        if args.cause_mechanism:
            dossier.setdefault("controllingIdea", {})["causeMechanism"] = args.cause_mechanism
        if args.master_synopsis:
            dossier["masterSynopsis"] = args.master_synopsis
        print("Updated book dossier fields.")

    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def cmd_import_ledger(args):
    """Parses plot_ledger.md and outputs dataset JSON."""
    ledger_path = Path(args.ledger)
    out_path = Path(args.out)

    with open(ledger_path, "r", encoding="utf-8") as f:
        content = f.read()

    base = None
    if out_path.exists():
        try:
            with open(out_path, "r", encoding="utf-8") as f:
                base = json.load(f)
        except (json.JSONDecodeError, OSError) as exc:
            print(f"⚠️  Existing dataset not reused ({exc}); importing as a new project.")

    dataset = parse_plot_ledger_markdown(content, base=base, topology_override=getattr(args, 'topology', None))
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(dataset, f, ensure_ascii=False, indent=2)

    print(f"✅ Successfully converted ledger '{ledger_path}' to JSON '{out_path}'!")
    print(f"   Parsed {len(dataset['nodes'])} nodes, {len(dataset['characters'])} characters, {len(dataset['eras'])} eras.")
    if base:
        kept = [k for k in ('id', 'topologyType', 'subtitle', 'background', 'chapters', 'bookDossier') if k in dataset]
        print(f"   Preserved from existing dataset: {', '.join(kept)}")

def cmd_validate(args):
    """Validates dataset JSON against SOP V3.1."""
    is_valid, errors, warnings = validate_file(args.data, strict=args.strict)
    if warnings:
        print(f"⚠️  {len(warnings)} Warnings:")
        for w in warnings:
            print(f"  - {w}")
    if not is_valid:
        print(f"\n❌ Validation FAILED ({len(errors)} errors):")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    else:
        print("✅ Validation PASSED! Dataset is fully compliant with SOP V3.1.")

def cmd_build(args):
    """Compiles dataset JSON into standalone HTML."""
    try:
        build_storyline_html(
            args.data,
            output_path=args.output,
            template_path=args.template,
            skip_validation=args.skip_validation,
            story_name=getattr(args, 'story_name', None),
            update_dashboard_flag=not getattr(args, 'no_dashboard', False),
            strict=getattr(args, 'strict', False),
            background_preset=getattr(args, 'background', None),
        )
    except (ValueError, FileNotFoundError) as exc:
        print(f"❌ Build failed: {exc}")
        sys.exit(1)

def cmd_dashboard(args):
    """Generates or updates the homepage dashboard for storylines."""
    from build_dashboard import update_dashboard
    storylines_dir = Path(args.dir).resolve()
    out_file = Path(args.output).resolve() if args.output else storylines_dir / "index.html"
    update_dashboard(storylines_dir, out_file)

def main():
    parser = argparse.ArgumentParser(description="Narrative Storyline Scaffolding & Builder CLI (SOP V3.1)")
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # init
    p_init = subparsers.add_parser("init", help="Initialize a new storyline project directory with templates")
    p_init.add_argument("--out-dir", "-o", default=None, help="Target output directory (default: ./storylines/<id>)")
    p_init.add_argument("--title", "-t", default="新故事图鉴", help="Title of the work")
    p_init.add_argument("--subtitle", "-s", default="", help="Subtitle")
    p_init.add_argument("--id", default="story_01", help="Unique project id")
    p_init.add_argument("--topology", choices=["dual-helix", "orthogonal", "git-polyphony", "layered-spacetime"], default="orthogonal", help="Narrative topology model")
    p_init.add_argument("--background", choices=VALID_BACKGROUND_PRESETS, default=DEFAULT_BACKGROUND_PRESET, help="Page background preset")

    # add-track
    p_track = subparsers.add_parser("add-track", help="Add or update a track in story dataset")
    p_track.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_track.add_argument("--id", type=int, required=True, help="Track ID integer")
    p_track.add_argument("--name", "-n", required=True, help="Track name (4-6 chars)")
    p_track.add_argument("--icon", default="📌", help="Track emoji icon")
    p_track.add_argument("--color", default="#e5a93c", help="Track HEX color")

    # add-era
    p_era = subparsers.add_parser("add-era", help="Add an era to story dataset")
    p_era.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_era.add_argument("--roman", required=True, help="Roman numeral (Ⅰ, Ⅱ, Ⅲ...)")
    p_era.add_argument("--name", "-n", required=True, help="Era name")
    p_era.add_argument("--sub", default=None, help="Sub caption / chapter range (omit to keep existing)")
    p_era.add_argument("--synopsis", default=None, help="200~300 character volume synopsis for Summary LOD 2")

    # add-character
    p_char = subparsers.add_parser("add-character", help="Add or update a character in story dataset")
    p_char.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_char.add_argument("--id", required=True, help="Unique char_id")
    p_char.add_argument("--name", "-n", required=True, help="Standard character name")
    p_char.add_argument("--en", default="", help="Original or alias name")
    p_char.add_argument("--faction", default="主要阵营", help="Faction or role")
    p_char.add_argument("--arc", default="", help="McKee character arc formula")
    p_char.add_argument("--totem", default="", help="Symbolic totem")
    p_char.add_argument("--tags", default="", help="Comma-separated destiny tags")
    p_char.add_argument("--quote", default="", help="Classic verbatim quote")
    p_char.add_argument("--bio", default="", help="Biographical narrative role")
    p_char.add_argument("--relations", default="", help="Comma-separated related char IDs")

    # add-node
    p_node = subparsers.add_parser("add-node", help="Add or update a narrative beat node in story dataset")
    p_node.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_node.add_argument("--id", required=True, help="Node ID (e.g. n1)")
    p_node.add_argument("--fabula", type=int, required=True, help="Objective physical story order")
    p_node.add_argument("--syuzhet", type=int, required=True, help="Narrative presentation order")
    p_node.add_argument("--era", type=int, required=True, help="Era index (0-based)")
    p_node.add_argument("--time-label", required=True, help="Time label (e.g. Ch.01, 1997年秋)")
    p_node.add_argument("--lod", type=int, choices=[1, 2, 3], default=2, help="LOD level (1=Act Climax, 2=Kernel, 3=Satellite)")
    p_node.add_argument("--host-track", type=int, required=True, help="Host track ID")
    p_node.add_argument("--tracks", required=True, help="Comma-separated participating track IDs (e.g. 0,1)")
    p_node.add_argument("--short-title", required=True, help="Capsule short title (strictly 6-10 chars)")
    p_node.add_argument("--title", required=True, help="Full title")
    p_node.add_argument("--value-charge", default="+ ➔ -", help="Value charge polarity change")
    p_node.add_argument("--totem", default="", help="Totem or MacGuffin")
    p_node.add_argument("--summary", required=True, help="Detailed causal summary")
    p_node.add_argument("--quote", default="", help="Verbatim quote")
    p_node.add_argument("--characters", default="", help="Comma-separated character IDs")
    p_node.add_argument("--chapter-id", default=None, help="Associated NarrativeChapter ID (SOP V3.1)")
    p_node.add_argument("--spawn-track", type=int, default=None, help="Track ID to spawn at this node")
    p_node.add_argument("--spawn-from", type=int, default=None, help="Mother track ID for spawn")
    p_node.add_argument("--spawn-label", default="分支诞生", help="Label for spawned branch")
    p_node.add_argument("--merge-track", type=int, default=None, help="Track ID to merge at this node")
    p_node.add_argument("--merge-into", type=int, default=None, help="Target track ID for merge")
    p_node.add_argument("--merge-label", default="并轨合流", help="Label for merged branch")
    p_node.add_argument("--terminate-track", type=int, default=None, help="Track ID to terminate at this node")
    p_node.add_argument("--terminate-label", default="支线覆灭", help="Label for terminated branch")

    # add-chapter (SOP V3.1)
    p_chap = subparsers.add_parser("add-chapter", help="Add or update a narrative chapter in story dataset (SOP V3.1)")
    p_chap.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_chap.add_argument("--id", required=True, help="Unique chapter ID (e.g. ch_01)")
    p_chap.add_argument("--index", type=int, required=True, help="1-based chapter sequence index")
    p_chap.add_argument("--title", required=True, help="Chapter title")
    p_chap.add_argument("--prose", required=True, help="Continuous narrative micro-prose (200~350 words)")
    p_chap.add_argument("--value-shift", default=None, help="Value charge polarity change (omit to keep existing)")
    p_chap.add_argument("--volume", default=None, help="Volume or Act name (omit to keep existing)")
    p_chap.add_argument("--themes", default=None, help="Comma-separated active theme IDs (omit to keep existing)")
    p_chap.add_argument("--nodes", default=None, help="Comma-separated linked node IDs (omit to keep existing)")
    p_chap.add_argument("--time-span", default=None, help="Chronotope time span (omit to keep existing)")
    p_chap.add_argument("--spatial-anchor", default=None, help="Chronotope spatial anchor (omit to keep existing)")
    p_chap.add_argument("--focalization", default=None, help="Chronotope focalization (omit to keep existing)")
    p_chap.add_argument("--quote", default=None, help="Signature quote (omit to keep existing)")
    p_chap.add_argument("--hooks", default=None, help="JSON array string of hooks or comma-separated hook descriptors")

    # set-dossier (SOP V3.1)
    p_dos = subparsers.add_parser("set-dossier", help="Set whole-book interpretation dossier (SOP V3.1)")
    p_dos.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_dos.add_argument("--from-json", default=None, help="Path to JSON file containing BookInterpretationDossier")
    p_dos.add_argument("--controlling-idea", default=None, help="Controlling idea statement")
    p_dos.add_argument("--core-value", default=None, help="Core value pair (e.g. '自由意志 vs 体制异化')")
    p_dos.add_argument("--cause-mechanism", default=None, help="Decisive driving cause mechanism")
    p_dos.add_argument("--master-synopsis", default=None, help="500-word master synopsis for Summary LOD 1")

    # import-ledger
    p_imp = subparsers.add_parser("import-ledger", help="Import a markdown plot_ledger.md and compile to JSON")
    p_imp.add_argument("--ledger", "-l", required=True, help="Path to plot_ledger.md")
    p_imp.add_argument("--out", "-o", required=True, help="Output story JSON path")
    p_imp.add_argument("--topology", choices=["dual-helix", "orthogonal", "git-polyphony", "layered-spacetime"], default=None, help="Override topologyType parsed from the ledger")

    # validate
    p_val = subparsers.add_parser("validate", help="Validate a story JSON dataset against SOP V3.1")
    p_val.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_val.add_argument("--strict", action="store_true", help="Enforce strict SOP V3.1 presence of chapters and bookDossier")

    # build
    p_bld = subparsers.add_parser("build", help="Build standalone HTML visualization application")
    p_bld.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_bld.add_argument("--output", "-o", default=None, help="Path to output HTML file or directory (default: storylines/<storyname>/<storyname>_storyline.html)")
    p_bld.add_argument("--story-name", default=None, help="Prefix name for <storyname>_storyline.html")
    p_bld.add_argument("--template", "-t", default=None, help="Custom template HTML path")
    p_bld.add_argument("--skip-validation", action="store_true", help="Skip schema validation")
    p_bld.add_argument("--strict", action="store_true", help="Enforce strict SOP V3.1 presence of chapters and bookDossier")
    p_bld.add_argument("--no-dashboard", action="store_true", help="Skip auto-updating storylines/index.html dashboard")
    p_bld.add_argument("--background", choices=VALID_BACKGROUND_PRESETS, default=None, help="Override the story background preset")

    # dashboard
    p_dash = subparsers.add_parser("dashboard", help="Generate or refresh storylines homepage dashboard (index.html)")
    p_dash.add_argument("--dir", "-d", default="./storylines", help="Path to unified storylines root directory (default: ./storylines)")
    p_dash.add_argument("--output", "-o", default=None, help="Optional output dashboard index.html path")
    p_dash.add_argument("--watch", "-w", action="store_true", help="Watch mode: continuously recompile dashboard on file changes")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    cmds = {
        "init": cmd_init,
        "add-track": cmd_add_track,
        "add-era": cmd_add_era,
        "add-character": cmd_add_character,
        "add-node": cmd_add_node,
        "add-chapter": cmd_add_chapter,
        "set-dossier": cmd_set_dossier,
        "import-ledger": cmd_import_ledger,
        "validate": cmd_validate,
        "build": cmd_build,
        "dashboard": cmd_dashboard
    }

    cmds[args.command](args)

if __name__ == "__main__":
    main()
