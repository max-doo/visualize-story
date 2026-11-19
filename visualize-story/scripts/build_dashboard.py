#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Narrative Storylines Dashboard Builder (SOP V3.1)
Compiles a clean, minimalist, high-density dashboard (storylines/index.html)
in the unified obsidian-dark aesthetic, free of unnecessary clutter, stats noise,
and emoji icons (using clean SVG vectors and colored dots instead).
"""

import os
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime

# Topology configuration dictionary (Zero emojis)
TOPOLOGY_META = {
    "git-polyphony": {
        "name": "复调群像分流",
        "badge": "border-red-500/25 text-red-300 bg-red-500/10",
        "color": "#ef4444",
        "desc": "多方博弈 · 支线生灭 · 复杂复调拓扑"
    },
    "orthogonal": {
        "name": "正交主副线",
        "badge": "border-amber-500/25 text-amber-300 bg-amber-500/10",
        "color": "#e5a93c",
        "desc": "宏微观交织 · 史诗命运 · 因果正交拓扑"
    },
    "dual-helix": {
        "name": "双螺旋交互",
        "badge": "border-violet-500/25 text-violet-300 bg-violet-500/10",
        "color": "#a78bfa",
        "desc": "内外双线 · 救赎希望 · 价值转换拓扑"
    },
    "layered-spacetime": {
        "name": "多层时空交错",
        "badge": "border-sky-500/25 text-sky-300 bg-sky-500/10",
        "color": "#38bdf8",
        "desc": "年代跨度 · 悬念解谜 · 跨时空交叠拓扑"
    }
}

DEFAULT_TOPOLOGY = {
    "name": "多轨交叉故事线",
    "badge": "border-amber-500/25 text-amber-300 bg-amber-500/10",
    "color": "#e5a93c",
    "desc": "多轨交叉叙事图鉴"
}

def scan_stories(storylines_dir):
    """
    Scans subdirectories in storylines_dir to collect story metadata.
    """
    storylines_path = Path(storylines_dir).resolve()
    if not storylines_path.exists():
        return []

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
        except Exception as e:
            print(f"⚠️ Warning: Failed to parse {data_file}: {e}", file=sys.stderr)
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
                htmls_all = list(item.glob("*.html"))
                if htmls_all:
                    storyline_file = htmls_all[0]

        rel_link = f"{folder_name}/{storyline_file.name}" if storyline_file else None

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
            "topologyDesc": topo_info["desc"],
            "relativeLink": rel_link,
            "htmlFile": storyline_file.name if storyline_file else f"{folder_name}_storyline.html",
            "controllingIdea": {
                "statement": ci_statement,
                "coreValue": ci_core_value,
                "causeMechanism": ci_mechanism
            },
            "masterSynopsis": master_synopsis,
            "sampleQuote": sample_quote,
            "eras": [{"roman": e.get("roman", ""), "name": e.get("name", ""), "sub": e.get("sub", "")} for e in eras],
            "tracks": [{"id": t.get("id", i), "name": t.get("name", f"Track {i}"), "color": t.get("color", "#d4a853"), "icon": t.get("icon", "📌")} for i, t in enumerate(tracks)],
            "characters": characters,
            "nodeCount": len(data.get("nodes", [])),
            "chapterCount": len(data.get("chapters", []))
        }
        stories.append(story_meta)

    return stories

def generate_dashboard_html(stories):
    """
    Generates clean, aesthetic dashboard HTML adhering strictly to Obsidian Dark UI tokens.
    """
    stories_json = json.dumps(stories, ensure_ascii=False, indent=2)
    total_stories = len(stories)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>故事线图鉴</title>
  
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  
  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Noto+Sans+SC:wght@300;400;500;600&family=Noto+Serif+SC:wght@400;600;700;900&display=swap" rel="stylesheet">

  <script>
    tailwind.config = {{
      darkMode: 'class',
      theme: {{
        extend: {{
          fontFamily: {{
            serif: ['"Noto Serif SC"', 'Georgia', 'serif'],
            sans: ['"Noto Sans SC"', 'system-ui', 'sans-serif'],
            cinzel: ['"Cinzel"', 'serif']
          }},
          colors: {{
            obsidian: {{
              deep: '#07090e',
              bg: '#0a0d14',
              surface: '#0f1420',
              card: '#141a29',
              border: 'rgba(255, 255, 255, 0.07)'
            }},
            parchment: '#f5ede2',
            gold: {{
              glow: '#fbbf24',
              dim: '#d4a853'
            }}
          }}
        }}
      }}
    }};
  </script>

  <style>
    /* Custom Scrollbar */
    ::-webkit-scrollbar {{ width: 5px; height: 5px; }}
    ::-webkit-scrollbar-track {{ background: #07090e; }}
    ::-webkit-scrollbar-thumb {{ background: #1e293b; border-radius: 3px; }}
    ::-webkit-scrollbar-thumb:hover {{ background: #d4a853; }}

    /* Subtle grid backdrop */
    .bg-grid-pattern {{
      background-size: 40px 40px;
      background-image: 
        linear-gradient(to right, rgba(255, 255, 255, 0.015) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(255, 255, 255, 0.015) 1px, transparent 1px);
    }}
  </style>
</head>

<body class="bg-obsidian-deep text-slate-300 font-sans min-h-screen antialiased bg-grid-pattern selection:bg-amber-500/30 selection:text-amber-200">

  <!-- ==================== TOP NAVIGATION ==================== -->
  <header class="sticky top-0 z-40 bg-obsidian-deep/85 backdrop-blur-md border-b border-obsidian-border">
    <div class="max-w-7xl mx-auto px-6 sm:px-8 h-14 flex items-center justify-between">
      <!-- Brand Logo (Pure Vector SVG) -->
      <div class="flex items-center space-x-2.5">
        <div class="w-7 h-7 rounded-md bg-amber-500/10 border border-amber-500/30 flex items-center justify-center text-amber-400">
          <svg class="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>
          </svg>
        </div>
        <span class="font-serif font-bold text-parchment text-sm tracking-wide">故事线</span>
      </div>

      <!-- Right: Story Count & Rescan (Clean Vector SVG) -->
      <div class="flex items-center space-x-3">
        <span id="story-count-pill" class="text-xs text-slate-400 font-serif">{total_stories} 篇故事</span>
        <button onclick="syncLocalDirectory()" class="text-xs text-slate-400 hover:text-amber-300 px-2.5 py-1 rounded-md border border-obsidian-border hover:border-amber-500/30 transition-colors flex items-center gap-1.5" title="从本地目录直接同步刷新">
          <svg class="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/>
          </svg>
          <span>重新扫描</span>
        </button>
      </div>
    </div>
  </header>

  <!-- ==================== MAIN CONTENT ==================== -->
  <main class="max-w-7xl mx-auto px-6 sm:px-8 py-8 space-y-6">
    
    <!-- Clean Minimalist Header & Search -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-2 border-b border-obsidian-border/70">
      <div>
        <h1 class="font-serif text-2xl font-bold text-parchment tracking-tight">故事图谱总览</h1>
        <p class="text-xs text-slate-400 mt-1">点击卡片直达完整多轨交叉故事线</p>
      </div>

      <!-- Search Input (Clean Vector SVG) -->
      <div class="relative w-full sm:w-72">
        <input 
          type="text" 
          id="search-input" 
          placeholder="搜索作品、人物、母题..." 
          oninput="handleSearch(this.value)"
          class="w-full bg-obsidian-surface border border-obsidian-border hover:border-white/20 focus:border-amber-500/50 rounded-lg pl-8 pr-7 py-1.5 text-xs text-parchment placeholder-slate-500 focus:outline-none transition-colors"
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

    <!-- Filter Pills Toolbar (No Emojis) -->
    <div class="flex items-center justify-between gap-2">
      <!-- Topology Buttons -->
      <div class="flex items-center flex-wrap gap-1.5" id="topology-filters">
        <button data-topo="all" onclick="setTopologyFilter('all')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-amber-500/20 text-amber-200 border border-amber-500/40">
          全部
        </button>
        <button data-topo="git-polyphony" onclick="setTopologyFilter('git-polyphony')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-obsidian-surface hover:bg-slate-800 text-slate-400 hover:text-slate-200 border border-obsidian-border">
          <span class="w-1.5 h-1.5 rounded-full bg-red-400 inline-block mr-1.5"></span>
          <span>复调群像分流</span>
        </button>
        <button data-topo="orthogonal" onclick="setTopologyFilter('orthogonal')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-obsidian-surface hover:bg-slate-800 text-slate-400 hover:text-slate-200 border border-obsidian-border">
          <span class="w-1.5 h-1.5 rounded-full bg-amber-400 inline-block mr-1.5"></span>
          <span>正交主副线</span>
        </button>
        <button data-topo="dual-helix" onclick="setTopologyFilter('dual-helix')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-obsidian-surface hover:bg-slate-800 text-slate-400 hover:text-slate-200 border border-obsidian-border">
          <span class="w-1.5 h-1.5 rounded-full bg-violet-400 inline-block mr-1.5"></span>
          <span>双螺旋交互</span>
        </button>
        <button data-topo="layered-spacetime" onclick="setTopologyFilter('layered-spacetime')" class="topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-obsidian-surface hover:bg-slate-800 text-slate-400 hover:text-slate-200 border border-obsidian-border">
          <span class="w-1.5 h-1.5 rounded-full bg-sky-400 inline-block mr-1.5"></span>
          <span>多层时空交错</span>
        </button>
      </div>

      <!-- Sort Selection -->
      <select id="sort-select" onchange="handleSort(this.value)" class="bg-obsidian-surface border border-obsidian-border rounded-lg px-2.5 py-1 text-xs text-slate-400 focus:outline-none hover:text-slate-200">
        <option value="default">默认推荐</option>
        <option value="title-asc">作品名称 (A➔Z)</option>
      </select>
    </div>

    <!-- ==================== STORIES GRID ==================== -->
    <div id="stories-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-2 xl:grid-cols-3 gap-5">
      <!-- Rendered dynamically by JavaScript -->
    </div>

    <!-- Empty State (Vector SVG, No Emoji) -->
    <div id="empty-state" class="hidden py-16 text-center space-y-2.5 bg-obsidian-surface/30 rounded-xl border border-dashed border-obsidian-border">
      <svg class="w-8 h-8 text-slate-600 mx-auto" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4"/>
      </svg>
      <div class="text-xs text-slate-400 font-serif">未检索到匹配的故事图鉴</div>
      <button onclick="resetFilters()" class="text-xs text-amber-300 hover:underline">重置筛选</button>
    </div>

  </main>

  <!-- ==================== FOOTER ==================== -->
  <footer class="mt-20 border-t border-obsidian-border py-6 text-center text-[11px] text-slate-600 font-serif">
    叙事多轨交叉故事线图鉴 · Standalone Interactive Visualizations
  </footer>

  <!-- ==================== STORY DETAIL DRAWER ==================== -->
  <div id="detail-drawer-overlay" onclick="closeDetailDrawer()" class="fixed inset-0 z-50 bg-black/60 backdrop-blur-sm opacity-0 pointer-events-none transition-opacity duration-200"></div>
  
  <aside id="detail-drawer" class="fixed top-0 right-0 z-50 w-full sm:w-[540px] lg:w-[600px] h-full bg-obsidian-bg border-l border-obsidian-border shadow-2xl transform translate-x-full transition-transform duration-250 ease-out flex flex-col">
    <!-- Drawer Header -->
    <div class="p-6 border-b border-obsidian-border flex items-start justify-between bg-obsidian-deep/50">
      <div>
        <div class="flex items-center space-x-2">
          <span id="drawer-topo-badge" class="px-2 py-0.5 rounded text-[11px] border"></span>
        </div>
        <h2 id="drawer-title" class="font-serif text-xl font-bold text-parchment mt-2"></h2>
        <p id="drawer-subtitle" class="text-xs text-slate-400 font-serif mt-0.5"></p>
      </div>
      <button onclick="closeDetailDrawer()" class="p-1 text-slate-400 hover:text-slate-200 rounded-lg hover:bg-obsidian-surface">
        <svg class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
        </svg>
      </button>
    </div>

    <!-- Drawer Tabs -->
    <div class="flex border-b border-obsidian-border px-6 text-xs font-serif bg-obsidian-deep/30">
      <button id="tab-btn-synopsis" onclick="switchDrawerTab('synopsis')" class="drawer-tab-btn py-3 px-3 border-b-2 border-amber-400 text-amber-300 font-medium">
        总览与控制观念
      </button>
      <button id="tab-btn-tracks" onclick="switchDrawerTab('tracks')" class="drawer-tab-btn py-3 px-3 border-b-2 border-transparent text-slate-400 hover:text-slate-200">
        多轨光谱
      </button>
      <button id="tab-btn-structure" onclick="switchDrawerTab('structure')" class="drawer-tab-btn py-3 px-3 border-b-2 border-transparent text-slate-400 hover:text-slate-200">
        纪元与人物
      </button>
    </div>

    <!-- Drawer Body -->
    <div id="drawer-content" class="flex-1 overflow-y-auto p-6 space-y-6">
      <!-- Injected by JavaScript -->
    </div>

    <!-- Drawer Footer / Launch Button -->
    <div class="p-4 border-t border-obsidian-border bg-obsidian-surface/60">
      <a id="drawer-launch-btn" href="#" class="w-full py-2.5 px-4 rounded-lg bg-amber-500 hover:bg-amber-400 text-obsidian-deep font-bold text-xs flex items-center justify-center space-x-2 transition-all">
        <span>进入故事线</span>
        <svg class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/>
        </svg>
      </a>
    </div>
  </aside>

  <!-- ==================== EMBEDDED DATA ==================== -->
  <script id="stories-data" type="application/json">
{stories_json}
  </script>

  <!-- ==================== CLIENT SCRIPT ==================== -->
  <script>
    let stories = [];
    let currentTopology = 'all';
    let searchQuery = '';
    let currentSort = 'default';
    let activeStory = null;
    let activeDrawerTab = 'synopsis';

    window.addEventListener('DOMContentLoaded', () => {{
      try {{
        const raw = document.getElementById('stories-data').textContent;
        stories = JSON.parse(raw);
      }} catch (err) {{
        console.error("Failed to parse embedded stories data", err);
      }}
      renderStories();
    }});

    function setTopologyFilter(topo) {{
      currentTopology = topo;
      document.querySelectorAll('.topo-btn').forEach(btn => {{
        if (btn.getAttribute('data-topo') === topo) {{
          btn.className = 'topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-amber-500/20 text-amber-200 border border-amber-500/40';
        }} else {{
          btn.className = 'topo-btn px-3 py-1 rounded-lg text-xs font-medium transition-all bg-obsidian-surface hover:bg-slate-800 text-slate-400 hover:text-slate-200 border border-obsidian-border';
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

    function handleSort(val) {{
      currentSort = val;
      renderStories();
    }}

    function resetFilters() {{
      setTopologyFilter('all');
      clearSearch();
      document.getElementById('sort-select').value = 'default';
      currentSort = 'default';
      renderStories();
    }}

    // Render Clean Story Cards (No emoji, no clutter)
    function renderStories() {{
      const grid = document.getElementById('stories-grid');
      const emptyState = document.getElementById('empty-state');
      const countEl = document.getElementById('story-count-pill');

      let filtered = stories.filter(s => {{
        if (currentTopology !== 'all' && s.topologyType !== currentTopology) {{
          return false;
        }}
        if (searchQuery) {{
          const str = (s.title + ' ' + s.subtitle + ' ' + s.topologyName + ' ' + (s.controllingIdea.statement || '') + ' ' + (s.sampleQuote || '') + ' ' + (s.characters || []).map(c => c.name).join(' ')).toLowerCase();
          if (!str.includes(searchQuery)) return false;
        }}
        return true;
      }});

      if (currentSort === 'title-asc') {{
        filtered.sort((a, b) => a.title.localeCompare(b.title, 'zh-CN'));
      }} else {{
        filtered.sort((a, b) => b.nodeCount - a.nodeCount);
      }}

      if (countEl) {{
        countEl.textContent = filtered.length + ' 篇故事';
      }}

      if (filtered.length === 0) {{
        grid.innerHTML = '';
        emptyState.classList.remove('hidden');
        return;
      }}
      emptyState.classList.add('hidden');

      grid.innerHTML = filtered.map(story => {{
        // Track badges (clean, concise tags with colored dots, no emoji)
        const trackPills = (story.tracks || []).slice(0, 4).map(t => `
          <span class="inline-flex items-center space-x-1.5 px-2 py-0.5 rounded text-[11px] font-sans border" style="border-color: ${{t.color}}30; background-color: ${{t.color}}12; color: ${{t.color}};">
            <span class="w-1.5 h-1.5 rounded-full shrink-0" style="background-color: ${{t.color}};"></span>
            <span class="truncate max-w-[90px]">${{t.name}}</span>
          </span>
        `).join('');

        const tracksMore = (story.tracks && story.tracks.length > 4) ? `
          <span class="px-1.5 py-0.5 rounded text-[10px] bg-slate-800 text-slate-400">+${{story.tracks.length - 4}}</span>
        ` : '';

        // Clean quote or summary
        let highlight = story.controllingIdea && story.controllingIdea.statement 
          ? story.controllingIdea.statement 
          : (story.sampleQuote || story.subtitle || "点击直达多轨时序与叙事流变图鉴。");
        if (highlight.length > 80) {{
          highlight = highlight.substring(0, 80) + '...';
        }}

        return `
          <article class="group relative flex flex-col justify-between bg-obsidian-surface hover:bg-obsidian-card rounded-xl border border-obsidian-border hover:border-amber-500/35 p-5 transition-all duration-200 hover:shadow-lg">
            
            <div class="space-y-3">
              <!-- Top Row: Topology & Detail Trigger -->
              <div class="flex items-center justify-between text-xs">
                <span class="inline-flex items-center space-x-1.5 px-2 py-0.5 rounded text-[11px] border ${{story.topologyBadge}}">
                  <span class="w-1.5 h-1.5 rounded-full shrink-0" style="background-color: ${{story.topologyColor}};"></span>
                  <span>${{story.topologyName}}</span>
                </span>
                <button onclick="openStoryDetail('${{story.id}}')" class="text-xs text-slate-400 hover:text-amber-300 transition-colors flex items-center gap-1">
                  <span>详情</span>
                </button>
              </div>

              <!-- Title & Subtitle -->
              <div>
                <a href="${{story.relativeLink || '#'}}" class="block font-serif font-bold text-base sm:text-lg text-parchment group-hover:text-amber-200 transition-colors leading-snug">
                  ${{story.title}}
                </a>
                <p class="text-xs text-slate-400 mt-1 line-clamp-1 font-serif">${{story.subtitle || ''}}</p>
              </div>

              <!-- Refined Quote/Summary (No heavy boxes) -->
              <div class="border-l-2 border-amber-500/40 pl-3 py-0.5 text-xs text-slate-300 italic font-serif leading-relaxed line-clamp-2">
                “${{highlight}}”
              </div>

              <!-- Track Spectrum -->
              <div class="pt-1 flex flex-wrap items-center gap-1.5">
                ${{trackPills}}
                ${{tracksMore}}
              </div>
            </div>

            <!-- Single Clean Action CTA (Vector SVG Arrow) -->
            <div class="mt-5 pt-3 border-t border-obsidian-border/60">
              <a href="${{story.relativeLink || '#'}}" class="w-full py-2 px-3 text-xs rounded-lg bg-obsidian-card hover:bg-amber-500 text-slate-200 hover:text-obsidian-deep font-bold border border-obsidian-border hover:border-amber-400 transition-all flex items-center justify-center space-x-1.5 group/btn">
                <span>进入故事线</span>
                <svg class="w-3.5 h-3.5 transition-transform group-hover/btn:translate-x-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/>
                </svg>
              </a>
            </div>

          </article>
        `;
      }}).join('');
    }}

    // Story Detail Drawer
    function openStoryDetail(storyId) {{
      activeStory = stories.find(s => s.id === storyId);
      if (!activeStory) return;

      document.getElementById('drawer-title').textContent = activeStory.title;
      document.getElementById('drawer-subtitle').textContent = activeStory.subtitle || '';
      
      const badge = document.getElementById('drawer-topo-badge');
      badge.className = 'px-2 py-0.5 rounded text-[11px] border ' + activeStory.topologyBadge;
      badge.innerHTML = `<span class="w-1.5 h-1.5 rounded-full inline-block mr-1.5" style="background-color: ${{activeStory.topologyColor}};"></span><span>${{activeStory.topologyName}}</span>`;

      document.getElementById('drawer-launch-btn').href = activeStory.relativeLink || '#';

      switchDrawerTab(activeDrawerTab);

      const overlay = document.getElementById('detail-drawer-overlay');
      const drawer = document.getElementById('detail-drawer');
      overlay.classList.remove('opacity-0', 'pointer-events-none');
      overlay.classList.add('opacity-100');
      drawer.classList.remove('translate-x-full');
      document.body.style.overflow = 'hidden';
    }}

    function closeDetailDrawer() {{
      const overlay = document.getElementById('detail-drawer-overlay');
      const drawer = document.getElementById('detail-drawer');
      overlay.classList.add('opacity-0', 'pointer-events-none');
      overlay.classList.remove('opacity-100');
      drawer.classList.add('translate-x-full');
      document.body.style.overflow = '';
    }}

    function switchDrawerTab(tabName) {{
      activeDrawerTab = tabName;
      document.querySelectorAll('.drawer-tab-btn').forEach(btn => {{
        btn.className = 'drawer-tab-btn py-3 px-3 border-b-2 border-transparent text-slate-400 hover:text-slate-200';
      }});
      const activeBtn = document.getElementById('tab-btn-' + tabName);
      if (activeBtn) {{
        activeBtn.className = 'drawer-tab-btn py-3 px-3 border-b-2 border-amber-400 text-amber-300 font-medium';
      }}

      const container = document.getElementById('drawer-content');
      if (!activeStory) return;

      if (tabName === 'synopsis') {{
        container.innerHTML = `
          <div class="space-y-4 font-serif">
            <div class="p-4 rounded-lg bg-obsidian-surface border border-amber-500/25 space-y-2">
              <div class="text-amber-300 font-bold text-xs flex items-center space-x-1.5">
                <span class="w-1.5 h-1.5 rounded-full bg-amber-400"></span>
                <span>核心控制观念 (Controlling Idea)</span>
              </div>
              <p class="text-xs text-parchment leading-relaxed">
                ${{activeStory.controllingIdea.statement || '暂无显式控制观念记录。'}}
              </p>
              ${{activeStory.controllingIdea.coreValue ? `
                <div class="mt-2 pt-2 border-t border-obsidian-border text-[11px] text-slate-400">
                  <span class="text-amber-400">母题对抗:</span> ${{activeStory.controllingIdea.coreValue}}
                </div>
              ` : ''}}
            </div>

            <div class="space-y-1.5">
              <div class="font-bold text-parchment text-xs">故事总览梗概</div>
              <p class="text-xs text-slate-300 leading-relaxed bg-obsidian-surface/60 p-3.5 rounded-lg border border-obsidian-border">
                ${{activeStory.masterSynopsis || activeStory.subtitle || '完整核事件时序与因果网已就绪。'}}
              </p>
            </div>

            ${{activeStory.sampleQuote ? `
              <div class="p-3 rounded-lg bg-amber-500/10 border-l-2 border-amber-400 text-xs text-amber-200 italic">
                “${{activeStory.sampleQuote}}”
              </div>
            ` : ''}}
          </div>
        `;
      }} else if (tabName === 'tracks') {{
        const tracksList = (activeStory.tracks || []).map(t => `
          <div class="p-3 rounded-lg bg-obsidian-surface border border-obsidian-border flex items-center justify-between">
            <div class="flex items-center space-x-2.5">
              <span class="w-2 h-2 rounded-full shrink-0" style="background-color: ${{t.color}};"></span>
              <span class="text-parchment font-medium text-xs">${{t.name}}</span>
            </div>
            <span class="text-[10px] text-slate-500 font-mono">${{t.color}}</span>
          </div>
        `).join('');

        container.innerHTML = `
          <div class="space-y-3 font-serif">
            <div class="text-xs text-slate-400">${{activeStory.topologyDesc}}</div>
            <div class="space-y-2">
              ${{tracksList || '<div class="text-slate-500">暂无轨道数据</div>'}}
            </div>
          </div>
        `;
      }} else if (tabName === 'structure') {{
        const erasHtml = (activeStory.eras || []).map(e => `
          <div class="p-2.5 rounded-lg bg-obsidian-surface border border-obsidian-border flex items-center space-x-2.5 font-serif">
            <span class="font-cinzel text-amber-400 font-bold text-sm w-5">${{e.roman}}</span>
            <div>
              <div class="text-parchment text-xs font-medium">${{e.name}}</div>
              <div class="text-[10px] text-slate-500">${{e.sub || ''}}</div>
            </div>
          </div>
        `).join('');

        const charsHtml = (activeStory.characters || []).map(c => `
          <div class="p-2.5 rounded-lg bg-obsidian-surface border border-obsidian-border font-serif">
            <div class="flex items-center justify-between">
              <span class="font-bold text-parchment text-xs">${{c.name}}</span>
              <span class="text-[10px] text-slate-500">${{c.faction || ''}}</span>
            </div>
            ${{c.totem ? `<div class="text-[10px] text-amber-300/80 mt-0.5">信物: ${{c.totem}}</div>` : ''}}
          </div>
        `).join('');

        container.innerHTML = `
          <div class="space-y-4 font-serif">
            <div class="space-y-2">
              <div class="text-xs font-bold text-parchment">纪元划分</div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
                ${{erasHtml || '<div class="text-slate-500">暂无纪元数据</div>'}}
              </div>
            </div>

            <div class="space-y-2 pt-2 border-t border-obsidian-border">
              <div class="text-xs font-bold text-parchment">主要人物</div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
                ${{charsHtml || '<div class="text-slate-500">暂无人物数据</div>'}}
              </div>
            </div>
          </div>
        `;
      }}
    }}

    // Local Directory Rescan
    async function syncLocalDirectory() {{
      if (!window.showDirectoryPicker) {{
        alert("请在项目终端运行：python visualize-story/scripts/storyline_cli.py dashboard 即可秒级完成全盘刷新。");
        return;
      }}
      try {{
        const dirHandle = await window.showDirectoryPicker();
        let count = 0;
        for await (const entry of dirHandle.values()) {{
          if (entry.kind === 'directory') {{
            try {{
              const fileHandle = await entry.getFileHandle('story_data.json');
              const file = await fileHandle.getFile();
              const text = await file.text();
              const json = JSON.parse(text);
              const cleanFolder = entry.name;
              const storyId = json.id || cleanFolder;
              const existingIdx = stories.findIndex(s => s.id === storyId);
              const topoType = json.topologyType || 'orthogonal';
              const topoMap = {{
                'git-polyphony': {{ name: '复调群像分流', badge: 'border-red-500/25 text-red-300 bg-red-500/10', color: '#ef4444' }},
                'orthogonal': {{ name: '正交主副线', badge: 'border-amber-500/25 text-amber-300 bg-amber-500/10', color: '#e5a93c' }},
                'dual-helix': {{ name: '双螺旋交互', badge: 'border-violet-500/25 text-violet-300 bg-violet-500/10', color: '#a78bfa' }},
                'layered-spacetime': {{ name: '多层时空交错', badge: 'border-sky-500/25 text-sky-300 bg-sky-500/10', color: '#38bdf8' }}
              }};
              const topoInfo = topoMap[topoType] || {{ name: '多轨交叉故事线', badge: 'border-amber-500/25 text-amber-300 bg-amber-500/10', color: '#e5a93c' }};

              const newMeta = {{
                id: storyId,
                folder: cleanFolder,
                title: json.title || cleanFolder,
                subtitle: json.subtitle || '',
                topologyType: topoType,
                topologyName: topoInfo.name,
                topologyBadge: topoInfo.badge,
                topologyColor: topoInfo.color,
                topologyDesc: '多轨交叉故事线',
                relativeLink: `${{cleanFolder}}/${{cleanFolder}}_storyline.html`,
                htmlFile: `${{cleanFolder}}_storyline.html`,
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
        if (count > 0) alert(`✅ 成功扫描并载入了 ${{count}} 篇故事线！`);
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

def update_dashboard(storylines_dir="./storylines", output_path=None):
    """
    Scans storylines_dir and compiles/writes clean index.html in storylines_dir.
    """
    storylines_path = Path(storylines_dir).resolve()
    if not storylines_path.exists():
        storylines_path.mkdir(parents=True, exist_ok=True)

    out_file = Path(output_path).resolve() if output_path else storylines_path / "index.html"
    
    stories = scan_stories(storylines_path)
    html_content = generate_dashboard_html(stories)

    out_file.parent.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    manifest_file = storylines_path / "manifest.json"
    with open(manifest_file, "w", encoding="utf-8") as mf:
        json.dump(stories, mf, ensure_ascii=False, indent=2)

    print(f"📊 Dashboard updated successfully!")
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
        print(f"❌ Failed to build dashboard: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
