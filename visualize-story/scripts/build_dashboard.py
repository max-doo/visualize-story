#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Narrative Storylines Dashboard Builder (SOP V3.1)
Compiles a luxury, minimalist, high-density dashboard (storylines/index.html)
in the unified Cosmic Obsidian aesthetic with dynamic stardust particles,
2x2 balanced symmetrical gallery layout, totemic visual motifs, and rich
lighting hierarchy — free of clutter and preachy text.
"""

import os
import sys
import json
import argparse
import re
import tempfile
from pathlib import Path
from datetime import datetime
from build_storyline import TRACK_ICON_KEYS

ASSET_DIR = Path(__file__).resolve().parent.parent / "assets"

EMOJI_PATTERN = re.compile(
    '[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uE000-\uF8FF]\uFE0F?'
)


def strip_decorative_symbols(value):
    """Remove emoji and decorative arrow glyphs from strings recursively."""
    if isinstance(value, str):
        cleaned = EMOJI_PATTERN.sub('', value)
        cleaned = re.sub(r'\s*[\u2190-\u21FF\u2794-\u27BF]+\s*', ' -> ', cleaned)
        return re.sub(r'\s{2,}', ' ', cleaned).strip()
    if isinstance(value, list):
        return [strip_decorative_symbols(item) for item in value]
    if isinstance(value, dict):
        return {key: strip_decorative_symbols(item) for key, item in value.items()}
    return value

# Topology configuration dictionary
TOPOLOGY_META = {
    "git-polyphony": {
        "name": "复调群像分流",
        "badge": "border-red-500/25 text-red-300 bg-red-500/10",
        "color": "#ef4444",
        "lightColor": "#f87171",
        "desc": "多方博弈 · 支线生灭 · 复杂复调拓扑",
        "totem": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
            <ellipse cx="20" cy="20" rx="16" ry="6" stroke="#ef4444" stroke-width="1.2" transform="rotate(-30 20 20)"/>
            <ellipse cx="20" cy="20" rx="16" ry="6" stroke="#f87171" stroke-width="1.2" transform="rotate(30 20 20)"/>
            <circle cx="20" cy="20" r="2.8" fill="#ef4444"/>
            <circle cx="9" cy="15" r="1.5" fill="#f87171"/>
            <circle cx="31" cy="25" r="1.5" fill="#f87171"/>
        </svg>"""
    },
    "orthogonal": {
        "name": "正交主副线",
        "badge": "border-amber-500/25 text-amber-300 bg-amber-500/10",
        "color": "#f59e0b",
        "lightColor": "#fbbf24",
        "desc": "宏微观交织 · 史诗命运 · 因果正交拓扑",
        "totem": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
            <circle cx="20" cy="20" r="16" stroke="#f59e0b" stroke-width="1.2" stroke-dasharray="3 3"/>
            <circle cx="20" cy="20" r="11" stroke="#fbbf24" stroke-width="1"/>
            <path d="M20 5V35M5 20H35" stroke="#f59e0b" stroke-width="0.8" stroke-opacity="0.6"/>
            <circle cx="20" cy="20" r="2.5" fill="#fbbf24"/>
        </svg>"""
    },
    "dual-helix": {
        "name": "双螺旋交互",
        "badge": "border-violet-500/25 text-violet-300 bg-violet-500/10",
        "color": "#a855f7",
        "lightColor": "#c084fc",
        "desc": "内外双线 · 价值转折 · 螺旋交织拓扑",
        "totem": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
            <path d="M7 7V33M13 7V33M20 7V33M27 7V33M33 7V33" stroke="#a855f7" stroke-width="1" stroke-opacity="0.5"/>
            <path d="M10 24C14 18 19 15 24 12C28 9 32 10 35 9" stroke="#c084fc" stroke-width="1.5" stroke-linecap="round"/>
            <path d="M24 12L27 17M30 10L32 14" stroke="#c084fc" stroke-width="1.2"/>
            <circle cx="35" cy="9" r="2" fill="#c084fc"/>
        </svg>"""
    },
    "layered-spacetime": {
        "name": "多层时空交错",
        "badge": "border-sky-500/25 text-sky-300 bg-sky-500/10",
        "color": "#38bdf8",
        "lightColor": "#7dd3fc",
        "desc": "年代跨度 · 悬念解谜 · 跨时空交叠拓扑",
        "totem": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
            <rect x="7" y="9" width="26" height="5" rx="1.5" stroke="#38bdf8" stroke-width="1.2"/>
            <rect x="7" y="18" width="26" height="5" rx="1.5" stroke="#7dd3fc" stroke-width="1.2"/>
            <rect x="7" y="27" width="26" height="5" rx="1.5" stroke="#38bdf8" stroke-width="1.2"/>
            <path d="M12 5V35M28 5V35" stroke="#38bdf8" stroke-width="0.8" stroke-dasharray="2 2"/>
            <circle cx="20" cy="20.5" r="1.8" fill="#7dd3fc"/>
        </svg>"""
    }
}

DEFAULT_TOPOLOGY = {
    "name": "多轨交叉故事线",
    "badge": "border-amber-500/25 text-amber-300 bg-amber-500/10",
    "color": "#f59e0b",
    "lightColor": "#fbbf24",
    "desc": "多轨交叉叙事图鉴",
    "totem": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
        <circle cx="20" cy="20" r="15" stroke="#f59e0b" stroke-width="1.2"/>
        <path d="M20 7V33M7 20H33" stroke="#fbbf24" stroke-width="0.8"/>
        <circle cx="20" cy="20" r="3" fill="#f59e0b"/>
    </svg>"""
}

