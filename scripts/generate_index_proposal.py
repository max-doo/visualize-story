import json
from pathlib import Path

def create_rich_minimal_proposal_html():
    manifest_path = Path("storylines/manifest.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        stories = json.load(f)

    # Handcrafted visual motifs and rich color schemes for each story
    THEMES = {
        "hundred_years_solitude": {
            "code": "ARCHIVE // 01",
            "accent": "#f59e0b",
            "accentLight": "#fbbf24",
            "accentDark": "#b45309",
            "borderGlow": "rgba(245, 158, 11, 0.3)",
            "gradient": "from-amber-500/20 via-amber-900/10 to-transparent",
            "title": "《百年孤独》",
            "sub": "加西亚·马尔克斯 著 · 家族宿命与魔幻现实",
            "quote": "“多年以后，面对行刑队，奥雷里亚诺·布恩迪亚上校将会回想起父亲带他去见识冰块的那个遥远的下午。”",
            "meta": "28 关键节点 · 5 纪元",
            "tracks": [
              {"name": "马孔多兴衰", "color": "#f59e0b"},
              {"name": "家族宿命", "color": "#a855f7"},
              {"name": "战争抗争", "color": "#ef4444"},
              {"name": "情欲与孤独", "color": "#10b981"}
            ],
            "characters": ["何塞", "乌尔苏拉", "奥雷里亚诺", "阿玛兰妲"],
            "totemSvg": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
                <circle cx="20" cy="20" r="16" stroke="#f59e0b" stroke-width="1.2" stroke-dasharray="3 3"/>
                <circle cx="20" cy="20" r="11" stroke="#fbbf24" stroke-width="1"/>
                <path d="M20 5V35M5 20H35" stroke="#f59e0b" stroke-width="0.8" stroke-opacity="0.6"/>
                <circle cx="20" cy="20" r="2.5" fill="#fbbf24"/>
            </svg>"""
        },
        "three_body_epic": {
            "code": "ARCHIVE // 02",
            "accent": "#ef4444",
            "accentLight": "#f87171",
            "accentDark": "#b91c1c",
            "borderGlow": "rgba(239, 68, 68, 0.3)",
            "gradient": "from-red-500/20 via-red-950/10 to-transparent",
            "title": "《三体》全三部",
            "sub": "刘慈欣 著 · 地球往事 · 黑暗森林 · 死神永生",
            "quote": "“人类文明在宇宙深渊的黑暗森林法则与降维灭绝打击下，于千万年文明长河中留下悲壮绝唱。”",
            "meta": "51 关键节点 · 4 纪元",
            "tracks": [
              {"name": "地球面壁威慑", "color": "#38bdf8"},
              {"name": "ETO降临监控", "color": "#ef4444"},
              {"name": "阶梯计划童话", "color": "#a855f7"},
              {"name": "星舰深渊文明", "color": "#10b981"}
            ],
            "characters": ["叶文洁", "罗辑", "汪淼", "章北海"],
            "totemSvg": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
                <ellipse cx="20" cy="20" rx="16" ry="6" stroke="#ef4444" stroke-width="1.2" transform="rotate(-30 20 20)"/>
                <ellipse cx="20" cy="20" rx="16" ry="6" stroke="#f87171" stroke-width="1.2" transform="rotate(30 20 20)"/>
                <circle cx="20" cy="20" r="2.8" fill="#ef4444"/>
                <circle cx="9" cy="15" r="1.5" fill="#f87171"/>
                <circle cx="31" cy="25" r="1.5" fill="#f87171"/>
            </svg>"""
        },
        "long_season": {
            "code": "ARCHIVE // 03",
            "accent": "#38bdf8",
            "accentLight": "#7dd3fc",
            "accentDark": "#0284c7",
            "borderGlow": "rgba(56, 189, 248, 0.3)",
            "gradient": "from-sky-500/20 via-sky-950/10 to-transparent",
            "title": "《漫长的季节》",
            "sub": "辛爽 导演 · 桦林碎尸悬案与时代下岗挽歌",
            "quote": "“向前看，别回头。”",
            "meta": "26 关键节点 · 3 大时空",
            "tracks": [
              {"name": "1997 · 桦钢秋日", "color": "#f59e0b"},
              {"name": "1998 · 碎尸惨案", "color": "#ef4444"},
              {"name": "2016 · 暮年追凶", "color": "#38bdf8"}
            ],
            "characters": ["王响", "龚彪", "马德胜", "沈墨"],
            "totemSvg": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
                <rect x="7" y="9" width="26" height="5" rx="1.5" stroke="#38bdf8" stroke-width="1.2"/>
                <rect x="7" y="18" width="26" height="5" rx="1.5" stroke="#7dd3fc" stroke-width="1.2"/>
                <rect x="7" y="27" width="26" height="5" rx="1.5" stroke="#38bdf8" stroke-width="1.2"/>
                <path d="M12 5V35M28 5V35" stroke="#38bdf8" stroke-width="0.8" stroke-dasharray="2 2"/>
                <circle cx="20" cy="20.5" r="1.8" fill="#7dd3fc"/>
            </svg>"""
        },
        "shawshank": {
            "code": "ARCHIVE // 04",
            "accent": "#a855f7",
            "accentLight": "#c084fc",
            "accentDark": "#7e22ce",
            "borderGlow": "rgba(168, 85, 247, 0.3)",
            "gradient": "from-purple-500/20 via-purple-950/10 to-transparent",
            "title": "《肖申克的救赎》",
            "sub": "斯蒂芬·金 原著 · 弗兰克·德拉邦特 执导",
            "quote": "“恐惧让你沦为囚徒，希望让你重获自由。”",
            "meta": "18 关键节点 · 3 纪元",
            "tracks": [
              {"name": "牢狱求生与越狱救赎", "color": "#f59e0b"},
              {"name": "制度化对抗与精神希望", "color": "#a855f7"}
            ],
            "characters": ["安迪", "瑞德", "诺顿", "布鲁克斯"],
            "totemSvg": """<svg class="w-10 h-10 opacity-85" viewBox="0 0 40 40" fill="none">
                <path d="M7 7V33M13 7V33M20 7V33M27 7V33M33 7V33" stroke="#a855f7" stroke-width="1" stroke-opacity="0.5"/>
                <path d="M10 24C14 18 19 15 24 12C28 9 32 10 35 9" stroke="#c084fc" stroke-width="1.5" stroke-linecap="round"/>
                <path d="M24 12L27 17M30 10L32 14" stroke="#c084fc" stroke-width="1.2"/>
                <circle cx="35" cy="9" r="2" fill="#c084fc"/>
            </svg>"""
        }
    }

    formatted_stories = []
    order = ["hundred_years_solitude", "three_body_epic", "long_season", "shawshank"]
    story_map = {s["id"]: s for s in stories}
    
    for sid in order:
        if sid in story_map:
            s = story_map[sid]
            theme = THEMES.get(sid, THEMES["hundred_years_solitude"])
            s["theme"] = theme
            formatted_stories.append(s)

    stories_json = json.dumps(formatted_stories, ensure_ascii=False)

    html_content = f"""<!DOCTYPE html>
<html lang="zh-CN" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>故事线</title>
  
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  
  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Noto+Sans+SC:wght@300;400;500;600&family=Noto+Serif+SC:wght@400;600;700;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">

  <script>
    tailwind.config = {{
      darkMode: 'class',
      theme: {{
        extend: {{
          fontFamily: {{
            serif: ['"Noto Serif SC"', 'Georgia', 'serif'],
            sans: ['"Noto Sans SC"', 'system-ui', 'sans-serif'],
            cinzel: ['"Cinzel"', 'serif'],
            mono: ['"JetBrains Mono"', 'monospace']
          }},
          colors: {{
            obsidian: {{
              deep: '#07080e',
              surface: 'rgba(15, 20, 32, 0.75)',
              card: '#121724',
              border: 'rgba(255, 255, 255, 0.08)'
            }},
            parchment: '#f5ede2',
          }}
        }}
      }}
    }};
  </script>

  <style>
    /* Custom Scrollbar */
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

  <!-- ==================== HEADER (Clean & Minimal) ==================== -->
  <header class="relative z-20 border-b border-white/[0.06] bg-obsidian-deep/75 backdrop-blur-md">
    <div class="max-w-6xl mx-auto px-6 h-14 flex items-center justify-between">
      <!-- Logo -->
      <a href="#" class="flex items-center space-x-2.5 group">
        <div class="w-6 h-6 rounded-md bg-amber-500/10 border border-amber-500/25 flex items-center justify-center text-amber-400 group-hover:border-amber-500/50 transition-colors">
          <svg class="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>
          </svg>
        </div>
        <span class="font-serif font-bold text-parchment text-sm tracking-wide">故事线</span>
      </a>

      <!-- Right: Story count & sync -->
      <div class="flex items-center space-x-3 text-xs text-slate-400 font-serif">
        <span id="story-count">4 篇故事</span>
        <button onclick="window.location.reload()" class="p-1 text-slate-400 hover:text-amber-300 transition-colors" title="刷新页面">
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
    <div class="absolute inset-0 bg-black/60 backdrop-blur-sm" onclick="closeDetail()"></div>
    <div class="relative z-10 w-full max-w-md h-full bg-[#0d121c] border-l border-white/10 p-6 sm:p-7 overflow-y-auto translate-x-full transition-transform duration-200 flex flex-col justify-between">
      <div class="space-y-5">
        <div class="flex items-start justify-between border-b border-white/[0.08] pb-3">
          <div>
            <h2 id="drawer-title" class="font-serif text-xl font-bold text-parchment"></h2>
            <p id="drawer-author" class="text-xs text-slate-400 font-serif mt-0.5"></p>
          </div>
          <button onclick="closeDetail()" class="text-slate-400 hover:text-white p-1">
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

  <!-- ==================== SCRIPT ==================== -->
  <script>
    const stories = {stories_json};
    let currentTopology = 'all';
    let searchQuery = '';

    window.addEventListener('DOMContentLoaded', () => {{
      initStardustCanvas();
      renderStories();
    }});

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
          const str = (s.theme.title + ' ' + s.theme.sub + ' ' + s.topologyName + ' ' + s.theme.quote + ' ' + (s.theme.characters || []).join(' ')).toLowerCase();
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

      grid.innerHTML = filtered.map(story => {{
        const theme = story.theme;

        // Tracks pills (rich & compact)
        const trackPills = (theme.tracks || []).map(t => `
          <span class="inline-flex items-center space-x-1.5 px-2 py-0.5 rounded text-[11px] font-sans border" style="border-color: ${{t.color}}35; background-color: ${{t.color}}15; color: ${{t.color}};">
            <span class="w-1.5 h-1.5 rounded-full shrink-0" style="background-color: ${{t.color}};"></span>
            <span class="truncate max-w-[120px]">${{t.name}}</span>
          </span>
        `).join('');

        // Character avatars stack
        const charPills = (theme.characters || []).map(c => `
          <div class="flex items-center justify-center w-6 h-6 rounded-full border border-white/10 bg-obsidian-deep/90 text-[10px] font-serif text-slate-300 font-medium" title="${{c}}">
            ${{c.charAt(0)}}
          </div>
        `).join('');

        return `
          <article 
            onclick="navigateTo('${{story.relativeLink}}')"
            class="story-card spotlight-card rounded-2xl p-6 sm:p-7 flex flex-col justify-between cursor-pointer group" 
            style="--hover-border: ${{theme.borderHover}}; --hover-glow: ${{theme.borderGlow}};"
            onmousemove="handleCardMouseMove(event, this)"
          >
            <!-- Top Gradient Atmosphere Wash (Brings Rich Cosmic Depth!) -->
            <div class="absolute inset-x-0 top-0 h-36 bg-gradient-to-b ${{theme.gradient}} pointer-events-none opacity-85"></div>

            <div class="relative z-10 space-y-4">
              
              <!-- Card Top Meta Header: Code & Totem Motif -->
              <div class="flex items-start justify-between">
                <div>
                  <div class="flex items-center space-x-2">
                    <span class="font-mono text-[10px] tracking-widest text-slate-400 font-semibold uppercase">${{theme.code}}</span>
                    <span class="text-slate-600">·</span>
                    <span class="inline-flex items-center space-x-1.5 px-2 py-0.5 rounded text-[10px] border font-medium" style="border-color: ${{theme.accent}}45; background-color: ${{theme.accent}}18; color: ${{theme.accentLight}};">
                      <span class="w-1.5 h-1.5 rounded-full shrink-0" style="background-color: ${{theme.accent}};"></span>
                      <span>${{story.topologyName}}</span>
                    </span>
                  </div>
                  <div class="text-[11px] font-mono text-slate-400 mt-1">${{theme.meta}}</div>
                </div>

                <!-- Totem Visual Motif (Visual Anchor!) -->
                <div class="shrink-0 p-2 rounded-xl bg-obsidian-deep/60 border border-white/10 backdrop-blur-sm group-hover:scale-105 transition-transform duration-300 shadow-inner">
                  ${{theme.totemSvg}}
                </div>
              </div>

              <!-- Title & Subtitle -->
              <div>
                <h3 class="font-serif font-bold text-xl sm:text-2xl text-parchment group-hover:text-amber-200 transition-colors leading-snug">
                  ${{theme.title}}
                </h3>
                <p class="text-xs text-slate-400 font-serif mt-1">
                  ${{theme.sub}}
                </p>
              </div>

              <!-- Core Quote Block (Museum Plaque with Glass Backing) -->
              <div class="relative pl-3.5 py-1.5 border-l-2 bg-obsidian-deep/45 rounded-r-xl pr-3" style="border-color: ${{theme.accent}};">
                <p class="text-xs text-slate-300 font-serif italic leading-relaxed">
                  ${{theme.quote}}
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
                  onclick="event.stopPropagation(); openDetail('${{story.id}}')" 
                  class="text-[11px] text-slate-400 hover:text-amber-300 transition-colors px-1.5 py-0.5 rounded hover:bg-white/5 flex items-center gap-0.5 ml-1"
                  title="查看详情"
                >
                  <span>详情</span>
                  <svg class="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                  </svg>
                </button>
              </div>

              <!-- Right: Rich Capsule CTA Button (Eye-catching & Luxurious!) -->
              <span 
                class="inline-flex items-center space-x-2 px-3.5 py-1.5 rounded-xl text-xs font-bold text-obsidian-deep transition-all shadow-md group-hover:shadow-lg group-hover:scale-[1.02]" 
                style="background-color: ${{theme.accentLight}};"
              >
                <span>进入故事线</span>
                <svg class="w-3.5 h-3.5 transition-transform group-hover:translate-x-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M14 5l7 7m0 0l-7 7m7-7H3"/>
                </svg>
              </span>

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
      if (url) window.location.href = url;
    }}

    // Detail Drawer
    function openDetail(storyId) {{
      const story = stories.find(s => s.id === storyId);
      if (!story) return;

      document.getElementById('drawer-title').textContent = story.theme.title;
      document.getElementById('drawer-author').textContent = story.theme.sub;
      document.getElementById('drawer-ci').textContent = story.controllingIdea.statement || story.theme.quote;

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

      document.getElementById('drawer-link').href = story.relativeLink || '#';

      const drawer = document.getElementById('detail-drawer');
      drawer.classList.remove('pointer-events-none', 'opacity-0');
      drawer.children[1].classList.remove('translate-x-full');
    }}

    function closeDetail() {{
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
  </script>
</body>
</html>
"""

    out_file = Path("storylines/index_proposal_preview.html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"✨ Rich-Minimal proposal successfully written: {out_file.resolve()}")

if __name__ == "__main__":
    create_rich_minimal_proposal_html()
