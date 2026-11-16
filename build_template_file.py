# -*- coding: utf-8 -*-
"""
Builder script to generate narrative-timeline/assets/template.html
Completely replicating 百年孤独故事线_典藏流光版.html's luxury aesthetic, structure, HUD overlays,
canvas effects, and interactivity while supporting generic SOP V3.0 story datasets.
"""

from pathlib import Path

OUT_PATH = Path("narrative-timeline/assets/template.html")

TEMPLATE_HTML = """<!DOCTYPE html>
<html lang="zh-CN" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title id="page-title">多轨交叉时间轴与叙事拓扑图鉴</title>
  
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  
  <!-- Google Fonts: Cinzel, Noto Serif SC, Noto Sans SC, JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700;800;900&family=Noto+Sans+SC:wght@300;400;500;600;700&family=Noto+Serif+SC:wght@300;400;500;600;700;900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">

  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            serif: ['"Noto Serif SC"', 'Georgia', 'serif'],
            sans: ['"Noto Sans SC"', 'system-ui', 'sans-serif'],
            cinzel: ['"Cinzel"', 'serif'],
            mono: ['"JetBrains Mono"', 'monospace']
          },
          colors: {
            obsidian: {
              deep: '#06070b',
              bg: '#090b12',
              surface: '#10131d',
              card: '#151926',
              border: 'rgba(255, 255, 255, 0.08)',
              borderGold: 'rgba(212, 168, 83, 0.4)'
            },
            parchment: '#f4ede0',
            gold: {
              light: '#fef08a',
              glow: '#fbbf24',
              DEFAULT: '#d4a853',
              dark: '#855b1a'
            }
          }
        }
      }
    }
  </script>

  <style>
    /* ==========================================================================
       1. GLOBAL RESET & LUXURY TYPOGRAPHY
       ========================================================================== */
    * {
      box-sizing: border-box;
      user-select: none;
    }
    
    html, body {
      background-color: #07080e;
      color: #ede5d5;
      overflow: hidden;
      height: 100vh;
      width: 100vw;
      font-family: "Noto Sans SC", system-ui, sans-serif;
    }

    /* Ambient Cosmic Vignette Background */
    .cosmic-atmosphere {
      background: 
        radial-gradient(circle at 18% 22%, rgba(212, 168, 83, 0.07) 0%, transparent 45%),
        radial-gradient(circle at 82% 62%, rgba(167, 139, 250, 0.06) 0%, transparent 50%),
        radial-gradient(circle at 50% 92%, rgba(52, 211, 153, 0.05) 0%, transparent 60%),
        radial-gradient(ellipse at 50% 0%, rgba(16, 22, 38, 0.95) 0%, #06070b 100%);
    }

    /* Static Planet Ring Arc (Fixed on viewport background - NEVER SCROLLS) */
    .planet-arc {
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
    }

    /* Static Stardust & Particle Canvas (Fixed on viewport - NEVER SCROLLS) */
    #stardust-canvas {
      position: fixed;
      inset: 0;
      width: 100vw;
      height: 100vh;
      pointer-events: none;
      z-index: 0;
    }

    /* Static Mountain Wilderness Silhouette (Fixed on viewport bottom - NEVER SCROLLS) */
    .macondo-scenery-layer {
      position: fixed;
      bottom: 0;
      left: 0;
      width: 100vw;
      height: 280px;
      pointer-events: none;
      z-index: 0;
      overflow: hidden;
    }
    .mountain-fog-flow {
      position: absolute;
      bottom: 0;
      left: 0;
      width: 200%;
      height: 180px;
      background: linear-gradient(90deg, 
        transparent 0%, 
        rgba(26, 35, 52, 0.25) 25%, 
        rgba(212, 168, 83, 0.05) 50%, 
        rgba(26, 35, 52, 0.25) 75%, 
        transparent 100%);
      filter: blur(35px);
      animation: fogDrift 45s linear infinite;
    }
    @keyframes fogDrift {
      0% { transform: translateX(0); }
      100% { transform: translateX(-50%); }
    }

    /* Custom Luxury Gold & Obsidian Scrollbars */
    ::-webkit-scrollbar {
      width: 6px;
      height: 6px;
    }
    ::-webkit-scrollbar-track {
      background: rgba(9, 11, 18, 0.85);
    }
    ::-webkit-scrollbar-thumb {
      background: rgba(212, 168, 83, 0.28);
      border-radius: 3px;
      border: 1px solid rgba(212, 168, 83, 0.18);
    }
    ::-webkit-scrollbar-thumb:hover {
      background: rgba(212, 168, 83, 0.55);
      box-shadow: 0 0 10px rgba(212, 168, 83, 0.45);
    }

    /* ==========================================================================
       2. SVG GLOW LINES & FLOW ANIMATIONS
       ========================================================================== */
    .track-aura-line {
      stroke-linecap: round;
      stroke-linejoin: round;
      opacity: 0.38;
      transition: opacity 0.4s ease, stroke-width 0.4s ease;
    }
    .track-neon-line {
      stroke-linecap: round;
      stroke-linejoin: round;
      opacity: 0.88;
      transition: opacity 0.4s ease;
    }
    .track-core-line {
      stroke-linecap: round;
      stroke-linejoin: round;
      opacity: 0.98;
      transition: opacity 0.4s ease;
    }

    .track-flow-pulse {
      stroke-linecap: round;
      stroke-dasharray: 20 180;
      animation: trackFlowLoop 12s linear infinite;
      pointer-events: none;
      opacity: 0.85;
    }
    @keyframes trackFlowLoop {
      from { stroke-dashoffset: 1600; }
      to { stroke-dashoffset: 0; }
    }

    .char-trajectory-glow {
      stroke-dasharray: 12 8;
      animation: trajectoryFlow 22s linear infinite;
      filter: drop-shadow(0 0 6px #fbbf24) drop-shadow(0 0 16px rgba(251, 191, 36, 0.55));
    }
    @keyframes trajectoryFlow {
      from { stroke-dashoffset: 1000; }
      to { stroke-dashoffset: 0; }
    }

    /* ==========================================================================
       3. CONCENTRIC RADIANT NODES (TRIPLE LAYER GLOW & PULSING RINGS)
       ========================================================================== */
    .node-outer-halo {
      border-radius: 9999px;
      animation: haloBreath 3.2s ease-in-out infinite;
      transform-origin: center;
      transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    @keyframes haloBreath {
      0%, 100% {
        transform: scale(1);
        opacity: 0.42;
      }
      50% {
        transform: scale(1.22);
        opacity: 0.88;
      }
    }

    .node-middle-ring {
      border-radius: 9999px;
      transition: all 0.25s ease;
    }

    .node-inner-core {
      border-radius: 9999px;
      background: #ffffff;
      box-shadow: 0 0 8px #ffffff, 0 0 16px currentColor;
      transition: all 0.25s ease;
    }

    .timeline-node-group:hover .node-outer-halo {
      animation: none;
      transform: scale(1.38);
      opacity: 1;
      filter: brightness(1.3);
    }
    .timeline-node-group:hover .node-middle-ring {
      transform: scale(1.15);
      border-width: 2.5px;
    }
    .timeline-node-group:hover .node-inner-core {
      transform: scale(1.3);
      box-shadow: 0 0 12px #ffffff, 0 0 22px #ffffff;
    }

    .node-leader-ray {
      height: 1.5px;
      background: linear-gradient(90deg, currentColor, rgba(255, 255, 255, 0.12));
      box-shadow: 0 0 6px currentColor;
      transition: all 0.3s ease;
    }

    /* ==========================================================================
       4. OBSIDIAN FROSTED GLASS CARDS & CAPSULES
       ========================================================================== */
    .obsidian-glass {
      background: rgba(14, 17, 26, 0.84);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(255, 255, 255, 0.08);
      box-shadow: 0 12px 36px -4px rgba(0, 0, 0, 0.7), inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }

    .obsidian-glass-gold {
      background: rgba(18, 21, 32, 0.88);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      border: 1px solid rgba(212, 168, 83, 0.42);
      box-shadow: 0 14px 40px rgba(0, 0, 0, 0.75), 0 0 22px rgba(212, 168, 83, 0.14), inset 0 1px 0 rgba(254, 240, 138, 0.2);
    }

    /* Sleek 170px Compact Event Pill (Non-overlapping & Breathing) */
    .node-card-pill {
      background: rgba(14, 18, 27, 0.88);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border: 1px solid rgba(255, 255, 255, 0.09);
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.58);
      transition: all 0.28s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .node-card-pill:hover {
      background: rgba(22, 28, 42, 0.96);
      border-color: rgba(212, 168, 83, 0.5);
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.78), 0 0 18px rgba(212, 168, 83, 0.28);
      transform: translateY(-2px);
    }

    /* ==========================================================================
       5. FIXED HUD OVERLAYS (NEVER SCROLL OUT OF VIEW!)
       ========================================================================== */
    /* Left ERA Master Card */
    .era-master-card {
      position: fixed;
      left: 20px;
      top: 50%;
      transform: translateY(-50%);
      width: 154px;
      padding: 20px 16px;
      border-radius: 14px;
      background: rgba(16, 19, 30, 0.88);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid rgba(212, 168, 83, 0.48);
      box-shadow: 0 18px 45px rgba(0, 0, 0, 0.75), 0 0 30px rgba(212, 168, 83, 0.15);
      z-index: 25;
      pointer-events: auto;
      transition: border-color 0.3s ease, box-shadow 0.3s ease;
      cursor: pointer;
    }
    .era-master-card:hover {
      border-color: rgba(251, 191, 36, 0.8);
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.85), 0 0 35px rgba(251, 191, 36, 0.25);
    }
    .era-master-card::after {
      content: '';
      position: absolute;
      top: 12px;
      bottom: 12px;
      right: -8px;
      width: 3.5px;
      border-radius: 2px;
      background: linear-gradient(180deg, #fbbf24, #d4a853, transparent);
      box-shadow: 0 0 12px #fbbf24;
    }

    /* Left Floating Trajectory Control Card */
    .trajectory-floating-card {
      position: fixed;
      left: 20px;
      top: calc(50% + 95px);
      width: 154px;
      padding: 12px;
      border-radius: 12px;
      background: rgba(16, 19, 30, 0.9);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid rgba(212, 168, 83, 0.4);
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.7);
      z-index: 25;
      pointer-events: auto;
    }

    /* Right Quick Chapter Nav */
    .chapter-quick-nav {
      position: fixed;
      right: 22px;
      bottom: 28px;
      z-index: 25;
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding: 16px 18px;
      border-radius: 14px;
      background: rgba(13, 16, 26, 0.85);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid rgba(255, 255, 255, 0.09);
      box-shadow: 0 14px 40px rgba(0, 0, 0, 0.65);
      pointer-events: auto;
    }
    .chapter-nav-item {
      display: flex;
      flex-direction: column;
      cursor: pointer;
      padding: 6px 12px;
      border-radius: 8px;
      transition: all 0.25s ease;
    }
    .chapter-nav-item:hover {
      background: rgba(212, 168, 83, 0.12);
    }
    .chapter-nav-item.active {
      background: rgba(212, 168, 83, 0.18);
      border-left: 2.5px solid #fbbf24;
      box-shadow: 0 0 14px rgba(251, 191, 36, 0.25);
    }
  </style>
</head>

<body class="flex flex-col h-screen w-screen overflow-hidden cosmic-atmosphere select-none">

  <!-- ==========================================================================
       FIXED BACKGROUND SCENERY (100% STATIC, NEVER ROLLS ON SCROLL!)
       ========================================================================== -->
  <div class="planet-arc"></div>
  <canvas id="stardust-canvas"></canvas>
  <div class="macondo-scenery-layer">
    <div class="mountain-fog-flow"></div>
    <svg viewBox="0 0 1600 300" preserveAspectRatio="none" class="absolute bottom-0 left-0 w-full h-[220px] opacity-75">
      <path d="M0 240 Q 150 140, 320 180 T 680 150 T 1050 170 T 1380 130 T 1600 170 L 1600 300 L 0 300 Z" fill="#121624" opacity="0.6"/>
      <path d="M0 260 Q 220 190, 480 230 T 920 200 T 1280 220 T 1600 210 L 1600 300 L 0 300 Z" fill="#0d111a" opacity="0.85"/>
      <path d="M0 280 Q 160 250, 360 270 T 780 255 T 1200 270 T 1600 260 L 1600 300 L 0 300 Z" fill="#06070b"/>
    </svg>
  </div>

  <!-- ==========================================================================
       FIXED HUD OVERLAYS (100% FIXED ON SCREEN, NEVER SCROLLS!)
       ========================================================================== -->
  <!-- Left ERA Master Card -->
  <div id="era-master-card" onclick="scrollToNextEra()" class="era-master-card hidden md:block" title="点击跳转至该时代">
    <div class="text-[10px] font-cinzel font-bold text-gold tracking-[0.25em] uppercase mb-1">
      ERA <span id="era-card-roman">I</span>
    </div>
    <h3 id="era-card-name" class="font-serif font-black text-sm text-parchment leading-snug mb-1 drop-shadow-[0_2px_6px_rgba(0,0,0,0.8)] truncate">
      创世与失眠
    </h3>
    <div id="era-card-sub" class="text-[10px] font-mono text-gold/80 tracking-wider truncate">
      Ch. 01–03
    </div>
  </div>

  <!-- Left Floating Trajectory Control Card -->
  <div id="trajectory-floating-card" class="trajectory-floating-card hidden md:block">
    <div class="flex items-center justify-between mb-1.5">
      <div class="flex items-center gap-1.5 text-xs font-serif text-parchment font-bold">
        <span class="w-3.5 h-3.5 text-gold flex items-center justify-center" id="icon-traj-card-flame"></span>
        <span>轨迹追踪</span>
      </div>
      <span class="text-[10px] font-mono text-gold/70">HUD</span>
    </div>

    <select id="char-trajectory-select" onchange="setCharacterTrajectory(this.value)"
            class="w-full bg-black/60 border border-gold/40 text-[11px] text-parchment rounded px-2 py-1.5 mb-2 focus:outline-none focus:border-gold">
      <option value="">全景 (无追踪)</option>
    </select>

    <!-- Visual Zoom Level Pill -->
    <div class="flex items-center justify-between pt-1 border-t border-white/10 text-[11px]">
      <span class="text-slate-400 font-mono">画布缩放</span>
      <div class="flex items-center gap-1">
        <button id="icon-zoomout-btn" onclick="changeZoom(-0.1)" class="w-5 h-5 rounded bg-white/5 hover:bg-gold/20 text-slate-300 flex items-center justify-center font-mono" title="缩小">-</button>
        <span id="zoom-label" class="font-mono text-gold px-1 font-bold">100%</span>
        <button id="icon-zoomin-btn" onclick="changeZoom(0.1)" class="w-5 h-5 rounded bg-white/5 hover:bg-gold/20 text-slate-300 flex items-center justify-center font-mono" title="放大">+</button>
      </div>
    </div>
  </div>

  <!-- Right Quick Chapter Navigation -->
  <div id="chapter-quick-nav" class="chapter-quick-nav hidden lg:flex">
    <div class="text-[9px] font-cinzel tracking-[0.2em] text-slate-400 uppercase font-semibold mb-1">
      CHAPTERS
    </div>
    <!-- Dynamically Populated by initChapterQuickNav -->
  </div>

  <!-- ==========================================================================
       TOP FIXED NAVIGATION HEADER (EXQUISITE GOLD OBSIDIAN)
       ========================================================================== -->
  <header class="h-16 shrink-0 bg-obsidian-deep/95 border-b border-obsidian-border px-5 flex items-center justify-between z-30 relative backdrop-blur-md">
    
    <!-- Left: Classical Gold Stamp & Book Title (Clean and compact) -->
    <div class="flex items-center gap-3.5 z-10 shrink-0 max-w-[260px] xl:max-w-[300px]">
      <div class="w-9 h-9 rounded-lg border border-gold/60 p-0.5 shadow-[0_0_14px_rgba(212,168,83,0.35)] bg-gradient-to-br from-gold/25 to-black/70 flex items-center justify-center shrink-0">
        <div id="header-stamp-char" class="w-full h-full border border-gold/40 rounded flex items-center justify-center font-serif font-black text-gold text-lg">
          史
        </div>
      </div>
      <div class="min-w-0 overflow-hidden">
        <div class="flex items-baseline gap-2">
          <h1 id="header-title" class="font-serif font-black text-sm tracking-wider text-parchment drop-shadow-[0_2px_8px_rgba(0,0,0,0.8)] truncate">
            多轨交叉时间轴
          </h1>
        </div>
        <p id="header-tagline" class="text-[10px] font-mono text-slate-400/90 tracking-wide truncate">
          竖向多轨交叉叙事图谱 · 典藏流光版
        </p>
      </div>
    </div>

    <!-- Center: Track Column Filters (EXACT ALIGNED WITH TIMELINE TRACKS) -->
    <div id="header-track-filters" class="absolute inset-0 pointer-events-none flex items-center overflow-hidden">
      <div id="header-track-filters-container" class="relative w-full h-full pointer-events-none"></div>
    </div>

    <!-- Right: High-tier Analysis Modals & Chronology Switch -->
    <div class="flex items-center gap-2 z-20 shrink-0">
      <!-- Chronology Toggle Button (Fabula vs Syuzhet) -->
      <button id="btn-chrono-toggle" onclick="toggleChronology()" title="切换物理时序 / 叙事呈现次序"
              class="px-2.5 py-1.5 rounded-lg bg-obsidian-surface/90 border border-obsidian-border text-xs text-slate-300 hover:text-parchment hover:border-gold/40 hover:bg-gold/10 transition flex items-center gap-1.5 shadow-sm">
        <span class="w-3.5 h-3.5 text-gold flex items-center justify-center" id="icon-chrono-btn"></span>
        <span id="chrono-label" class="font-serif">物理时序</span>
      </button>

      <!-- Character Dossier Drawer Button -->
      <button onclick="toggleCharacterDrawer()" title="人物全景图鉴"
              class="px-2.5 py-1.5 rounded-lg bg-obsidian-surface/90 border border-obsidian-border text-xs text-slate-300 hover:text-parchment hover:border-gold/40 hover:bg-gold/10 transition flex items-center gap-1.5 shadow-sm">
        <span class="w-3.5 h-3.5 text-gold flex items-center justify-center" id="icon-users-btn"></span>
        <span class="hidden md:inline font-serif">人物图鉴</span>
      </button>

      <!-- Complete Genealogy / Relationship Matrix Modal Button -->
      <button onclick="openGenealogyModal()" title="世系谱系与人物关系全景图"
              class="px-2.5 py-1.5 rounded-lg bg-obsidian-surface/90 border border-gold/40 text-xs text-amber-300 hover:text-amber-100 hover:border-gold hover:bg-gold/15 transition flex items-center gap-1.5 shadow-[0_0_12px_rgba(212,168,83,0.18)]">
        <span class="w-3.5 h-3.5 text-gold flex items-center justify-center" id="icon-tree-btn"></span>
        <span class="hidden md:inline font-serif">关系谱系</span>
      </button>

      <!-- Thematic Analysis / Homonym Matrix Modal Button -->
      <button onclick="openHomonymModal()" title="深度辨析与叙事脉络"
              class="px-2.5 py-1.5 rounded-lg bg-obsidian-surface/90 border border-obsidian-border text-xs text-slate-300 hover:text-parchment hover:border-purple-400/50 hover:bg-purple-500/10 transition flex items-center gap-1.5 shadow-sm">
        <span class="w-3.5 h-3.5 text-purple-300 flex items-center justify-center" id="icon-compass-btn"></span>
        <span class="hidden md:inline font-serif">深度辨析</span>
      </button>
    </div>
  </header>

  <!-- Mobile Track Filter Bar -->
  <div id="mobile-track-bar" class="md:hidden flex items-center justify-between px-3 py-2 bg-obsidian-deep/95 border-b border-obsidian-border overflow-x-auto gap-2 z-20"></div>

  <!-- Trajectory Active Banner -->
  <div id="trajectory-banner" class="hidden absolute top-20 left-1/2 -translate-x-1/2 z-30 px-4 py-1.5 rounded-full obsidian-glass-gold flex items-center gap-3 shadow-[0_8px_30px_rgba(251,191,36,0.3)] border border-gold">
    <span class="w-4 h-4 text-gold flex items-center justify-center" id="icon-traj-flame"></span>
    <span class="text-xs font-serif text-parchment">
      正在追踪 <strong id="traj-char-name" class="text-gold font-bold"></strong> 的一生轨迹
      (<span id="traj-node-count" class="font-mono text-amber-200">0</span> 处事件交汇)
    </span>
    <button onclick="setCharacterTrajectory('')" class="text-slate-400 hover:text-white transition p-0.5 ml-1">
      <span class="w-3.5 h-3.5 block" id="icon-traj-close"></span>
    </button>
  </div>

  <!-- ==========================================================================
       MAIN TIMELINE VIEWPORT
       ========================================================================== -->
  <main id="timeline-viewport" class="flex-1 relative overflow-auto cursor-grab active:cursor-grabbing">

    <!-- Stage Container (Canvas Area: Dynamic width and height) -->
    <div id="timeline-stage" class="relative mx-auto origin-top" style="width: 1440px; min-height: 5600px;">
      
      <!-- Left Ruler: Time / Era Vertical Milestones -->
      <div id="timeline-left-ruler" class="absolute left-6 top-0 bottom-0 w-36 pointer-events-none z-10"></div>

      <!-- Main SVG Layer: Glow Lines, Guides & Flowing Pulses -->
      <svg id="timeline-svg" class="absolute inset-0 w-full h-full pointer-events-none z-0" style="min-width: 1440px; min-height: 5600px;">
        <defs id="svg-defs">
          <!-- Standard Luxury Glow Filters -->
          <filter id="glow-gold" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur in="SourceGraphic" stdDeviation="3.5" result="blur1" />
            <feGaussianBlur in="SourceGraphic" stdDeviation="9" result="blur2" />
            <feMerge>
              <feMergeNode in="blur2" />
              <feMergeNode in="blur1" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>

          <filter id="glow-purple" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur in="SourceGraphic" stdDeviation="3.5" result="blur1" />
            <feGaussianBlur in="SourceGraphic" stdDeviation="9" result="blur2" />
            <feMerge>
              <feMergeNode in="blur2" />
              <feMergeNode in="blur1" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>

          <filter id="glow-red" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur in="SourceGraphic" stdDeviation="3.5" result="blur1" />
            <feGaussianBlur in="SourceGraphic" stdDeviation="9" result="blur2" />
            <feMerge>
              <feMergeNode in="blur2" />
              <feMergeNode in="blur1" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>

          <filter id="glow-green" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur in="SourceGraphic" stdDeviation="3.5" result="blur1" />
            <feGaussianBlur in="SourceGraphic" stdDeviation="9" result="blur2" />
            <feMerge>
              <feMergeNode in="blur2" />
              <feMergeNode in="blur1" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>

          <filter id="glow-cyan" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur in="SourceGraphic" stdDeviation="4" result="blur1" />
            <feGaussianBlur in="SourceGraphic" stdDeviation="11" result="blur2" />
            <feMerge>
              <feMergeNode in="blur2" />
              <feMergeNode in="blur1" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>

          <filter id="glow-sky" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur in="SourceGraphic" stdDeviation="3.5" result="blur1" />
            <feGaussianBlur in="SourceGraphic" stdDeviation="9" result="blur2" />
            <feMerge>
              <feMergeNode in="blur2" />
              <feMergeNode in="blur1" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>

        <!-- Subtle Grid Guide Lines -->
        <g id="svg-grid-guides" opacity="0.3"></g>

        <!-- Track Outer Glow Atmosphere Paths -->
        <g id="svg-track-glows"></g>

        <!-- Main Track Neon & Core Paths -->
        <g id="svg-track-paths"></g>

        <!-- Character Trajectory Highlight Path -->
        <g id="svg-char-trajectory"></g>
      </svg>

      <!-- Interactive Nodes Layer (170px Compact Sleek Cards, Zero Overlap!) -->
      <div id="timeline-nodes-layer" class="absolute inset-0 pointer-events-auto z-10"></div>

    </div>
  </main>

  <!-- ==========================================================================
       INTERACTIVE POPOVER: DETAILED EVENT MODAL (OBSIDIAN GLASS)
       ========================================================================== -->
  <div id="popover-backdrop" onclick="unpinNodePopover()"
       class="hidden fixed inset-0 z-40 bg-black/60 backdrop-blur-sm transition-opacity duration-300"></div>

  <div id="node-popover"
       class="hidden fixed z-50 w-96 max-w-[92vw] obsidian-glass rounded-xl p-5 shadow-[0_20px_50px_rgba(0,0,0,0.85)] border border-gold/40 transition-all duration-300 pointer-events-auto">
    <div class="flex items-center justify-between pb-3 mb-3 border-b border-white/10">
      <div class="flex items-center gap-2">
        <span id="pop-chapter" class="px-2 py-0.5 rounded text-[11px] font-mono font-bold bg-white/10 text-slate-300 border border-white/10"></span>
        <div id="pop-tracks" class="flex items-center gap-1"></div>
        <span id="pop-pin-badge" class="hidden px-2 py-0.5 rounded text-[11px] font-bold bg-amber-500/20 text-gold border border-gold/40 flex items-center gap-1">
          <span class="w-3 h-3 block" id="icon-pop-pinned"></span> 已锁定
        </span>
      </div>
      <button onclick="unpinNodePopover()" class="text-slate-400 hover:text-white transition p-1">
        <span class="w-3.5 h-3.5 block" id="icon-pop-close"></span>
      </button>
    </div>

    <h3 id="pop-title" class="font-serif font-black text-base text-parchment mb-2 leading-snug"></h3>
    
    <div class="flex items-center gap-2 mb-3">
      <div id="pop-totem"></div>
      <span id="pop-charge" class="hidden text-[10px] font-mono px-2 py-0.5 rounded bg-white/5 border border-white/10 text-slate-300"></span>
    </div>

    <p id="pop-summary" class="text-xs text-slate-300 leading-relaxed font-sans mb-4"></p>

    <div id="pop-quote-container" class="relative pl-3.5 py-1 mb-4 border-l-2 border-gold/70 bg-gold/5 rounded-r">
      <p id="pop-quote" class="text-xs italic text-amber-100/90 font-serif leading-relaxed"></p>
    </div>

    <div>
      <div class="text-[10px] font-mono text-slate-400 uppercase tracking-wider mb-2 flex items-center gap-1">
        <span class="w-3.5 h-3.5 text-gold flex items-center justify-center" id="icon-pop-users"></span> 登场与牵涉人物
      </div>
      <div id="pop-characters" class="flex flex-wrap gap-1.5"></div>
    </div>
  </div>

  <!-- ==========================================================================
       CHARACTER DOSSIER DRAWER
       ========================================================================== -->
  <div id="character-drawer"
       class="fixed top-0 right-0 bottom-0 w-96 max-w-[90vw] z-50 obsidian-glass border-l border-gold/30 shadow-[0_0_50px_rgba(0,0,0,0.8)] transform translate-x-full transition-transform duration-300 flex flex-col">
    <div class="p-5 border-b border-white/10 flex items-center justify-between">
      <div class="flex items-center gap-2.5">
        <span class="w-5 h-5 text-gold flex items-center justify-center" id="icon-drawer-users"></span>
        <h3 id="drawer-title" class="font-serif font-black text-base text-parchment">人物图鉴档案</h3>
      </div>
      <button onclick="toggleCharacterDrawer()" class="text-slate-400 hover:text-white transition p-1">
        <span class="w-4 h-4 block" id="icon-drawer-close"></span>
      </button>
    </div>
    <div id="drawer-gen-tabs" class="flex border-b border-white/10 overflow-x-auto p-1 gap-1 text-xs font-serif bg-black/20"></div>
    <div id="drawer-char-list" class="flex-1 overflow-y-auto p-4 space-y-3"></div>
  </div>

  <!-- ==========================================================================
       CHARACTER FULL MODAL
       ========================================================================== -->
  <div id="character-modal"
       class="hidden fixed inset-0 z-[60] bg-black/80 backdrop-blur-md flex items-center justify-center p-4">
    <div class="relative w-full max-w-2xl max-h-[90vh] obsidian-glass-gold rounded-2xl overflow-hidden shadow-[0_25px_60px_rgba(0,0,0,0.9)] flex flex-col border border-gold/40">
      <button onclick="closeCharacterModal()" class="absolute top-4 right-4 text-slate-400 hover:text-white transition p-1.5 rounded-lg bg-black/40 hover:bg-black/60 z-10">
        <span class="w-4 h-4 block" id="icon-modal-close"></span>
      </button>

      <div class="overflow-y-auto p-7 space-y-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span id="modal-char-gen" class="px-2 py-0.5 rounded text-[11px] font-mono font-bold bg-amber-500/20 text-gold border border-gold/30"></span>
            <span id="modal-char-lifespan" class="text-xs font-mono text-slate-400"></span>
          </div>
          <h2 id="modal-char-name" class="font-serif font-black text-2xl text-parchment tracking-wide mb-1"></h2>
          <div id="modal-char-spanish" class="font-cinzel text-xs text-gold/80 tracking-widest uppercase"></div>
        </div>

        <div id="modal-char-symbol"></div>

        <div id="modal-quote-box" class="relative pl-4 py-2 border-l-2 border-gold bg-gold/5 rounded-r">
          <p id="modal-char-quote" class="text-xs italic text-amber-100 font-serif leading-relaxed"></p>
        </div>

        <div>
          <h4 class="text-xs font-mono text-slate-400 uppercase tracking-wider mb-1.5">人物生平与宿命结局</h4>
          <p id="modal-char-bio" class="text-xs text-slate-300 leading-relaxed font-sans"></p>
        </div>

        <div>
          <h4 class="text-xs font-mono text-slate-400 uppercase tracking-wider mb-2">核心关系与纽带</h4>
          <div id="modal-char-relations" class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs"></div>
        </div>

        <div class="pt-2 flex items-center justify-between border-t border-white/10">
          <button id="modal-btn-trace" onclick=""
                  class="px-4 py-2 rounded-lg bg-gold text-slate-950 font-serif font-bold text-xs hover:bg-amber-300 transition shadow-[0_0_15px_rgba(251,191,36,0.4)] flex items-center gap-2">
            <span class="w-4 h-4 block" id="icon-modal-trace"></span>
            <span>在时间轴上高亮此人一生轨迹</span>
          </button>
          <span class="text-[11px] text-slate-400 font-mono">共参与 <span id="modal-char-events-count" class="text-gold font-bold"></span> 处节点</span>
        </div>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       HOMONYM & THEMATIC ANALYSIS MODAL
       ========================================================================== -->
  <div id="homonym-modal"
       class="hidden fixed inset-0 z-50 bg-black/80 backdrop-blur-md flex items-center justify-center p-4">
    <div class="relative w-full max-w-4xl max-h-[85vh] obsidian-glass-gold rounded-2xl overflow-hidden shadow-[0_25px_60px_rgba(0,0,0,0.9)] flex flex-col border border-purple-500/40">
      
      <div class="p-5 border-b border-white/10 flex items-center justify-between bg-black/30">
        <div class="flex items-center gap-3">
          <span class="w-5 h-5 text-purple-400 flex items-center justify-center" id="icon-homonym-compass"></span>
          <h3 id="homonym-modal-title" class="font-serif font-black text-base text-parchment">叙事全景 · 核心阵营与人物宿命辨析</h3>
        </div>
        <button onclick="closeHomonymModal()" class="text-slate-400 hover:text-white transition p-1">
          <span class="w-4 h-4 block" id="icon-homonym-close"></span>
        </button>
      </div>

      <div class="overflow-y-auto p-6 space-y-6">
        <div>
          <h4 id="homonym-col1-title" class="font-serif font-bold text-sm text-sky-400 mb-3 flex items-center gap-1.5">
            <span class="w-4 h-4 flex items-center justify-center" id="icon-hn-fish"></span> 核心主角与驱动者 — 命运探寻与关键抉择
          </h4>
          <div id="homonym-aurelianos" class="grid grid-cols-1 md:grid-cols-3 gap-3"></div>
        </div>

        <div>
          <h4 id="homonym-col2-title" class="font-serif font-bold text-sm text-amber-400 mb-3 flex items-center gap-1.5">
            <span class="w-4 h-4 flex items-center justify-center" id="icon-hn-compass"></span> 宿命对抗与催化者 — 时代狂潮与激进力量
          </h4>
          <div id="homonym-arcadios" class="grid grid-cols-1 md:grid-cols-3 gap-3"></div>
        </div>

        <div>
          <h4 id="homonym-col3-title" class="font-serif font-bold text-sm text-purple-400 mb-3 flex items-center gap-1.5">
            <span class="w-4 h-4 flex items-center justify-center" id="icon-hn-butterfly"></span> 守护者、见证人与宿命纽带
          </h4>
          <div id="homonym-women" class="grid grid-cols-1 md:grid-cols-2 gap-3"></div>
        </div>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       GENEALOGY COMPLETE TREE / RELATIONSHIP MATRIX MODAL
       ========================================================================== -->
  <div id="genealogy-modal"
       class="hidden fixed inset-0 z-50 bg-black/85 backdrop-blur-md flex items-center justify-center p-3 sm:p-6">
    <div id="genealogy-modal-dialog"
         class="relative w-full h-[92vh] max-w-6xl obsidian-glass-gold rounded-2xl overflow-hidden shadow-[0_30px_70px_rgba(0,0,0,0.95)] flex flex-col border border-gold/40">
      
      <div class="p-4 px-6 border-b border-white/10 flex items-center justify-between bg-black/40">
        <div class="flex items-center gap-3">
          <span class="w-5 h-5 text-gold flex items-center justify-center" id="icon-tree-modal"></span>
          <h3 id="tree-modal-title" class="font-serif font-black text-base text-parchment">人物关系世系谱图 · 全景矩阵</h3>
        </div>

        <div class="flex items-center gap-3">
          <div class="flex items-center rounded-lg bg-black/40 border border-white/10 p-0.5">
            <button onclick="setTreeZoom(-0.15)" class="p-1 px-2 text-slate-300 hover:text-white text-xs font-mono">-</button>
            <span id="tree-zoom-text" class="px-1 text-[11px] font-mono text-gold">100%</span>
            <button onclick="setTreeZoom(0.15)" class="p-1 px-2 text-slate-300 hover:text-white text-xs font-mono">+</button>
            <button onclick="resetTreeZoom()" class="p-1 px-2 text-slate-400 hover:text-white text-xs font-mono">重置</button>
          </div>
          <button onclick="closeGenealogyModal()" class="text-slate-400 hover:text-white transition p-1">
            <span class="w-5 h-5 block" id="icon-tree-close"></span>
          </button>
        </div>
      </div>

      <div id="tree-viewport" class="flex-1 relative overflow-hidden bg-obsidian-deep cursor-grab active:cursor-grabbing">
        <div id="tree-canvas" class="absolute origin-top-left transition-transform duration-75" style="width: 1400px; height: 1100px;">
          <div id="tree-axis-layer" class="absolute inset-0 pointer-events-none"></div>
          <svg id="tree-svg-layer" class="absolute inset-0 w-full h-full pointer-events-none"></svg>
          <div id="tree-nodes-layer" class="absolute inset-0 pointer-events-auto"></div>
        </div>

        <div id="tree-hover-card" class="hidden absolute z-30 w-80 obsidian-glass rounded-xl p-4 border border-gold/40 shadow-2xl pointer-events-none">
          <div class="flex items-center justify-between mb-1">
            <span id="th-badge" class="px-1.5 py-0.5 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-gold border border-gold/30"></span>
            <span id="th-lifespan" class="text-[10px] font-mono text-slate-400"></span>
          </div>
          <h4 id="th-name" class="font-serif font-black text-base text-parchment mb-0.5"></h4>
          <div id="th-spanish" class="font-cinzel text-[10px] text-gold/80 mb-2"></div>
          <div id="th-symbol" class="mb-2"></div>
          <p id="th-bio" class="text-[11px] text-slate-300 font-sans leading-relaxed mb-3 line-clamp-3"></p>
          <div class="pt-2 border-t border-white/10 flex items-center justify-between text-[11px] text-gold font-serif">
            <span>点击查看完整档案</span>
            <span class="text-slate-400 font-mono">→</span>
          </div>
        </div>
      </div>

    </div>
  </div>

  <!-- EMBEDDED DATASET SCRIPT (Injected by builder or custom loaded) -->
  <script id="story-data" type="application/json">
/* __STORY_DATA_PLACEHOLDER__ */
  </script>

  <!-- ==========================================================================
       JAVASCRIPT APPLICATION ENGINE
       ========================================================================== -->
  <script>
    // ============================================================================
    // 0. NOBLE VECTOR SVG ICON REGISTRY (100% PURE SVG, ZERO EMOJI)
    // ============================================================================
    const SVG_ICONS = {
      'search': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>`,
      'zoom-in': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="11" cy="11" r="8"/><line x1="11" y1="8" x2="11" y2="14"/><line x1="8" y1="11" x2="14" y2="11"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>`,
      'zoom-out': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="11" cy="11" r="8"/><line x1="8" y1="11" x2="14" y2="11"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>`,
      'rotate-ccw': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>`,
      'pin': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><line x1="12" y1="17" x2="12" y2="22"/><path d="M5 17h14v-1.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V6h1a2 2 0 0 0 0-4H8a2 2 0 0 0 0 4h1v4.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24Z"/></svg>`,
      'pinned': `<svg viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="1.5" class="w-full h-full"><polygon points="12 2 15 9 22 9 17 14 19 21 12 17 5 21 7 14 2 9 9 9 12 2"/></svg>`,
      'close': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>`,
      'users': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>`,
      'compass': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/></svg>`,
      'tree': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M12 19v3"/><path d="M12 19a7 7 0 0 1-7-7c0-2.3 1.1-4.3 2.8-5.6C7.5 4.8 9.6 4 12 4s4.5.8 4.2 2.4c1.7 1.3 2.8 3.3 2.8 5.6a7 7 0 0 1-7 7Z"/><path d="M12 9v5"/><path d="m9 12 3-3 3 3"/></svg>`,
      'sparkles': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3L12 3z"/><path d="M5 3v4"/><path d="M19 17v4"/><path d="M3 5h4"/><path d="M17 19h4"/></svg>`,
      'convergence': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="12" cy="12" r="3.5"/><path d="M3 5h6l3 7"/><path d="M3 19h6l3-7"/><path d="M15 12h6"/><polyline points="18 9 21 12 18 15"/></svg>`,
      'trajectory': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M12 2c.5 2 2 3.5 2 5.5A4 4 0 0 1 10 11.5c0-.8.3-1.5.8-2C9.5 11 8 13 8 15a4 4 0 0 0 8 0c0-3.5-3-5.5-4-13Z"/><path d="M12 18v4"/><path d="m9 22 6 0"/></svg>`,
      'chrono': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="m16 3 4 4-4 4"/><path d="M20 7H4"/><path d="m8 21-4-4 4-4"/><path d="M4 17h16"/></svg>`,
      'book': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1-2.5-2.5Z"/><path d="M6 2v20"/></svg>`,
      'map-pin': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>`,
      'layers': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.84l8.57 3.9a2 2 0 0 0 1.66 0l8.57-3.9a1 1 0 0 0 0-1.84Z"/><path d="m2 12 10 4.5 10-4.5"/><path d="m2 17 10 4.5 10-4.5"/></svg>`,
      'check': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><polyline points="20 6 9 17 4 12"/></svg>`,
      'eye': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>`,
      'clock': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>`,
      'info': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>`,
      'ice': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><polygon points="12 2 22 8.5 22 15.5 12 22 2 15.5 2 8.5 12 2"/><line x1="12" y1="22" x2="12" y2="15.5"/><polyline points="22 8.5 12 15.5 2 8.5"/></svg>`,
      'fish': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M6.5 12c.94-3.46 4.94-6 8.5-6 3.56 0 6.06 2.54 7 6-.94 3.46-3.44 6-7 6s-7.56-2.54-8.5-6Z"/><path d="M18 12v.5"/><path d="M16 10h.01"/><path d="M2 8l4.5 4L2 16l2-4-2-4Z"/></svg>`,
      'butterfly': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="m12 15-2-6a3 3 0 1 0-5 3c2 2 5 3 7 3Z"/><path d="m12 15 2-6a3 3 0 1 1 5 3c-2 2-5 3-7 3Z"/><path d="m12 15-1.5 5a1.5 1.5 0 0 0 3 0L12 15Z"/><line x1="12" y1="9" x2="12" y2="4"/></svg>`,
      'scroll': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M8 21h12a2 2 0 0 0 2-2v-2H10v2a2 2 0 1 1-4 0V5a2 2 0 1 0-4 0v3h4"/><path d="M19 17V5a2 2 0 0 0-2-2H4"/></svg>`,
      'flame': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/></svg>`,
      'cross': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M11 2h2v7h7v2h-7v11h-2V11H4V9h7V2z"/></svg>`,
      'sword': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><polyline points="14.5 17.5 3 6 3 3 6 3 17.5 14.5"/><line x1="13" y1="19" x2="19" y2="13"/><line x1="16" y1="16" x2="20" y2="20"/><line x1="19" y1="21" x2="21" y2="19"/></svg>`,
      'train': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><rect width="16" height="14" x="4" y="4" rx="2"/><path d="M4 11h16"/><path d="m8 18-2 3"/><path d="m18 21-2-3"/><circle cx="8" cy="15" r="1"/></svg>`,
      'rain': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"/><path d="m8 19-2 3"/><path d="m12 19-2 3"/><path d="m16 19-2 3"/></svg>`,
      'storm': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M12.8 3a8 8 0 0 0-8.6 3.2 8 8 0 0 0 1.2 9.8L3 18"/><path d="M18.8 8a8 8 0 0 1-.2 8.6 8 8 0 0 1-9.8 1.2L7 20"/><circle cx="12" cy="12" r="3"/></svg>`,
      'crown': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="m2 4 3 12h14l3-12-6 7-4-7-4 7-6-7zm3 16h14"/></svg>`,
      'blood': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M12 2s-7 7.5-7 12a7 7 0 0 0 14 0c0-4.5-7-12-7-12Z"/></svg>`,
      'tree-chestnut': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M12 22v-6"/><path d="M12 16a7 7 0 0 1-7-7c0-3.8 3.1-7 7-7s7 3.2 7 7a7 7 0 0 1-7 7Z"/><path d="M12 9v4"/><path d="m9 11 3-2 3 2"/></svg>`
    };

    function getIcon(name, extraClass = 'w-4 h-4', extraStyle = '') {
      const svg = SVG_ICONS[name] || SVG_ICONS['info'];
      return `<span class="inline-flex items-center justify-center shrink-0 ${extraClass}" style="${extraStyle}">${svg}</span>`;
    }

    function parseTotemOrSymbol(rawStr) {
      if (!rawStr) return { key: 'info', text: '' };
      let key = 'info';
      if (rawStr.includes('冰块') || rawStr.includes('冰')) key = 'ice';
      else if (rawStr.includes('金鱼') || rawStr.includes('鱼')) key = 'fish';
      else if (rawStr.includes('蝴蝶')) key = 'butterfly';
      else if (rawStr.includes('羊皮卷') || rawStr.includes('信') || rawStr.includes('书') || rawStr.includes('卷')) key = 'scroll';
      else if (rawStr.includes('暴雨') || rawStr.includes('雨')) key = 'rain';
      else if (rawStr.includes('风暴') || rawStr.includes('飓风')) key = 'storm';
      else if (rawStr.includes('火车') || rawStr.includes('列车')) key = 'train';
      else if (rawStr.includes('树') || rawStr.includes('林')) key = 'tree-chestnut';
      else if (rawStr.includes('剑') || rawStr.includes('刀') || rawStr.includes('决斗')) key = 'sword';
      else if (rawStr.includes('火') || rawStr.includes('炎') || rawStr.includes('枪')) key = 'flame';
      else if (rawStr.includes('王') || rawStr.includes('皇') || rawStr.includes('冠')) key = 'crown';
      else if (rawStr.includes('血') || rawStr.includes('亡魂') || rawStr.includes('鬼魂') || rawStr.includes('死')) key = 'blood';
      else if (rawStr.includes('星') || rawStr.includes('光') || rawStr.includes('眼')) key = 'sparkles';
      else if (rawStr.includes('十字') || rawStr.includes('圣')) key = 'cross';
      else if (rawStr.includes('时间') || rawStr.includes('表') || rawStr.includes('钟')) key = 'clock';

      const cleanText = rawStr.replace(/[\\uD800-\\uDBFF][\\uDC00-\\uDFFF]|[\\u2600-\\u27BF]|[\\uE000-\\uF8FF]/g, '').trim();
      return { key, text: cleanText };
    }

    function renderTotemBadge(rawStr, badgeClass = 'bg-amber-500/10 text-amber-300 border-amber-500/30') {
      const { key, text } = parseTotemOrSymbol(rawStr);
      return `
        <span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-md text-xs font-serif font-medium border ${badgeClass} shadow-sm">
          ${getIcon(key, 'w-3.5 h-3.5')}
          <span class="truncate max-w-[280px]">${text}</span>
        </span>
      `;
    }

    // ============================================================================
    // 1. DATA INGESTION & NORMALIZATION ENGINE (SOP V3.0)
    // ============================================================================
    let STORY_DATA = window.__STORY_DATA__ || null;
    if (!STORY_DATA) {
      const rawEl = document.getElementById('story-data');
      if (rawEl) {
        let raw = rawEl.textContent.trim();
        if (raw && !raw.includes('__STORY_DATA_PLACEHOLDER__')) {
          if (raw.startsWith('window.__STORY_DATA__ =')) {
            raw = raw.replace(/^window\\.__STORY_DATA__\\s*=\\s*/, '').replace(/;\\s*$/, '');
          }
          try {
            STORY_DATA = JSON.parse(raw);
          } catch (e) {
            console.error("Failed to parse story-data JSON", e);
          }
        }
      }
    }

    // Default Fallback Dataset
    if (!STORY_DATA) {
      STORY_DATA = {
        title: "多轨交叉时间轴",
        subtitle: "NARRATIVE VISUALIZATION",
        topologyType: "orthogonal",
        defaultChronology: "fabula",
        tracks: [
          { id: 0, name: "主线探索", color: "#f59e0b", badgeClass: "bg-amber-500/15 text-amber-200 border-amber-500/35" },
          { id: 1, name: "宿命纽带", color: "#a855f7", badgeClass: "bg-purple-500/15 text-purple-200 border-purple-500/35" }
        ],
        eras: [{ roman: "Ⅰ", name: "创世序章", sub: "Part 1" }],
        nodes: [],
        characters: {}
      };
    }

    // Compute generous track spacing centered in stage
    const rawTracks = STORY_DATA.tracks || [];
    const TRACK_GAP = 280;
    const totalTracksWidth = Math.max(0, (rawTracks.length - 1) * TRACK_GAP);
    const calculatedStageWidth = Math.max(1440, totalTracksWidth + 600);
    const startTrackX = Math.round((calculatedStageWidth - totalTracksWidth) / 2);

    // If tracks are missing x or have crowded x (< 320), auto-center them
    const needAutoSpacing = rawTracks.some(t => !t.x || t.x < 320);

    const TRACKS = rawTracks.map((t, idx) => {
      const defaultFilterId = ['glow-gold', 'glow-purple', 'glow-cyan', 'glow-red', 'glow-green', 'glow-sky'][idx % 6];
      const assignedX = (!needAutoSpacing && t.x) ? t.x : (startTrackX + idx * TRACK_GAP);
      return {
        id: t.id !== undefined ? t.id : idx,
        key: t.key || `track_${idx}`,
        name: t.name || `Track ${idx + 1}`,
        color: t.color || '#f59e0b',
        glowColor: t.glowColor || t.color || 'rgba(245, 158, 11, 0.75)',
        glowSoft: t.glowSoft || 'rgba(245, 158, 11, 0.15)',
        filterId: t.filterId || defaultFilterId,
        badgeClass: t.badgeClass || t.badge || 'bg-amber-500/15 text-amber-200 border-amber-500/35',
        x: assignedX
      };
    });

    const CHARACTERS = STORY_DATA.characters || {};

    // Global Interactive State
    const state = {
      chronology: STORY_DATA.defaultChronology || 'fabula',
      activeTrackFilter: 'all',
      onlyConvergence: false,
      activeCharTrajectory: null,
      zoomLevel: 1.0,
      pinnedNodeId: null,
      hoveredNodeId: null,
      currentEraId: 1
    };

    const ROW_GAP = 180;
    const START_Y = 140;

    function getSortedNodes() {
      if (!STORY_DATA || !STORY_DATA.nodes) return [];
      const nodes = [...STORY_DATA.nodes];
      if (state.chronology === 'syuzhet') {
        nodes.sort((a, b) => (a.syuzhetOrder || 0) - (b.syuzhetOrder || 0));
      } else {
        nodes.sort((a, b) => (a.fabulaOrder || 0) - (b.fabulaOrder || 0));
      }
      return nodes.map((n, idx) => ({
        ...n,
        row: idx,
        chapCode: n.chapCode || n.timeLabel || `№ ${idx + 1}`,
        chapter: n.chapter || n.timeLabel || `Ch. ${idx + 1}`,
        shortTitle: n.shortTitle || n.title,
        title: n.title || n.shortTitle,
        totem: n.totem || n.symbol || '',
        quote: n.quote || '',
        summary: n.summary || '',
        characters: n.characters || [],
        isConvergence: n.tracks && n.tracks.length > 1
      }));
    }

    function getNormalizedEras(sortedNodes) {
      if (!STORY_DATA.eras || STORY_DATA.eras.length === 0) {
        return [{
          id: 1,
          roman: 'Ⅰ',
          name: '全篇纪元',
          sub: `共 ${sortedNodes.length} 幕`,
          startRow: 0,
          endRow: Math.max(0, sortedNodes.length - 1),
          color: 'border-amber-500/40 text-amber-300 bg-amber-500/5'
        }];
      }
      return STORY_DATA.eras.map((era, idx) => {
        const nodesInEra = sortedNodes.filter(n => n.eraIndex === idx);
        let startRow = 0;
        let endRow = sortedNodes.length - 1;
        if (nodesInEra.length > 0) {
          startRow = Math.min(...nodesInEra.map(n => n.row));
          endRow = Math.max(...nodesInEra.map(n => n.row));
        } else {
          const chunk = Math.floor(sortedNodes.length / STORY_DATA.eras.length);
          startRow = idx * chunk;
          endRow = idx === STORY_DATA.eras.length - 1 ? sortedNodes.length - 1 : (idx + 1) * chunk - 1;
        }
        return {
          id: idx + 1,
          roman: era.roman || ['Ⅰ', 'Ⅱ', 'Ⅲ', 'Ⅳ', 'Ⅴ', 'Ⅵ', 'Ⅶ', 'Ⅷ'][idx] || `${idx + 1}`,
          name: era.name,
          sub: era.sub || '',
          startRow: era.startRow !== undefined ? era.startRow : startRow,
          endRow: era.endRow !== undefined ? era.endRow : endRow,
          color: era.color || 'border-amber-500/40 text-amber-300 bg-amber-500/5'
        };
      });
    }

    function getRowY(row) {
      return START_Y + row * ROW_GAP;
    }

    function getDimensions(sortedNodes) {
      const totalRows = Math.max(sortedNodes.length, 1);
      const stageHeight = START_Y + totalRows * ROW_GAP + 260;
      const lastTrackX = TRACKS.length > 0 ? TRACKS[TRACKS.length - 1].x : 1200;
      const stageWidth = Math.max(calculatedStageWidth, lastTrackX + 320);
      return { totalRows, stageWidth, stageHeight };
    }

    // ============================================================================
    // 2. HEADER TRACK FILTERS & REAL-TIME ALIGNMENT ENGINE
    // ============================================================================
    function renderTopTrackHeaders() {
      const container = document.getElementById('header-track-filters-container');
      if (!container) return;

      let html = `
        <!-- ALL TRACKS (Left Anchor in Header) -->
        <button id="btn-track-all" onclick="setTrackFilter('all')"
                style="left: 0px;"
                class="pointer-events-auto absolute top-1/2 -translate-y-1/2 -translate-x-1/2 px-3.5 py-1.5 rounded-full text-xs font-serif font-medium transition-all duration-300 flex items-center gap-1.5 bg-obsidian-surface/90 text-white border border-white/20 shadow-[0_0_12px_rgba(255,255,255,0.2)] hover:bg-white/20 hover:scale-105">
          <span class="w-1.5 h-1.5 rounded-full bg-white shadow-[0_0_6px_#fff]"></span>
          <span>全部</span>
        </button>
      `;

      TRACKS.forEach(t => {
        html += `
          <!-- TRACK ${t.id} HEADER -->
          <div id="track-col-header-${t.id}"
               style="left: 0px;"
               class="pointer-events-auto absolute top-1/2 -translate-y-1/2 -translate-x-1/2 flex items-center">
            <button id="btn-track-${t.id}" onclick="setTrackFilter(${t.id})"
                    class="px-3.5 py-1.5 rounded-full text-xs font-serif font-bold transition-all duration-300 flex items-center gap-1.5 text-parchment bg-obsidian-surface/95 border border-white/15 shadow-[0_0_14px_${t.glowColor}] hover:scale-105">
              <span class="w-2.5 h-2.5 rounded-full shadow-[0_0_8px_${t.color}]" style="background-color: ${t.color};"></span>
              <span>${t.name}</span>
            </button>
          </div>
        `;
      });

      html += `
        <!-- CONVERGENCE FILTER (Right Anchor in Header) -->
        <button id="btn-only-convergence" onclick="toggleOnlyConvergence()"
                style="left: 0px;"
                class="pointer-events-auto absolute top-1/2 -translate-y-1/2 -translate-x-1/2 px-3.5 py-1.5 rounded-full text-xs font-serif font-medium transition-all duration-300 flex items-center gap-1.5 text-cyan-200 bg-obsidian-surface/95 border border-cyan-500/30 hover:border-cyan-400 hover:bg-cyan-500/10 hover:scale-105">
          <span class="w-2 h-2 rounded-full bg-cyan-400 shadow-[0_0_8px_#06b6d4]"></span>
          <span>交汇点</span>
        </button>
      `;

      container.innerHTML = html;
      syncTrackHeadersPosition();

      // Also populate mobile track bar
      const mobileBar = document.getElementById('mobile-track-bar');
      if (mobileBar) {
        mobileBar.innerHTML = `
          <button onclick="setTrackFilter('all')" class="px-2.5 py-1 rounded-full text-xs font-serif bg-white/10 text-white shrink-0">全部</button>
          ${TRACKS.map(t => `
            <button onclick="setTrackFilter(${t.id})" class="px-2.5 py-1 rounded-full text-xs font-serif shrink-0 border border-white/10" style="color: ${t.color}; background: ${t.color}18;">
              ${t.name}
            </button>
          `).join('')}
          <button onclick="toggleOnlyConvergence()" class="px-2.5 py-1 rounded-full text-xs font-serif text-cyan-300 bg-cyan-500/10 shrink-0">交汇点</button>
        `;
      }
    }

    function syncTrackHeadersPosition() {
      const stage = document.getElementById('timeline-stage');
      const headerContainer = document.getElementById('header-track-filters-container');
      if (!stage || !headerContainer) return;

      const hRect = headerContainer.getBoundingClientRect();
      const sRect = stage.getBoundingClientRect();
      const stageLeftInHeader = sRect.left - hRect.left;

      TRACKS.forEach(t => {
        const el = document.getElementById(`track-col-header-${t.id}`);
        if (el) {
          const screenX = stageLeftInHeader + (t.x * state.zoomLevel);
          el.style.left = `${screenX}px`;
        }
      });

      const allBtn = document.getElementById('btn-track-all');
      if (allBtn && TRACKS.length > 0) {
        allBtn.style.left = `${stageLeftInHeader + (TRACKS[0].x * state.zoomLevel) - 96}px`;
      }

      const convBtn = document.getElementById('btn-only-convergence');
      if (convBtn && TRACKS.length > 0) {
        convBtn.style.left = `${stageLeftInHeader + (TRACKS[TRACKS.length - 1].x * state.zoomLevel) + 98}px`;
      }
    }

    // ============================================================================
    // 3. SVG RENDERING ENGINE (MULTI-LAYER GLOW, S-CURVES & PULSES)
    // ============================================================================
    function buildVerticalTrackSVGPath(trackId, sortedNodes) {
      const track = TRACKS.find(t => t.id === trackId) || TRACKS[0];
      const baseX = track.x;
      const totalRows = sortedNodes.length;
      const rowPoints = [];

      for (let row = 0; row < totalRows; row++) {
        const node = sortedNodes[row];
        const y = getRowY(row);
        if (node && node.tracks && node.tracks.includes(trackId)) {
          const host = TRACKS.find(t => t.id === node.hostTrack) || track;
          rowPoints.push({ x: host.x, y });
        } else {
          rowPoints.push({ x: baseX, y });
        }
      }

      let d = `M ${baseX} 40`;
      for (let i = 0; i < rowPoints.length; i++) {
        const curr = rowPoints[i];
        const prevX = i === 0 ? baseX : rowPoints[i - 1].x;
        const prevY = i === 0 ? 40 : rowPoints[i - 1].y;

        if (prevX === curr.x) {
          d += ` L ${curr.x} ${curr.y}`;
        } else {
          const startCurveY = prevY + (curr.y - prevY) * 0.16;
          const endCurveY = curr.y - 14;
          const cp1y = startCurveY + (endCurveY - startCurveY) * 0.52;
          const cp2y = endCurveY - (endCurveY - startCurveY) * 0.48;

          d += ` L ${prevX} ${startCurveY}`;
          d += ` C ${prevX} ${cp1y}, ${curr.x} ${cp2y}, ${curr.x} ${endCurveY}`;
          d += ` L ${curr.x} ${curr.y}`;
        }

        if (i === rowPoints.length - 1) {
          d += ` L ${curr.x} ${curr.y + 70}`;
        }
      }
      return d;
    }

    function renderSVGTracksAndGuides(sortedNodes) {
      const guidesGroup = document.getElementById('svg-grid-guides');
      const glowsGroup = document.getElementById('svg-track-glows');
      const pathsGroup = document.getElementById('svg-track-paths');
      const defs = document.getElementById('svg-defs');
      if (!guidesGroup || !glowsGroup || !pathsGroup) return;

      const { totalRows, stageWidth, stageHeight } = getDimensions(sortedNodes);

      // Dynamically add track glow filters to defs if needed
      if (defs) {
        TRACKS.forEach(t => {
          if (!document.getElementById(`glow-track-${t.id}`)) {
            defs.innerHTML += `
              <filter id="glow-track-${t.id}" x="-50%" y="-50%" width="200%" height="200%">
                <feGaussianBlur in="SourceGraphic" stdDeviation="3.5" result="blur1" />
                <feGaussianBlur in="SourceGraphic" stdDeviation="9" result="blur2" />
                <feMerge>
                  <feMergeNode in="blur2" />
                  <feMergeNode in="blur1" />
                  <feMergeNode in="SourceGraphic" />
                </feMerge>
              </filter>
            `;
          }
        });
      }

      let guidesHtml = '';
      TRACKS.forEach(t => {
        guidesHtml += `
          <line x1="${t.x}" y1="30" x2="${t.x}" y2="${stageHeight - 60}"
                stroke="rgba(255, 255, 255, 0.05)" stroke-width="1" stroke-dasharray="3 6" />
        `;
      });
      for (let r = 0; r < totalRows; r++) {
        const y = getRowY(r);
        guidesHtml += `
          <line x1="180" y1="${y}" x2="${stageWidth - 100}"
                stroke="rgba(255, 255, 255, 0.03)" stroke-width="1" stroke-dasharray="2 8" />
        `;
      }
      guidesGroup.innerHTML = guidesHtml;

      let glowsHtml = '';
      let pathsHtml = '';

      TRACKS.forEach(t => {
        const pathData = buildVerticalTrackSVGPath(t.id, sortedNodes);

        glowsHtml += `
          <path id="track-aura-${t.id}"
                d="${pathData}"
                fill="none"
                stroke="${t.color}"
                stroke-width="11"
                filter="url(#${t.filterId})"
                class="track-aura-line" />
        `;

        pathsHtml += `
          <path id="track-neon-${t.id}"
                d="${pathData}"
                fill="none"
                stroke="${t.color}"
                stroke-width="3.8"
                class="track-neon-line" />
          <path id="track-core-${t.id}"
                d="${pathData}"
                fill="none"
                stroke="#ffffff"
                stroke-width="1.6"
                class="track-core-line" />
          <path d="${pathData}"
                fill="none"
                stroke="#ffffff"
                stroke-width="2.2"
                filter="drop-shadow(0 0 6px ${t.color})"
                class="track-flow-pulse" />
        `;
      });

      glowsGroup.innerHTML = glowsHtml;
      pathsGroup.innerHTML = pathsHtml;
    }

    // ============================================================================
    // 4. TIMELINE NODES RENDERING (SPACIOUS 170PX COMPACT PILLS & ZERO OVERLAP)
    // ============================================================================
    function renderTimelineNodes(sortedNodes) {
      const container = document.getElementById('timeline-nodes-layer');
      if (!container) return;

      container.innerHTML = sortedNodes.map((node) => {
        const hostTrack = TRACKS.find(t => t.id === node.hostTrack) || TRACKS[0];
        const x = hostTrack.x;
        const y = getRowY(node.row);
        const primaryTrack = hostTrack;
        const isConvergence = node.tracks && node.tracks.length > 1;

        const haloColor = isConvergence ? '#06b6d4' : primaryTrack.color;
        const ringBorderColor = primaryTrack.color;
        const outerSize = isConvergence ? 34 : (node.lod === 1 ? 32 : 26);
        const middleSize = isConvergence ? 18 : (node.lod === 1 ? 16 : 14);
        const coreSize = isConvergence ? 7 : (node.lod === 1 ? 6 : 5);

        // Smart pill placement to avoid collisions
        let placeLeft = false;
        const trackIdx = TRACKS.findIndex(t => t.id === node.hostTrack);
        if (trackIdx === 0) {
          placeLeft = false;
        } else if (trackIdx === TRACKS.length - 1) {
          placeLeft = true;
        } else {
          placeLeft = (node.row % 2 === 0);
        }

        if (node.labelSide === 'left') placeLeft = true;
        if (node.labelSide === 'right') placeLeft = false;

        const cardWidth = 170;
        const rayWidth = 22;
        const pillLeftOffset = placeLeft ? -(cardWidth + rayWidth) : rayWidth;
        const rayLeft = placeLeft ? -rayWidth : 0;

        const { key: totemKey, text: totemCleanText } = parseTotemOrSymbol(node.totem);

        return `
          <div id="node-el-${node.id}"
               style="left: ${x}px; top: ${y}px; width: 40px; height: 40px;"
               onmouseenter="handleNodeHover('${node.id}', event)"
               onmouseleave="handleNodeLeave('${node.id}')"
               onclick="handleNodeClick('${node.id}', event)"
               class="timeline-node-group absolute -translate-x-1/2 -translate-y-1/2 z-10 flex items-center justify-center cursor-pointer">

            <!-- Triple Concentric Radiant Node -->
            <div id="node-halo-${node.id}"
                 style="width: ${outerSize}px; height: ${outerSize}px; border-color: ${haloColor};"
                 class="node-outer-halo absolute border border-opacity-70"></div>

            <div style="width: ${middleSize}px; height: ${middleSize}px; border-color: ${ringBorderColor}; box-shadow: 0 0 8px ${ringBorderColor};"
                 class="node-middle-ring absolute border-2 bg-obsidian-deep/90 flex items-center justify-center">
              <div style="width: ${coreSize}px; height: ${coreSize}px; color: ${primaryTrack.color};"
                   class="node-inner-core"></div>
            </div>

            <!-- Connector Leader Ray -->
            <div style="width: ${rayWidth}px; left: ${rayLeft}px; color: ${ringBorderColor};"
                 class="node-leader-ray absolute top-1/2 -translate-y-1/2 pointer-events-none"></div>

            <!-- Compact Sleek Event Card (Non-overlapping 170px pill) -->
            <div id="node-card-pill-${node.id}"
                 style="width: ${cardWidth}px; left: ${pillLeftOffset}px;"
                 class="node-card-pill absolute top-1/2 -translate-y-1/2 p-2.5 rounded-xl border border-white/10 transition-all duration-300">
              
              <div class="flex items-center justify-between mb-1">
                <span class="text-[9px] font-mono font-bold text-gold/80 tracking-wide truncate max-w-[100px]">
                  ${node.chapCode}
                </span>
                ${isConvergence ? `
                  <span class="text-[9px] font-serif font-bold text-cyan-300 flex items-center gap-0.5">
                    ${getIcon('convergence', 'w-2.5 h-2.5')} 汇聚
                  </span>
                ` : `
                  <span class="w-1.5 h-1.5 rounded-full" style="background-color: ${primaryTrack.color};"></span>
                `}
              </div>

              <h4 class="font-serif font-bold text-xs text-parchment line-clamp-2 mb-1.5 leading-snug">
                ${node.shortTitle || node.title}
              </h4>

              <div class="flex items-center gap-1 text-[10px] text-slate-300/90 font-serif">
                <span class="text-gold shrink-0">${getIcon(totemKey, 'w-3 h-3')}</span>
                <span class="truncate">${totemCleanText || primaryTrack.name}</span>
              </div>

            </div>

          </div>
        `;
      }).join('');
    }

    // ============================================================================
    // 5. LEFT VERTICAL RULER
    // ============================================================================
    function renderLeftVerticalRuler(sortedNodes) {
      const ruler = document.getElementById('timeline-left-ruler');
      if (!ruler) return;

      const eras = getNormalizedEras(sortedNodes);
      const erasHtml = eras.map(era => {
        const top = getRowY(era.startRow) - 50;
        const height = Math.max(90, (era.endRow - era.startRow + 1) * ROW_GAP);
        return `
          <div style="top: ${top}px; height: ${height}px;"
               class="absolute left-0 w-full rounded-lg border border-gold/20 bg-gold/5 p-2.5 flex flex-col justify-between pointer-events-auto shadow-sm">
            <div>
              <div class="font-cinzel text-xs font-black text-gold mb-0.5">ERA ${era.roman}</div>
              <div class="font-serif font-bold text-xs text-parchment leading-tight truncate">${era.name}</div>
            </div>
            <div class="font-mono text-[10px] text-gold/70 truncate">${era.sub}</div>
          </div>
        `;
      }).join('');

      let ticksHtml = '';
      const totalRows = sortedNodes.length;
      for (let r = 0; r < totalRows; r++) {
        const y = getRowY(r);
        const node = sortedNodes[r];
        const chapShort = node ? node.chapCode : '';
        ticksHtml += `
          <div style="top: ${y}px;" class="absolute right-0 flex items-center gap-2 -translate-y-1/2">
            <span class="font-mono text-[10px] text-slate-400 truncate max-w-[80px]">${chapShort}</span>
            <div class="w-2.5 h-[1.5px] bg-gold/40"></div>
          </div>
        `;
      }

      ruler.innerHTML = erasHtml + ticksHtml;
    }

    // ============================================================================
    // 6. VISUAL STATE & INTERACTIVITY UPDATES
    // ============================================================================
    function updateActiveVisuals(sortedNodes = getSortedNodes()) {
      const { activeTrackFilter, onlyConvergence, activeCharTrajectory } = state;

      ['all', ...TRACKS.map(t => t.id)].forEach(id => {
        const btn = document.getElementById(`btn-track-${id}`);
        if (!btn) return;
        const isActive = activeTrackFilter === id;
        btn.classList.toggle('ring-1', isActive);
        btn.classList.toggle('ring-gold', isActive);
        btn.classList.toggle('bg-white/20', isActive);
      });

      const convBtn = document.getElementById('btn-only-convergence');
      if (convBtn) {
        convBtn.classList.toggle('ring-1', onlyConvergence);
        convBtn.classList.toggle('ring-cyan-400', onlyConvergence);
        convBtn.classList.toggle('bg-cyan-500/20', onlyConvergence);
      }

      TRACKS.forEach(t => {
        const aura = document.getElementById(`track-aura-${t.id}`);
        const neon = document.getElementById(`track-neon-${t.id}`);
        const core = document.getElementById(`track-core-${t.id}`);
        if (!aura || !neon || !core) return;

        const isMatch = activeTrackFilter === 'all' || activeTrackFilter === t.id;
        aura.style.opacity = isMatch ? '0.38' : '0.08';
        neon.style.opacity = isMatch ? '0.88' : '0.15';
        core.style.opacity = isMatch ? '0.98' : '0.2';
      });

      sortedNodes.forEach(node => {
        const el = document.getElementById(`node-el-${node.id}`);
        if (!el) return;

        let visible = true;
        if (activeTrackFilter !== 'all' && (!node.tracks || !node.tracks.includes(activeTrackFilter))) {
          visible = false;
        }
        if (onlyConvergence && (!node.tracks || node.tracks.length < 2)) {
          visible = false;
        }

        const isTrajectoryHit = activeCharTrajectory && node.characters && node.characters.includes(activeCharTrajectory);
        el.style.opacity = visible ? '1' : '0.15';
        el.style.filter = visible ? 'none' : 'grayscale(80%)';
        
        if (isTrajectoryHit) {
          el.style.opacity = '1';
          el.style.filter = 'none';
          el.classList.add('scale-105');
        } else {
          el.classList.remove('scale-105');
        }
      });

      renderCharacterTrajectoryPath(sortedNodes);
    }

    function renderCharacterTrajectoryPath(sortedNodes = getSortedNodes()) {
      const trajGroup = document.getElementById('svg-char-trajectory');
      const banner = document.getElementById('trajectory-banner');
      if (!trajGroup) return;

      if (!state.activeCharTrajectory) {
        trajGroup.innerHTML = '';
        banner?.classList.add('hidden');
        return;
      }

      const charId = state.activeCharTrajectory;
      const char = CHARACTERS[charId];
      const matchingNodes = sortedNodes.filter(n => n.characters && n.characters.includes(charId));

      if (banner && char) {
        banner.classList.remove('hidden');
        document.getElementById('traj-char-name').innerText = char.name;
        document.getElementById('traj-node-count').innerText = matchingNodes.length;
      }

      if (matchingNodes.length < 2) {
        trajGroup.innerHTML = '';
        return;
      }

      let d = '';
      for (let i = 0; i < matchingNodes.length; i++) {
        const node = matchingNodes[i];
        const host = TRACKS.find(t => t.id === node.hostTrack) || TRACKS[0];
        const x = host.x;
        const y = getRowY(node.row);

        if (i === 0) {
          d += `M ${x} ${y}`;
        } else {
          const prevNode = matchingNodes[i - 1];
          const prevHost = TRACKS.find(t => t.id === prevNode.hostTrack) || TRACKS[0];
          const px = prevHost.x;
          const py = getRowY(prevNode.row);
          const midY = (py + y) / 2;
          d += ` C ${px} ${midY}, ${x} ${midY}, ${x} ${y}`;
        }
      }

      trajGroup.innerHTML = `
        <path d="${d}" fill="none" stroke="#fbbf24" stroke-width="3"
              class="char-trajectory-glow" />
      `;
    }

    // ============================================================================
    // 7. POPOVER & PINNING LOGIC
    // ============================================================================
    function handleNodeHover(nodeId, event) {
      if (state.pinnedNodeId) return;
      showNodePopover(nodeId, event);
    }

    function handleNodeLeave(nodeId) {
      if (state.pinnedNodeId) return;
      hideNodePopover();
    }

    function handleNodeClick(nodeId, event) {
      event.stopPropagation();
      if (state.pinnedNodeId === nodeId) {
        unpinNodePopover();
      } else {
        state.pinnedNodeId = nodeId;
        showNodePopover(nodeId, event, true);
      }
    }

    function showNodePopover(nodeId, event, isPinned = false) {
      const popover = document.getElementById('node-popover');
      const backdrop = document.getElementById('popover-backdrop');
      const sortedNodes = getSortedNodes();
      const node = sortedNodes.find(n => n.id === nodeId);
      if (!popover || !node) return;

      const host = TRACKS.find(t => t.id === node.hostTrack) || TRACKS[0];
      const { key: totemKey, text: totemCleanText } = parseTotemOrSymbol(node.totem);

      document.getElementById('pop-chapter').innerText = node.chapCode || node.chapter;
      
      const tracksContainer = document.getElementById('pop-tracks');
      tracksContainer.innerHTML = (node.tracks || [node.hostTrack]).map(tid => {
        const t = TRACKS.find(tr => tr.id === tid);
        if (!t) return '';
        return `<span class="px-1.5 py-0.5 rounded text-[10px] font-serif border ${t.badgeClass}">${t.name}</span>`;
      }).join('');

      const pinBadge = document.getElementById('pop-pin-badge');
      if (isPinned) {
        pinBadge.classList.remove('hidden');
        backdrop?.classList.remove('hidden');
      } else {
        pinBadge.classList.add('hidden');
        backdrop?.classList.add('hidden');
      }

      document.getElementById('pop-title').innerText = node.title;
      document.getElementById('pop-totem').innerHTML = renderTotemBadge(node.totem);
      
      const chargeEl = document.getElementById('pop-charge');
      if (chargeEl && node.valueCharge) {
        chargeEl.innerText = node.valueCharge;
        chargeEl.classList.remove('hidden');
      } else if (chargeEl) {
        chargeEl.classList.add('hidden');
      }

      document.getElementById('pop-summary').innerText = node.summary;
      
      const quoteContainer = document.getElementById('pop-quote-container');
      const quoteEl = document.getElementById('pop-quote');
      if (node.quote && node.quote.trim()) {
        quoteEl.innerText = `“${node.quote}”`;
        quoteContainer?.classList.remove('hidden');
      } else {
        quoteContainer?.classList.add('hidden');
      }

      const charsContainer = document.getElementById('pop-characters');
      charsContainer.innerHTML = (node.characters || []).map(cid => {
        const c = CHARACTERS[cid];
        const name = c ? c.name : cid;
        return `
          <button onclick="event.stopPropagation(); openCharacterModal('${cid}')"
                  class="px-2 py-1 rounded bg-white/10 hover:bg-gold/20 text-parchment hover:text-gold text-xs font-serif transition flex items-center gap-1 border border-white/10">
            ${getIcon('users', 'w-3 h-3')}
            <span>${name}</span>
          </button>
        `;
      }).join('');

      const clickX = event.clientX;
      const clickY = event.clientY;

      let popX = clickX + 20;
      let popY = clickY - 20;
      if (popX + 384 > window.innerWidth) popX = clickX - 400;
      if (popY + 380 > window.innerHeight) popY = window.innerHeight - 400;
      if (popX < 10) popX = 10;
      if (popY < 70) popY = 70;

      popover.style.left = `${popX}px`;
      popover.style.top = `${popY}px`;
      popover.classList.remove('hidden');
    }

    function hideNodePopover() {
      if (state.pinnedNodeId) return;
      document.getElementById('node-popover')?.classList.add('hidden');
      document.getElementById('popover-backdrop')?.classList.add('hidden');
    }

    function unpinNodePopover() {
      state.pinnedNodeId = null;
      hideNodePopover();
    }

    // ============================================================================
    // 8. CHARACTER DOSSIER & MODAL LOGIC
    // ============================================================================
    function toggleCharacterDrawer() {
      const drawer = document.getElementById('character-drawer');
      if (!drawer) return;
      drawer.classList.toggle('translate-x-full');
    }

    function initCharacterRoster() {
      const select = document.getElementById('char-trajectory-select');
      const tabs = document.getElementById('drawer-gen-tabs');
      const list = document.getElementById('drawer-char-list');
      if (!select || !tabs || !list) return;

      let optionsHtml = '<option value="">全景 (无追踪)</option>';
      Object.values(CHARACTERS).forEach(c => {
        optionsHtml += `<option value="${c.id}">${c.name} (${c.faction || c.genLabel || '主要人物'})</option>`;
      });
      select.innerHTML = optionsHtml;

      // Extract unique factions / generations
      const factions = new Set();
      Object.values(CHARACTERS).forEach(c => {
        if (c.faction) factions.add(c.faction);
        else if (c.genLabel) factions.add(c.genLabel);
      });

      const tabsData = [{ id: 'all', label: '全部' }];
      Array.from(factions).slice(0, 8).forEach(f => {
        tabsData.push({ id: f, label: f });
      });

      tabs.innerHTML = tabsData.map(g => `
        <button onclick="filterDrawerChars('${g.id}')"
                class="px-2.5 py-1 rounded text-slate-400 hover:text-white transition whitespace-nowrap">
          ${g.label}
        </button>
      `).join('');

      renderDrawerCharList('all');
    }

    function filterDrawerChars(filterKey) {
      renderDrawerCharList(filterKey);
    }

    function renderDrawerCharList(filterKey) {
      const list = document.getElementById('drawer-char-list');
      if (!list) return;

      const chars = Object.values(CHARACTERS).filter(c => {
        if (filterKey === 'all') return true;
        return (c.faction === filterKey) || (c.genLabel === filterKey);
      });

      list.innerHTML = chars.map(c => {
        const symbolStr = c.symbol || c.totem || '';
        const { key: symbolKey, text: symbolText } = parseTotemOrSymbol(symbolStr);
        return `
          <div onclick="openCharacterModal('${c.id}')"
               class="p-3.5 rounded-xl obsidian-glass hover:border-gold/50 cursor-pointer transition">
            <div class="flex items-center justify-between mb-1">
              <span class="text-[10px] font-mono text-gold px-1.5 py-0.5 rounded bg-gold/10 border border-gold/30">
                ${c.faction || c.genLabel || '人物档案'}
              </span>
              <span class="text-[10px] font-mono text-slate-400">${c.lifespan || c.arc || ''}</span>
            </div>
            <h4 class="font-serif font-black text-sm text-parchment">${c.name}</h4>
            <div class="text-[10px] font-cinzel text-gold/70 mb-2">${c.spanish || c.en || ''}</div>
            <div class="text-xs text-slate-300 flex items-center gap-1.5 mb-2">
              <span class="text-gold">${getIcon(symbolKey, 'w-3.5 h-3.5')}</span>
              <span class="truncate">${symbolText || '标志信物'}</span>
            </div>
            <p class="text-xs text-slate-400 line-clamp-2 italic font-serif">“${c.quote || c.bio || ''}”</p>
          </div>
        `;
      }).join('');
    }

    function openCharacterModal(charId) {
      const c = CHARACTERS[charId];
      if (!c) return;

      const modal = document.getElementById('character-modal');
      document.getElementById('modal-char-gen').innerText = c.faction || c.genLabel || '人物阵营';
      document.getElementById('modal-char-lifespan').innerText = c.lifespan || c.arc || '';
      document.getElementById('modal-char-name').innerText = c.name;
      document.getElementById('modal-char-spanish').innerText = c.spanish || c.en || '';
      document.getElementById('modal-char-symbol').innerHTML = renderTotemBadge(c.symbol || c.totem || '');
      
      const quoteBox = document.getElementById('modal-quote-box');
      const quoteEl = document.getElementById('modal-char-quote');
      if (c.quote && c.quote.trim()) {
        quoteEl.innerText = `“${c.quote}”`;
        quoteBox?.classList.remove('hidden');
      } else {
        quoteBox?.classList.add('hidden');
      }

      document.getElementById('modal-char-bio').innerText = c.bio || '暂无生平详述';

      const sortedNodes = getSortedNodes();
      const count = sortedNodes.filter(n => n.characters && n.characters.includes(charId)).length;
      document.getElementById('modal-char-events-count').innerText = count;

      const traceBtn = document.getElementById('modal-btn-trace');
      traceBtn.onclick = () => {
        setCharacterTrajectory(charId);
        closeCharacterModal();
      };

      const relsContainer = document.getElementById('modal-char-relations');
      if (c.relations && typeof c.relations === 'object') {
        relsContainer.innerHTML = Object.entries(c.relations).map(([relType, relTarget]) => {
          const targetName = Array.isArray(relTarget) ? relTarget.map(tid => CHARACTERS[tid]?.name || tid).join(', ') : (CHARACTERS[relTarget]?.name || relTarget);
          return `
            <div class="p-2 rounded bg-white/5 border border-white/5 flex items-center justify-between">
              <span class="text-slate-400">${relType}</span>
              <span class="text-parchment font-serif font-medium truncate max-w-[140px]">${targetName}</span>
            </div>
          `;
        }).join('');
      } else {
        relsContainer.innerHTML = '<span class="text-slate-500">无特殊关联记载</span>';
      }

      modal.classList.remove('hidden');
    }

    function closeCharacterModal() {
      document.getElementById('character-modal')?.classList.add('hidden');
    }

    // ============================================================================
    // 9. HOMONYM & THEMATIC ANALYSIS MODAL
    // ============================================================================
    function openHomonymModal() {
      const modal = document.getElementById('homonym-modal');
      const chars = Object.values(CHARACTERS);

      // Distribute characters or thematic groups into 3 columns
      const col1 = chars.slice(0, Math.ceil(chars.length / 3));
      const col2 = chars.slice(Math.ceil(chars.length / 3), Math.ceil((chars.length * 2) / 3));
      const col3 = chars.slice(Math.ceil((chars.length * 2) / 3));

      const renderItems = (items) => items.map(item => `
        <div onclick="openCharacterModal('${item.id}')" class="p-3 rounded-xl obsidian-glass border border-white/5 hover:border-gold/40 cursor-pointer transition">
          <div class="text-[10px] font-mono text-gold mb-1">${item.faction || item.genLabel || '核心角色'}</div>
          <div class="font-serif font-black text-xs text-parchment mb-1">${item.name}</div>
          <p class="text-[11px] text-slate-400 font-sans leading-relaxed line-clamp-2">${item.lifespan || item.arc || item.bio || ''}</p>
        </div>
      `).join('');

      document.getElementById('homonym-aurelianos').innerHTML = renderItems(col1);
      document.getElementById('homonym-arcadios').innerHTML = renderItems(col2);
      document.getElementById('homonym-women').innerHTML = renderItems(col3);

      modal.classList.remove('hidden');
    }

    function closeHomonymModal() {
      document.getElementById('homonym-modal')?.classList.add('hidden');
    }

    // ============================================================================
    // 10. GENEALOGY / RELATIONSHIP COMPLETE TREE MODAL (PAN & ZOOM)
    // ============================================================================
    let treeState = { zoom: 1.0, panX: 40, panY: 40 };

    function openGenealogyModal() {
      const modal = document.getElementById('genealogy-modal');
      modal.classList.remove('hidden');
      renderGenealogyCanvas();
      applyTreeTransform();
    }

    function closeGenealogyModal() {
      document.getElementById('genealogy-modal')?.classList.add('hidden');
    }

    function setTreeZoom(delta) {
      treeState.zoom = Math.max(0.4, Math.min(2.0, treeState.zoom + delta));
      applyTreeTransform();
    }

    function resetTreeZoom() {
      treeState.zoom = 1.0;
      treeState.panX = 40;
      treeState.panY = 40;
      applyTreeTransform();
    }

    function applyTreeTransform() {
      const canvas = document.getElementById('tree-canvas');
      const text = document.getElementById('tree-zoom-text');
      if (!canvas || !text) return;
      canvas.style.transform = `translate(${treeState.panX}px, ${treeState.panY}px) scale(${treeState.zoom})`;
      text.innerText = `${Math.round(treeState.zoom * 100)}%`;
    }

    function renderGenealogyCanvas() {
      const axisLayer = document.getElementById('tree-axis-layer');
      const svgLayer = document.getElementById('tree-svg-layer');
      const nodesLayer = document.getElementById('tree-nodes-layer');
      if (!axisLayer || !svgLayer || !nodesLayer) return;

      const chars = Object.values(CHARACTERS);
      if (chars.length === 0) return;

      const cols = 4;
      const colWidth = 240;
      const rowHeight = 140;
      const startX = 80;
      const startY = 80;

      const treeNodes = chars.map((c, idx) => {
        const col = idx % cols;
        const row = Math.floor(idx / cols);
        const x = startX + col * colWidth;
        const y = startY + row * rowHeight;
        return { ...c, x, y };
      });

      const numRows = Math.ceil(chars.length / cols);
      let axisHtml = '';
      for (let r = 0; r < numRows; r++) {
        const y = startY + r * rowHeight;
        axisHtml += `
          <div style="top: ${y}px;" class="absolute left-6 right-6 border-b border-white/5 flex items-center justify-between text-[10px] font-mono text-slate-500">
            <span>人物梯队 #${r + 1}</span>
          </div>
        `;
      }
      axisLayer.innerHTML = axisHtml;

      // Build relationship links
      const links = [];
      treeNodes.forEach(src => {
        if (src.relations && typeof src.relations === 'object') {
          Object.values(src.relations).forEach(target => {
            const targets = Array.isArray(target) ? target : [target];
            targets.forEach(tgtId => {
              const dst = treeNodes.find(n => n.id === tgtId);
              if (dst && src.id !== dst.id) {
                links.push([src, dst]);
              }
            });
          });
        }
      });

      let svgHtml = '';
      links.forEach(([s, d]) => {
        const midY = (s.y + d.y) / 2;
        svgHtml += `
          <path d="M ${s.x + 80} ${s.y + 24} C ${s.x + 80} ${midY}, ${d.x + 80} ${midY}, ${d.x + 80} ${d.y + 24}"
                fill="none" stroke="rgba(212, 168, 83, 0.4)" stroke-width="1.8" />
        `;
      });
      svgLayer.innerHTML = svgHtml;

      nodesLayer.innerHTML = treeNodes.map(n => `
        <div onclick="openCharacterModal('${n.id}')"
             style="left: ${n.x}px; top: ${n.y}px;"
             class="absolute w-44 p-2.5 rounded-xl obsidian-glass border border-gold/40 text-parchment hover:border-gold hover:scale-105 transition cursor-pointer text-center shadow-lg">
          <div class="text-[9px] font-mono text-gold/70 mb-0.5 truncate">${n.faction || n.genLabel || '人物档案'}</div>
          <div class="font-serif font-bold text-xs truncate">${n.name}</div>
        </div>
      `).join('');
    }

    // ============================================================================
    // 11. STATIC AMBIENT PARTICLES (FIXED CANVAS LOOP)
    // ============================================================================
    function initSceneryEffects() {
      const canvas = document.getElementById('stardust-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let w = canvas.width = window.innerWidth;
      let h = canvas.height = window.innerHeight;

      window.addEventListener('resize', () => {
        w = canvas.width = window.innerWidth;
        h = canvas.height = window.innerHeight;
      });

      const particles = [];
      for (let i = 0; i < 40; i++) {
        particles.push({
          x: Math.random() * w,
          y: Math.random() * h,
          radius: Math.random() * 1.5 + 0.6,
          isButterfly: i % 4 === 0,
          speedY: -(Math.random() * 0.35 + 0.1),
          speedX: (Math.random() - 0.5) * 0.3,
          opacity: Math.random() * 0.5 + 0.2,
          pulse: Math.random() * Math.PI * 2
        });
      }

      function draw() {
        ctx.clearRect(0, 0, w, h);

        particles.forEach(p => {
          p.y += p.speedY;
          p.x += p.speedX;
          p.pulse += 0.03;
          if (p.y < -10) p.y = h + 10;
          if (p.x < -10) p.x = w + 10;
          if (p.x > w + 10) p.x = -10;

          const currentOpacity = p.opacity * (0.6 + 0.4 * Math.sin(p.pulse));

          if (p.isButterfly) {
            ctx.save();
            ctx.translate(p.x, p.y);
            ctx.fillStyle = `rgba(251, 191, 36, ${currentOpacity * 0.8})`;
            ctx.beginPath();
            const wingAngle = Math.sin(p.pulse * 3) * 3;
            ctx.ellipse(-2, 0, 3, Math.abs(wingAngle) + 1, 0, 0, Math.PI * 2);
            ctx.ellipse(2, 0, 3, Math.abs(wingAngle) + 1, 0, 0, Math.PI * 2);
            ctx.fill();
            ctx.restore();
          } else {
            ctx.fillStyle = `rgba(212, 168, 83, ${currentOpacity})`;
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
            ctx.fill();
          }
        });

        requestAnimationFrame(draw);
      }

      draw();
    }

    // ============================================================================
    // 12. ERA OBSERVER & LIVE CHAPTER SYNC
    // ============================================================================
    function initEraMasterCardObserver(sortedNodes) {
      const viewport = document.getElementById('timeline-viewport');
      if (!viewport) return;

      const eras = getNormalizedEras(sortedNodes);
      const totalRows = sortedNodes.length;

      viewport.addEventListener('scroll', () => {
        const scrollTop = viewport.scrollTop;
        const centerRow = Math.max(0, Math.min(totalRows - 1, Math.round((scrollTop + viewport.clientHeight / 2 - START_Y) / ROW_GAP)));
        
        const currentEra = eras.find(e => centerRow >= e.startRow && centerRow <= e.endRow) || eras[0];
        if (currentEra && currentEra.id !== state.currentEraId) {
          state.currentEraId = currentEra.id;
          
          const romanEl = document.getElementById('era-card-roman');
          const nameEl = document.getElementById('era-card-name');
          const subEl = document.getElementById('era-card-sub');
          if (romanEl) romanEl.innerText = currentEra.roman;
          if (nameEl) nameEl.innerText = currentEra.name;
          if (subEl) subEl.innerText = currentEra.sub;

          document.querySelectorAll('.chapter-nav-item').forEach((el, idx) => {
            el.classList.toggle('active', (idx + 1) === currentEra.id);
          });
        }
      });
    }

    function initChapterQuickNav(sortedNodes) {
      const container = document.getElementById('chapter-quick-nav');
      if (!container) return;

      const eras = getNormalizedEras(sortedNodes);
      container.innerHTML = `
        <div class="text-[9px] font-cinzel tracking-[0.2em] text-slate-400 uppercase font-semibold mb-1">
          CHAPTERS
        </div>
        ` + eras.map((era, idx) => `
          <div class="chapter-nav-item ${idx === 0 ? 'active' : ''}" onclick="scrollToEra(${era.id})">
            <span class="text-[10px] font-cinzel text-gold font-bold">${era.roman} · ${era.sub || ''}</span>
            <span class="text-xs font-serif text-slate-300 truncate">${era.name}</span>
          </div>
        `).join('');
    }

    function scrollToEra(eraId) {
      const sortedNodes = getSortedNodes();
      const eras = getNormalizedEras(sortedNodes);
      const era = eras.find(e => e.id === eraId);
      if (!era) return;
      const targetY = getRowY(era.startRow) - 100;
      document.getElementById('timeline-viewport')?.scrollTo({
        top: Math.max(0, targetY),
        behavior: 'smooth'
      });
    }

    function scrollToNextEra() {
      const sortedNodes = getSortedNodes();
      const eras = getNormalizedEras(sortedNodes);
      let nextId = state.currentEraId + 1;
      if (nextId > eras.length) nextId = 1;
      scrollToEra(nextId);
    }

    // Controls
    function setTrackFilter(trackId) {
      state.activeTrackFilter = trackId;
      updateActiveVisuals();
    }

    function toggleOnlyConvergence() {
      state.onlyConvergence = !state.onlyConvergence;
      updateActiveVisuals();
    }

    function setCharacterTrajectory(charId) {
      state.activeCharTrajectory = charId || null;
      const select = document.getElementById('char-trajectory-select');
      if (select) select.value = charId || '';
      updateActiveVisuals();
    }

    function toggleChronology() {
      state.chronology = (state.chronology === 'fabula') ? 'syuzhet' : 'fabula';
      const label = document.getElementById('chrono-label');
      if (label) label.innerText = (state.chronology === 'fabula') ? '物理时序' : '叙事时序';
      renderAll();
    }

    function changeZoom(delta) {
      state.zoomLevel = Math.max(0.6, Math.min(1.6, state.zoomLevel + delta));
      applyZoom();
    }

    function resetZoom() {
      state.zoomLevel = 1.0;
      applyZoom();
    }

    function applyZoom() {
      const stage = document.getElementById('timeline-stage');
      const label = document.getElementById('zoom-label');
      if (!stage || !label) return;
      stage.style.transform = `scale(${state.zoomLevel})`;
      label.innerText = `${Math.round(state.zoomLevel * 100)}%`;
      syncTrackHeadersPosition();
    }

    function mountStaticIcons() {
      const setIcon = (id, iconName) => {
        const el = document.getElementById(id);
        if (el && SVG_ICONS[iconName]) el.innerHTML = SVG_ICONS[iconName];
      };
      setIcon('icon-chrono-btn', 'chrono');
      setIcon('icon-users-btn', 'users');
      setIcon('icon-tree-btn', 'tree');
      setIcon('icon-compass-btn', 'compass');
      setIcon('icon-zoomin-btn', 'zoom-in');
      setIcon('icon-zoomout-btn', 'zoom-out');
      setIcon('icon-traj-flame', 'trajectory');
      setIcon('icon-traj-close', 'close');
      setIcon('icon-pop-pinned', 'pinned');
      setIcon('icon-pop-close', 'close');
      setIcon('icon-pop-users', 'users');
      setIcon('icon-drawer-users', 'users');
      setIcon('icon-drawer-close', 'close');
      setIcon('icon-modal-close', 'close');
      setIcon('icon-modal-trace', 'trajectory');
      setIcon('icon-homonym-compass', 'compass');
      setIcon('icon-homonym-close', 'close');
      setIcon('icon-hn-fish', 'fish');
      setIcon('icon-hn-compass', 'compass');
      setIcon('icon-hn-butterfly', 'butterfly');
      setIcon('icon-tree-modal', 'tree');
      setIcon('icon-tree-close', 'close');
      setIcon('icon-traj-card-flame', 'trajectory');
    }

    function initStoryMetadata() {
      const title = STORY_DATA.title || '多轨交叉时间轴';
      const cleanTitle = title.replace(/[《》]/g, '').trim();
      const stampChar = cleanTitle ? cleanTitle.charAt(0) : '史';
      
      const stampEl = document.getElementById('header-stamp-char');
      if (stampEl) stampEl.innerText = stampChar;

      const titleEl = document.getElementById('header-title');
      if (titleEl) titleEl.innerText = title;

      const subEl = document.getElementById('header-subtitle');
      if (subEl) subEl.innerText = STORY_DATA.subtitle || 'NARRATIVE VISUALIZATION';

      const topoMap = {
        'orthogonal': '正交多轨史诗拓扑',
        'dual-helix': '双螺旋对立拓扑',
        'git-polyphony': 'Git分支复调叙事拓扑',
        'layered-spacetime': '分层时空跳跃拓扑'
      };
      const topoText = topoMap[STORY_DATA.topologyType] || '多轨交叉叙事图谱';
      const tagEl = document.getElementById('header-tagline');
      if (tagEl) tagEl.innerText = `${topoText} · 典藏流光版`;

      const chronoLabel = document.getElementById('chrono-label');
      if (chronoLabel) chronoLabel.innerText = (state.chronology === 'fabula') ? '物理时序' : '叙事时序';

      // Initialize ERA Master Card with actual Era 1 content immediately
      const sortedNodes = getSortedNodes();
      const eras = getNormalizedEras(sortedNodes);
      if (eras.length > 0) {
        const romanEl = document.getElementById('era-card-roman');
        const nameEl = document.getElementById('era-card-name');
        const subEl = document.getElementById('era-card-sub');
        if (romanEl) romanEl.innerText = eras[0].roman;
        if (nameEl) nameEl.innerText = eras[0].name;
        if (subEl) subEl.innerText = eras[0].sub;
      }
    }

    function renderAll() {
      const sortedNodes = getSortedNodes();
      const { stageWidth, stageHeight } = getDimensions(sortedNodes);

      const stage = document.getElementById('timeline-stage');
      const svg = document.getElementById('timeline-svg');
      if (stage) {
        stage.style.width = `${stageWidth}px`;
        stage.style.minHeight = `${stageHeight}px`;
      }
      if (svg) {
        svg.style.minWidth = `${stageWidth}px`;
        svg.style.minHeight = `${stageHeight}px`;
      }

      renderTopTrackHeaders();
      renderSVGTracksAndGuides(sortedNodes);
      renderTimelineNodes(sortedNodes);
      renderLeftVerticalRuler(sortedNodes);
      initChapterQuickNav(sortedNodes);
      updateActiveVisuals(sortedNodes);
      syncTrackHeadersPosition();
    }

    // ============================================================================
    // 13. INITIALIZATION SEQUENCE
    // ============================================================================
    window.addEventListener('DOMContentLoaded', () => {
      initStoryMetadata();
      mountStaticIcons();
      initCharacterRoster();
      renderAll();
      initSceneryEffects();

      const sortedNodes = getSortedNodes();
      initEraMasterCardObserver(sortedNodes);

      // Viewport scroll & window resize synchronization for Header Track Filters
      const viewport = document.getElementById('timeline-viewport');
      if (viewport) {
        viewport.addEventListener('scroll', syncTrackHeadersPosition);
      }
      window.addEventListener('resize', syncTrackHeadersPosition);
    });
  </script>
</body>
</html>
"""

with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(TEMPLATE_HTML)

print(f"✅ Successfully wrote new template to: {OUT_PATH}")
print(f"   Size: {OUT_PATH.stat().st_size:,} bytes")