def scan_stories(storylines_dir, link_overrides=None):
    """
    Scans subdirectories in storylines_dir to collect story metadata.
    """
    storylines_path = Path(storylines_dir).resolve()
    if not storylines_path.exists():
        return []

    link_overrides = link_overrides or {}
    stories = []
    
    # Check all subdirectories
    for item in sorted(storylines_path.iterdir()):
        if not item.is_dir() or item.name.startswith(('.', '__')):
            continue

        data_file = item / "story_data.json"
        if not data_file.exists():
            continue

        try:
            with open(data_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            for track in data.get("tracks", []):
                if isinstance(track, dict):
                    icon = str(track.get("icon") or "").strip()
                    if icon in TRACK_ICON_KEYS:
                        track["icon"] = TRACK_ICON_KEYS[icon]
            data = strip_decorative_symbols(data)
        except Exception as e:
            print(f"Warning: Failed to parse {data_file}: {e}", file=sys.stderr)
            continue

        folder_name = item.name
        story_id = data.get("id", folder_name)
        title = data.get("title", folder_name)
        subtitle = data.get("subtitle", "")
        topo_type = data.get("topologyType", "orthogonal")
        topo_info = TOPOLOGY_META.get(topo_type, DEFAULT_TOPOLOGY)

        # Locate compiled storyline HTML
        storyline_file = None
        candidates = [
            item / f"{folder_name}_storyline.html",
            item / f"{story_id}_storyline.html",
            item / "storyline.html"
        ]
        for c in candidates:
            if c.exists():
                storyline_file = c
                break

        if not storyline_file:
            htmls = list(item.glob("*_storyline.html"))
            if htmls:
                storyline_file = htmls[0]
            else:
                htmls_all = [
                    path
                    for path in sorted(item.glob("*.html"))
                    if not path.name.endswith("_genealogy.html")
                    and not path.name.startswith("index")
                ]
                if htmls_all:
                    storyline_file = htmls_all[0]

        override = link_overrides.get(folder_name) or {}
        rel_link = override.get("relativeLink") or (
            f"{folder_name}/{storyline_file.name}" if storyline_file else None
        )

        # Locate compiled genealogy workbench (dual-wing build)
        genealogy_file = None
        genealogy_candidates = [
            item / f"{folder_name}_genealogy.html",
            item / f"{story_id}_genealogy.html",
        ]
        for c in genealogy_candidates:
            if c.exists():
                genealogy_file = c
                break
        if not genealogy_file:
            htmls = sorted(item.glob("*_genealogy.html"))
            if htmls:
                genealogy_file = htmls[0]
        genealogy_link = override.get("genealogyLink") or (
            f"{folder_name}/{genealogy_file.name}" if genealogy_file else None
        )
        genealogy_meta = {}
        genealogy_namespace = data.get("genealogy") or {}
        if genealogy_namespace:
            bands = (
                genealogy_namespace.get("bands")
                or genealogy_namespace.get("generations")
                or []
            )
            relations = genealogy_namespace.get("unions") or {}
            ui_labels = genealogy_namespace.get("uiLabels") or {}
            genealogy_meta = {
                "mode": genealogy_namespace.get("mode") or "kinship",
                "bands": len(bands),
                "generations": len(bands),
                "characters": len(genealogy_namespace.get("characterOverrides", {})),
                "relations": len(relations),
                "unions": len(relations),
                "metanarrativeEdges": len(genealogy_namespace.get("metanarrativeEdges", [])),
                "label": ui_labels.get("navLabel") or (
                    "关系图谱"
                    if (genealogy_namespace.get("mode") or "kinship") == "network"
                    else "关系谱系"
                ),
                "cta": ui_labels.get("dashboardCta") or (
                    "图谱"
                    if (genealogy_namespace.get("mode") or "kinship") == "network"
                    else "谱系"
                ),
                "entryTitle": ui_labels.get("entryTitle") or "打开人物关系图谱",
            }

        # Dossier & Controlling Idea
        dossier = data.get("bookDossier", {}) or {}
        controlling_idea = dossier.get("controllingIdea", {}) or {}
        ci_statement = controlling_idea.get("statement", "")
        ci_core_value = controlling_idea.get("coreValue", "")
        ci_mechanism = controlling_idea.get("causeMechanism", "")
        master_synopsis = dossier.get("masterSynopsis", "")

        # Sample Quote / Summary
        sample_quote = ""
        if data.get("chapters"):
            for ch in data["chapters"]:
                if ch.get("keyQuote"):
                    sample_quote = ch["keyQuote"]
                    break
        if not sample_quote and data.get("nodes"):
            for n in data["nodes"]:
                if n.get("quote"):
                    sample_quote = n["quote"]
                    break

        eras = data.get("eras", [])
        tracks = data.get("tracks", [])

        # Characters summary (top 8)
        chars_dict = data.get("characters", {}) or {}
        characters = []
        for cid, cinfo in list(chars_dict.items())[:8]:
            characters.append({
                "id": cid,
                "name": cinfo.get("name", cid),
                "faction": cinfo.get("faction", ""),
                "totem": cinfo.get("totem", ""),
                "arc": cinfo.get("arc", ""),
                "quote": cinfo.get("quote", ""),
                "tags": cinfo.get("tags", [])
            })

        story_meta = {
            "id": story_id,
            "folder": folder_name,
            "title": title,
            "subtitle": subtitle,
            "topologyType": topo_type,
            "topologyName": topo_info["name"],
            "topologyBadge": topo_info["badge"],
            "topologyColor": topo_info["color"],
            "topologyLightColor": topo_info["lightColor"],
            "topologyDesc": topo_info["desc"],
            "totemSvg": data.get("totemSvg") or topo_info["totem"],
            "themeColor": data.get("themeColor") or topo_info["color"],
            "relativeLink": rel_link,
            "htmlFile": override.get("htmlFile") or (
                storyline_file.name if storyline_file else f"{folder_name}_storyline.html"
            ),
            "genealogyLink": genealogy_link,
            "genealogyFile": override.get("genealogyFile") or (
                genealogy_file.name if genealogy_file else None
            ),
            "genealogy": genealogy_meta,
            "genealogyLabel": genealogy_meta.get("label") or "关系谱系",
            "genealogyCta": genealogy_meta.get("cta") or "谱系",
            "genealogyTitle": genealogy_meta.get("entryTitle") or "打开人物关系图谱",
            "controllingIdea": {
                "statement": ci_statement,
                "coreValue": ci_core_value,
                "causeMechanism": ci_mechanism
            },
            "masterSynopsis": master_synopsis,
            "sampleQuote": sample_quote,
            "eras": [{"roman": e.get("roman", ""), "name": e.get("name", ""), "sub": e.get("sub", "")} for e in eras],
            "tracks": [{"id": t.get("id", i), "name": t.get("name", f"Track {i}"), "color": t.get("color", "#d4a853"), "icon": t.get("icon", "map-pin")} for i, t in enumerate(tracks)],
            "characters": characters,
            "nodeCount": len(data.get("nodes", [])),
            "chapterCount": len(data.get("chapters", []))
        }
        stories.append(story_meta)

    # Sort stably (Hundred Years -> Three Body -> Long Season -> Shawshank or by id)
    preferred_order = ["hundred_years_solitude", "three_body_epic", "long_season", "shawshank"]
    def sort_key(s):
        if s["id"] in preferred_order:
            return preferred_order.index(s["id"])
        return 999
    stories.sort(key=sort_key)

    return stories

def generate_dashboard_html(stories):
    """
    Generates luxury, minimalist, high-density dashboard HTML adhering strictly to Cosmic Obsidian tokens.
    """
    stories_json = json.dumps(stories, ensure_ascii=False, indent=2)
    total_stories = len(stories)
    offline_tailwind_css = (ASSET_DIR / "tailwind.offline.css").read_text(encoding="utf-8")
    offline_tailwind_css = re.sub(
        r"/\*! tailwindcss[^*]*\*/",
        "",
        offline_tailwind_css,
        count=1,
    )

    html = f"""<!DOCTYPE html>
<html lang="zh-CN" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>故事线</title>
  
  <!-- Build-time Tailwind CSS; no runtime CDN or remote fonts. -->
  <style id="tailwind-offline">{offline_tailwind_css}</style>

  <style>
    /* Custom Luxury Gold & Obsidian Scrollbars */
    ::-webkit-scrollbar {{ width: 5px; height: 5px; }}
    ::-webkit-scrollbar-track {{ background: #07080e; }}
    ::-webkit-scrollbar-thumb {{ background: rgba(212, 168, 83, 0.25); border-radius: 3px; }}
    ::-webkit-scrollbar-thumb:hover {{ background: rgba(212, 168, 83, 0.5); }}

    /* Cosmic Atmosphere Background (Identical to Storyline luxury edition) */
    body {{
      background-color: #07080e;
      background-image: 
        radial-gradient(circle at 18% 22%, rgba(212, 168, 83, 0.08) 0%, transparent 45%),
        radial-gradient(circle at 82% 62%, rgba(167, 139, 250, 0.07) 0%, transparent 50%),
        radial-gradient(circle at 50% 92%, rgba(52, 211, 153, 0.05) 0%, transparent 60%),
        radial-gradient(ellipse at 50% 0%, rgba(16, 22, 38, 0.95) 0%, #06070b 100%);
      background-attachment: fixed;
    }}

    /* Celestial Planet Arc */
    .planet-arc {{
      position: fixed;
      top: -160px;
      left: -120px;
      width: 520px;
      height: 520px;
      border-radius: 9999px;
      border: 1px solid rgba(255, 255, 255, 0.035);
      box-shadow: inset 0 0 70px rgba(167, 139, 250, 0.03), 0 0 90px rgba(56, 189, 248, 0.02);
      pointer-events: none;
      z-index: 0;
    }}

    /* Stardust Particle Canvas */
    #stardust-canvas {{
      position: fixed;
      inset: 0;
      width: 100vw;
      height: 100vh;
      pointer-events: none;
      z-index: 0;
    }}

    /* Scenery Fog Flow */
    .macondo-scenery-layer {{
      position: fixed;
      bottom: 0;
      left: 0;
      width: 100vw;
      height: 220px;
      pointer-events: none;
      z-index: 0;
      overflow: hidden;
    }}
    .mountain-fog-flow {{
      position: absolute;
      bottom: 0;
      left: 0;
      width: 200%;
      height: 160px;
      background: linear-gradient(90deg, 
        transparent 0%, 
        rgba(26, 35, 52, 0.25) 25%, 
        rgba(212, 168, 83, 0.05) 50%, 
        rgba(26, 35, 52, 0.25) 75%, 
        transparent 100%);
      filter: blur(35px);
      animation: fogDrift 45s linear infinite;
    }}
    @keyframes fogDrift {{
      0% {{ transform: translateX(0); }}
      100% {{ transform: translateX(-50%); }}
    }}

    /* Rich, Multi-layered Glassmorphism Card */
    .story-card {{
      background: linear-gradient(155deg, rgba(22, 29, 44, 0.85) 0%, rgba(11, 15, 25, 0.92) 100%);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(255, 255, 255, 0.09);
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.08);
      transition: all 0.32s cubic-bezier(0.16, 1, 0.3, 1);
      position: relative;
      overflow: hidden;
    }}
    .story-card:hover {{
      transform: translateY(-4px);
      border-color: var(--hover-border, rgba(212, 168, 83, 0.45));
      box-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.65), 0 0 30px -5px var(--hover-glow, rgba(212, 168, 83, 0.25));
    }}

    /* Spotlight Glow */
    .spotlight-card::before {{
      content: '';
      position: absolute;
      inset: -1px;
      background: radial-gradient(350px circle at var(--mouse-x, -999px) var(--mouse-y, -999px), rgba(255, 255, 255, 0.12), transparent 45%);
      pointer-events: none;
      z-index: 10;
      opacity: 0;
      transition: opacity 0.3s;
    }}
    .spotlight-card:hover::before {{
      opacity: 1;
    }}
  </style>
</head>

<body class="text-slate-300 font-sans min-h-screen antialiased selection:bg-amber-500/30 selection:text-amber-200 relative overflow-x-hidden">

  <!-- ==================== FIXED BACKGROUND ==================== -->
  <div class="planet-arc"></div>
  <canvas id="stardust-canvas"></canvas>
  <div class="macondo-scenery-layer">
    <div class="mountain-fog-flow"></div>
  </div>

  <!-- ==================== HEADER (Clean & Minimal with Bespoke Logo) ==================== -->
  <header class="relative z-20 border-b border-white/[0.06] bg-obsidian-deep/75 backdrop-blur-md">
    <div class="max-w-6xl mx-auto px-6 h-14 flex items-center justify-between">
      
      <!-- Bespoke Storyline Pure Vector SVG Logo -->
      <a href="#" class="flex items-center space-x-2.5 group">
        <div class="w-7 h-7 rounded-lg bg-amber-500/10 border border-amber-500/25 flex items-center justify-center text-amber-400 group-hover:border-amber-500/50 group-hover:bg-amber-500/20 transition-all shadow-inner">
          <!-- True 3D Dual-Track Mobius Loop (Bespoke Handcrafted SVG) -->
          <svg class="w-4 h-4" viewBox="0 0 32 32" fill="none">
            <!-- Primary Track Passing Under (Deep Amber Gold) -->
            <path d="M16 16C12.2 11.2 8.5 7 4.8 7C1.8 7 0.5 10.2 0.5 16C0.5 21.8 1.8 25 4.8 25C8.5 25 12.2 20.8 16 16" stroke="#d97706" stroke-width="2.2" stroke-linecap="round"/>
            <!-- Overpass Mask with Depth Gap -->
            <path d="M16 16C19.8 11.2 23.5 7 27.2 7C30.2 7 31.5 10.2 31.5 16C31.5 21.8 30.2 25 27.2 25C23.5 25 19.8 20.8 16 16" stroke="#07080e" stroke-width="4.6" stroke-linecap="round"/>
            <!-- Primary Track Passing Over (Bright Amber Gold) -->
            <path d="M16 16C19.8 11.2 23.5 7 27.2 7C30.2 7 31.5 10.2 31.5 16C31.5 21.8 30.2 25 27.2 25C23.5 25 19.8 20.8 16 16" stroke="#fbbf24" stroke-width="2.2" stroke-linecap="round"/>
            <!-- Secondary Parallel Worldline (Parchment Gold Under) -->
            <path d="M16 16C13 12.5 10 9.5 6.5 9.5C4 9.5 2.5 11.5 2.5 16C2.5 20.5 4 22.5 6.5 22.5C10 22.5 13 19.5 16 16" stroke="#f5ede2" stroke-width="1.1" stroke-opacity="0.75" stroke-linecap="round"/>
            <!-- Secondary Parallel Worldline Overpass with Depth Gap -->
            <path d="M16 16C19 12.5 22 9.5 25.5 9.5C28 9.5 29.5 11.5 29.5 16C29.5 20.5 28 22.5 25.5 22.5C22 22.5 19 19.5 16 16" stroke="#07080e" stroke-width="3.2" stroke-linecap="round"/>
            <path d="M16 16C19 12.5 22 9.5 25.5 9.5C28 9.5 29.5 11.5 29.5 16C29.5 20.5 28 22.5 25.5 22.5C22 22.5 19 19.5 16 16" stroke="#f5ede2" stroke-width="1.1" stroke-opacity="0.75" stroke-linecap="round"/>
            <!-- Chrono Turning Node -->
            <circle cx="16" cy="16" r="1.6" fill="#fbbf24"/>
          </svg>
        </div>
        <span class="font-serif font-bold text-parchment text-sm tracking-wide group-hover:text-amber-200 transition-colors">故事线</span>
      </a>

      <!-- Right: Story Count & Actions -->
      <div class="flex items-center space-x-3 text-xs text-slate-400 font-serif">
        <span id="story-count">{total_stories} 篇故事</span>
        <button onclick="syncLocalDirectory()" class="p-1 text-slate-400 hover:text-amber-300 transition-colors" title="重新扫描">
          <svg class="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/>
          </svg>
        </button>
      </div>
    </div>
  </header>

  <!-- ==================== MAIN CONTENT ==================== -->
  <main class="relative z-10 max-w-6xl mx-auto px-6 py-7 space-y-6">
    
    <!-- Controls Bar: Topology Tabs & Search (Clean & Minimal) -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      <!-- Topology Filter Buttons -->
      <div class="flex items-center flex-wrap gap-1.5" id="topology-filters">
        <button data-topo="all" onclick="setTopologyFilter('all')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-amber-500/20 text-amber-200 border border-amber-500/40">
          全部
        </button>
        <button data-topo="orthogonal" onclick="setTopologyFilter('orthogonal')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-white/[0.03] hover:bg-white/[0.07] text-slate-400 hover:text-slate-200 border border-white/[0.06]">
          <span class="w-1.5 h-1.5 rounded-full bg-amber-400 inline-block mr-1.5"></span>
          <span>正交主副线</span>
        </button>
        <button data-topo="git-polyphony" onclick="setTopologyFilter('git-polyphony')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-white/[0.03] hover:bg-white/[0.07] text-slate-400 hover:text-slate-200 border border-white/[0.06]">
          <span class="w-1.5 h-1.5 rounded-full bg-red-400 inline-block mr-1.5"></span>
          <span>复调群像分流</span>
        </button>
        <button data-topo="layered-spacetime" onclick="setTopologyFilter('layered-spacetime')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-white/[0.03] hover:bg-white/[0.07] text-slate-400 hover:text-slate-200 border border-white/[0.06]">
          <span class="w-1.5 h-1.5 rounded-full bg-sky-400 inline-block mr-1.5"></span>
          <span>多层时空交错</span>
        </button>
        <button data-topo="dual-helix" onclick="setTopologyFilter('dual-helix')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-white/[0.03] hover:bg-white/[0.07] text-slate-400 hover:text-slate-200 border border-white/[0.06]">
          <span class="w-1.5 h-1.5 rounded-full bg-violet-400 inline-block mr-1.5"></span>
          <span>双螺旋交互</span>
        </button>
      </div>

      <!-- Search Input -->
      <div class="relative w-full sm:w-64">
        <input 
          type="text" 
          id="search-input" 
          placeholder="搜索作品、人物、母题..." 
          oninput="handleSearch(this.value)"
          class="w-full bg-white/[0.03] border border-white/[0.08] hover:border-white/20 focus:border-amber-500/50 rounded-lg pl-8 pr-7 py-1.5 text-xs text-parchment placeholder-slate-500 focus:outline-none transition-colors"
        />
        <svg class="w-3.5 h-3.5 text-slate-500 absolute left-2.5 top-2 pointer-events-none" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
        </svg>
        <button id="clear-search" onclick="clearSearch()" class="hidden absolute right-2.5 top-2 text-slate-500 hover:text-slate-300 text-xs">
          <svg class="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
          </svg>
        </button>
      </div>
    </div>

    <!-- ==================== RICH 2x2 CARDS GRID ==================== -->
    <div id="stories-grid" class="grid grid-cols-1 md:grid-cols-2 gap-6 pt-1">
      <!-- Rendered via JS -->
    </div>

    <!-- Empty State -->
    <div id="empty-state" class="hidden text-center py-16 text-slate-500 text-xs font-serif">
      未找到匹配的故事线
    </div>

  </main>

  <!-- ==================== STORY DETAIL DRAWER ==================== -->
  <div id="detail-drawer" class="fixed inset-0 z-50 pointer-events-none opacity-0 transition-opacity duration-200 flex justify-end">
    <div class="absolute inset-0 bg-black/60 backdrop-blur-sm" onclick="closeDetailDrawer()"></div>
    <div class="relative z-10 w-full max-w-md h-full bg-[#0d121c] border-l border-white/10 p-6 sm:p-7 overflow-y-auto translate-x-full transition-transform duration-200 flex flex-col justify-between">
      <div class="space-y-5">
        <div class="flex items-start justify-between border-b border-white/[0.08] pb-3">
          <div>
            <h2 id="drawer-title" class="font-serif text-xl font-bold text-parchment"></h2>
            <p id="drawer-author" class="text-xs text-slate-400 font-serif mt-0.5"></p>
          </div>
          <button onclick="closeDetailDrawer()" class="text-slate-400 hover:text-white p-1">
            <svg class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="space-y-1.5">
          <div class="text-[11px] text-slate-400 font-mono">核心控制思想</div>
          <p id="drawer-ci" class="text-xs text-slate-200 font-serif italic leading-relaxed"></p>
        </div>

        <div class="space-y-2">
          <div class="text-[11px] text-slate-400 font-mono">大幕纪元</div>
          <div id="drawer-eras" class="grid grid-cols-2 gap-2"></div>
        </div>

        <div class="space-y-2">
          <div class="text-[11px] text-slate-400 font-mono">主要人物</div>
          <div id="drawer-characters" class="space-y-1.5"></div>
        </div>
      </div>

      <div class="pt-5 border-t border-white/[0.08]">
        <a id="drawer-link" href="#" class="w-full py-2.5 rounded-lg bg-amber-500 hover:bg-amber-400 text-obsidian-deep font-bold text-xs flex items-center justify-center gap-1.5 transition-colors">
          <span>进入完整故事线</span>
          <svg class="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/>
          </svg>
        </a>
      </div>
    </div>
  </div>

  <!-- ==================== JAVASCRIPT ==================== -->
  <script>
    let stories = {stories_json};
    let currentTopology = 'all';
    let searchQuery = '';

    window.addEventListener('DOMContentLoaded', () => {{
      initStardustCanvas();
      renderStories();
    }});

    // Helper: Hex to RGBA
    function hexToRgba(hex, alpha) {{
      let c = hex.replace('#', '');
      if (c.length === 3) c = c.split('').map(x => x + x).join('');
      const num = parseInt(c, 16);
      return `rgba(${{(num >> 16) & 255}}, ${{(num >> 8) & 255}}, ${{num & 255}}, ${{alpha}})`;
    }}

    function setTopologyFilter(topo) {{
      currentTopology = topo;
      document.querySelectorAll('.topo-btn').forEach(btn => {{
        if (btn.getAttribute('data-topo') === topo) {{
          btn.className = 'topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-amber-500/20 text-amber-200 border border-amber-500/40';
        }} else {{
          btn.className = 'topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-white/[0.03] hover:bg-white/[0.07] text-slate-400 hover:text-slate-200 border border-white/[0.06]';
        }}
      }});
      renderStories();
    }}

    function handleSearch(val) {{
      searchQuery = val.trim().toLowerCase();
      document.getElementById('clear-search').classList.toggle('hidden', !searchQuery);
      renderStories();
    }}

    function clearSearch() {{
      document.getElementById('search-input').value = '';
      searchQuery = '';
      document.getElementById('clear-search').classList.add('hidden');
      renderStories();
    }}

    function renderStories() {{
      const grid = document.getElementById('stories-grid');
      const emptyState = document.getElementById('empty-state');
      const countEl = document.getElementById('story-count');

      let filtered = stories.filter(s => {{
        if (currentTopology !== 'all' && s.topologyType !== currentTopology) return false;
        if (searchQuery) {{
          const str = (s.title + ' ' + (s.subtitle || '') + ' ' + s.topologyName + ' ' + (s.sampleQuote || '') + ' ' + (s.characters || []).map(c => c.name).join(' ')).toLowerCase();
          if (!str.includes(searchQuery)) return false;
        }}
        return true;
      }});

      if (countEl) {{
        countEl.textContent = filtered.length + ' 篇故事';
      }}

      if (filtered.length === 0) {{
        grid.innerHTML = '';
        emptyState.classList.remove('hidden');
        return;
      }}
      emptyState.classList.add('hidden');

      grid.innerHTML = filtered.map((story, idx) => {{
        const primaryColor = story.themeColor || story.topologyColor || '#f59e0b';
        const lightColor = story.topologyLightColor || primaryColor;
        const borderHover = hexToRgba(primaryColor, 0.45);
        const borderGlow = hexToRgba(primaryColor, 0.28);
        const topGlowRgba = hexToRgba(primaryColor, 0.18);
        const archiveCode = `ARCHIVE // 0${{idx + 1}}`;

        // Format clean title
        let displayTitle = story.title;
        let displaySub = story.subtitle || '';
        if (story.id === 'three_body_epic' || story.title.includes('全三部')) {{
          displayTitle = '《三体》全三部';
          displaySub = '刘慈欣 著 · 地球往事 · 黑暗森林 · 死神永生';
        }}

        // Clean quote or statement
        let quoteText = story.sampleQuote || (story.controllingIdea && story.controllingIdea.statement) || '时空流转，命运自成闭环。';

        // Track pills
        const trackPills = (story.tracks || []).slice(0, 4).map(t => `
          <span class="inline-flex items-center space-x-1.5 px-2 py-0.5 rounded text-[11px] font-sans border" style="border-color: ${{t.color}}35; background-color: ${{t.color}}15; color: ${{t.color}};">
            <span class="w-1.5 h-1.5 rounded-full shrink-0" style="background-color: ${{t.color}};"></span>
            <span class="truncate max-w-[120px]">${{t.name}}</span>
          </span>
        `).join('');

        // Character mini badges
        const charPills = (story.characters || []).slice(0, 4).map(c => `
          <div class="flex items-center justify-center w-6 h-6 rounded-full border border-white/10 bg-obsidian-deep/90 text-[10px] font-serif text-slate-300 font-medium" title="${{c.name}} (${{c.faction || ''}})">
            ${{c.name.charAt(0)}}
          </div>
        `).join('');

        const metaText = `${{story.nodeCount}} 节点 · ${{story.eras?.length || story.chapterCount || 0}} 纪元`;
        const genealogyCta = story.genealogyLink ? `
          <button
            onclick="event.stopPropagation(); navigateTo('${{story.genealogyLink}}')"
            class="inline-flex items-center space-x-1.5 px-3 py-1.5 rounded-xl text-xs font-serif border border-white/15 bg-white/5 text-slate-200 hover:bg-white/10 hover:border-white/25 transition-all"
            title="${{story.genealogyTitle || '打开人物关系图谱'}}"
          >
            <span>${{story.genealogyCta || '谱系'}}</span>
            <svg class="w-3.5 h-3.5 opacity-70" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8" d="M7 4v6a3 3 0 003 3h7M7 4H4m3 0h3m7 9v4m0 4h-3m3 0h3"/>
            </svg>
          </button>
        ` : '';
        const cardTarget = story.relativeLink || story.genealogyLink || '';
        const cardAction = cardTarget
          ? `onclick="navigateTo('${{cardTarget}}')"`
          : '';

        return `
          <article 
            ${{cardAction}}
            class="story-card spotlight-card rounded-2xl p-6 sm:p-7 flex flex-col justify-between ${{cardTarget ? 'cursor-pointer' : ''}} group" 
            style="--hover-border: ${{borderHover}}; --hover-glow: ${{borderGlow}};"
            onmousemove="handleCardMouseMove(event, this)"
          >
            <!-- Top Gradient Atmosphere Wash (Rich Cosmic Depth) -->
            <div class="absolute inset-x-0 top-0 h-36 pointer-events-none opacity-85" style="background: linear-gradient(180deg, ${{topGlowRgba}} 0%, transparent 100%);"></div>

            <div class="relative z-10 space-y-4">
              
              <!-- Card Top Meta Header: Code & Totem Motif -->
              <div class="flex items-start justify-between">
                <div>
                  <div class="flex items-center space-x-2">
                    <span class="font-mono text-[10px] tracking-widest text-slate-400 font-semibold uppercase">${{archiveCode}}</span>
                    <span class="text-slate-600">·</span>
                    <span class="inline-flex items-center space-x-1.5 px-2 py-0.5 rounded text-[10px] border font-medium" style="border-color: ${{primaryColor}}45; background-color: ${{primaryColor}}18; color: ${{lightColor}};">
                      <span class="w-1.5 h-1.5 rounded-full shrink-0" style="background-color: ${{primaryColor}};"></span>
                      <span>${{story.topologyName}}</span>
                    </span>
                  </div>
                  <div class="text-[11px] font-mono text-slate-400 mt-1">${{metaText}}</div>
                </div>

                <!-- Totem Visual Motif (Visual Anchor) -->
                <div class="shrink-0 p-2 rounded-xl bg-obsidian-deep/60 border border-white/10 backdrop-blur-sm group-hover:scale-105 transition-transform duration-300 shadow-inner">
                  ${{story.totemSvg}}
                </div>
              </div>

              <!-- Title & Subtitle -->
              <div>
                <h3 class="font-serif font-bold text-xl sm:text-2xl text-parchment group-hover:text-amber-200 transition-colors leading-snug">
                  ${{displayTitle}}
                </h3>
                <p class="text-xs text-slate-400 font-serif mt-1">
                  ${{displaySub}}
                </p>
              </div>

              <!-- Core Quote Block (Museum Plaque with Glass Backing) -->
              <div class="relative pl-3.5 py-1.5 border-l-2 bg-obsidian-deep/45 rounded-r-xl pr-3" style="border-color: ${{primaryColor}};">
                <p class="text-xs text-slate-300 font-serif italic leading-relaxed line-clamp-2">
                  ${{quoteText}}
                </p>
              </div>

              <!-- Tracks -->
              <div class="pt-1 flex flex-wrap items-center gap-1.5">
                ${{trackPills}}
              </div>

            </div>

            <!-- Bottom Interaction Bar: Characters & High-Contrast Capsule CTA -->
            <div class="relative z-10 mt-6 pt-4 border-t border-white/[0.08] flex items-center justify-between gap-3">
              
              <!-- Left: Characters & Quick Detail -->
              <div class="flex items-center space-x-2">
                <div class="flex -space-x-1.5">
                  ${{charPills}}
                </div>
                <button 
                  onclick="event.stopPropagation(); openDetailDrawer('${{story.id}}')" 
                  class="text-[11px] text-slate-400 hover:text-amber-300 transition-colors px-1.5 py-0.5 rounded hover:bg-white/5 flex shrink-0 items-center gap-0.5 ml-1 whitespace-nowrap"
                  title="查看详情"
                >
                  <span>详情</span>
                  <svg class="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                  </svg>
                </button>
              </div>

              <!-- Right: Dual-wing CTAs -->
              <div class="flex items-center gap-2 shrink-0">
                ${{genealogyCta}}
                <span 
                  class="inline-flex items-center space-x-2 px-3.5 py-1.5 rounded-xl text-xs font-bold text-obsidian-deep transition-all shadow-md group-hover:shadow-lg group-hover:scale-[1.02]" 
                  style="background-color: ${{lightColor}};"
                >
                  <span>故事线</span>
                  <svg class="w-3.5 h-3.5 transition-transform group-hover:translate-x-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M14 5l7 7m0 0l-7 7m7-7H3"/>
                  </svg>
                </span>
              </div>

            </div>

          </article>
        `;
      }}).join('');
    }}

    function handleCardMouseMove(e, card) {{
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      card.style.setProperty('--mouse-x', `${{x}}px`);
      card.style.setProperty('--mouse-y', `${{y}}px`);
    }}

    function navigateTo(url) {{
        if (url && url !== '#' && url !== 'undefined' && url !== 'null') window.location.href = url;
    }}

    // Detail Drawer
    function openDetailDrawer(storyId) {{
      const story = stories.find(s => s.id === storyId);
      if (!story) return;

      document.getElementById('drawer-title').textContent = story.title;
      document.getElementById('drawer-author').textContent = (story.subtitle || '') + ' · ' + story.topologyName;
      document.getElementById('drawer-ci').textContent = (story.controllingIdea && story.controllingIdea.statement) || story.sampleQuote;

      const erasContainer = document.getElementById('drawer-eras');
      erasContainer.innerHTML = (story.eras || []).map(e => `
        <div class="p-2 rounded bg-white/[0.03] border border-white/[0.05]">
          <div class="text-[10px] text-amber-400/80 font-mono">${{e.roman || ''}}</div>
          <div class="text-xs font-serif text-slate-200 truncate">${{e.name}}</div>
        </div>
      `).join('');

      const charsContainer = document.getElementById('drawer-characters');
      charsContainer.innerHTML = (story.characters || []).slice(0, 4).map(c => `
        <div class="p-2 rounded bg-white/[0.03] border border-white/[0.05] flex items-center justify-between text-xs">
          <span class="font-serif text-slate-200">${{c.name}}</span>
          <span class="text-[11px] text-slate-400 font-serif">${{c.faction || ''}}</span>
        </div>
      `).join('');

      document.getElementById('drawer-link').href = story.relativeLink || story.genealogyLink || '#';

      const drawer = document.getElementById('detail-drawer');
      drawer.classList.remove('pointer-events-none', 'opacity-0');
      drawer.children[1].classList.remove('translate-x-full');
    }}

    function closeDetailDrawer() {{
      const drawer = document.getElementById('detail-drawer');
      drawer.classList.add('opacity-0');
      drawer.children[1].classList.add('translate-x-full');
      setTimeout(() => drawer.classList.add('pointer-events-none'), 200);
    }}

    // Stardust Canvas
    function initStardustCanvas() {{
      const canvas = document.getElementById('stardust-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');

      let width = canvas.width = window.innerWidth;
      let height = canvas.height = window.innerHeight;

      window.addEventListener('resize', () => {{
        width = canvas.width = window.innerWidth;
        height = canvas.height = window.innerHeight;
      }});

      const particles = [];
      const count = 70;

      for (let i = 0; i < count; i++) {{
        particles.push({{
          x: Math.random() * width,
          y: Math.random() * height,
          radius: Math.random() * 1.3 + 0.3,
          alpha: Math.random() * 0.65 + 0.15,
          speedY: -(Math.random() * 0.16 + 0.04),
          speedX: (Math.random() - 0.5) * 0.08,
          color: Math.random() > 0.4 ? 'rgba(212, 168, 83, ' : 'rgba(167, 139, 250, '
        }});
      }}

      function animate() {{
        ctx.clearRect(0, 0, width, height);
        for (let p of particles) {{
          p.y += p.speedY;
          p.x += p.speedX;
          if (p.y < 0) p.y = height;
          if (p.x < 0) p.x = width;
          if (p.x > width) p.x = 0;

          ctx.beginPath();
          ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
          ctx.fillStyle = p.color + p.alpha + ')';
          ctx.fill();
        }}
        requestAnimationFrame(animate);
      }}
      animate();
    }}

    // Local Directory Rescan via File System API
    async function syncLocalDirectory() {{
      try {{
        if (!window.showDirectoryPicker) {{
          window.location.reload();
          return;
        }}
        const dirHandle = await window.showDirectoryPicker({{ mode: 'read' }});
        let count = 0;
        for await (const entry of dirHandle.values()) {{
          if (entry.kind === 'directory' && !entry.name.startsWith('.') && !entry.name.startsWith('__')) {{
            try {{
              const dataHandle = await entry.getFileHandle('story_data.json');
              const file = await dataHandle.getFile();
              const text = await file.text();
              const json = JSON.parse(text);

              const existingIdx = stories.findIndex(s => s.id === json.id || s.folder === entry.name);
              const newMeta = {{
                id: json.id || entry.name,
                folder: entry.name,
                title: json.title || entry.name,
                subtitle: json.subtitle || '',
                topologyType: json.topologyType || 'orthogonal',
                topologyName: json.topologyType === 'git-polyphony' ? '复调群像分流' :
                              json.topologyType === 'dual-helix' ? '双螺旋交互' :
                              json.topologyType === 'layered-spacetime' ? '多层时空交错' : '正交主副线',
                topologyColor: json.topologyType === 'git-polyphony' ? '#ef4444' :
                               json.topologyType === 'dual-helix' ? '#a855f7' :
                               json.topologyType === 'layered-spacetime' ? '#38bdf8' : '#f59e0b',
                topologyLightColor: json.topologyType === 'git-polyphony' ? '#f87171' :
                                    json.topologyType === 'dual-helix' ? '#c084fc' :
                                    json.topologyType === 'layered-spacetime' ? '#7dd3fc' : '#fbbf24',
                relativeLink: `${{entry.name}}/${{entry.name}}_storyline.html`,
                controllingIdea: {{
                  statement: json.bookDossier?.controllingIdea?.statement || '',
                  coreValue: json.bookDossier?.controllingIdea?.coreValue || '',
                  causeMechanism: json.bookDossier?.controllingIdea?.causeMechanism || ''
                }},
                masterSynopsis: json.bookDossier?.masterSynopsis || '',
                sampleQuote: json.nodes?.[0]?.quote || '',
                eras: json.eras || [],
                tracks: json.tracks || [],
                characters: Object.values(json.characters || {{}}).slice(0, 8),
                nodeCount: (json.nodes || []).length
              }};

              if (existingIdx >= 0) {{
                stories[existingIdx] = newMeta;
              }} else {{
                stories.push(newMeta);
              }}
              count++;
            }} catch (ignore) {{}}
          }}
        }}
        renderStories();
        if (count > 0) alert(`成功扫描并载入了 ${{count}} 篇故事线！`);
      }} catch (err) {{
        if (err.name !== 'AbortError') console.error(err);
      }}
    }}

    document.addEventListener('keydown', (e) => {{
      if (e.key === 'Escape') closeDetailDrawer();
    }});
  </script>
</body>
</html>
"""
    return html

def build_dashboard_payload(storylines_dir="./storylines", output_path=None, link_overrides=None):
    """Render the dashboard in memory without touching the storylines directory."""
    storylines_path = Path(storylines_dir).resolve()
    out_file = Path(output_path).resolve() if output_path else storylines_path / "index.html"
    stories = scan_stories(storylines_path, link_overrides=link_overrides)
    return {
        "root": storylines_path,
        "out_file": out_file,
        "html": generate_dashboard_html(stories),
        "manifest_file": storylines_path / "manifest.json",
        "manifest": json.dumps(stories, ensure_ascii=False, indent=2),
        "stories": stories,
    }


def update_dashboard(storylines_dir="./storylines", output_path=None, link_overrides=None):
    """
    Scans storylines_dir and compiles/writes clean index.html in storylines_dir.
    """
    payload = build_dashboard_payload(storylines_dir, output_path, link_overrides)
    storylines_path = payload["root"]
    out_file = payload["out_file"]
    stories = payload["stories"]

    from storyline_cli import _commit_staged_files

    staged = []
    try:
        for target, text in (
            (out_file, payload["html"]),
            (payload["manifest_file"], payload["manifest"]),
        ):
            target.parent.mkdir(parents=True, exist_ok=True)
            fd, name = tempfile.mkstemp(
                prefix=f".{target.name}.", suffix=".tmp", dir=str(target.parent)
            )
            os.close(fd)
            staged_path = Path(name)
            with open(staged_path, "w", encoding="utf-8") as handle:
                handle.write(text)
            staged.append((staged_path, target))
        _commit_staged_files(staged)
    finally:
        for staged_path, _ in staged:
            if staged_path.exists():
                try:
                    staged_path.unlink()
                except OSError:
                    pass

    print("Dashboard updated successfully!")
    print(f"   Dashboard File: {out_file}")
    print(f"   Stories Found:  {len(stories)}")
    for s in stories:
        print(f"     • [{s['topologyName']}] {s['title']} -> {s['relativeLink']}")
    return out_file

def main():
    parser = argparse.ArgumentParser(description="Compile clean storylines homepage dashboard (storylines/index.html).")
    parser.add_argument('--storylines-dir', '--dir', '-d', dest='storylines_dir', default="./storylines", help="Path to unified storylines root directory.")
    parser.add_argument('--output', '-o', default=None, help="Optional output index.html path.")

    args = parser.parse_args()
    try:
        update_dashboard(args.storylines_dir, args.output)
    except Exception as e:
        print(f"Failed to build dashboard: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
