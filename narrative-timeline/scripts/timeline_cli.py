#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Timeline Scaffolding & Management CLI (SOP V3.0)
Unified command-line interface for creating, editing, validating, and building
narrative multi-track timeline visualization projects.
"""

import sys
import json
import argparse
from pathlib import Path

# Local module imports
from validate_timeline import validate_dataset, validate_file
from build_timeline import build_timeline_html
from parse_ledger import parse_plot_ledger_markdown

SCRIPT_DIR = Path(__file__).resolve().parent

def cmd_init(args):
    """Scaffolds a new narrative timeline project with template files."""
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    title = args.title or "故事多线时间轴"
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
        "id": args.id or "story_timeline",
        "title": title,
        "subtitle": args.subtitle or "竖向多轨交叉叙事图鉴",
        "topologyType": topology,
        "defaultChronology": "fabula",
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

> 本文档由 SOP V3.0 脚手架自动生成。用于在生成可视化时间轴前沉淀客观事实与时序。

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
### 纪元 I：初章纪元（对应原著范围：Ch.01 - Ch.05）
* **[Beat 01]**
  * **叙事序 (`syuzhetOrder`)**：1 | **故事客观序 (`fabulaOrder`)**：1
  * **时间刻度**：第 1 章
  * **核心动作与不可逆转折**：主角因冲突踏上旅程，旧生活格局彻底打破
  * **价值负荷转换**：`+ ➔ -`
  * **涉及人物 ID**：`[char_protagonist]`
  * **视觉信物**：🗝️ 初始信物
  * **原著金句**：“一切伟大事物的开端，往往都裹挟在看似微不足道的偶然之中。”
  * **因果钩子**：触发后续主线任务
  * **LOD**：1
"""
    with open(ledger_file, "w", encoding="utf-8") as f:
        f.write(ledger_template)

    print(f"✨ Successfully initialized project at: {out_dir}")
    print(f"   📄 Structured JSON:    {data_file}")
    print(f"   📝 Markdown Ledger:    {ledger_file}")
    print(f"\nNext Steps:")
    print(f"   1. Edit {ledger_file.name} or {data_file.name}")
    print(f"   2. Validate: python scripts/timeline_cli.py validate --data {data_file}")
    print(f"   3. Compile:  python scripts/timeline_cli.py build --data {data_file} --output {out_dir}/timeline.html")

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

    new_era = {
        "roman": args.roman or "Ⅰ",
        "name": args.name,
        "sub": args.sub or ""
    }
    data.setdefault("eras", []).append(new_era)
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Added era: {new_era['roman']} {new_era['name']}")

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

    # Add or update
    existing = [i for i, n in enumerate(data.get("nodes", [])) if n["id"] == args.id]
    if existing:
        data["nodes"][existing[0]] = new_node
        print(f"Updated node '{args.id}': {args.title}")
    else:
        data.setdefault("nodes", []).append(new_node)
        print(f"Added node '{args.id}': {args.title}")

    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def cmd_import_ledger(args):
    """Parses plot_ledger.md and outputs dataset JSON."""
    ledger_path = Path(args.ledger)
    out_path = Path(args.out)

    with open(ledger_path, "r", encoding="utf-8") as f:
        content = f.read()

    dataset = parse_plot_ledger_markdown(content)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(dataset, f, ensure_ascii=False, indent=2)

    print(f"✅ Successfully converted ledger '{ledger_path}' to JSON '{out_path}'!")
    print(f"   Parsed {len(dataset['nodes'])} nodes, {len(dataset['characters'])} characters, {len(dataset['eras'])} eras.")

def cmd_validate(args):
    """Validates dataset JSON against SOP V3.0."""
    is_valid, errors, warnings = validate_file(args.data)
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
        print("✅ Validation PASSED! Dataset is fully compliant with SOP V3.0.")

def cmd_build(args):
    """Compiles dataset JSON into standalone HTML."""
    build_timeline_html(args.data, args.output, args.template, args.skip_validation)

def main():
    parser = argparse.ArgumentParser(description="Narrative Timeline Scaffolding & Builder CLI (SOP V3.0)")
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # init
    p_init = subparsers.add_parser("init", help="Initialize a new timeline project directory with templates")
    p_init.add_argument("--out-dir", "-o", default="./my_timeline", help="Target output directory")
    p_init.add_argument("--title", "-t", default="新故事时间轴", help="Title of the work")
    p_init.add_argument("--subtitle", "-s", default="", help="Subtitle")
    p_init.add_argument("--id", default="story_01", help="Unique project id")
    p_init.add_argument("--topology", choices=["dual-helix", "orthogonal", "git-polyphony", "layered-spacetime"], default="orthogonal", help="Narrative topology model")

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
    p_era.add_argument("--sub", default="", help="Sub caption / chapter range")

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
    p_node.add_argument("--spawn-track", type=int, default=None, help="Track ID to spawn at this node")
    p_node.add_argument("--spawn-from", type=int, default=None, help="Mother track ID for spawn")
    p_node.add_argument("--spawn-label", default="分支诞生", help="Label for spawned branch")
    p_node.add_argument("--merge-track", type=int, default=None, help="Track ID to merge at this node")
    p_node.add_argument("--merge-into", type=int, default=None, help="Target track ID for merge")
    p_node.add_argument("--merge-label", default="并轨合流", help="Label for merged branch")
    p_node.add_argument("--terminate-track", type=int, default=None, help="Track ID to terminate at this node")
    p_node.add_argument("--terminate-label", default="支线覆灭", help="Label for terminated branch")

    # import-ledger
    p_imp = subparsers.add_parser("import-ledger", help="Import a markdown plot_ledger.md and compile to JSON")
    p_imp.add_argument("--ledger", "-l", required=True, help="Path to plot_ledger.md")
    p_imp.add_argument("--out", "-o", required=True, help="Output story JSON path")

    # validate
    p_val = subparsers.add_parser("validate", help="Validate a story JSON dataset against SOP V3.0")
    p_val.add_argument("--data", "-d", required=True, help="Path to story JSON")

    # build
    p_bld = subparsers.add_parser("build", help="Build standalone HTML visualization application")
    p_bld.add_argument("--data", "-d", required=True, help="Path to story JSON")
    p_bld.add_argument("--output", "-o", required=True, help="Path to output HTML file")
    p_bld.add_argument("--template", "-t", default=None, help="Custom template HTML path")
    p_bld.add_argument("--skip-validation", action="store_true", help="Skip schema validation")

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
        "import-ledger": cmd_import_ledger,
        "validate": cmd_validate,
        "build": cmd_build
    }

    cmds[args.command](args)

if __name__ == "__main__":
    main()
