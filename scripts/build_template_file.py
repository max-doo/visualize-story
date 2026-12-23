# -*- coding: utf-8 -*-
"""
Builder script to generate visualize-story/assets/template.html (SOP V3.1).
"""
from pathlib import Path

OUT_PATH = Path(__file__).resolve().parent.parent / "visualize-story" / "assets" / "template.html"

TEMPLATE_HTML = r'''<!DOCTYPE html>
<html lang="zh-CN" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title id="page-title">多轨交叉故事线与叙事拓扑图鉴</title>
  
  <!-- Build-time Tailwind CSS; no runtime CDN or remote fonts. -->
  <style id="tailwind-offline">/* __TAILWIND_CSS__ */</style>

  <style>
    /* ==========================================================================
       1. GLOBAL RESET & LUXURY TYPOGRAPHY
       ========================================================================== */
:root {
      /* UNIFIED TYPOGRAPHY SCALE (Strict Floor: 12px / 0.75rem) */
      --font-2xl: 1.5rem;    /* 24px: Display / Hero */
      --font-xl: 1.25rem;    /* 20px: Title / H1 */
      --font-lg: 1.125rem;   /* 18px: Subhead / H2 */
      --font-base: 1rem;     /* 16px: Card Title / Section */
      --font-sm: 0.875rem;   /* 14px: Body / Regular */
      --font-xs: 0.75rem;    /* 12px: HARD MINIMUM FLOOR (Badges, Metas, Labels) */
    }

    * {
      box-sizing: border-box;
      user-select: none;
    }
    
    html, body {
      background-color: #05060a;
      color: #ede5d5;
      overflow: hidden;
      height: 100vh;
      width: 100vw;
      font-family: "Noto Sans SC", system-ui, sans-serif;
      font-size: 16px;
    }

    .font-serif {
      font-family: "Noto Serif SC", "Songti SC", "SimSun", ui-serif, Georgia, serif;
    }

    /* Preset-driven GPU fluid background */
    #epic-shader-canvas {
      position: fixed;
      inset: 0;
      width: 100vw;
      height: 100vh;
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
      z-index: 1;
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

    .storyline-node-group:hover .node-outer-halo {
      animation: none;
      transform: scale(1.38);
      opacity: 1;
      filter: brightness(1.3);
    }
    .storyline-node-group:hover .node-middle-ring {
      transform: scale(1.15);
      border-width: 2.5px;
    }
    .storyline-node-group:hover .node-inner-core {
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
      transform: translateY(-50%) scale(1);
      transform-origin: center center;
      transition: all 0.28s cubic-bezier(0.16, 1, 0.3, 1);
      z-index: 20;
      cursor: pointer;
    }
    .storyline-node-group:hover .node-card-pill,
    .node-card-pill:hover {
      background: rgba(22, 28, 42, 0.98);
      border-color: rgba(212, 168, 83, 0.65);
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.85), 0 0 22px rgba(212, 168, 83, 0.35);
      transform: translateY(-50%) scale(1.08);
      z-index: 35;
    }

    /* ==========================================================================
       5. FIXED HUD OVERLAYS (NEVER SCROLL OUT OF VIEW!)
       ========================================================================== */
    /* ==========================================================================
       5. LEFT CONTROL RAIL & DOCKED RIGHT SIDEBAR STYLES (SOP V3.1 UPGRADE)
       ========================================================================== */
    #left-control-rail {
      z-index: 40;
      transition: top 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      scrollbar-width: none;
      -ms-overflow-style: none;
    }
    #left-control-rail::-webkit-scrollbar {
      display: none;
    }

    .action-dock-btn {
      width: 100%;
      padding: 6px 10px;
      border-radius: 8px;
      font-size: 12px;
      color: #cbd5e1;
      border: 1px solid transparent;
      transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
    }
    .action-dock-btn:hover {
      color: #fdf6e7;
      background: rgba(212, 168, 83, 0.15);
      border-color: rgba(212, 168, 83, 0.45);
      transform: translateX(2px);
    }
    .action-dock-btn.active {
      color: #fbbf24;
      background: rgba(212, 168, 83, 0.22);
      border-color: rgba(212, 168, 83, 0.7);
      box-shadow: 0 0 14px rgba(212, 168, 83, 0.3);
    }

    /* Left Quick Chapter Nav */
    .chapter-quick-nav {
      pointer-events: auto;
    }
    .chapter-nav-item {
      display: flex;
      flex-direction: column;
      cursor: pointer;
      padding: 5px 8px;
      border-radius: 6px;
      transition: all 0.25s ease;
      border: 1px solid transparent;
    }
    .chapter-nav-item:hover {
      background: rgba(212, 168, 83, 0.12);
      border-color: rgba(212, 168, 83, 0.3);
    }
    .chapter-nav-item.active {
      background: rgba(212, 168, 83, 0.2);
      border-left: 2.5px solid #fbbf24;
      box-shadow: 0 0 12px rgba(251, 191, 36, 0.25);
    }

    /* Trajectory Floating Card in Left Rail */
    .trajectory-floating-card {
      pointer-events: auto;
    }

    /* Right Docked Sidebar (Occupies page space side-by-side, NO overlay mask) */
    #right-docked-sidebar {
      width: 480px;
      max-width: 42vw;
      min-width: 380px;
    }
    @media (max-width: 1280px) {
      #right-docked-sidebar {
        width: 420px;
        min-width: 340px;
      }
    }
    @media (max-width: 1024px) {
      #right-docked-sidebar {
        width: 360px;
        min-width: 300px;
      }
    }

    /* ==========================================================================
       SOP V3.1 EXTENSIONS: ANTI-SPOILER, PULSE GLOW & COMPANION
       ========================================================================== */
    .spoiler-masked {
      opacity: 0.18 !important;
      filter: blur(4px) grayscale(0.7) !important;
      transition: all 0.3s ease;
    }
    .spoiler-masked:hover {
      opacity: 0.55 !important;
      filter: blur(2px) grayscale(0.3) !important;
    }
    .node-pulse-highlight {
      animation: pulseNodeGlow 1.2s ease-in-out infinite alternate !important;
      z-index: 40 !important;
    }
    @keyframes pulseNodeGlow {
      0% { transform: scale(1); filter: drop-shadow(0 0 6px #fbbf24); }
      100% { transform: scale(1.15); filter: drop-shadow(0 0 25px #fbbf24) drop-shadow(0 0 40px #f59e0b); }
    }
    .chapter-flash-highlight {
      animation: flashChapterBorder 1.8s ease-out 1;
    }
    @keyframes flashChapterBorder {
      0% { border-color: #fbbf24; box-shadow: 0 0 35px rgba(251, 191, 36, 0.7); background: rgba(212, 168, 83, 0.15); }
      100% { border-color: rgba(255, 255, 255, 0.08); box-shadow: none; background: rgba(16, 19, 29, 0.7); }
    }

    /* Mobile FAB (hidden on desktop; flex is restored inside the mobile media query above) */
    #mobile-rail-fab {
      display: none;
      position: fixed;
      left: 10px;
      bottom: calc(14px + env(safe-area-inset-bottom, 0px));
      z-index: 46;
      width: 44px;
      height: 44px;
      border-radius: 12px;
      align-items: center;
      justify-content: center;
      background: rgba(13, 16, 26, 0.92);
      border: 1px solid rgba(212, 168, 83, 0.45);
      box-shadow: 0 6px 22px rgba(0, 0, 0, 0.65), 0 0 14px rgba(212, 168, 83, 0.15);
      color: #e8c877;
      backdrop-filter: blur(10px);
    }
    #mobile-rail-fab:active {
      transform: scale(0.94);
    }

    /* ==========================================================================
       MOBILE ADAPTATION (<= 767px): sheet rails, compact chrome, touch canvas
       ========================================================================== */
    @media (max-width: 767px) {
      body {
        height: 100dvh;
      }
      #main-stage-wrapper {
        height: auto !important;
        min-height: 0;
      }
      /* Header: slim padding, hide desktop-aligned track pills & global pills */
      header {
        height: 3.5rem !important;
        padding-left: 0.5rem !important;
        padding-right: 0.5rem !important;
      }
      #header-track-filters,
      #header-global-filters {
        display: none !important;
      }
      #header-title {
        font-size: 1rem;
      }
      #header-tagline {
        display: none;
      }
      #btn-chrono-toggle {
        display: none !important;
      }
      /* Title group must yield so the spoiler control stays on-screen */
      #header-title-group {
        flex: 1 1 0%;
        min-width: 0;
        flex-shrink: 1 !important;
        overflow: hidden;
      }
      #spoiler-select {
        max-width: 84px !important;
      }
      /* Left rail becomes a slide-in sheet controlled by the FAB */
      #left-control-rail {
        left: 0 !important;
        top: 3.5rem !important;
        bottom: 0 !important;
        width: 240px !important;
        padding: 10px 10px 24px 10px;
        background: rgba(6, 8, 14, 0.96);
        border-right: 1px solid rgba(212, 168, 83, 0.28);
        backdrop-filter: blur(14px);
        pointer-events: auto !important;
        transform: translateX(-105%);
        transition: transform 0.28s ease;
        overflow-y: auto;
      }
      #left-control-rail.mobile-open {
        transform: translateX(0);
      }
      #left-control-rail > div {
        width: 100%;
      }
      /* Right docked sidebar becomes a full-screen overlay */
      #right-docked-sidebar {
        position: fixed !important;
        top: 0;
        right: 0;
        bottom: 0;
        width: 100vw !important;
        max-width: 100vw !important;
        min-width: 0 !important;
        z-index: 55;
        border-left: none;
        background: rgba(10, 13, 21, 0.97);
      }
      /* Node popover becomes a bottom sheet */
      #node-popover.mobile-sheet {
        left: 0 !important;
        right: 0 !important;
        top: auto !important;
        bottom: 0 !important;
        width: 100% !important;
        max-width: 100% !important;
        max-height: 68dvh;
        overflow-y: auto;
        border-radius: 16px 16px 0 0 !important;
        border-bottom: none !important;
        padding: 14px 16px calc(16px + env(safe-area-inset-bottom, 0px)) !important;
        background: rgba(11, 14, 23, 0.98);
      }
      /* Sheet drag handle (swipe-to-dismiss affordance) */
      .sheet-handle {
        display: none;
      }
      #node-popover.mobile-sheet .sheet-handle {
        display: flex;
        justify-content: center;
        padding: 0 0 8px 0;
      }
      #node-popover.mobile-sheet .sheet-handle::before {
        content: "";
        width: 40px;
        height: 4px;
        border-radius: 2px;
        background: rgba(212, 168, 83, 0.5);
      }
      /* Sheet header badges: nowrap chips; pin badge hidden (pinning is default) */
      #node-popover.mobile-sheet #pop-pin-badge {
        display: none !important;
      }
      #node-popover.mobile-sheet #pop-chapter,
      #node-popover.mobile-sheet #pop-tracks span {
        white-space: nowrap;
        flex-shrink: 0;
      }
      #node-popover.mobile-sheet #pop-chapter {
        max-width: 36vw;
        overflow: hidden;
        text-overflow: ellipsis;
      }
      #node-popover.mobile-sheet #pop-tracks {
        overflow-x: auto;
        scrollbar-width: none;
        flex-wrap: nowrap !important;
        flex: 1 1 0%;
        min-width: 0;
        max-width: 42vw;
      }
      /* Bigger close hit-area on touch */
      #node-popover.mobile-sheet > div:first-child > button {
        padding: 6px;
      }
      /* Character modal breathes to the edges */
      #character-modal {
        padding: 8px !important;
      }
      #character-modal .overflow-y-auto {
        padding: 18px !important;
      }
      /* Canvas accepts pan + pinch gestures */
      #storyline-viewport {
        touch-action: pan-x pan-y;
        -webkit-overflow-scrolling: touch;
      }
      /* Larger tap targets in HUD zoom controls */
      #icon-zoomout-btn, #icon-zoomin-btn {
        width: 30px !important;
        height: 30px !important;
      }
      /* Filter pills: comfortable touch height */
      #mobile-track-bar button {
        padding-top: 7px;
        padding-bottom: 7px;
        white-space: nowrap;
      }
      /* Trajectory banner never overflows narrow screens */
      #trajectory-banner {
        max-width: calc(100vw - 20px);
        top: 7rem !important;
        left: 0.5rem !important;
        right: 0.5rem !important;
        transform: none !important;
        justify-content: center;
      }
      /* Dramatic analytics panel: compact mobile chrome */
      #dramatic-analytics-dashboard {
        padding: 8px 10px !important;
      }
      #dramatic-analytics-dashboard > div:first-child {
        flex-wrap: wrap;
        row-gap: 4px;
      }
      #dramatic-analytics-dashboard h4 {
        line-height: 1.35;
      }
      #dramatic-analytics-dashboard h4 .font-mono {
        display: none;
      }
      #analytics-title-full {
        display: none;
      }
      #analytics-title-short {
        display: inline !important;
      }
      #dramatic-analytics-dashboard .flex.items-center.gap-3 {
        flex-wrap: wrap;
        row-gap: 4px;
      }
      /* Waveform canvas gets more vertical room on touch screens */
      #dramatic-analytics-dashboard .h-28 {
        height: 9.5rem !important;
      }
      /* Character roster cards: faction badge never fights the meta text */
      .char-card-mobile-meta {
        max-width: 46%;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
      #mobile-rail-fab {
        display: flex;
      }
    }

    /* Very narrow phones (<= 380px): shrink the header title a notch */
    @media (max-width: 380px) {
      #header-title {
        font-size: 0.9rem;
      }
      #spoiler-select {
        max-width: 72px !important;
      }
    }


  </style>
</head>

<body class="flex flex-col h-screen w-screen overflow-hidden select-none">

  <!-- ==========================================================================
       PRESET-DRIVEN FIXED BACKGROUND (GPU FLUID + PARTICLES)
       ========================================================================== -->
  <canvas id="epic-shader-canvas"></canvas>
  <canvas id="stardust-canvas"></canvas>

  <!-- Mobile FAB: toggles the left control rail sheet -->
  <button id="mobile-rail-fab" onclick="toggleMobileRail()" title="打开导航与工具"
          aria-label="导航与工具">
    <svg class="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M4 6h16M4 12h16M4 18h10"/>
    </svg>
  </button>

  <!-- ==========================================================================
       LEFT CONTROL RAIL (NAVIGATION, TOOLS, CHAPTERS & ZOOM HUD - CONSOLIDATED)
       ========================================================================== -->
  <aside id="left-control-rail" class="fixed left-4 top-20 bottom-4 w-44 z-[40] flex flex-col gap-2.5 pointer-events-none no-scrollbar overflow-y-auto">
    
    <!-- 1. Left Function Action Dock (Moved from top bar - 截图红框处) -->
    <div id="left-action-dock" class="pointer-events-auto bg-obsidian-surface/90 border border-gold/30 rounded-xl p-2 shadow-2xl backdrop-blur-md flex flex-col gap-1 shrink-0">
      <div class="text-xs font-cinzel font-bold text-gold/80 tracking-[0.2em] px-2 py-1 uppercase border-b border-white/5 flex items-center justify-between mb-0.5">
        <span>功能导航</span>
        <span class="text-xs font-mono text-slate-500">TOOLS</span>
      </div>

      <!-- Chapter Companion Button (SOP V3.1) -->
      <button id="btn-chapter-companion" onclick="toggleSidebarView('companion')" title="章节流光伴读 (Summary LOD)"
              class="action-dock-btn">
        <span class="w-4 h-4 text-gold flex items-center justify-center shrink-0" id="icon-companion-btn"></span>
        <span class="font-serif">章节伴读</span>
      </button>

      <!-- Book Interpretation Dossier Modal Button (SOP V3.1) -->
      <button id="btn-book-dossier" onclick="toggleSidebarView('dossier')" title="全景深度解读全景智库 (DIMENSION-5)"
              class="action-dock-btn">
        <span class="w-4 h-4 text-gold flex items-center justify-center shrink-0" id="icon-dossier-btn"></span>
        <span class="font-serif">全书解读</span>
      </button>

      <!-- Character Dossier Drawer Button -->
      <button id="btn-character-drawer" onclick="toggleSidebarView('character')" title="人物全景图鉴"
              class="action-dock-btn">
        <span class="w-4 h-4 text-gold flex items-center justify-center shrink-0" id="icon-users-btn"></span>
        <span class="font-serif">人物图鉴</span>
      </button>

      <!-- Dramatic Analytics Waveform Button (SOP V3.1) -->
      <button id="btn-dramatic-analytics" onclick="toggleDramaticAnalytics()" title="创作者视区 · 麦基价值波形与伏笔张力"
              class="action-dock-btn">
        <span class="w-4 h-4 text-purple-300 flex items-center justify-center shrink-0" id="icon-analytics-btn"></span>
        <span class="font-serif">剧作波形</span>
      </button>

      <!-- Complete Genealogy / Relationship Matrix Modal Button -->
      <a id="btn-genealogy" href="#" target="_self" onclick="handleGenealogyClick(event)" title="世系谱系与人物关系全景工作台"
         class="action-dock-btn">
        <span class="w-4 h-4 text-gold flex items-center justify-center shrink-0" id="icon-tree-btn"></span>
        <span class="font-serif" id="btn-genealogy-label">关系谱系</span>
      </a>

    </div>

    <!-- 2. Left Quick Chapter Navigation Directory (原右下角导航目录) -->
    <div id="chapter-quick-nav" class="pointer-events-auto bg-obsidian-surface/90 border border-gold/30 rounded-xl p-2 shadow-2xl backdrop-blur-md flex flex-col gap-1 shrink-0">
      <div class="text-xs font-cinzel font-bold text-gold/80 tracking-[0.2em] px-2 py-1 uppercase border-b border-white/5 flex items-center justify-between mb-0.5">
        <span>章节目录</span>
        <span class="text-xs font-mono text-slate-500">INDEX</span>
      </div>
      <!-- Populated dynamically by initChapterQuickNav -->
    </div>

    <!-- 3. Left Trajectory & Zoom HUD Card -->
    <div id="trajectory-floating-card" class="pointer-events-auto bg-obsidian-surface/90 border border-gold/30 rounded-xl p-2.5 shadow-2xl backdrop-blur-md shrink-0">
      <div class="flex items-center justify-between mb-1.5">
        <div class="flex items-center gap-1.5 text-xs font-serif text-parchment font-bold">
          <span class="w-3.5 h-3.5 text-gold flex items-center justify-center shrink-0" id="icon-traj-card-flame"></span>
          <span>轨迹追踪</span>
        </div>
        <span class="text-xs font-mono text-gold/70">HUD</span>
      </div>

      <select id="char-trajectory-select" onchange="setCharacterTrajectory(this.value)"
              class="w-full bg-black/60 border border-gold/40 text-xs text-parchment rounded px-2 py-1.5 mb-2 focus:outline-none focus:border-gold">
        <option value="">全景 (无追踪)</option>
      </select>

      <!-- Visual Zoom Level Pill -->
      <div class="flex items-center justify-between pt-1 border-t border-white/10 text-xs">
        <span class="text-slate-400 font-mono">画布缩放</span>
        <div class="flex items-center gap-1">
          <button id="icon-zoomout-btn" onclick="changeZoom(-0.1)" class="w-5 h-5 rounded bg-white/5 hover:bg-gold/20 text-slate-300 flex items-center justify-center font-mono" title="缩小">-</button>
          <span id="zoom-label" class="font-mono text-gold px-1 font-bold">100%</span>
          <button id="icon-zoomin-btn" onclick="changeZoom(0.1)" class="w-5 h-5 rounded bg-white/5 hover:bg-gold/20 text-slate-300 flex items-center justify-center font-mono" title="放大">+</button>
        </div>
      </div>
    </div>

    <!-- Hidden compatibility elements for ERA Master Card observer -->
    <div id="era-master-card" class="hidden">
      <span id="era-card-roman">I</span>
      <h3 id="era-card-name"></h3>
      <div id="era-card-sub"></div>
    </div>
  </aside>

  <!-- ==========================================================================
       TOP FIXED NAVIGATION HEADER (EXQUISITE GOLD OBSIDIAN - NO COLLISION)
       ========================================================================== -->
  <header style="z-index: 45;" class="h-16 shrink-0 bg-obsidian-deep/95 border-b border-obsidian-border px-4 sm:px-6 flex items-center justify-between z-[45] relative backdrop-blur-md">
    
    <!-- Left: Sleek Pill Back Button & Pure Title (Refined Plan B) -->
    <div class="flex items-center gap-3 z-10 shrink-0 max-w-[360px]" id="header-title-group">
      <a href="../index.html" title="返回故事大盘看板" class="sm:hidden flex items-center justify-center w-9 h-9 rounded-lg border border-white/10 bg-white/[0.04] text-slate-300 shrink-0">
        <svg class="w-4 h-4 text-slate-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M15 19l-7-7 7-7"/>
        </svg>
      </a>
      <a href="../index.html" title="返回故事大盘看板" class="hidden sm:flex items-center gap-1.5 h-8 px-2.5 rounded-lg border border-white/10 hover:border-amber-400/40 bg-white/[0.04] hover:bg-amber-500/10 text-slate-300 hover:text-amber-200 shadow-sm transition-all duration-200 shrink-0 text-xs font-serif group">
        <svg class="w-3.5 h-3.5 transition-transform group-hover:-translate-x-0.5 text-slate-400 group-hover:text-amber-200" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M15 19l-7-7 7-7"/>
        </svg>
        <span>返回</span>
      </a>
      <div class="min-w-0 overflow-hidden flex flex-col justify-center">
        <h1 id="header-title" class="font-serif font-black text-xl tracking-wider text-parchment drop-shadow-[0_2px_8px_rgba(0,0,0,0.85)] truncate select-none">
          多轨交叉故事线
        </h1>
        <p id="header-tagline" class="text-xs font-mono text-slate-400/80 tracking-wide truncate mt-0.5">
          竖向多轨交叉叙事图谱 · 典藏流光版
        </p>
      </div>
    </div>

    <!-- Center-Left: Global View Filters (全部 & 交汇点 - 独立胶囊标签，与底部时间轴右边缘严格对齐) -->
    <div id="header-global-filters" class="flex items-center gap-2 z-30 pointer-events-auto absolute top-1/2" style="left: 416px; transform: translate(-100%, -50%);">
      <!-- Tag 1: 全部 (独立流光胶囊) -->
      <button id="btn-track-all" onclick="setTrackFilter('all')" title="显示全部剧情线"
              class="header-track-btn px-3 py-1.5 rounded-full text-xs font-serif font-bold transition-all duration-300 flex items-center gap-1.5 bg-obsidian-surface/95 border border-white/20 text-parchment shadow-[0_0_12px_rgba(255,255,255,0.15)] hover:border-white/50 hover:bg-white/10 hover:scale-105 active:scale-95">
        <span class="w-2 h-2 rounded-full bg-white shadow-[0_0_8px_#ffffff]"></span>
        <span>全部</span>
      </button>

      <!-- Tag 2: 交汇点 (独立高亮胶囊) -->
      <button id="btn-only-convergence" onclick="toggleOnlyConvergence()" title="仅高亮跨轨迹交汇事件"
              class="header-track-btn px-3 py-1.5 rounded-full text-xs font-serif font-bold transition-all duration-300 flex items-center gap-1.5 bg-obsidian-surface/95 border border-cyan-500/30 text-cyan-200 shadow-[0_0_12px_rgba(6,182,212,0.2)] hover:border-cyan-400 hover:bg-cyan-500/15 hover:scale-105 active:scale-95">
        <span class="w-2 h-2 rounded-full bg-cyan-400 shadow-[0_0_8px_#22d3ee]"></span>
        <span>交汇点</span>
      </button>
    </div>

    <!-- Center: Track Column Filters (EXACT ALIGNED WITH STORYLINE TRACKS) -->
    <div id="header-track-filters" class="flex-1 h-full relative overflow-visible pointer-events-none mx-2">
      <div id="header-track-filters-container" class="relative w-full h-full pointer-events-none"></div>
    </div>

    <!-- Right: Minimal Essential Storyline Controls ONLY (No Collision!) -->
    <div class="flex items-center gap-2 z-20 shrink-0">
      <!-- Chronology Toggle Button (Fabula vs Syuzhet) -->
      <button id="btn-chrono-toggle" onclick="toggleChronology()" title="切换物理时序 / 叙事呈现次序"
              class="px-2.5 py-1.5 rounded-lg bg-obsidian-surface/90 border border-obsidian-border text-xs text-slate-300 hover:text-parchment hover:border-gold/40 hover:bg-gold/10 transition flex items-center gap-1.5 shadow-sm">
        <span class="w-3.5 h-3.5 text-gold flex items-center justify-center" id="icon-chrono-btn"></span>
        <span id="chrono-label" class="font-serif">物理时序</span>
      </button>

      <!-- Global Anti-Spoiler Progressive Reveal Mask -->
      <div class="flex items-center gap-1 bg-obsidian-surface/90 border border-obsidian-border rounded-lg px-2 py-1 text-xs text-slate-300" title="防剧透渐进遮罩">
        <span class="w-3.5 h-3.5 text-emerald-400 flex items-center justify-center" id="icon-shield-btn"></span>
        <select id="spoiler-select" onchange="setSpoilerCeiling(this.value)" class="bg-transparent text-xs text-parchment focus:outline-none cursor-pointer max-w-[110px]">
          <option value="all" class="bg-obsidian-deep text-parchment">全书解禁</option>
        </select>
      </div>
    </div>
  </header>

  <!-- ==========================================================================
       DRAMATIC ANALYTICS DASHBOARD (SOP V3.1)
       ========================================================================== -->
  <div id="dramatic-analytics-dashboard"
       class="hidden bg-obsidian-deep/95 border-b border-gold/30 backdrop-blur-xl z-20 px-4 py-3 shadow-[0_12px_30px_rgba(0,0,0,0.85)] transition-all">
    <div class="flex items-center justify-between mb-2">
      <div class="flex items-center gap-2">
        <span class="w-4 h-4 text-purple-300 flex items-center justify-center" id="icon-analytics-title"></span>
        <h4 class="font-serif font-black text-xs text-parchment tracking-wider flex items-center gap-2">
          <span id="analytics-title-full">创作者透视 · 麦基全书价值振荡波形与伏笔张力弦</span>
          <span id="analytics-title-short" style="display:none;">剧作价值波形</span>
          <span class="text-xs font-mono text-gold/80 font-normal">McKee Value Curve & Foreshadowing Chords</span>
        </h4>
      </div>
      <div class="flex items-center gap-3 text-xs font-mono text-slate-400">
        <span class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-emerald-400 inline-block"></span> +2 极乐/大胜</span>
        <span class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-amber-400 inline-block"></span> 0 平台</span>
        <span class="flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-rose-500 inline-block"></span> -2 绝望/灾难</span>
        <button onclick="toggleDramaticAnalytics()" class="text-slate-400 hover:text-white p-1 ml-2">
          <span class="w-3.5 h-3.5 block" id="icon-analytics-close"></span>
        </button>
      </div>
    </div>
    <div class="relative w-full h-28 bg-black/40 rounded-xl border border-white/5 p-2 overflow-hidden">
      <svg id="analytics-svg" class="w-full h-full overflow-visible"></svg>
      <div id="analytics-tooltip" class="absolute hidden pointer-events-none px-2 py-1 rounded bg-obsidian-card border border-gold/40 text-xs font-serif text-parchment shadow-lg z-30"></div>
    </div>
  </div>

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
       MAIN STORYLINE VIEWPORT
       ========================================================================== -->
  <!-- Main Stage Wrapper (Side-by-side flex container) -->
  <div id="main-stage-wrapper" class="flex-1 flex flex-row overflow-hidden relative w-full h-[calc(100vh-64px)]">
  <main id="storyline-viewport" class="flex-1 relative z-10 overflow-auto cursor-grab active:cursor-grabbing transition-all duration-300">

    <!-- Left Ruler: Time / Era Vertical Milestones (Fixed position, unscaled by stage zoom) -->
    <div id="storyline-left-ruler" class="absolute pointer-events-none z-20 w-[160px]"></div>

    <!-- Stage Container (Canvas Area: Dynamic width and height) -->
    <div id="storyline-stage" class="relative min-w-full" style="width: 1920px; min-height: 5600px; transform-origin: 416px 0;">
      
      <!-- Track Anchors Layer for Zero-Error Header Pill Synchronization -->
      <div id="storyline-track-anchors" class="absolute inset-0 pointer-events-none"></div>

      <!-- Main SVG Layer: Glow Lines, Guides & Flowing Pulses -->
      <svg id="storyline-svg" class="absolute inset-0 w-full h-full pointer-events-none z-0" style="min-width: 1440px; min-height: 5600px;">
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
      <div id="storyline-nodes-layer" class="absolute inset-0 pointer-events-auto z-10"></div>

    </div>
  </main>

    <!-- ==========================================================================
         UNIFIED RIGHT DOCKED SIDEBAR (NO MASK · SIDE-BY-SIDE READING · SOP V3.1)
         ========================================================================== -->
    <aside id="right-docked-sidebar" class="hidden shrink-0 h-full obsidian-glass border-l border-gold/30 shadow-[0_0_50px_rgba(0,0,0,0.85)] flex flex-col z-50 transition-all duration-300">
      
      <!-- Unified Sidebar Header with Tab Switcher & Close Button -->
      <div class="p-3 border-b border-white/10 flex items-center justify-between bg-obsidian-deep/90 shrink-0">
        <div class="flex items-center gap-1 bg-black/40 p-0.5 rounded-lg border border-white/10 text-xs">
          <button id="tab-sidebar-companion" onclick="switchSidebarView('companion')"
                  class="px-2.5 py-1 rounded font-serif transition flex items-center gap-1 text-gold bg-gold/20 font-bold border border-gold/40 shadow-sm">
            <span class="w-3.5 h-3.5 text-gold flex items-center justify-center shrink-0" id="icon-side-tab-companion"></span>
            <span>章节伴读</span>
          </button>
          <button id="tab-sidebar-dossier" onclick="switchSidebarView('dossier')"
                  class="px-2.5 py-1 rounded font-serif transition flex items-center gap-1 text-slate-300 hover:text-parchment">
            <span class="w-3.5 h-3.5 text-gold flex items-center justify-center shrink-0" id="icon-side-tab-dossier"></span>
            <span>全书解读</span>
          </button>
          <button id="tab-sidebar-character" onclick="switchSidebarView('character')"
                  class="px-2.5 py-1 rounded font-serif transition flex items-center gap-1 text-slate-300 hover:text-parchment">
            <span class="w-3.5 h-3.5 text-gold flex items-center justify-center shrink-0" id="icon-side-tab-character"></span>
            <span>人物图鉴</span>
          </button>
        </div>
        <button id="sidebar-btn-close" onclick="closeRightSidebar()" class="text-slate-400 hover:text-white transition p-1.5 rounded hover:bg-white/10" title="收起侧边栏">
          <span class="w-4 h-4 block" id="icon-right-sidebar-close"></span>
        </button>
      </div>

      <!-- VIEW 1: Chapter Companion (章节伴读) -->
      <div id="sidebar-view-companion" class="flex-1 flex flex-col min-h-0 overflow-hidden">
        <!-- Summary LOD Switcher Toolbar (三级自适应变焦) -->
        <div class="px-3 sm:px-4 py-2 border-b border-white/10 bg-black/30 flex items-center justify-between gap-1 sm:gap-2 overflow-x-auto no-scrollbar shrink-0">
          <div class="flex items-center gap-1 text-xs shrink-0">
            <button id="lod-btn-1" onclick="setCompanionLOD(1)"
                    class="px-2 sm:px-2.5 py-1 rounded font-serif transition border border-white/10 hover:border-gold/30 text-slate-300">
              全书 (L1)
            </button>
            <button id="lod-btn-2" onclick="setCompanionLOD(2)"
                    class="px-2 sm:px-2.5 py-1 rounded font-serif transition border border-white/10 hover:border-gold/30 text-slate-300">
              分卷 (L2)
            </button>
            <button id="lod-btn-3" onclick="setCompanionLOD(3)"
                    class="px-2 sm:px-2.5 py-1 rounded font-serif transition border border-gold/50 bg-gold/20 text-gold font-bold">
              逐章 (L3)
            </button>
          </div>
          
          <!-- Dual Reading Engine Toggle (Prose vs Beat Mode, active in LOD 3) -->
          <div id="companion-mode-toggle" class="flex items-center gap-1 bg-black/40 p-0.5 rounded-lg border border-white/10 text-xs shrink-0">
            <button id="mode-btn-prose" onclick="setCompanionMode('prose')"
                    class="px-2 py-0.5 rounded bg-gold/20 text-gold font-serif transition">
              <span class="inline-flex items-center gap-1"><span class="w-3 h-3 inline-flex items-center justify-center" id="icon-mode-prose"></span>散文</span>
            </button>
            <button id="mode-btn-beat" onclick="setCompanionMode('beat')"
                    class="px-2 py-0.5 rounded text-slate-400 hover:text-slate-200 font-serif transition">
              <span class="inline-flex items-center gap-1"><span class="w-3 h-3 inline-flex items-center justify-center" id="icon-mode-beat"></span>透析</span>
            </button>
          </div>
        </div>

        <!-- Companion Main Scrollable Content -->
        <div id="companion-content-list" class="flex-1 overflow-y-auto p-4 space-y-4"></div>
      </div>

      <!-- VIEW 2: Book Interpretation Dossier (全书解读智库 DIMENSION-5) -->
      <div id="sidebar-view-dossier" class="hidden flex-1 flex flex-col min-h-0 overflow-hidden">
        <!-- McKee Controlling Idea Formula Banner -->
        <div id="dossier-controlling-idea-box" class="px-4 py-3 bg-gold/10 border-b border-gold/25 flex flex-col justify-between gap-2 shrink-0">
          <div class="flex-1 min-w-0">
            <div class="text-xs font-mono uppercase tracking-wider text-gold/80 mb-0.5 flex items-center gap-1.5">
              <span>罗伯特·麦基控制观念</span>
              <span class="text-slate-400">Controlling Idea</span>
            </div>
            <p id="dossier-idea-statement" class="font-serif text-xs md:text-sm text-amber-100 font-semibold leading-snug drop-shadow-sm truncate">
              “加载中...”
            </p>
          </div>
          <div id="dossier-idea-badges" class="flex items-center gap-1.5 shrink-0 overflow-x-auto no-scrollbar"></div>
        </div>

        <!-- Dimension Tabs (5 Dims) -->
        <div class="flex border-b border-white/10 overflow-x-auto bg-black/30 px-2 py-1 gap-1 text-xs font-serif shrink-0 no-scrollbar">
          <button onclick="switchDossierTab('dim1')" id="tab-btn-dim1" class="px-2.5 py-1 rounded text-slate-300 hover:text-parchment hover:bg-white/5 transition flex items-center gap-1 shrink-0">
            <span class="flex items-center gap-1"><span class="w-3 h-3 inline-flex items-center justify-center text-current" id="icon-tab-dim1"></span>场域</span>
          </button>
          <button onclick="switchDossierTab('dim2')" id="tab-btn-dim2" class="px-2.5 py-1 rounded bg-gold/20 text-gold font-bold border border-gold/40 shadow-sm transition flex items-center gap-1 shrink-0">
            <span class="flex items-center gap-1"><span class="w-3 h-3 inline-flex items-center justify-center text-current" id="icon-tab-dim2"></span>母题</span>
          </button>
          <button onclick="switchDossierTab('dim3')" id="tab-btn-dim3" class="px-2.5 py-1 rounded text-slate-300 hover:text-parchment hover:bg-white/5 transition flex items-center gap-1 shrink-0">
            <span class="flex items-center gap-1"><span class="w-3 h-3 inline-flex items-center justify-center text-current" id="icon-tab-dim3"></span>诗学</span>
          </button>
          <button onclick="switchDossierTab('dim4')" id="tab-btn-dim4" class="px-2.5 py-1 rounded text-slate-300 hover:text-parchment hover:bg-white/5 transition flex items-center gap-1 shrink-0">
            <span class="flex items-center gap-1"><span class="w-3 h-3 inline-flex items-center justify-center text-current" id="icon-tab-dim4"></span>星系</span>
          </button>
          <button onclick="switchDossierTab('dim5')" id="tab-btn-dim5" class="px-2.5 py-1 rounded text-slate-300 hover:text-parchment hover:bg-white/5 transition flex items-center gap-1 shrink-0">
            <span class="flex items-center gap-1"><span class="w-3 h-3 inline-flex items-center justify-center text-current" id="icon-tab-dim5"></span>指南</span>
          </button>
        </div>

        <!-- Tab Content Area -->
        <div id="dossier-tab-content" class="flex-1 overflow-y-auto p-4 space-y-4"></div>
      </div>

      <!-- VIEW 3: Character Directory (人物图鉴档案) -->
      <div id="sidebar-view-character" class="hidden flex-1 flex flex-col min-h-0 overflow-hidden">
        <div id="drawer-gen-tabs" class="flex border-b border-white/10 overflow-x-auto p-1.5 gap-1 text-xs font-serif bg-black/20 shrink-0"></div>
        <div id="drawer-char-list" class="flex-1 overflow-y-auto p-4 space-y-3"></div>
      </div>
    </aside>
  </div>

  <!-- ==========================================================================
       INTERACTIVE POPOVER: DETAILED EVENT MODAL (OBSIDIAN GLASS)
       ========================================================================== -->
  <div id="popover-backdrop" onclick="unpinNodePopover()"
       class="hidden fixed inset-0 z-40 bg-black/60 backdrop-blur-sm transition-opacity duration-300"></div>

  <div id="node-popover"
       onmouseenter="handlePopoverEnter()"
       onmouseleave="handlePopoverLeave()"
       class="hidden fixed z-50 w-96 max-w-[92vw] obsidian-glass rounded-xl p-5 shadow-[0_20px_50px_rgba(0,0,0,0.85)] border border-gold/40 transition-opacity duration-200 pointer-events-auto">
    <div class="sheet-handle" id="sheet-drag-handle"></div>
    <div class="flex items-center justify-between pb-3 mb-3 border-b border-white/10">
      <div class="flex items-center gap-2">
        <span id="pop-chapter" class="px-2 py-0.5 rounded text-xs font-mono font-bold bg-white/10 text-slate-300 border border-white/10"></span>
        <div id="pop-tracks" class="flex items-center gap-1"></div>
        <span id="pop-pin-badge" class="hidden px-2 py-0.5 rounded text-xs font-bold bg-amber-500/20 text-gold border border-gold/40 flex items-center gap-1">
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
      <span id="pop-charge" class="hidden text-xs font-mono px-2 py-0.5 rounded bg-white/5 border border-white/10 text-slate-300"></span>
    </div>

    <p id="pop-summary" class="text-xs text-slate-300 leading-relaxed font-sans mb-4"></p>

    <div id="pop-quote-container" class="relative pl-3.5 py-1 mb-4 border-l-2 border-gold/70 bg-gold/5 rounded-r">
      <p id="pop-quote" class="text-xs italic text-amber-100/90 font-serif leading-relaxed"></p>
    </div>

    <!-- SOP V3.1: Jump to Chapter Companion Button -->
    <div id="pop-chapter-jump-container" class="mb-4">
      <button id="pop-btn-goto-chapter" onclick="handlePopoverJumpToChapter()"
              class="w-full py-1.5 px-3 rounded-lg bg-gold/15 hover:bg-gold/25 border border-gold/40 text-gold text-xs font-serif flex items-center justify-between transition shadow-sm">
        <span class="flex items-center gap-1.5">
          <span class="w-3.5 h-3.5 block" id="icon-pop-jump-book"></span>
            <span id="pop-jump-chapter-label">查看所属章节散文伴读</span>
        </span>
        <span class="font-mono text-gold/80 text-xs">→</span>
      </button>
    </div>

    <div>
      <div class="text-xs font-mono text-slate-400 uppercase tracking-wider mb-2 flex items-center gap-1">
        <span class="w-3.5 h-3.5 text-gold flex items-center justify-center" id="icon-pop-users"></span> 登场与牵涉人物
      </div>
      <div id="pop-characters" class="flex flex-wrap gap-1.5"></div>
    </div>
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
          <div class="flex items-center gap-2 mb-1.5" style="padding-right: 2.4rem;">
            <span id="modal-char-gen" class="px-2 py-0.5 rounded text-xs font-mono font-bold bg-amber-500/20 text-gold border border-gold/30 whitespace-nowrap shrink-0 overflow-hidden text-ellipsis" style="max-width: 42%;"></span>
            <span id="modal-char-lifespan" class="text-xs font-mono text-slate-400 flex-1 min-w-0 truncate"></span>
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

        <div class="pt-2 flex items-center justify-between border-t border-white/10 gap-2 flex-wrap">
          <div class="flex items-center gap-2 flex-wrap">
            <button id="modal-btn-trace" onclick=""
                    class="px-4 py-2 rounded-lg bg-gold text-slate-950 font-serif font-bold text-xs hover:bg-amber-300 transition shadow-[0_0_15px_rgba(251,191,36,0.4)] flex items-center gap-2">
              <span class="w-4 h-4 block" id="icon-modal-trace"></span>
              <span>在故事线上高亮此人一生轨迹</span>
            </button>
            <a id="modal-btn-genealogy" href="#"
               class="hidden px-3 py-2 rounded-lg border border-gold/40 text-gold hover:bg-gold/15 transition text-xs font-serif flex items-center gap-1.5 shadow-[0_0_10px_rgba(251,191,36,0.15)]"
               title="在人物关系谱系中查看此人族谱与羁绊">
              <span>⚡ 在人物关系谱系中查看</span>
            </a>
          </div>
          <span class="text-xs text-slate-400 font-mono">共参与 <span id="modal-char-events-count" class="text-gold font-bold"></span> 处节点</span>
        </div>
      </div>
    </div>
  </div>



  <!-- EMBEDDED DATASET SCRIPT (Injected by builder or custom loaded) -->
  <script id="story-data" type="application/json">
/* __STORY_DATA_PLACEHOLDER__ */
  </script>

  <script id="background-presets" type="application/json">
/* __BACKGROUND_PRESETS_PLACEHOLDER__ */
  </script>

  <!-- ==========================================================================
       JAVASCRIPT APPLICATION ENGINE
       ========================================================================== -->
  <script>
    // ============================================================================
    // 0. NOBLE VECTOR SVG ICON REGISTRY (100% PURE SVG, ZERO EMOJI)
    // ============================================================================
    const SVG_ICONS = {
      'microscope': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M6 18h8"/><path d="M3 22h18"/><path d="M9 14v-2a6 6 0 0 1 12 0"/><path d="m14 14 2.5 2.5"/><path d="M7 3h4"/><path d="M9 3v5"/></svg>`,
      'landmark': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M3 21h18"/><path d="M4 10h16"/><path d="M5 10 12 4l7 6"/><path d="M6 10v8"/><path d="M10 10v8"/><path d="M14 10v8"/><path d="M18 10v8"/></svg>`,
      'balance': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M12 3v18"/><path d="M5 7h14"/><path d="m5 7-3 6h6L5 7Z"/><path d="m19 7-3 6h6l-3-6Z"/><path d="M8 21h8"/></svg>`,
      'ruler': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="m3 16 13-13 5 5L8 21l-5-5Z"/><path d="m9 10 2 2"/><path d="m12 7 2 2"/><path d="m6 13 2 2"/></svg>`,
      'galaxy': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="12" cy="12" r="3"/><path d="M12 2c5.5 2.5 8 6 8 10s-2.5 7.5-8 10c-5.5-2.5-8-6-8-10s2.5-7.5 8-10Z"/><path d="M2 12h20"/></svg>`,
      'rocket': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2 0-2.8-.8-.7-2-.7-3-.2Z"/><path d="m12 15-3-3c1-4 4-7 9-8 1 5-2 9-6 11l-3-3Z"/><circle cx="15" cy="9" r="1.5"/><path d="m9 15-2 2"/><path d="m6 18 2-2"/></svg>`,
      'dove': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M20 5c-2 0-3.5 1-4.5 2.5C14 10 11 11 8 11c-2 0-3.5-.6-5-1.5 1 3 3.5 5 7 5.5l-2 4"/><path d="M8 11c0-4 3-7 7-7 2 0 3.5 1 5 1-1 1.5-1 3 0 4-1.5 4-5 6-9 6"/></svg>`,
      'leaf': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M20 4C10 4 4 8 4 15c0 3 2 5 5 5 7 0 11-6 11-16Z"/><path d="M4 20c3-5 7-8 12-11"/></svg>`,
      'pickaxe': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M4 20 14 10"/><path d="M13 4c5 0 8 2 9 5-4-2-7-2-11-1-3 1-5 1-7 0 2-2 5-3 9-4Z"/></svg>`,
      'lock': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>`,
      'parent': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="9" cy="6" r="3"/><circle cx="17" cy="8" r="2"/><path d="M3 21v-2a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5v2"/><path d="m16 14 4-3 2 3"/></svg>`,
      'partner': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="8" cy="7" r="3"/><circle cx="16" cy="7" r="3"/><path d="M2 21v-2a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5v2"/><path d="M14 19a5 5 0 0 1 5-5h1a5 5 0 0 1 2 5v2"/><path d="m10 14 2-2 2 2"/></svg>`,
      'child': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><circle cx="12" cy="6" r="3"/><path d="M6 21v-2a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5v2"/><path d="M12 14v4"/><path d="M9 16h6"/></svg>`,
      'companion': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1-2.5-2.5Z"/><path d="M6 2v20"/><path d="M10 7h6"/><path d="M10 11h6"/></svg>`,
      'dossier': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="m16 6 4 14"/><path d="M12 6v14"/><path d="M8 8v12"/><path d="M4 4v16"/><path d="M4 20h16"/></svg>`,
      'analytics': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>`,
      'shield': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>`,
      'unlock': `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="w-full h-full"><rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 9.9-1"/></svg>`,
      'spark': `<svg viewBox="0 0 24 24" fill="currentColor" class="w-full h-full"><polygon points="12 2 15 9 22 12 15 15 12 22 9 15 2 12 9 9 12 2"/></svg>`,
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

    function getRelationLabel(relType) {
      const labels = {
        parents: '父母',
        parent: '父母',
        partners: '伴侣',
        partner: '伴侣',
        spouse: '伴侣',
        children: '子女',
        child: '子女',
        others: '其他关联',
        other: '其他关联',
        siblings: '兄弟姐妹',
        sibling: '兄弟姐妹'
      };
      return labels[String(relType || '').toLowerCase()] || '相关人物';
    }

    function getRelationIcon(relType) {
      const key = String(relType || '').toLowerCase();
      if (key === 'parents' || key === 'parent') return 'parent';
      if (key === 'partners' || key === 'partner' || key === 'spouse') return 'partner';
      if (key === 'children' || key === 'child') return 'child';
      if (key === 'siblings' || key === 'sibling') return 'users';
      return 'info';
    }

    function renderBilingualTitle(title, subtitle) {
      const cleanTitle = String(title || '').trim();
      const cleanSubtitle = String(subtitle || '').trim().replace(/^[（(]|[）)]$/g, '').trim();
      const hasLatin = /[A-Za-z]/.test(cleanSubtitle);
      if (!cleanSubtitle || !hasLatin) {
        return `<span class="block">${cleanTitle}</span>`;
      }
      return `
        <span class="block">
          <span class="block">${cleanTitle}</span>
          <span class="block text-xs font-cinzel font-normal text-gold/80 leading-snug mt-1">${cleanSubtitle}</span>
        </span>
      `;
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
      else if (rawStr.includes('防护') || rawStr.includes('盾')) key = 'shield';
      else if (rawStr.includes('观察') || rawStr.includes('凝视')) key = 'eye';
      else if (rawStr.includes('远征') || rawStr.includes('宇宙') || rawStr.includes('星空')) key = 'galaxy';
      else if (rawStr.includes('飞升') || rawStr.includes('飞船') || rawStr.includes('火箭')) key = 'rocket';
      else if (rawStr.includes('希望') || rawStr.includes('鸽')) key = 'dove';
      else if (rawStr.includes('落叶') || rawStr.includes('秋天')) key = 'leaf';
      else if (rawStr.includes('挖掘') || rawStr.includes('矿') || rawStr.includes('镐')) key = 'pickaxe';
      else if (rawStr.includes('星') || rawStr.includes('光') || rawStr.includes('眼')) key = 'sparkles';
      else if (rawStr.includes('十字') || rawStr.includes('圣')) key = 'cross';
      else if (rawStr.includes('时间') || rawStr.includes('表') || rawStr.includes('钟')) key = 'clock';

      const cleanText = rawStr.replace(/[\uD800-\uDBFF][\uDC00-\uDFFF]|[\u2600-\u27BF]|[\uE000-\uF8FF]|\uFE0F/g, '').trim();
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
            raw = raw.replace(/^window\.__STORY_DATA__\s*=\s*/, '').replace(/;\s*$/, '');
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
        title: "多轨交叉故事线",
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

    // ============================================================================
    // BACKGROUND PRESET REGISTRY (BOUND AT BUILD TIME)
    // ============================================================================
    function readBackgroundRegistry() {
      const el = document.getElementById('background-presets');
      if (!el) return null;
      const raw = el.textContent.trim();
      if (!raw || raw.includes('__BACKGROUND_PRESETS_PLACEHOLDER__')) return null;
      try {
        return JSON.parse(raw);
      } catch (e) {
        console.error("Failed to parse background presets", e);
        return null;
      }
    }

    const BACKGROUND_REGISTRY = readBackgroundRegistry();
    const BACKGROUND_PRESETS = (BACKGROUND_REGISTRY && BACKGROUND_REGISTRY.presets) || {};
    const DEFAULT_BACKGROUND_PRESET = (BACKGROUND_REGISTRY && BACKGROUND_REGISTRY.default) || 'cosmic';

    function getActiveBackgroundPreset() {
      const declared = STORY_DATA.background && STORY_DATA.background.preset;
      const presetKey = declared && BACKGROUND_PRESETS[declared] ? declared : DEFAULT_BACKGROUND_PRESET;
      return {
        key: presetKey,
        ...(BACKGROUND_PRESETS[presetKey] || {})
      };
    }

    // ============================================================================
    // DYNAMIC RESPONSIVE TRACK & STAGE LAYOUT ENGINE (1080p, 2K/2560p, Ultrawide)
    // ============================================================================
    const rawTracks = STORY_DATA.tracks || [];

    function getResponsiveLayout() {
      const viewport = document.getElementById("storyline-viewport");
      const vpWidth = (viewport && viewport.clientWidth > 0) ? viewport.clientWidth : window.innerWidth;
      const stageWidth = Math.max(1920, vpWidth);
      const N = Math.max(rawTracks.length, 1);

      const isMobile = vpWidth < 768;
      if (isMobile) {
        // Compact mobile geometry: slim era ruler, content-driven width, no
        // desktop title/filter padding — tracks pack from the left edge.
        const trackGap = 208;
        const totalTracksSpan = Math.max(0, (N - 1) * trackGap);
        const startTrackX = 140;
        const rulerLeft = 8;
        const rulerWidth = 96;
        return { stageWidth: 0, trackGap, center: 0, startTrackX, rulerLeft, rulerWidth, isMobile };
      }

      // Dynamic track gap based on screen width
      let trackGap = 240;
      if (stageWidth >= 2200) {
        trackGap = 280;
      } else if (stageWidth < 1600) {
        trackGap = 220;
      }

      const totalTracksSpan = Math.max(0, (N - 1) * trackGap);
      const center = Math.round(stageWidth / 2);
      let startTrackX = Math.round(center - totalTracksSpan / 2);
      // Shifted Track 0 & Time Ruler to the right to grant generous breathing space for title & filters
      startTrackX = Math.max(640, startTrackX);

      // Position Time Ruler in the golden pocket between Left Rail (ends at 192px) and Track 0
      const rulerLeft = Math.max(380, Math.min(420, Math.round((192 + startTrackX - 160) / 2)));

      return { stageWidth, trackGap, center, startTrackX, rulerLeft, rulerWidth: 160, isMobile };
    }

    const TRACKS = rawTracks.map((t, idx) => {
      const defaultFilterId = ['glow-gold', 'glow-purple', 'glow-cyan', 'glow-red', 'glow-green', 'glow-sky'][idx % 6];
      return {
        id: t.id !== undefined ? t.id : idx,
        key: t.key || `track_${idx}`,
        name: t.name || `Track ${idx + 1}`,
        color: t.color || '#f59e0b',
        glowColor: t.glowColor || t.color || 'rgba(245, 158, 11, 0.75)',
        glowSoft: t.glowSoft || 'rgba(245, 158, 11, 0.15)',
        filterId: t.filterId || defaultFilterId,
        badgeClass: t.badgeClass || t.badge || 'bg-amber-500/15 text-amber-200 border-amber-500/35',
        x: 480 + idx * 240
      };
    });

    function updateDynamicTrackCoordinates() {
      const { trackGap, startTrackX, rulerLeft, rulerWidth } = getResponsiveLayout();
      TRACKS.forEach((t, idx) => {
        t.x = startTrackX + idx * trackGap;
      });
      const ruler = document.getElementById("storyline-left-ruler");
      if (ruler) {
        const viewport = document.getElementById("storyline-viewport");
        const scrollLeft = viewport ? (viewport.scrollLeft || 0) : 0;
        ruler.style.left = `${rulerLeft + scrollLeft}px`;
        ruler.style.width = `${rulerWidth}px`;
      }
      const stage = document.getElementById("storyline-stage");
      if (stage) {
        stage.style.transformOrigin = `${rulerLeft + rulerWidth}px 0px`;
      }
      const gf = document.getElementById("header-global-filters");
      if (gf) {
        gf.style.left = `${rulerLeft + rulerWidth}px`;
      }
    }

    function syncLeftRulerPosition() {
      const ruler = document.getElementById("storyline-left-ruler");
      const viewport = document.getElementById("storyline-viewport");
      if (!ruler || !viewport) return;
      const { rulerLeft } = getResponsiveLayout();
      ruler.style.left = `${rulerLeft + (viewport.scrollLeft || 0)}px`;
    }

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
      currentEraId: 1,
      // SOP V3.1 State Extensions
      companionOpen: false,
      companionLOD: 3,       // 1 = Macro, 2 = Volume, 3 = Chapter
      companionMode: 'prose', // 'prose' | 'beat'
      analyticsOpen: false,
      spoilerChapter: null,  // null = all unlocked, number = spoiler cutoff
      unlockedChapters: new Set(),
      dossierSpoilerUnlocked: false,
      dossierTab: 'dim2'     // 'dim1', 'dim2', 'dim3', 'dim4', 'dim5'
    };

    const ROW_GAP = 180;
    const START_Y = 140;

    // ============================================================================
    // SOP V3.1 EXTENSIONS: CHAPTER COMPANION, DOSSIER & ANALYTICS
    // ============================================================================

    // 1. Data Normalization with Graceful Fallback
    function getNormalizedChapters() {
      if (STORY_DATA.chapters && Array.isArray(STORY_DATA.chapters) && STORY_DATA.chapters.length > 0) {
        return [...STORY_DATA.chapters].sort((a, b) => (a.chapterIndex || 0) - (b.chapterIndex || 0));
      }
      // Synthesize virtual chapters from eras and nodes
      const sorted = getSortedNodes();
      const eras = getNormalizedEras(sorted);
      if (eras.length > 0) {
        return eras.map((era, idx) => {
          const eraNodes = sorted.filter(n => (n.eraIndex ?? 0) === idx);
          const firstNode = eraNodes[0] || {};
          const summaries = eraNodes.map(n => n.summary).join(' ');
          return {
            id: `ch_synth_${idx + 1}`,
            volumeOrAct: `${era.roman} ${era.name}`,
            chapterIndex: idx + 1,
            title: `${era.name} · 篇章纪要`,
            chronotopes: [
              {
                timeSpan: era.sub || firstNode.timeLabel || '时空演进',
                spatialAnchor: '核心场景空间',
                focalization: '全景叙事聚焦'
              }
            ],
            proseStory: summaries.slice(0, 320) || '本卷汇聚了关键历史转折与人物命运激荡，不可逆的因果脉络在此深刻展开。',
            valueChargeShift: firstNode.valueCharge || '+ → -',
            activeThemes: ['theme_core'],
            keyQuote: firstNode.quote || '',
            hooks: [],
            nodeIds: eraNodes.map(n => n.id)
          };
        });
      }
      return [];
    }

    function getNormalizedDossier() {
      if (STORY_DATA.bookDossier && typeof STORY_DATA.bookDossier === 'object') {
        return STORY_DATA.bookDossier;
      }
      const title = STORY_DATA.title || '宏大叙事史诗';
      return {
        controllingIdea: {
          statement: `在《${title}》的宏阔世界中，人类意志与历史律动的搏杀构成了不可逆的叙事因果。`,
          coreValue: '存在意志 vs 历史宿命',
          causeMechanism: '在多维时空博弈与极端危机抉择中寻求超越'
        },
        masterSynopsis: `《${title}》是一部展现多线交织、因果演化的叙事史诗。全书通过多条时空维度的平行推演与激烈交汇，深刻揭示了宿命、人性与历史潮流之间的辩证博弈。`,
        dialecticalThemes: [
          {
            id: 'theme_core',
            name: '意志与宿命',
            thesis: '个体在既定历史中的意志抗争与抉择',
            antithesis: '庞大因果网络的不可违逆性与冷酷规律',
            color: '#e5a93c'
          },
          {
            id: 'theme_order',
            name: '秩序与危机',
            thesis: '对确定性与安宁的坚守追求',
            antithesis: '动荡危机爆发对旧有格局的彻底颠覆',
            color: '#a78bfa'
          }
        ],
        historicalContext: `《${title}》诞生于深刻的时代语境变迁之中。作品借由错综复杂的时空拓扑架构，折射出现代人面对技术狂飙、社会异化与存在虚无时的精神突围与沉思。`,
        narrativePoetics: {
          structureRationale: `选用 ${STORY_DATA.topologyType || '多轨交叉'} 拓扑形态，旨在使多条平行因果线在关键奇点产生剧烈张力交汇，全景式呈现命运的立体织锦。`,
          perspectiveAndVoice: '多视点交错聚焦与全知叙述有机结合，既保持了局部场景的情感亲和力，又赋予整体史诗般的冷峻纵深。',
          symbolicNetwork: [
            {
                totem: '命运羊皮卷',
              literalMeaning: '贯穿事件的关键信物与记录',
              symbolicMeaning: '时间长河中不可磨灭的因果律动与历史见证'
            }
          ]
        },
        archetypalConstellation: '核心人物群像展现了从迷茫试炼到顿悟抉择的完整命运弧光，正义与抗争者在绝境中迸发出人性的璀璨微光。',
        contemporaryValue: '作品对现代读者具有极强的精神投射价值：无论外部环境多么不可捉摸，个体在内心深处坚守的尊严与信念永远是破局的最强力量。',
        readingGuide: {
          targetAudience: '文学叙事爱好者、复杂多线剧作创作者、哲学与社科探究者',
          keyPitfallsToAvoid: [
            '切勿以线性单一因果看待多轨交汇事件，注意主副线之间的平行对位',
            '留意关键信物与伏笔在不同章节之间的跨度流转',
            '结合双时序（物理时序与叙事次序）深入理解作者的叙事策略'
          ],
          recommendedReadingPacing: '建议结合流光伴读通读主干散文（约20分钟），随后开启剧作波形复盘高潮律动。'
        }
      };
    }

    // ============================================================================
    // 2. UNIFIED RIGHT DOCKED SIDEBAR CONTROLLER (SOP V3.1 UPGRADE)
    // ============================================================================
    state.sidebarView = null; // null | 'companion' | 'dossier' | 'character'

    function toggleSidebarView(viewName) {
      if (state.sidebarView === viewName) {
        closeRightSidebar();
      } else {
        openRightSidebar(viewName);
      }
    }

    function openRightSidebar(viewName) {
      state.sidebarView = viewName;
      state.companionOpen = (viewName === 'companion');
      closeMobileRailIfOpen();

      const sidebar = document.getElementById('right-docked-sidebar');
      if (sidebar) {
        sidebar.classList.remove('hidden');
      }

      // Switch active view container
      const views = {
        'companion': document.getElementById('sidebar-view-companion'),
        'dossier': document.getElementById('sidebar-view-dossier'),
        'character': document.getElementById('sidebar-view-character')
      };
      Object.keys(views).forEach(key => {
        if (views[key]) {
          views[key].classList.toggle('hidden', key !== viewName);
        }
      });

      // Update Sidebar Header Tab buttons
      ['companion', 'dossier', 'character'].forEach(key => {
        const tab = document.getElementById(`tab-sidebar-${key}`);
        if (tab) {
          if (key === viewName) {
            tab.className = 'px-2.5 py-1 rounded font-serif transition flex items-center gap-1 text-gold bg-gold/20 font-bold border border-gold/40 shadow-sm';
          } else {
            tab.className = 'px-2.5 py-1 rounded font-serif transition flex items-center gap-1 text-slate-300 hover:text-parchment hover:bg-white/5';
          }
        }
      });

      // Update Left Action Dock buttons highlight
      const dockButtons = {
        'companion': document.getElementById('btn-chapter-companion'),
        'dossier': document.getElementById('btn-book-dossier'),
        'character': document.getElementById('btn-character-drawer')
      };
      Object.keys(dockButtons).forEach(key => {
        const btn = dockButtons[key];
        if (btn) {
          if (key === viewName) {
            btn.classList.add('active');
          } else {
            btn.classList.remove('active');
          }
        }
      });

      // Render content if needed
      if (viewName === 'companion') {
        renderChapterCompanion();
      } else if (viewName === 'dossier') {
        renderBookDossier();
      }

      // Re-align track header filters with canvas tracks
      requestAnimationFrame(() => syncTrackHeadersPosition());
      setTimeout(() => syncTrackHeadersPosition(), 320);
    }

    function closeRightSidebar() {
      state.sidebarView = null;
      state.companionOpen = false;

      const sidebar = document.getElementById('right-docked-sidebar');
      if (sidebar) {
        sidebar.classList.add('hidden');
      }

      // Reset Left Action Dock buttons
      ['companion', 'dossier', 'character'].forEach(key => {
        const btn = document.getElementById(key === 'character' ? 'btn-character-drawer' : (key === 'companion' ? 'btn-chapter-companion' : 'btn-book-dossier'));
        if (btn) {
          btn.classList.remove('active');
        }
      });

      // Re-align track header filters with canvas tracks as viewport expands
      requestAnimationFrame(() => syncTrackHeadersPosition());
      setTimeout(() => syncTrackHeadersPosition(), 320);
    }

    function switchSidebarView(viewName) {
      openRightSidebar(viewName);
    }

    // Backwards-compatible wrappers
    function toggleChapterCompanion() {
      toggleSidebarView('companion');
    }

    function toggleCharacterDrawer() {
      toggleSidebarView('character');
    }

    function openBookDossierModal(initialTab = 'dim2') {
      state.dossierTab = initialTab;
      openRightSidebar('dossier');
    }

    function closeBookDossierModal() {
      if (state.sidebarView === 'dossier') {
        closeRightSidebar();
      }
    }

    function setCompanionLOD(lod) {
      state.companionLOD = lod;
      ['lod-btn-1', 'lod-btn-2', 'lod-btn-3'].forEach((id, idx) => {
        const btn = document.getElementById(id);
        if (btn) {
          const active = idx + 1 === lod;
          btn.className = active
            ? 'px-2.5 py-1 rounded text-xs font-serif transition border border-gold/50 bg-gold/20 text-gold font-bold shadow-sm'
            : 'px-2.5 py-1 rounded text-xs font-serif transition border border-white/10 hover:border-gold/30 text-slate-300';
        }
      });
      const modeToggle = document.getElementById('companion-mode-toggle');
      if (modeToggle) {
        modeToggle.style.display = lod === 3 ? 'flex' : 'none';
      }
      renderChapterCompanion();
    }

    function setCompanionMode(mode) {
      state.companionMode = mode;
      const proseBtn = document.getElementById('mode-btn-prose');
      const beatBtn = document.getElementById('mode-btn-beat');
      if (proseBtn && beatBtn) {
        if (mode === 'prose') {
          proseBtn.className = 'px-2 py-0.5 rounded bg-gold/20 text-gold font-serif transition';
          beatBtn.className = 'px-2 py-0.5 rounded text-slate-400 hover:text-slate-200 font-serif transition';
        } else {
          proseBtn.className = 'px-2 py-0.5 rounded text-slate-400 hover:text-slate-200 font-serif transition';
          beatBtn.className = 'px-2 py-0.5 rounded bg-gold/20 text-gold font-serif transition';
        }
      }
      renderChapterCompanion();
    }

    function renderChapterCompanion() {
      const container = document.getElementById('companion-content-list');
      if (!container) return;

      const chapters = getNormalizedChapters();
      const dossier = getNormalizedDossier();

      const isDossierMasked = state.spoilerChapter !== null && !state.dossierSpoilerUnlocked;

      if (state.companionLOD === 1) {
        // LOD 1: Macro View
        container.innerHTML = `
          <div class="space-y-4">
            <div class="p-4 rounded-xl bg-gold/10 border border-gold/30">
              <div class="text-xs font-mono text-gold uppercase tracking-wider mb-1 flex items-center justify-between">
                <span>麦基核心控制观念</span>
                ${isDossierMasked ? `<span class="inline-flex items-center gap-1 px-1.5 py-0.2 rounded bg-amber-500/20 text-amber-300 border border-amber-500/30 text-xs">${getIcon('shield', 'w-3 h-3')} 防剧透保护中</span>` : ''}
              </div>
              <p class="font-serif text-sm text-parchment leading-relaxed mb-2 font-bold ${isDossierMasked ? 'filter blur-sm select-none opacity-50' : ''}">
                “${dossier.controllingIdea.statement}”
              </p>
              ${isDossierMasked ? `
                <div class="p-2 mb-2 rounded bg-black/40 border border-gold/30 text-center">
                  <button onclick="unlockDossierSpoiler()" class="px-3 py-1 rounded-lg bg-gold/25 hover:bg-gold/35 text-gold text-xs font-serif transition">
                    ${getIcon('eye', 'w-3.5 h-3.5')} 解除终局遮罩查看控制观念
                  </button>
                </div>
              ` : ''}
              <div class="flex flex-wrap gap-2 text-xs font-mono">
                <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-200 border border-amber-500/30">
                  极性: ${dossier.controllingIdea.coreValue}
                </span>
                <span class="px-2 py-0.5 rounded bg-purple-500/20 text-purple-200 border border-purple-500/30">
                  因果: ${dossier.controllingIdea.causeMechanism}
                </span>
              </div>
            </div>

            <div class="relative p-4 rounded-xl bg-obsidian-surface/90 border border-white/10">
              <div class="text-xs font-mono text-slate-400 uppercase tracking-wider mb-2 flex items-center justify-between">
                <span>全书宏观高层梗概 (Summary LOD 1 · 2分钟速览)</span>
                <span class="text-gold">500字总览</span>
              </div>
              <p class="font-serif text-xs md:text-sm text-parchment/90 leading-relaxed whitespace-pre-line ${isDossierMasked ? 'filter blur-sm select-none opacity-50' : ''}">
                ${dossier.masterSynopsis}
              </p>
              ${isDossierMasked ? `
                <div class="absolute inset-0 z-10 backdrop-blur-sm bg-obsidian-deep/75 rounded-xl border border-dashed border-gold/40 flex flex-col items-center justify-center p-4 text-center">
                  <span class="flex items-center justify-center gap-1.5 text-gold text-base mb-1">${getIcon('shield', 'w-4 h-4')} 全书大纲防剧透保护</span>
                  <p class="text-xs font-mono text-slate-300 mb-2">当前设定进度为第 ${state.spoilerChapter} 章，全书大纲已折叠终局转折</p>
                  <button onclick="unlockDossierSpoiler()" class="px-3 py-1 rounded-lg bg-gold/25 hover:bg-gold/35 text-gold text-xs font-serif border border-gold/40 transition">
                    解除剧透保护查看梗概
                  </button>
                </div>
              ` : ''}
            </div>

            <div class="p-4 rounded-xl bg-obsidian-surface/90 border border-white/10">
              <div class="text-xs font-mono text-slate-400 uppercase tracking-wider mb-2">
                二元对抗母题矩阵 (LitCharts 风格)
              </div>
              <div class="grid grid-cols-1 gap-2">
                ${dossier.dialecticalThemes.map(th => `
                  <div class="p-2.5 rounded-lg bg-black/40 border border-white/5 flex flex-col gap-1">
                    <div class="flex items-center justify-between">
                      <span class="text-xs font-serif font-bold text-parchment flex items-center gap-1.5">
                        <span class="w-2.5 h-2.5 rounded-full inline-block" style="background-color: ${th.color}"></span>
                        ${th.name}
                      </span>
                    </div>
                    <div class="text-xs text-slate-300 font-sans flex items-start gap-1">
                      <span class="text-emerald-400 font-mono shrink-0">[正]</span>
                      <span>${th.thesis}</span>
                    </div>
                    <div class="text-xs text-slate-400 font-sans flex items-start gap-1">
                      <span class="text-rose-400 font-mono shrink-0">[反]</span>
                      <span>${th.antithesis}</span>
                    </div>
                  </div>
                `).join('')}
              </div>
            </div>
          </div>
        `;
      } else if (state.companionLOD === 2) {
        // LOD 2: Volume / Act View
        const volumeMap = new Map();
        chapters.forEach(ch => {
          const vol = ch.volumeOrAct || '未分卷章节序列';
          if (!volumeMap.has(vol)) volumeMap.set(vol, []);
          volumeMap.get(vol).push(ch);
        });

        container.innerHTML = `
          <div class="space-y-4">
            <div class="text-xs font-mono text-gold/80 flex items-center justify-between px-1">
              <span>分卷与大幕流变导航 (Summary LOD 2 · 5分钟透析)</span>
              <span>共 ${volumeMap.size} 个宏观叙事单元</span>
            </div>
            ${Array.from(volumeMap.entries()).map(([volName, volChaps], idx) => {
              const startVal = volChaps[0]?.valueChargeShift?.split('->')[0]?.trim() || '+';
              const endVal = volChaps[volChaps.length - 1]?.valueChargeShift?.split('->')[1]?.trim() || '-';
              const allNodeIds = volChaps.flatMap(c => c.nodeIds || []);
              const isVolMasked = state.spoilerChapter !== null && !state.dossierSpoilerUnlocked && (volChaps[0]?.chapterIndex || 0) > state.spoilerChapter;
              const firstChapId = volChaps[0]?.id;
              return `
                <div class="relative p-4 rounded-xl bg-obsidian-surface/90 border border-white/10 hover:border-gold/30 transition shadow-sm space-y-3">
                  ${isVolMasked ? `
                    <div class="absolute inset-0 z-20 backdrop-blur-md bg-obsidian-deep/85 rounded-xl border border-dashed border-gold/40 flex flex-col items-center justify-center p-4 text-center">
                      <span class="text-gold text-base mb-1">${getIcon('shield', 'w-5 h-5')}</span>
                      <p class="font-serif text-xs text-amber-200 font-bold mb-1">${volName} · 篇章剧透防护</p>
                      <p class="text-xs font-mono text-slate-400 mb-2">包含第 ${volChaps[0]?.chapterIndex} 至 ${volChaps[volChaps.length - 1]?.chapterIndex} 章剧情</p>
                      <button onclick="unlockDossierSpoiler()"
                              class="px-3 py-1 rounded-lg bg-gold/20 hover:bg-gold/30 text-gold text-xs font-serif border border-gold/40 transition">
                        点击解除遮罩
                      </button>
                    </div>
                  ` : ''}
                  <div class="flex items-start justify-between gap-2">
                    <div>
                      <span class="text-xs font-mono px-2 py-0.5 rounded bg-gold/15 text-gold border border-gold/30">
                        VOL 0${idx + 1}
                      </span>
                      <h4 class="font-serif font-black text-sm text-parchment mt-1">${volName}</h4>
                    </div>
                    <span class="px-2 py-0.5 rounded bg-purple-500/20 text-purple-200 border border-purple-500/30 text-xs font-mono">
                      极性流变: ${startVal} -> ${endVal}
                    </span>
                  </div>

                  <p class="font-serif text-xs text-parchment/85 leading-relaxed">
                    本卷涵盖第 ${volChaps[0]?.chapterIndex} 至第 ${volChaps[volChaps.length - 1]?.chapterIndex} 章，
                    记录了 ${volChaps.map(c => `《${c.title}》`).join('、')} 等关键叙事节点。
                    ${volChaps[0]?.proseStory?.slice(0, 110)}...
                  </p>

                  <div class="pt-2 border-t border-white/5 flex items-center justify-between text-xs gap-2">
                    <span class="text-slate-400 font-mono text-xs">${volChaps.length} 个章节 · ${allNodeIds.length} 处事件</span>
                    <div class="flex items-center gap-1.5">
                      <button onclick="setCompanionLOD(3); openChapterCompanionAndFocus('${firstChapId}')"
                              class="px-2 py-1 rounded bg-white/10 hover:bg-white/20 text-slate-200 text-xs font-serif transition">
                        ${getIcon('book', 'w-3 h-3')} 展开本卷
                      </button>
                      ${allNodeIds.length > 0 ? `
                        <button onclick="focusAndPulseNode('${allNodeIds[0]}')"
                                class="px-2 py-1 rounded bg-gold/15 hover:bg-gold/25 text-gold text-xs font-serif transition flex items-center gap-1">
                          <span class="flex items-center gap-1">${getIcon('sparkles', 'w-3 h-3')} 飞渡首节点</span>
                        </button>
                      ` : ''}
                    </div>
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        `;
      } else {
        // LOD 3: Chapter-by-Chapter
        container.innerHTML = `
          <div class="space-y-4">
            <div class="text-xs font-mono text-gold/80 flex items-center justify-between px-1">
              <span>逐章流光伴读 (Summary LOD 3)</span>
              <span>共 ${chapters.length} 章</span>
            </div>
            ${chapters.map(ch => {
              const isMasked = state.spoilerChapter !== null && ch.chapterIndex > state.spoilerChapter && !state.unlockedChapters.has(ch.id);
              const themeColorMap = new Map((dossier.dialecticalThemes || []).map(t => [t.id, t.color]));

              return `
                <div id="companion-chap-${ch.id}" class="relative p-4 rounded-xl bg-obsidian-surface/90 border border-white/10 hover:border-gold/30 transition-all space-y-3">
                  ${isMasked ? `
                    <div class="absolute inset-0 z-20 backdrop-blur-md bg-obsidian-deep/85 rounded-xl border border-dashed border-gold/40 flex flex-col items-center justify-center p-4 text-center">
                      <span class="text-gold text-base mb-1">${getIcon('shield', 'w-5 h-5')}</span>
                      <p class="font-serif text-xs text-amber-200 font-bold mb-1">第 ${ch.chapterIndex} 章 · 剧情剧透防护</p>
                      <p class="text-xs font-mono text-slate-400 mb-2">当前设定阅读进度为第 ${state.spoilerChapter} 章</p>
                      <button onclick="unlockSingleChapter('${ch.id}')"
                              class="px-3 py-1 rounded-lg bg-gold/20 hover:bg-gold/30 text-gold text-xs font-serif border border-gold/40 transition">
                        点击解除遮罩
                      </button>
                    </div>
                  ` : ''}

                  <!-- Chapter Header -->
                  <div class="flex items-start justify-between gap-2">
                    <div class="flex items-center gap-2">
                      <span class="font-mono text-xs font-bold px-2 py-0.5 rounded bg-gold/15 text-gold border border-gold/30">
                        Ch.${String(ch.chapterIndex).padStart(2, '0')}
                      </span>
                      <h4 class="font-serif font-black text-sm text-parchment">${ch.title}</h4>
                    </div>
                    ${ch.volumeOrAct ? `
                      <span class="text-xs font-mono text-slate-400 bg-white/5 px-2 py-0.5 rounded truncate max-w-[120px]">
                        ${ch.volumeOrAct}
                      </span>
                    ` : ''}
                  </div>

                  <!-- Chronotopes (时空锚标) -->
                  ${ch.chronotopes && ch.chronotopes.length > 0 ? `
                    <div class="flex flex-wrap gap-1.5 text-xs font-mono text-slate-300">
                      ${ch.chronotopes.map(ct => `
                        <span class="px-2 py-0.5 rounded bg-black/40 border border-white/5 flex items-center gap-1">
                          <span class="text-gold">${getIcon('clock', 'w-3 h-3')}</span> ${ct.timeSpan}
                        </span>
                        <span class="px-2 py-0.5 rounded bg-black/40 border border-white/5 flex items-center gap-1">
                          <span class="text-emerald-400">${getIcon('map-pin', 'w-3 h-3')}</span> ${ct.spatialAnchor}
                        </span>
                        <span class="px-2 py-0.5 rounded bg-black/40 border border-white/5 flex items-center gap-1">
                          <span class="text-purple-400">${getIcon('eye', 'w-3 h-3')}</span> ${ct.focalization}
                        </span>
                      `).join('')}
                    </div>
                  ` : ''}

                  <!-- Content: Prose or Beat Mode -->
                  ${state.companionMode === 'prose' ? `
                    <div class="space-y-2">
                      <p class="font-serif text-xs md:text-sm text-parchment/95 leading-relaxed whitespace-pre-line">
                        ${ch.proseStory}
                      </p>
                      ${ch.keyQuote ? `
                        <div class="relative pl-3 py-1 border-l-2 border-gold/60 bg-gold/5 rounded-r">
                          <p class="text-xs italic text-amber-100/90 font-serif">“${ch.keyQuote}”</p>
                        </div>
                      ` : ''}
                    </div>
                  ` : `
                    <div class="space-y-2 text-xs">
                      <div class="flex items-center justify-between p-2 rounded bg-black/30 border border-white/5">
                        <span class="text-slate-400 font-mono text-xs">麦基价值跃迁:</span>
                        <span class="font-mono text-gold font-bold">${ch.valueChargeShift || 'N/A'}</span>
                      </div>
                      ${ch.hooks && ch.hooks.length > 0 ? `
                        <div class="space-y-1">
                          <div class="text-xs font-mono text-slate-400 uppercase">跨章伏笔契约:</div>
                          ${ch.hooks.map(hk => `
                            <div class="p-2 rounded bg-black/40 border border-white/5 text-xs font-sans flex items-start gap-1.5">
                              <span class="px-1 py-0.2 rounded font-mono text-xs ${hk.type === 'setup' ? 'bg-amber-500/20 text-amber-300' : 'bg-emerald-500/20 text-emerald-300'}">
                                ${hk.type === 'setup' ? '埋下悬念' : '回收伏笔'}
                              </span>
                              <span class="text-slate-300">${hk.description}</span>
                            </div>
                          `).join('')}
                        </div>
                      ` : ''}
                    </div>
                  `}

                  <!-- Active Themes & Footer -->
                  <div class="pt-2 border-t border-white/5 flex items-center justify-between gap-2">
                    <div class="flex flex-wrap gap-1">
                      ${(ch.activeThemes || []).map(thId => {
                        const color = themeColorMap.get(thId) || '#d4a853';
                        const thObj = (dossier.dialecticalThemes || []).find(t => t.id === thId);
                        const name = thObj ? thObj.name : thId;
                        return `
                          <span class="px-1.5 py-0.5 rounded text-xs font-serif border border-white/10" style="color: ${color}; background-color: ${color}15;">
                            ${name}
                          </span>
                        `;
                      }).join('')}
                    </div>

                    ${ch.nodeIds && ch.nodeIds.length > 0 ? `
                      <button onclick="focusAndPulseNode('${ch.nodeIds[0]}')"
                              class="px-2 py-1 rounded bg-gold/15 hover:bg-gold/25 text-gold text-xs font-serif transition flex items-center gap-1 shrink-0">
                        <span class="flex items-center gap-1">${getIcon('sparkles', 'w-3 h-3')} 飞渡聚焦节点</span>
                      </button>
                    ` : ''}
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        `;
      }
    }

    function unlockSingleChapter(chapId) {
      state.unlockedChapters.add(chapId);
      renderChapterCompanion();
    }

    // 3. Book Interpretation Dossier Controller
    function openBookDossierModal(initialTab = 'dim2') {
      if (state.companionOpen) {
        toggleChapterCompanion();
      }
      state.dossierTab = initialTab;
      const modal = document.getElementById('book-dossier-modal');
      if (modal) modal.classList.remove('hidden');
      renderBookDossier();
    }

    function closeBookDossierModal() {
      const modal = document.getElementById('book-dossier-modal');
      if (modal) modal.classList.add('hidden');
    }

    function switchDossierTab(tabId) {
      state.dossierTab = tabId;
      ['dim1', 'dim2', 'dim3', 'dim4', 'dim5'].forEach(tid => {
        const btn = document.getElementById(`tab-btn-${tid}`);
        if (btn) {
          const active = tid === tabId;
          btn.className = active
            ? 'px-3 py-1.5 rounded-lg bg-gold/20 text-gold font-bold border border-gold/40 shadow-sm transition flex items-center gap-1.5'
            : 'px-3 py-1.5 rounded-lg text-slate-300 hover:text-parchment hover:bg-white/5 transition flex items-center gap-1.5';
        }
      });
      renderBookDossier();
    }

    function unlockDossierSpoiler() {
      state.dossierSpoilerUnlocked = true;
      renderBookDossier();
      if (state.companionOpen) {
        renderChapterCompanion();
      }
    }

    function renderBookDossier() {
      const dossier = getNormalizedDossier();
      const contentEl = document.getElementById('dossier-tab-content');
      const statementEl = document.getElementById('dossier-idea-statement');
      const badgesEl = document.getElementById('dossier-idea-badges');
      const isSpoilerProtected = state.spoilerChapter !== null && !state.dossierSpoilerUnlocked;

      if (statementEl) {
        if (isSpoilerProtected) {
          statementEl.innerHTML = `
            <span class="filter blur-sm select-none opacity-50">“${dossier.controllingIdea.statement}”</span>
            <button onclick="unlockDossierSpoiler()" class="ml-2 text-xs px-2.5 py-0.5 rounded bg-gold/25 text-gold border border-gold/40 hover:bg-gold/35 font-serif font-normal">
              ${getIcon('eye', 'w-3.5 h-3.5')} 解除终局遮罩
            </button>
          `;
        } else {
          statementEl.innerText = `“${dossier.controllingIdea.statement}”`;
        }
      }
      if (badgesEl) {
        badgesEl.innerHTML = `
          <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-200 border border-amber-500/30 text-xs font-mono">
            ${dossier.controllingIdea.coreValue}
          </span>
          ${isSpoilerProtected ? `<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 border border-amber-500/30 text-xs font-mono">${getIcon('shield', 'w-3 h-3')} 终局解析折叠中</span>` : ''}
        `;
      }

      if (!contentEl) return;

      if (state.dossierTab === 'dim1') {
        contentEl.innerHTML = `
          <div class="space-y-4">
            <div class="p-4 rounded-xl bg-obsidian-card border border-white/10">
              <h4 class="font-serif font-black text-base text-parchment mb-2 flex items-center gap-2">
                ${renderBilingualTitle('时代场域与创作前构', 'Paul Ricoeur Mimesis 1 & Historical Context')}
              </h4>
              <p class="font-serif text-xs md:text-sm text-parchment/90 leading-relaxed">
                ${dossier.historicalContext}
              </p>
            </div>
          </div>
        `;
      } else if (state.dossierTab === 'dim2') {
        contentEl.innerHTML = `
          <div class="space-y-4">
            <div class="p-4 rounded-xl bg-obsidian-card border border-white/10">
              <h4 class="font-serif font-black text-base text-parchment mb-2 flex items-center gap-2">
                ${renderBilingualTitle('终极冲突与罗伯特·麦基控制观念', 'Controlling Idea & Dialectical Matrix')}
              </h4>
              ${isSpoilerProtected ? `
                <div class="p-2.5 mb-3 rounded-lg bg-amber-500/15 border border-amber-500/40 text-amber-200 text-xs flex items-center justify-between">
                  <span class="flex items-center gap-1.5">${getIcon('shield', 'w-3.5 h-3.5')} 防剧透保护中：已折叠涉及后文大结局与终极控制观念的推导细节</span>
                  <button onclick="unlockDossierSpoiler()" class="px-2.5 py-0.5 rounded bg-gold/25 hover:bg-gold/35 text-gold font-bold">解除遮罩</button>
                </div>
              ` : ''}
              <div class="p-3.5 rounded-lg bg-gold/10 border border-gold/30 mb-4">
                <div class="text-xs font-mono text-gold mb-1">控制观念论断公式：</div>
                <p class="font-serif text-sm text-amber-100 font-semibold mb-2">
                  “${dossier.controllingIdea.statement}”
                </p>
                <div class="text-xs text-slate-300 font-sans space-y-1">
                  <div><strong>核心价值对偶：</strong> ${dossier.controllingIdea.coreValue}</div>
                  <div><strong>决定胜负之根本动因：</strong> ${dossier.controllingIdea.causeMechanism}</div>
                </div>
              </div>

              <h5 class="font-serif font-bold text-sm text-parchment mb-2">二元对抗母题矩阵 (LitCharts 追踪母表)</h5>
              <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
                ${dossier.dialecticalThemes.map(th => `
                  <div class="p-3 rounded-lg bg-black/40 border border-white/5 space-y-1.5">
                    <div class="flex items-center justify-between">
                      <span class="font-serif font-bold text-sm text-parchment flex items-center gap-1.5">
                        <span class="w-3 h-3 rounded-full" style="background-color: ${th.color}"></span>
                        ${th.name}
                      </span>
                    </div>
                    <div class="text-xs text-slate-300"><span class="text-emerald-400 font-mono">[正题]</span> ${th.thesis}</div>
                    <div class="text-xs text-slate-400"><span class="text-rose-400 font-mono">[反题]</span> ${th.antithesis}</div>
                  </div>
                `).join('')}
              </div>
            </div>
          </div>
        `;
      } else if (state.dossierTab === 'dim3') {
        const poetics = dossier.narrativePoetics || {};
        contentEl.innerHTML = `
          <div class="space-y-4">
            <div class="p-4 rounded-xl bg-obsidian-card border border-white/10 space-y-3">
              <h4 class="font-serif font-black text-base text-parchment flex items-center gap-2">
                ${renderBilingualTitle('叙事构形与形式诗学', 'Poetics, Structure & Barthes S/Z Codes')}
              </h4>
              <div class="text-xs md:text-sm text-parchment/90 space-y-2">
                <div><strong>时空拓扑架构原由：</strong> ${poetics.structureRationale || 'N/A'}</div>
                <div><strong>视点聚焦与叙述可靠性：</strong> ${poetics.perspectiveAndVoice || 'N/A'}</div>
              </div>

              <h5 class="font-serif font-bold text-sm text-parchment mt-4 mb-2">核心信物与象征网络 (Symbolic Totem Network)</h5>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                ${(poetics.symbolicNetwork || []).map(sym => `
                  <div class="p-3 rounded-lg bg-black/40 border border-white/5 space-y-1">
                    <div class="flex items-center gap-1.5 font-serif font-bold text-xs text-gold">
                      ${getIcon(parseTotemOrSymbol(sym.totem).key, 'w-3.5 h-3.5')}
                      <span>${parseTotemOrSymbol(sym.totem).text || '象征信物'}</span>
                    </div>
                    <div class="text-xs text-slate-300"><strong>表层指代：</strong>${sym.literalMeaning}</div>
                    <div class="text-xs text-amber-200/90"><strong>深层隐喻：</strong>${sym.symbolicMeaning}</div>
                  </div>
                `).join('')}
              </div>
            </div>
          </div>
        `;
      } else if (state.dossierTab === 'dim4') {
        contentEl.innerHTML = `
          <div class="space-y-4">
            <div class="p-4 rounded-xl bg-obsidian-card border border-white/10">
              <h4 class="font-serif font-black text-base text-parchment mb-2 flex items-center gap-2">
                ${renderBilingualTitle('人物星系与心理深渊', 'Character Constellations & Frye Archetypes')}
              </h4>
              ${isSpoilerProtected ? `
                <div class="p-2.5 mb-3 rounded-lg bg-amber-500/15 border border-amber-500/40 text-amber-200 text-xs flex items-center justify-between">
                  <span class="flex items-center gap-1.5">${getIcon('shield', 'w-3.5 h-3.5')} 防剧透保护中：包含核心人物的终局命运与弧光归宿分析</span>
                  <button onclick="unlockDossierSpoiler()" class="px-2.5 py-0.5 rounded bg-gold/25 hover:bg-gold/35 text-gold font-bold">解除遮罩</button>
                </div>
              ` : ''}
              <p class="font-serif text-xs md:text-sm text-parchment/90 leading-relaxed">
                ${dossier.archetypalConstellation}
              </p>
            </div>
          </div>
        `;
      } else {
        // Dim 5
        const guide = dossier.readingGuide || {};
        contentEl.innerHTML = `
          <div class="space-y-4">
            <div class="p-4 rounded-xl bg-obsidian-card border border-white/10 space-y-3">
              <h4 class="font-serif font-black text-base text-parchment flex items-center gap-2">
                ${renderBilingualTitle('当代回响与读者导引指南', 'Refiguration, Mimesis 3 & Field Guide')}
              </h4>
              ${isSpoilerProtected ? `
                <div class="p-2.5 mb-1 rounded-lg bg-amber-500/15 border border-amber-500/40 text-amber-200 text-xs flex items-center justify-between">
                  <span class="flex items-center gap-1.5">${getIcon('shield', 'w-3.5 h-3.5')} 防剧透保护中：阅读避坑指南可能包含后文重大结局提示</span>
                  <button onclick="unlockDossierSpoiler()" class="px-2.5 py-0.5 rounded bg-gold/25 hover:bg-gold/35 text-gold font-bold">解除遮罩</button>
                </div>
              ` : ''}
              <p class="font-serif text-xs md:text-sm text-parchment/90 leading-relaxed">
                ${dossier.contemporaryValue}
              </p>

              <div class="p-3.5 rounded-lg bg-black/40 border border-white/10 space-y-2 text-xs">
                <div><strong>适用读者群：</strong> <span class="text-slate-300">${guide.targetAudience || '大众读者'}</span></div>
                <div><strong>节奏建议：</strong> <span class="text-slate-300">${guide.recommendedReadingPacing || '循序渐进'}</span></div>
                <div>
                  <strong>专业阅读避坑建议：</strong>
                  <ul class="list-disc list-inside mt-1 text-slate-400 space-y-1">
                    ${(guide.keyPitfallsToAvoid || []).map(p => `<li>${p}</li>`).join('')}
                  </ul>
                </div>
              </div>
            </div>
          </div>
        `;
      }
    }

    // 4. Dramatic Analytics Dashboard Controller
    function toggleDramaticAnalytics() {
      state.analyticsOpen = !state.analyticsOpen;
      const dash = document.getElementById('dramatic-analytics-dashboard');
      if (dash) {
        dash.classList.toggle('hidden', !state.analyticsOpen);
      }
      const rail = document.getElementById('left-control-rail');
      if (rail && !isMobileLayout()) {
        rail.style.top = state.analyticsOpen ? '196px' : '80px';
      }
      if (isMobileLayout()) closeMobileRailIfOpen();
      if (state.analyticsOpen) {
        renderDramaticAnalytics();
      }
    }

    function showPointTooltip(event, idx, scoreLabel) {
      const tooltip = document.getElementById('analytics-tooltip');
      if (!tooltip) return;
      const chapters = getNormalizedChapters();
      const ch = chapters[idx];
      if (!ch) return;
      tooltip.innerHTML = `
        <div class="font-bold text-amber-200">Ch.${ch.chapterIndex} · ${ch.title}</div>
        <div class="text-xs text-slate-300 mt-0.5">麦基极性: <span class="font-mono text-gold">${ch.valueChargeShift || 'N/A'}</span> (极性值: ${scoreLabel})</div>
        <div class="text-xs text-slate-400 mt-0.5">点击飞渡定位节点并呼出伴读</div>
      `;
      tooltip.classList.remove('hidden');
      moveAnalyticsTooltip(event);
    }

    function showChordTooltip(event, setupTitle, payoffTitle, desc) {
      const tooltip = document.getElementById('analytics-tooltip');
      if (!tooltip) return;
      tooltip.innerHTML = `
        <div class="flex items-center gap-1.5 font-bold text-purple-200">${getIcon('convergence', 'w-3.5 h-3.5')}<span>跨章伏笔张力弦</span></div>
        <div class="text-xs text-slate-300 mt-0.5"><span class="text-amber-400">埋下:</span> ${setupTitle} -> <span class="text-emerald-400">回收:</span> ${payoffTitle}</div>
        <div class="text-xs text-slate-400 mt-0.5">${desc}</div>
      `;
      tooltip.classList.remove('hidden');
      moveAnalyticsTooltip(event);
    }

    function moveAnalyticsTooltip(event) {
      const tooltip = document.getElementById('analytics-tooltip');
      if (!tooltip || tooltip.classList.contains('hidden')) return;
      const rect = tooltip.parentElement.getBoundingClientRect();
      const x = event.clientX - rect.left + 12;
      const y = event.clientY - rect.top - 36;
      tooltip.style.left = `${Math.min(x, Math.max(10, rect.width - 240))}px`;
      tooltip.style.top = `${Math.max(4, y)}px`;
    }

    function hideAnalyticsTooltip() {
      const tooltip = document.getElementById('analytics-tooltip');
      if (tooltip) tooltip.classList.add('hidden');
    }

    function renderDramaticAnalytics() {
      const svg = document.getElementById('analytics-svg');
      if (!svg) return;

      const chapters = getNormalizedChapters();
      if (!chapters || chapters.length === 0) return;

      const width = svg.clientWidth || 900;
      const height = svg.clientHeight || 110;
      svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
      const paddingX = Math.min(50, Math.max(30, width * 0.04));
      const zeroY = height / 2;

      // Robust McKee value score parser evaluating destination/end state of polarity turn
      const parseSingleVal = (part) => {
        if (!part) return 0;
        if (part.includes('+++')) return 3;
        if (part.includes('---')) return -3;
        if (part.includes('++') || part.includes('+2') || part.includes('大胜') || part.includes('极乐') || part.includes('救赎')) return 2;
        if (part.includes('--') || part.includes('-2') || part.includes('绝望') || part.includes('灾难') || part.includes('覆灭')) return -2;
        if (part.includes('+')) return 1;
        if (part.includes('-')) return -1;
        return 0;
      };

      const parseValueScore = (vStr) => {
        if (!vStr) return 0;
        if (vStr.includes('->')) {
          const parts = vStr.split('->');
          return parseSingleVal(parts[parts.length - 1].trim());
        }
        if (vStr.includes('->')) {
          const parts = vStr.split('->');
          return parseSingleVal(parts[parts.length - 1].trim());
        }
        return parseSingleVal(vStr);
      };

      const stepX = (width - paddingX * 2) / Math.max(1, chapters.length - 1);
      const points = chapters.map((ch, idx) => {
        const score = parseValueScore(ch.valueChargeShift);
        // Map score (-2 to +2) safely inside vertical bounds (amplitude factor 0.17 * height)
        const y = zeroY - score * (height * 0.17);
        const x = paddingX + idx * stepX;
        return { x, y, score, ch };
      });

      // SVG Baseline and Grid
      let svgHtml = `
        <defs>
          <linearGradient id="wave-grad" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.25" />
            <stop offset="100%" stop-color="#fbbf24" stop-opacity="0" />
          </linearGradient>
        </defs>
        <!-- Zero Baseline -->
        <line x1="10" y1="${zeroY}" x2="${width - 10}" y2="${zeroY}" stroke="rgba(255, 255, 255, 0.15)" stroke-dasharray="4,4" />
      `;

      // Build Wave Path
      if (points.length > 1) {
        let dCurve = `M ${points[0].x} ${points[0].y}`;
        for (let i = 0; i < points.length - 1; i++) {
          const p0 = points[i];
          const p1 = points[i + 1];
          const cpX = (p0.x + p1.x) / 2;
          dCurve += ` C ${cpX} ${p0.y}, ${cpX} ${p1.y}, ${p1.x} ${p1.y}`;
        }

        const dFill = `${dCurve} L ${points[points.length - 1].x} ${height - 4} L ${points[0].x} ${height - 4} Z`;

        svgHtml += `
          <path d="${dFill}" fill="url(#wave-grad)" />
          <path d="${dCurve}" fill="none" stroke="#fbbf24" stroke-width="2.5" filter="drop-shadow(0 0 6px rgba(251, 191, 36, 0.5))" />
        `;
      }

      // Foreshadowing Tension Chords
      const setupMap = new Map();
      chapters.forEach((ch, cIdx) => {
        (ch.hooks || []).forEach(hk => {
          if (hk.type === 'setup' && hk.hookId) setupMap.set(hk.hookId, { cIdx, ch, hk });
        });
      });

      chapters.forEach((ch, cIdx) => {
        (ch.hooks || []).forEach(hk => {
          if (hk.type === 'payoff' && hk.relatedHookId && setupMap.has(hk.relatedHookId)) {
            const setupObj = setupMap.get(hk.relatedHookId);
            const x1 = points[setupObj.cIdx].x;
            const x2 = points[cIdx].x;
            const chordSpan = Math.abs(cIdx - setupObj.cIdx);
            const arcY = Math.max(10, zeroY - 20 - Math.min(22, chordSpan * 4));
            const setupTitle = setupObj.ch.title.replace(/'/g, "\'");
            const payoffTitle = ch.title.replace(/'/g, "\'");
            const desc = (hk.description || '').replace(/'/g, "\'");
            svgHtml += `
              <path d="M ${x1} ${zeroY} Q ${(x1 + x2) / 2} ${arcY} ${x2} ${zeroY}"
                    fill="none" stroke="rgba(167, 139, 250, 0.75)" stroke-width="2" stroke-dasharray="3,3"
                    class="hover:stroke-purple-300 hover:stroke-[3.5] cursor-pointer transition-all"
                    onmouseenter="showChordTooltip(event, '${setupTitle}', '${payoffTitle}', '${desc}')"
                    onmousemove="moveAnalyticsTooltip(event)"
                    onmouseleave="hideAnalyticsTooltip()" />
            `;
          }
        });
      });

      // Plot Points
      points.forEach((p, idx) => {
        const color = p.score > 0 ? '#34d399' : (p.score < 0 ? '#f43f5e' : '#fbbf24');
        const scoreLabel = p.score > 0 ? `+${p.score}` : `${p.score}`;
        // Dense chapters on narrow screens: rotate captions so they stop colliding
        const dense = stepX < 34;
        const caption = dense
          ? `<text x="${p.x + 4}" y="${height - 4}" font-size="12" fill="rgba(255,255,255,0.7)" font-family="monospace" text-anchor="end" transform="rotate(-55 ${p.x + 4} ${height - 4})">${p.ch.chapterIndex}</text>`
          : `<text x="${p.x}" y="${height - 5}" font-size="12" fill="rgba(255,255,255,0.7)" font-family="monospace" text-anchor="middle">Ch.${p.ch.chapterIndex}</text>`;
        svgHtml += `
          <g class="cursor-pointer"
             onclick="handleAnalyticsPointClick(${idx})"
             onmouseenter="showPointTooltip(event, ${idx}, '${scoreLabel}')"
             onmousemove="moveAnalyticsTooltip(event)"
             onmouseleave="hideAnalyticsTooltip()">
            <circle cx="${p.x}" cy="${p.y}" r="5" fill="${color}" stroke="#06070b" stroke-width="1.8"
                    class="hover:r-7 transition-all drop-shadow-[0_0_6px_${color}]" />
            ${caption}
          </g>
        `;
      });

      svg.innerHTML = svgHtml;
    }

    function handleAnalyticsPointClick(idx) {
      const chapters = getNormalizedChapters();
      const ch = chapters[idx];
      if (!ch) return;
      if (ch.nodeIds && ch.nodeIds.length > 0) {
        focusAndPulseNode(ch.nodeIds[0]);
      }
      openChapterCompanionAndFocus(ch.id);
    }

    // 5. Bidirectional Anchoring & Fly-To Focus
    function focusAndPulseNode(nodeId) {
      if (!nodeId) return;
      const nodeEl = document.getElementById(`node-el-${nodeId}`);
      const viewport = document.getElementById('storyline-viewport');
      if (nodeEl && viewport) {
        const rect = nodeEl.getBoundingClientRect();
        const vRect = viewport.getBoundingClientRect();
        const targetTop = viewport.scrollTop + (rect.top - vRect.top) - (vRect.height / 2) + (rect.height / 2);
        const targetLeft = viewport.scrollLeft + (rect.left - vRect.left) - (vRect.width / 2) + (rect.width / 2);

        viewport.scrollTo({
          top: Math.max(0, targetTop),
          left: Math.max(0, targetLeft),
          behavior: 'smooth'
        });

        nodeEl.classList.add('node-pulse-highlight');
        setTimeout(() => {
          nodeEl.classList.remove('node-pulse-highlight');
        }, 2600);
      }
    }

    function openChapterCompanionAndFocus(chapterId) {
      if (!chapterId) return;
      const sidebar = document.getElementById('right-docked-sidebar');
      const isHidden = !sidebar || sidebar.classList.contains('hidden');
      if (state.sidebarView !== 'companion' || isHidden) {
        openRightSidebar('companion');
      }
      if (state.companionLOD !== 3) {
        setCompanionLOD(3);
      }
      const doScroll = () => {
        const card = document.getElementById(`companion-chap-${chapterId}`);
        if (card) {
          card.scrollIntoView({ behavior: 'smooth', block: 'center' });
          card.classList.remove('chapter-flash-highlight');
          void card.offsetWidth;
          card.classList.add('chapter-flash-highlight');
          setTimeout(() => {
            card.classList.remove('chapter-flash-highlight');
          }, 2400);
        }
      };
      setTimeout(doScroll, 80);
      setTimeout(doScroll, 350);
    }

    function handlePopoverJumpToChapter() {
      unpinNodePopover();
      const popChapterEl = document.getElementById('pop-chapter');
      const chapId = popChapterEl?.dataset?.chapterId;
      if (chapId) {
        openChapterCompanionAndFocus(chapId);
      } else {
        toggleChapterCompanion();
      }
    }

    // 6. Anti-Spoiler Controller
    function setSpoilerCeiling(val) {
      if (val === 'all') {
        state.spoilerChapter = null;
      } else {
        state.spoilerChapter = parseInt(val, 10);
      }

      // Update storyline nodes with .spoiler-masked
      const sorted = getSortedNodes();
      const chapters = getNormalizedChapters();
      const nodeChapterMap = new Map();
      chapters.forEach(c => {
        (c.nodeIds || []).forEach(nid => nodeChapterMap.set(nid, c.chapterIndex));
      });

      sorted.forEach(node => {
        const el = document.getElementById(`node-el-${node.id}`);
        if (!el) return;
        const chapIdx = node.chapterIndex || nodeChapterMap.get(node.id) || (node.eraIndex + 1);
        const isMasked = state.spoilerChapter !== null && chapIdx > state.spoilerChapter;
        el.classList.toggle('spoiler-masked', isMasked);
      });

      if (state.companionOpen) {
        renderChapterCompanion();
      }
    }

    function initSpoilerDropdown() {
      const select = document.getElementById('spoiler-select');
      if (!select) return;
      const chapters = getNormalizedChapters();
      select.innerHTML = '<option value="all" class="bg-obsidian-deep text-parchment">全书解禁 (无剧透保护)</option>';
      chapters.forEach(ch => {
        const opt = document.createElement('option');
        opt.value = String(ch.chapterIndex);
        opt.className = 'bg-obsidian-deep text-parchment';
        opt.innerText = `防剧透: 读至第 ${ch.chapterIndex} 章`;
        select.appendChild(opt);
      });
    }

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
      const { stageWidth: calcWidth } = getResponsiveLayout();
      const lastTrackX = TRACKS.length > 0 ? TRACKS[TRACKS.length - 1].x : 1480;
      const stageWidth = Math.max(calcWidth, lastTrackX + 320);
      return { totalRows, stageWidth, stageHeight };
    }

    // ============================================================================
    // 2. HEADER TRACK FILTERS & REAL-TIME ALIGNMENT ENGINE
    // ============================================================================
    function renderTopTrackHeaders() {
      const container = document.getElementById('header-track-filters-container');
      if (!container) return;

      let html = '';
      TRACKS.forEach(t => {
        html += `
          <!-- TRACK ${t.id} HEADER -->
          <div id="track-col-header-${t.id}"
               style="left: 0px;"
               class="pointer-events-auto absolute top-1/2 -translate-y-1/2 -translate-x-1/2 flex items-center">
            <button id="btn-track-${t.id}" onclick="setTrackFilter(${t.id})"
                    class="header-track-btn px-3.5 py-1.5 rounded-full text-xs font-serif font-bold transition-all duration-300 flex items-center gap-1.5 text-parchment bg-obsidian-surface/95 border border-white/15 shadow-[0_0_14px_${t.glowColor}] hover:scale-105">
              <span class="w-2.5 h-2.5 rounded-full shadow-[0_0_8px_${t.color}]" style="background-color: ${t.color};"></span>
              <span>${t.name}</span>
            </button>
          </div>
        `;
      });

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
          <button onclick="toggleChronology()" class="px-2.5 py-1 rounded-full text-xs font-serif text-gold bg-gold/10 border border-gold/20 shrink-0"><span id="mobile-chrono-label">${(state.chronology === 'fabula') ? '物理时序' : '叙事时序'}</span></button>
        `;
      }
    }

    function syncTrackHeadersPosition() {
      const headerContainer = document.getElementById('header-track-filters-container');
      if (!headerContainer) return;
      const hRect = headerContainer.getBoundingClientRect();

      TRACKS.forEach(t => {
        const el = document.getElementById(`track-col-header-${t.id}`);
        const anchor = document.getElementById(`track-anchor-${t.id}`);
        if (el && anchor) {
          const aRect = anchor.getBoundingClientRect();
          const screenX = aRect.left - hRect.left;
          el.style.left = `${screenX}px`;
        }
      });
    }

    // ============================================================================
    // 3. SVG RENDERING ENGINE (MULTI-LAYER GLOW, S-CURVES & PULSES)
    // ============================================================================
    function buildVerticalTrackSVGPath(trackId, sortedNodes) {
      if (!Array.isArray(sortedNodes) || sortedNodes.length === 0) return '';

      const track = TRACKS.find(t => t.id === trackId) || TRACKS[0];
      const baseX = track.x;
      const rowHeight = (typeof ROW_GAP !== 'undefined') 
        ? ROW_GAP 
        : (typeof getRowY === 'function' ? (getRowY(1) - getRowY(0)) : 180);

      // 1. 抽取该轨道显式参与的全部物理事件节点
      const activeEvents = [];
      for (let i = 0; i < sortedNodes.length; i++) {
        const node = sortedNodes[i];
        if (node && node.tracks && node.tracks.includes(trackId)) {
          const host = TRACKS.find(t => t.id === node.hostTrack) || track;
          activeEvents.push({
            row: i,
            x: host.x,
            y: getRowY(i)
          });
        }
      }

      if (activeEvents.length === 0) return '';
      if (activeEvents.length === 1) {
        const pt = activeEvents[0];
        return `M ${pt.x} ${pt.y - 10} L ${pt.x} ${pt.y + 10}`;
      }

      // 2. 规划极简、自然、零冗余折返的航标序列
      // 核心法则：
      // (1) 相邻事件紧凑（gap <= 2，即中间仅 0 或 1 行空隙）：两点直接相连，绝不插入任何中间拐弯点！
      // (2) 长期空闲（gap >= 3）：事件结束后平滑归位母港 baseX 保持纵向列感与防挤压，下一事件前平滑出航。
      const rawWaypoints = [];

      for (let k = 0; k < activeEvents.length; k++) {
        const curr = activeEvents[k];
        rawWaypoints.push({ x: curr.x, y: curr.y });

        if (k < activeEvents.length - 1) {
          const next = activeEvents[k + 1];
          const gap = next.row - curr.row;

          if (gap <= 2) {
            // 两点之间直接相连！不插入任何中间插值点，彻底杜绝中途波浪曲折
            continue;
          } else {
            // 充分空间（>= 2 行空闲）：平滑回归母港车道，避免多轨长时间共线挤压
            const totalDy = next.y - curr.y;
            const glideLen = Math.min(rowHeight * 1.5, totalDy * 0.35);

            if (Math.abs(curr.x - baseX) > 1) {
              rawWaypoints.push({ x: baseX, y: curr.y + glideLen });
            }
            if (Math.abs(next.x - baseX) > 1) {
              rawWaypoints.push({ x: baseX, y: next.y - glideLen });
            }
          }
        }
      }

      // 去除可能产生的相邻重复点
      const waypoints = [];
      for (let i = 0; i < rawWaypoints.length; i++) {
        const pt = rawWaypoints[i];
        if (waypoints.length > 0) {
          const last = waypoints[waypoints.length - 1];
          if (Math.abs(last.x - pt.x) < 0.5 && Math.abs(last.y - pt.y) < 0.5) {
            continue;
          }
        }
        waypoints.push(pt);
      }

      // 3. 全域反对称连续三次贝塞尔流式拼接（两点单段自然过渡，无中间多余拐点）
      let d = `M ${waypoints[0].x} ${waypoints[0].y}`;
      for (let i = 1; i < waypoints.length; i++) {
        const p0 = waypoints[i - 1];
        const p1 = waypoints[i];

        if (Math.abs(p0.x - p1.x) < 0.5) {
          d += ` L ${p1.x} ${p1.y}`;
        } else {
          const dy = p1.y - p0.y;
          const cp1y = p0.y + dy * 0.5;
          const cp2y = p1.y - dy * 0.5;
          d += ` C ${p0.x} ${cp1y}, ${p1.x} ${cp2y}, ${p1.x} ${p1.y}`;
        }
      }

      return d;
    }

    function renderSVGTracksAndGuides(sortedNodes) {
      const guidesGroup = document.getElementById('svg-grid-guides');
      const glowsGroup = document.getElementById('svg-track-glows');
      const pathsGroup = document.getElementById('svg-track-paths');
      const defs = document.getElementById('svg-defs');
      const anchorsGroup = document.getElementById('storyline-track-anchors');
      if (!guidesGroup || !glowsGroup || !pathsGroup) return;

      const { totalRows, stageWidth, stageHeight } = getDimensions(sortedNodes);

      // Render track anchors inside stage for zero-error header alignment
      if (anchorsGroup) {
        anchorsGroup.innerHTML = TRACKS.map(t =>
          `<div id="track-anchor-${t.id}" class="absolute top-0 pointer-events-none" style="left: ${t.x}px; width: 0; height: 0;"></div>`
        ).join('');
      }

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
        const activeNodes = sortedNodes.filter(n => n && n.tracks && n.tracks.includes(t.id));
        if (activeNodes.length > 0) {
          const firstRow = activeNodes[0].row;
          const lastRow = activeNodes[activeNodes.length - 1].row;
          const minY = getRowY(firstRow);
          const maxY = getRowY(lastRow);
          guidesHtml += `
            <line x1="${t.x}" y1="${minY}" x2="${t.x}" y2="${maxY}"
                  stroke="rgba(255, 255, 255, 0.04)" stroke-width="1" stroke-dasharray="3 6" />
          `;
        }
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
        if (!pathData) return;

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
    // 4. STORYLINE NODES RENDERING (SPACIOUS 170PX COMPACT PILLS & ZERO OVERLAP)
    // ============================================================================
    function renderStorylineNodes(sortedNodes) {
      const container = document.getElementById('storyline-nodes-layer');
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
        const chapters = getNormalizedChapters();
        const chapObj = chapters.find(c => c.id === node.chapterId || (c.nodeIds || []).includes(node.id));
        const chapIdx = chapObj ? chapObj.chapterIndex : (node.chapterIndex || (node.eraIndex + 1));
        const isMasked = state.spoilerChapter !== null && chapIdx > state.spoilerChapter;

        return `
          <div id="node-el-${node.id}"
               style="left: ${x}px; top: ${y}px; width: 40px; height: 40px;"
               onmouseenter="handleNodeHover('${node.id}', event)"
               onmouseleave="handleNodeLeave('${node.id}')"
               onclick="handleNodeClick('${node.id}', event)"
               class="storyline-node-group absolute -translate-x-1/2 -translate-y-1/2 z-10 flex items-center justify-center cursor-pointer ${isMasked ? 'spoiler-masked' : ''}">

            <!-- Expanded invisible tap target for touch devices -->
      <div class="node-hit-area absolute rounded-full" style="width: 44px; height: 44px; left: 50%; top: 50%; transform: translate(-50%, -50%);"></div>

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
                <span class="text-xs font-mono font-bold text-gold/80 tracking-wide truncate max-w-[100px]">
                  ${node.chapCode}
                </span>
                ${isConvergence ? `
                  <span class="text-xs font-serif font-bold text-cyan-300 flex items-center gap-0.5">
                    ${getIcon('convergence', 'w-2.5 h-2.5')} 汇聚
                  </span>
                ` : `
                  <span class="w-1.5 h-1.5 rounded-full" style="background-color: ${primaryTrack.color};"></span>
                `}
              </div>

              <h4 class="font-serif font-bold text-xs text-parchment line-clamp-2 mb-1.5 leading-snug">
                ${node.shortTitle || node.title}
              </h4>

              <div class="flex items-center gap-1 text-xs text-slate-300/90 font-serif">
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
      const ruler = document.getElementById('storyline-left-ruler');
      if (!ruler) return;
      const { rulerLeft, rulerWidth, isMobile } = getResponsiveLayout();
      const viewport = document.getElementById('storyline-viewport');
      const scrollLeft = viewport ? (viewport.scrollLeft || 0) : 0;
      ruler.style.left = `${rulerLeft + scrollLeft}px`;
      ruler.style.width = `${rulerWidth}px`;

      const z = state.zoomLevel;
      const eras = getNormalizedEras(sortedNodes);
      const erasHtml = eras.map(era => {
        const top = (getRowY(era.startRow) - 50) * z;
        const height = Math.max(80, ((era.endRow - era.startRow + 1) * ROW_GAP) * z);
        const pad = isMobile ? 'p-1.5' : 'p-2.5';
        return `
          <div style="top: ${top}px; height: ${height}px;"
               class="absolute left-0 w-full rounded-lg border border-gold/20 bg-gold/5 ${pad} flex flex-col justify-between pointer-events-auto shadow-sm backdrop-blur-[2px]">
            <div>
              <div class="font-cinzel text-xs font-black text-gold mb-0.5">${isMobile ? '' : 'ERA '}${era.roman}</div>
              <div class="font-serif font-bold text-xs text-parchment leading-tight ${isMobile ? 'line-clamp-2' : 'truncate'}">${era.name}</div>
            </div>
            ${isMobile ? '' : `<div class="font-mono text-xs text-gold/70 truncate">${era.sub}</div>`}
          </div>
        `;
      }).join('');

      let ticksHtml = '';
      const totalRows = sortedNodes.length;
      for (let r = 0; r < totalRows; r++) {
        const y = getRowY(r) * z;
        const node = sortedNodes[r];
        const chapShort = node ? node.chapCode : '';
        // On the slim mobile ruler, era-card titles occupy the card top;
        // suppress colliding tick labels over that band.
        if (isMobile && eras.some(era => r >= era.startRow && (y - ((getRowY(era.startRow) - 50) * z)) < 64)) {
          continue;
        }
        ticksHtml += `
          <div style="top: ${y}px;" class="absolute right-0 flex items-center gap-2 -translate-y-1/2">
            <span class="font-mono text-xs text-slate-400 truncate ${isMobile ? 'max-w-[56px]' : 'max-w-[80px]'}">${chapShort}</span>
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
        btn.classList.toggle('ring-2', isActive);
        btn.classList.toggle('ring-white/70', isActive && id === 'all');
        btn.classList.toggle('ring-gold', isActive && id !== 'all');
        btn.classList.toggle('bg-white/20', isActive);
      });

      const convBtn = document.getElementById('btn-only-convergence');
      if (convBtn) {
        convBtn.classList.toggle('ring-2', onlyConvergence);
        convBtn.classList.toggle('ring-cyan-400', onlyConvergence);
        convBtn.classList.toggle('bg-cyan-500/25', onlyConvergence);
        convBtn.classList.toggle('shadow-[0_0_16px_rgba(6,182,212,0.4)]', onlyConvergence);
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
    let popoverHideTimer = null;

    function handleNodeHover(nodeId, event) {
      if (isMobileLayout()) return;
      if (popoverHideTimer) {
        clearTimeout(popoverHideTimer);
        popoverHideTimer = null;
      }
      showNodePopover(nodeId, event);
    }

    function handleNodeLeave(nodeId) {
      if (state.pinnedNodeId) return;
      if (popoverHideTimer) clearTimeout(popoverHideTimer);
      popoverHideTimer = setTimeout(() => {
        hideNodePopover();
      }, 260);
    }

    function handlePopoverEnter() {
      if (popoverHideTimer) {
        clearTimeout(popoverHideTimer);
        popoverHideTimer = null;
      }
    }

    function handlePopoverLeave() {
      if (state.pinnedNodeId) return;
      if (popoverHideTimer) clearTimeout(popoverHideTimer);
      popoverHideTimer = setTimeout(() => {
        hideNodePopover();
      }, 200);
    }

    function handleNodeClick(nodeId, event) {
      if (event && typeof event.stopPropagation === 'function') event.stopPropagation();

      // Immediately hide popover and clear any hover timer
      if (popoverHideTimer) {
        clearTimeout(popoverHideTimer);
        popoverHideTimer = null;
      }

      // Locate chapter and jump to chapter companion card
      const sortedNodes = getSortedNodes();
      const node = sortedNodes.find(n => n.id === nodeId);
      if (!node) return;

      // On touch devices a tap pins the detail bottom-sheet instead of jumping
      // straight into the full-screen companion sidebar.
      if (isMobileLayout()) {
        state.pinnedNodeId = nodeId;
        showNodePopover(nodeId, event, true);
        const nodeElTap = document.getElementById(`node-el-${node.id}`);
        if (nodeElTap) {
          nodeElTap.classList.add('node-pulse-highlight');
          setTimeout(() => nodeElTap.classList.remove('node-pulse-highlight'), 2200);
        }
        return;
      }

      state.pinnedNodeId = null;
      hideNodePopover();

      let targetChapId = node.chapterId;
      if (!targetChapId) {
        const chapters = getNormalizedChapters();
        const found = chapters.find(c => (c.nodeIds || []).includes(node.id));
        if (found) targetChapId = found.id;
      }

      // Add node pulse highlight on canvas
      const nodeEl = document.getElementById(`node-el-${node.id}`);
      if (nodeEl) {
        nodeEl.classList.add('node-pulse-highlight');
        setTimeout(() => nodeEl.classList.remove('node-pulse-highlight'), 2200);
      }

      if (targetChapId) {
        openChapterCompanionAndFocus(targetChapId);
      } else {
        openRightSidebar('companion');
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

      let targetChapId = node.chapterId;
      if (!targetChapId) {
        const chapters = getNormalizedChapters();
        const found = chapters.find(c => (c.nodeIds || []).includes(node.id));
        if (found) targetChapId = found.id;
      }

      document.getElementById('pop-chapter').innerText = node.chapCode || node.chapter || `Node #${node.id}`;
      const chapJumpContainer = document.getElementById('pop-chapter-jump-container');
      const popChapterEl = document.getElementById('pop-chapter');
      if (popChapterEl) {
        popChapterEl.dataset.chapterId = targetChapId || '';
      }
      if (chapJumpContainer) {
        chapJumpContainer.style.display = 'block';
        const label = document.getElementById('pop-jump-chapter-label');
        if (label) {
          label.innerText = targetChapId ? `查看所属章节散文伴读 (${targetChapId})` : '打开章节流光伴读';
        }
      }
      
      const tracksContainer = document.getElementById('pop-tracks');
      tracksContainer.innerHTML = (node.tracks || [node.hostTrack]).map(tid => {
        const t = TRACKS.find(tr => tr.id === tid);
        if (!t) return '';
        return `<span class="px-1.5 py-0.5 rounded text-xs font-serif border ${t.badgeClass}">${t.name}</span>`;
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

      const chaptersList = getNormalizedChapters();
      const nodeChapObj = chaptersList.find(c => c.id === targetChapId || (c.nodeIds || []).includes(node.id));
      const nodeChapIdx = nodeChapObj ? nodeChapObj.chapterIndex : (node.chapterIndex || (node.eraIndex + 1));
      const isThisNodeMasked = state.spoilerChapter !== null && nodeChapIdx > state.spoilerChapter;

      const sumEl = document.getElementById('pop-summary');
      if (sumEl) {
        if (isThisNodeMasked) {
          sumEl.innerHTML = `
            <div class="p-2 mb-2 rounded bg-amber-500/15 border border-amber-500/40 text-amber-200 text-xs font-mono flex items-center gap-1.5">
              <span class="flex items-center gap-1">${getIcon('shield', 'w-3.5 h-3.5')} 防剧透保护中 (第 ${state.spoilerChapter} 章后节点)</span>
            </div>
            <div class="text-slate-300">${node.summary}</div>
          `;
        } else {
          sumEl.innerText = node.summary;
        }
      }
      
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

      if (isMobileLayout()) {
        // Bottom-sheet presentation on phones: CSS pins geometry, a pinned
        // backdrop provides the dismiss affordance.
        popover.classList.add('mobile-sheet');
        popover.style.left = '';
        popover.style.top = '';
        backdrop?.classList.remove('hidden');
        popover.classList.remove('hidden');
        return;
      }

      popover.classList.remove('mobile-sheet');
      const sidebar = document.getElementById('right-docked-sidebar');
      const sidebarWidth = (sidebar && !sidebar.classList.contains('hidden')) ? sidebar.offsetWidth : 0;
      const maxAvailableWidth = window.innerWidth - sidebarWidth;

      let popX = clickX + 20;
      let popY = clickY - 20;
      if (popX + 384 > maxAvailableWidth) popX = Math.max(10, clickX - 400);
      if (popY + 380 > window.innerHeight) popY = Math.max(70, window.innerHeight - 400);
      if (popX < 10) popX = 10;
      if (popY < 70) popY = 70;

      popover.style.left = `${popX}px`;
      popover.style.top = `${popY}px`;
      popover.classList.remove('hidden');
    }

    function hideNodePopover() {
      if (state.pinnedNodeId) return;
      if (popoverHideTimer) {
        clearTimeout(popoverHideTimer);
        popoverHideTimer = null;
      }
      document.getElementById('node-popover')?.classList.add('hidden');
      document.getElementById('popover-backdrop')?.classList.add('hidden');
    }

    function unpinNodePopover() {
      state.pinnedNodeId = null;
      if (popoverHideTimer) {
        clearTimeout(popoverHideTimer);
        popoverHideTimer = null;
      }
      document.getElementById('node-popover')?.classList.add('hidden');
      document.getElementById('popover-backdrop')?.classList.add('hidden');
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
        const symbolStr = c.symbol || c.totem || c.totemSymbol || '';
        const { key: symbolKey, text: symbolText } = parseTotemOrSymbol(symbolStr);
        return `
          <div onclick="openCharacterModal('${c.id}')"
               class="p-3.5 rounded-xl obsidian-glass hover:border-gold/50 cursor-pointer transition">
            <div class="flex items-center justify-between mb-1">
              <span class="text-xs font-mono text-gold px-1.5 py-0.5 rounded bg-gold/10 border border-gold/30 whitespace-nowrap shrink-0 max-w-[54%] overflow-hidden text-ellipsis">
                ${c.faction || c.genLabel || '人物档案'}
              </span>
              <span class="text-xs font-mono text-slate-400 char-card-mobile-meta text-right">${c.lifespan || c.arc || c.epitaph || ''}</span>
            </div>
            <h4 class="font-serif font-black text-sm text-parchment">${c.name}</h4>
            <div class="text-xs font-cinzel text-gold/70 mb-2">${c.spanish || c.en || ''}</div>
            <div class="text-xs text-slate-300 flex items-center gap-1.5 mb-2">
              <span class="text-gold">${getIcon(symbolKey, 'w-3.5 h-3.5')}</span>
              <span class="truncate">${symbolText || '标志信物'}</span>
            </div>
            <p class="text-xs text-slate-400 line-clamp-2 italic font-serif">“${c.quote || c.signatureQuote || c.bio || ''}”</p>
          </div>
        `;
      }).join('');
    }

    function openCharacterModal(charId) {
      const c = CHARACTERS[charId];
      if (!c) return;

      const modal = document.getElementById('character-modal');
      document.getElementById('modal-char-gen').innerText = c.faction || c.genLabel || '人物阵营';
      document.getElementById('modal-char-lifespan').innerText = c.lifespan || c.arc || c.epitaph || '';
      document.getElementById('modal-char-name').innerText = c.name;
      document.getElementById('modal-char-spanish').innerText = c.spanish || c.en || '';

      const totemRaw = (c.symbol || c.totem || c.totemSymbol || '').trim();
      const symbolEl = document.getElementById('modal-char-symbol');
      if (totemRaw) {
        symbolEl.innerHTML = renderTotemBadge(totemRaw);
        symbolEl.classList.remove('hidden');
      } else {
        symbolEl.innerHTML = '';
        symbolEl.classList.add('hidden');
      }
      
      const quoteBox = document.getElementById('modal-quote-box');
      const quoteEl = document.getElementById('modal-char-quote');
      const quoteStr = (c.quote || c.signatureQuote || '').trim();
      if (quoteStr) {
        quoteEl.innerText = (quoteStr.startsWith('“') && quoteStr.endsWith('”')) ? quoteStr : `“${quoteStr}”`;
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
        const entries = Object.entries(c.relations).filter(([_, relTarget]) => {
          if (Array.isArray(relTarget)) return relTarget.length > 0;
          return Boolean(relTarget);
        });
        if (entries.length > 0) {
          relsContainer.innerHTML = entries.map(([relType, relTarget]) => {
            const targetName = Array.isArray(relTarget)
              ? relTarget.map(tid => CHARACTERS[tid]?.name || tid).join(', ')
              : (CHARACTERS[relTarget]?.name || relTarget);
            const relLabel = getRelationLabel(relType);
            return `
              <div class="p-2 rounded bg-white/5 border border-white/5 flex items-center justify-between">
                <span class="flex items-center gap-1.5 text-slate-400">${getIcon(getRelationIcon(relType), 'w-3.5 h-3.5')} ${relLabel}</span>
                <span class="text-parchment font-serif font-medium truncate max-w-[180px]">${targetName}</span>
              </div>
            `;
          }).join('');
        } else {
          relsContainer.innerHTML = '<span class="text-slate-500 col-span-2">无特殊关联记载</span>';
        }
      } else {
        relsContainer.innerHTML = '<span class="text-slate-500 col-span-2">无特殊关联记载</span>';
      }

      const genealogyBtn = document.getElementById('modal-btn-genealogy');
      if (genealogyBtn) {
        const storyDataObj = (typeof STORY_DATA !== 'undefined' && STORY_DATA) ? STORY_DATA : (window.__STORY_DATA__ || {});
        const hasGenealogy = Boolean(storyDataObj.genealogyWorkbench || storyDataObj.genealogy);
        if (hasGenealogy) {
          const storyId = storyDataObj.id || 'story';
          const baseUrl = storyDataObj.genealogyWorkbench || `./${storyId}_genealogy.html`;
          genealogyBtn.href = `${baseUrl}?focus=${encodeURIComponent(charId)}`;
          genealogyBtn.classList.remove('hidden');
        } else {
          genealogyBtn.classList.add('hidden');
        }
      }

      modal.classList.remove('hidden');
    }

    function closeCharacterModal() {
      document.getElementById('character-modal')?.classList.add('hidden');
    }

    // ============================================================================
    // 10. GENEALOGY / RELATIONSHIP WORKBENCH NAVIGATION
    // ============================================================================
    function handleGenealogyClick(event) {
      const storyDataObj = (typeof STORY_DATA !== 'undefined' && STORY_DATA) ? STORY_DATA : (window.__STORY_DATA__ || {});
      const workbenchUrl = storyDataObj.genealogyWorkbench || (storyDataObj.id ? `./${storyDataObj.id}_genealogy.html` : null);
      if (workbenchUrl) {
        window.location.href = workbenchUrl;
        if (event) {
          event.preventDefault();
          event.stopPropagation();
        }
        return false;
      }
      return false;
    }

    // ============================================================================
    // 11. PRESET-DRIVEN ATMOSPHERE (GPU FLUID + ASCENDING PARTICLES)
    // ============================================================================
    function initSceneryEffects() {
      const shaderCanvas = document.getElementById('epic-shader-canvas');
      const particleCanvas = document.getElementById('stardust-canvas');
      if (!particleCanvas) return;

      const preset = getActiveBackgroundPreset();
      if (!Array.isArray(preset.cBase)) return;

      const pCtx = particleCanvas.getContext('2d');
      const gl = shaderCanvas ? shaderCanvas.getContext('webgl') : null;
      let w = window.innerWidth;
      let h = window.innerHeight;

      function rgb01ToCss(color, alpha = 1) {
        const [r, g, b] = color.map(v => Math.round(Math.max(0, Math.min(1, v)) * 255));
        return `rgba(${r}, ${g}, ${b}, ${alpha})`;
      }

      document.body.dataset.backgroundPreset = preset.key;
      document.body.style.backgroundColor = rgb01ToCss(preset.cBase);
      document.body.style.backgroundImage =
        `radial-gradient(circle at 50% 8%, ${rgb01ToCss(preset.cHigh, 0.16)} 0%, transparent 58%),` +
        `radial-gradient(circle at 82% 75%, ${rgb01ToCss(preset.cMid, 0.12)} 0%, transparent 52%)`;

      function resizeCanvases() {
        w = window.innerWidth;
        h = window.innerHeight;
        particleCanvas.width = w;
        particleCanvas.height = h;
        if (shaderCanvas) {
          shaderCanvas.width = w;
          shaderCanvas.height = h;
          if (gl) gl.viewport(0, 0, w, h);
        }
      }
      window.addEventListener('resize', resizeCanvases);
      resizeCanvases();

      let mouseX = w * 0.5, mouseY = h * 0.5;
      let targetMouseX = w * 0.5, targetMouseY = h * 0.5;
      window.addEventListener('mousemove', (e) => {
        targetMouseX = e.clientX;
        targetMouseY = e.clientY;
      });

      let program = null, posBuffer = null;
      if (gl) {
        const vertexShader = gl.createShader(gl.VERTEX_SHADER);
        gl.shaderSource(vertexShader, `
          attribute vec2 a_pos;
          void main() { gl_Position = vec4(a_pos, 0.0, 1.0); }
        `);
        gl.compileShader(vertexShader);

        const fragmentShader = gl.createShader(gl.FRAGMENT_SHADER);
        gl.shaderSource(fragmentShader, `
          precision highp float;
          uniform vec2 u_res;
          uniform vec2 u_mouse;
          uniform float u_time;
          uniform vec3 u_c_base;
          uniform vec3 u_c_mid;
          uniform vec3 u_c_high;
          uniform vec3 u_c_haze;

          float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453123); }
          float noise(vec2 p) {
            vec2 i = floor(p);
            vec2 f = fract(p);
            f = f * f * (3.0 - 2.0 * f);
            return mix(
              mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x),
              mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x),
              f.y
            );
          }
          float fbm(vec2 p) {
            float v = 0.0;
            float a = 0.5;
            for (int i = 0; i < 4; i++) {
              v += a * noise(p);
              p *= 2.04;
              a *= 0.5;
            }
            return v;
          }

          void main() {
            vec2 st = gl_FragCoord.xy / u_res.xy;
            st.x *= u_res.x / u_res.y;

            vec2 m = u_mouse;
            m.x *= u_res.x / u_res.y;
            float mouseAttract = smoothstep(0.55, 0.0, length(st - m));

            vec2 q = vec2(fbm(st + 0.04 * u_time), fbm(st + vec2(1.0)));
            vec2 r = vec2(
              fbm(st + q + vec2(1.7, 9.2) + 0.06 * u_time + mouseAttract * 0.12),
              fbm(st + q + vec2(8.3, 2.8) + 0.04 * u_time)
            );
            float f = fbm(st + r);
            float f2 = f * f;

            vec3 col = u_c_base;
            col += u_c_mid * clamp(f2 * 1.35, 0.0, 1.0);
            col += u_c_high * clamp(length(q) * 0.75, 0.0, 1.0) * (r.x * r.x) * 1.2;
            col += u_c_haze * clamp(r.y * 0.8, 0.0, 1.0) * 0.35;
            col = pow(col, vec3(1.15));

            gl_FragColor = vec4(col, 1.0);
          }
        `);
        gl.compileShader(fragmentShader);

        if (gl.getShaderParameter(fragmentShader, gl.COMPILE_STATUS)) {
          program = gl.createProgram();
          gl.attachShader(program, vertexShader);
          gl.attachShader(program, fragmentShader);
          gl.linkProgram(program);
          if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
            console.error("Background shader link failed", gl.getProgramInfoLog(program));
            program = null;
          }
        } else {
          console.error("Background shader compile failed", gl.getShaderInfoLog(fragmentShader));
        }

        posBuffer = gl.createBuffer();
        gl.bindBuffer(gl.ARRAY_BUFFER, posBuffer);
        gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([
          -1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1, 1
        ]), gl.STATIC_DRAW);
      }

      const particles = [];
      const particleCount = 150;
      const [minSpeed, maxSpeed] = preset.particleSpeed || [0.35, 1.2];
      for (let i = 0; i < particleCount; i++) {
        particles.push({
          x: Math.random() * w,
          y: Math.random() * h,
          speedY: -(Math.random() * (maxSpeed - minSpeed) + minSpeed),
          speedX: (Math.random() - 0.5) * 0.35,
          size: Math.random() * 3.2 + 1.2,
          alpha: Math.random() * 0.8 + 0.2,
          rotation: Math.random() * Math.PI * 2,
          rotSpeed: (Math.random() - 0.5) * 0.04,
          oscillationFreq: Math.random() * 0.02 + 0.01,
          life: Math.random(),
          maxLife: Math.random() * 0.006 + 0.0025,
          isPetal: i % 3 === 0
        });
      }

      let currBase = [...preset.cBase];
      let currMid = [...preset.cMid];
      let currHigh = [...preset.cHigh];
      let currHaze = [...preset.cHaze];
      const startTime = performance.now();

      function drawParticle(p, alpha, index) {
        pCtx.save();
        pCtx.translate(p.x, p.y);
        pCtx.rotate(p.rotation);

        if (preset.particle === 'stardust') {
          const glow = pCtx.createRadialGradient(0, 0, 0, 0, 0, p.size * 2.8);
          glow.addColorStop(0, `rgba(224, 242, 254, ${alpha})`);
          glow.addColorStop(0.4, `rgba(56, 189, 248, ${alpha * 0.5})`);
          glow.addColorStop(1, 'transparent');
          pCtx.fillStyle = glow;
          pCtx.beginPath();
          pCtx.arc(0, 0, p.size * 2.8, 0, Math.PI * 2);
          pCtx.fill();

          if (p.size > 2.6 && alpha > 0.5) {
            pCtx.strokeStyle = `rgba(167, 139, 250, ${alpha * 0.4})`;
            pCtx.lineWidth = 0.8;
            pCtx.beginPath();
            pCtx.moveTo(-p.size * 3.5, 0);
            pCtx.lineTo(p.size * 3.5, 0);
            pCtx.moveTo(0, -p.size * 3.5);
            pCtx.lineTo(0, p.size * 3.5);
            pCtx.stroke();
          }
        } else if (preset.particle === 'snow') {
          pCtx.fillStyle = p.isPetal
            ? `rgba(248, 250, 252, ${alpha * 0.8})`
            : `rgba(251, 191, 36, ${alpha * 0.5})`;
          pCtx.beginPath();
          pCtx.arc(0, 0, p.size * 1.4, 0, Math.PI * 2);
          pCtx.fill();
        } else if (preset.particle === 'vapor') {
          const glow = pCtx.createRadialGradient(0, 0, 0, 0, 0, p.size * 2.6);
          glow.addColorStop(0, `rgba(243, 232, 255, ${alpha})`);
          glow.addColorStop(0.5, `rgba(129, 140, 248, ${alpha * 0.45})`);
          glow.addColorStop(1, 'transparent');
          pCtx.fillStyle = glow;
          pCtx.beginPath();
          pCtx.arc(0, 0, p.size * 2.6, 0, Math.PI * 2);
          pCtx.fill();
        } else {
          pCtx.fillStyle = index % 2 === 0
            ? `rgba(245, 158, 11, ${alpha * 0.75})`
            : `rgba(244, 63, 94, ${alpha * 0.5})`;
          pCtx.beginPath();
          pCtx.arc(0, 0, p.size * 1.5, 0, Math.PI * 2);
          pCtx.fill();
        }

        pCtx.restore();
      }

      function drawLoop(now) {
        requestAnimationFrame(drawLoop);
        const t = (now - startTime) / 1000;

        mouseX += (targetMouseX - mouseX) * 0.06;
        mouseY += (targetMouseY - mouseY) * 0.06;

        for (let i = 0; i < 3; i++) {
          currBase[i] += (preset.cBase[i] - currBase[i]) * 0.05;
          currMid[i] += (preset.cMid[i] - currMid[i]) * 0.05;
          currHigh[i] += (preset.cHigh[i] - currHigh[i]) * 0.05;
          currHaze[i] += (preset.cHaze[i] - currHaze[i]) * 0.05;
        }

        if (gl && program) {
          gl.useProgram(program);
          gl.uniform2f(gl.getUniformLocation(program, "u_res"), w, h);
          gl.uniform2f(gl.getUniformLocation(program, "u_mouse"), mouseX, h - mouseY);
          gl.uniform1f(gl.getUniformLocation(program, "u_time"), t * 0.28);
          gl.uniform3f(gl.getUniformLocation(program, "u_c_base"), currBase[0], currBase[1], currBase[2]);
          gl.uniform3f(gl.getUniformLocation(program, "u_c_mid"), currMid[0], currMid[1], currMid[2]);
          gl.uniform3f(gl.getUniformLocation(program, "u_c_high"), currHigh[0], currHigh[1], currHigh[2]);
          gl.uniform3f(gl.getUniformLocation(program, "u_c_haze"), currHaze[0], currHaze[1], currHaze[2]);

          const posLoc = gl.getAttribLocation(program, "a_pos");
          gl.enableVertexAttribArray(posLoc);
          gl.bindBuffer(gl.ARRAY_BUFFER, posBuffer);
          gl.vertexAttribPointer(posLoc, 2, gl.FLOAT, false, 0, 0);
          gl.drawArrays(gl.TRIANGLES, 0, 6);
        }

        pCtx.clearRect(0, 0, w, h);
        pCtx.save();
        pCtx.globalCompositeOperation = 'screen';

        particles.forEach((p, index) => {
          p.y += p.speedY;
          p.x += p.speedX + Math.sin(t * 1.5 + p.y * p.oscillationFreq) * 0.7;
          p.rotation += p.rotSpeed;
          p.life += p.maxLife;

          if (p.y < -30 || p.life > 1.0) {
            p.y = h + Math.random() * 25;
            p.x = Math.random() * w;
            p.life = 0;
          }
          if (p.x < -30) p.x = w + 20;
          if (p.x > w + 30) p.x = -20;

          const dx = mouseX - p.x;
          const dy = mouseY - p.y;
          const dist = Math.sqrt(dx * dx + dy * dy);
          if (dist > 0.001 && dist < 180) {
            p.x -= (dx / dist) * 1.4;
            p.y -= 1.2;
          }

          const alpha = Math.sin(p.life * Math.PI) * p.alpha;
          if (alpha > 0) drawParticle(p, alpha, index);
        });

        pCtx.restore();
      }

      requestAnimationFrame(drawLoop);
    }

    // ============================================================================
    // 12. ERA OBSERVER & LIVE CHAPTER SYNC
    // ============================================================================
    function initEraMasterCardObserver(sortedNodes) {
      const viewport = document.getElementById('storyline-viewport');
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
        <div class="text-xs font-cinzel font-bold text-gold/80 tracking-[0.2em] px-2 py-1 uppercase border-b border-white/5 flex items-center justify-between mb-0.5">
          <span>章节目录</span>
          <span class="text-xs font-mono text-slate-500">INDEX</span>
        </div>
        <div class="flex flex-col gap-1 max-h-56 overflow-y-auto no-scrollbar">
        ` + eras.map((era, idx) => `
          <div class="chapter-nav-item ${idx === 0 ? 'active' : ''}" onclick="scrollToEra(${era.id})" title="${era.name}">
            <span class="text-xs font-cinzel text-gold font-bold">${era.roman} · ${era.sub || ''}</span>
            <span class="text-xs font-serif text-slate-300 truncate">${era.name}</span>
          </div>
        `).join('') + `
        </div>`;
    }

    function scrollToEra(eraId) {
      const sortedNodes = getSortedNodes();
      const eras = getNormalizedEras(sortedNodes);
      const era = eras.find(e => e.id === eraId);
      if (!era) return;
      closeMobileRailIfOpen();
      const targetY = getRowY(era.startRow) - 100;
      document.getElementById('storyline-viewport')?.scrollTo({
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
      if (charId && isMobileLayout()) closeMobileRailIfOpen();
      updateActiveVisuals();
    }

    function toggleChronology() {
      state.chronology = (state.chronology === 'fabula') ? 'syuzhet' : 'fabula';
      const label = document.getElementById('chrono-label');
      if (label) label.innerText = (state.chronology === 'fabula') ? '物理时序' : '叙事时序';
      const mobileLabel = document.getElementById('mobile-chrono-label');
      if (mobileLabel) mobileLabel.innerText = (state.chronology === 'fabula') ? '物理时序' : '叙事时序';
      renderAll();
    }

    function changeZoom(delta) {
      const { min, max } = getZoomRange();
      state.zoomLevel = Math.max(min, Math.min(max, state.zoomLevel + delta));
      applyZoom();
    }

    function resetZoom() {
      state.zoomLevel = isMobileLayout() ? 0.8 : 1.0;
      applyZoom();
    }

    function isMobileLayout() {
      const viewport = document.getElementById('storyline-viewport');
      const w = (viewport && viewport.clientWidth > 0) ? viewport.clientWidth : window.innerWidth;
      return w < 768;
    }

    function getZoomRange() {
      return isMobileLayout() ? { min: 0.5, max: 2.0 } : { min: 0.6, max: 1.6 };
    }

    function applyZoom() {
      const stage = document.getElementById('storyline-stage');
      const label = document.getElementById('zoom-label');
      if (!stage || !label) return;
      stage.style.transform = `scale(${state.zoomLevel})`;
      label.innerText = `${Math.round(state.zoomLevel * 100)}%`;
      const sortedNodes = getSortedNodes();
      renderLeftVerticalRuler(sortedNodes);
      syncTrackHeadersPosition();
    }

    // Zoom centered on a viewport point: keeps the visual anchor stable by
    // compensating scroll offsets after the scale transform is applied.
    function applyZoomAnchored(vpX, vpY) {
      const viewport = document.getElementById('storyline-viewport');
      const stage = document.getElementById('storyline-stage');
      if (!viewport || !stage) { applyZoom(); return; }
      const oldZ = state.zoomLevel;
      const originX = parseFloat((stage.style.transformOrigin || '0').split('px')[0]) || 0;
      const contentX = (viewport.scrollLeft + vpX - originX) / oldZ;
      const contentY = (viewport.scrollTop + vpY) / oldZ;
      return { contentX, contentY, originX, vpX, vpY };
    }

    function setZoomAnchored(newZ, anchor) {
      const viewport = document.getElementById('storyline-viewport');
      if (!viewport) return;
      const { min, max } = getZoomRange();
      state.zoomLevel = Math.max(min, Math.min(max, newZ));
      applyZoom();
      const z = state.zoomLevel;
      const rect = viewport.getBoundingClientRect();
      viewport.scrollLeft = anchor.contentX * z + anchor.originX - anchor.vpX;
      viewport.scrollTop = anchor.contentY * z - anchor.vpY;
    }

    function mountStaticIcons() {
      const setIcon = (id, iconName) => {
        const el = document.getElementById(id);
        if (el && SVG_ICONS[iconName]) el.innerHTML = SVG_ICONS[iconName];
      };
      setIcon('icon-chrono-btn', 'chrono');
      setIcon('icon-users-btn', 'users');
      setIcon('icon-tree-btn', 'tree');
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

      setIcon('icon-traj-card-flame', 'trajectory');
      setIcon('icon-companion-btn', 'companion');
      setIcon('icon-dossier-btn', 'dossier');
      setIcon('icon-analytics-btn', 'analytics');
      setIcon('icon-side-tab-companion', 'companion');
      setIcon('icon-side-tab-dossier', 'dossier');
      setIcon('icon-side-tab-character', 'users');
      setIcon('icon-mode-prose', 'book');
      setIcon('icon-mode-beat', 'search');
      setIcon('icon-tab-dim1', 'tree-chestnut');
      setIcon('icon-tab-dim2', 'layers');
      setIcon('icon-tab-dim3', 'compass');
      setIcon('icon-tab-dim4', 'users');
      setIcon('icon-tab-dim5', 'map-pin');
      setIcon('icon-right-sidebar-close', 'close');
      setIcon('icon-shield-btn', 'shield');
      setIcon('icon-analytics-title', 'analytics');
      setIcon('icon-analytics-close', 'close');
    }

    function initStoryMetadata() {
      const title = STORY_DATA.title || '多轨交叉故事线';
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
        'git-polyphony': '复调群像分流拓扑',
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

      initGenealogyEntrance();
    }

    function initGenealogyEntrance() {
      const btn = document.getElementById('btn-genealogy');
      if (!btn) return;
      const storyDataObj = (typeof STORY_DATA !== 'undefined' && STORY_DATA) ? STORY_DATA : (window.__STORY_DATA__ || {});
      const hasGenealogy = Boolean(storyDataObj.genealogyWorkbench || storyDataObj.genealogy);
      if (!hasGenealogy) {
        btn.classList.add('hidden');
        return;
      }
      btn.classList.remove('hidden');
      const genealogyNs = (typeof storyDataObj.genealogy === 'object' && storyDataObj.genealogy) ? storyDataObj.genealogy : {};
      const uiLabels = genealogyNs.uiLabels || {};
      const isNetwork = genealogyNs.mode === 'network';
      
      const labelEl = document.getElementById('btn-genealogy-label') || btn.querySelector('.font-serif');
      if (labelEl) {
        labelEl.innerText = uiLabels.navLabel || (isNetwork ? '关系图谱' : '关系谱系');
      }
      btn.title = uiLabels.entryTitle || (isNetwork ? '打开人物关系图谱全景工作台' : '打开人物关系谱系全景工作台');

      const workbenchUrl = storyDataObj.genealogyWorkbench || (storyDataObj.id ? `./${storyDataObj.id}_genealogy.html` : null);
      if (workbenchUrl) {
        btn.href = workbenchUrl;
      }
    }

    function renderAll() {
      updateDynamicTrackCoordinates();
      const sortedNodes = getSortedNodes();
      const { stageWidth, stageHeight } = getDimensions(sortedNodes);

      const stage = document.getElementById('storyline-stage');
      const svg = document.getElementById('storyline-svg');
      if (stage) {
        stage.style.width = `${stageWidth}px`;
        stage.style.minHeight = `${stageHeight}px`;
        stage.style.marginLeft = '0px';
      }
      if (svg) {
        svg.style.minWidth = `${stageWidth}px`;
        svg.style.minHeight = `${stageHeight}px`;
      }

      renderTopTrackHeaders();
      renderSVGTracksAndGuides(sortedNodes);
      renderStorylineNodes(sortedNodes);
      renderLeftVerticalRuler(sortedNodes);
      initChapterQuickNav(sortedNodes);
      updateActiveVisuals(sortedNodes);
      syncTrackHeadersPosition();
      applyZoom();
    }

    // ============================================================================
    // MOBILE RAIL SHEET & TOUCH PINCH-ZOOM
    // ============================================================================
    function toggleMobileRail(forceOpen) {
      const rail = document.getElementById('left-control-rail');
      if (!rail) return;
      if (typeof forceOpen === 'boolean') {
        rail.classList.toggle('mobile-open', forceOpen);
      } else {
        rail.classList.toggle('mobile-open');
      }
    }

    function closeMobileRailIfOpen() {
      if (!isMobileLayout()) return;
      toggleMobileRail(false);
    }

    let pendingPinchZoom = null;
    let pinchRaf = null;

    // Wire touch gestures: one finger pans (native scroll), two fingers pinch-zoom
    // the storyline stage around the pinch midpoint.
    function initTouchGestures() {
      const viewport = document.getElementById('storyline-viewport');
      if (!viewport) return;

      let pinchStartDist = 0;
      let pinchStartZoom = 1;
      let pinchAnchor = null;

      const getPinchInfo = (touches) => {
        const dx = touches[0].clientX - touches[1].clientX;
        const dy = touches[0].clientY - touches[1].clientY;
        const rect = viewport.getBoundingClientRect();
        return {
          dist: Math.hypot(dx, dy),
          midX: (touches[0].clientX + touches[1].clientX) / 2 - rect.left,
          midY: (touches[0].clientY + touches[1].clientY) / 2 - rect.top
        };
      };

      viewport.addEventListener('touchstart', (e) => {
        if (e.touches.length === 2) {
          const info = getPinchInfo(e.touches);
          pinchStartDist = info.dist;
          pinchStartZoom = state.zoomLevel;
          pinchAnchor = applyZoomAnchored(info.midX, info.midY);
        }
      }, { passive: true });

      viewport.addEventListener('touchmove', (e) => {
        if (e.touches.length === 2 && pinchStartDist > 0 && pinchAnchor) {
          e.preventDefault();
          const info = getPinchInfo(e.touches);
          const scale = info.dist / pinchStartDist;
          pinchAnchor.vpX = info.midX;
          pinchAnchor.vpY = info.midY;
          // rAF-throttle zoom application; the full ruler re-render inside
           // applyZoom is too expensive to run per touchmove event.
          pendingPinchZoom = pinchStartZoom * scale;
          if (!pinchRaf) {
            pinchRaf = requestAnimationFrame(() => {
              pinchRaf = null;
              if (pendingPinchZoom !== null && pinchAnchor) {
                setZoomAnchored(pendingPinchZoom, pinchAnchor);
              }
            });
          }
        }
      }, { passive: false });

      const endPinch = (e) => {
        if (!e.touches || e.touches.length < 2) {
          pinchStartDist = 0;
          pinchAnchor = null;
        }
      };
      viewport.addEventListener('touchend', endPinch, { passive: true });
      viewport.addEventListener('touchcancel', endPinch, { passive: true });

      // Backdrop semantics for the mobile rail sheet: tapping the canvas while
      // the sheet is open closes it instead of triggering canvas interactions.
      viewport.addEventListener('click', (e) => {
        const rail = document.getElementById('left-control-rail');
        if (rail && rail.classList.contains('mobile-open') && isMobileLayout()) {
          toggleMobileRail(false);
          e.stopPropagation();
          e.preventDefault();
        }
      }, true);

      // Double-tap zoom: toggles between the fit-level and a reading-level zoom,
      // anchored on the tapped point. Suppressed when the tap hits a node.
      let lastTapTime = 0;
      let lastTapX = 0;
      let lastTapY = 0;
      viewport.addEventListener('touchend', (e) => {
        if (!isMobileLayout()) return;
        if (e.touches.length > 0) return;
        const t = e.changedTouches[0];
        if (!t) return;
        const now = Date.now();
        const rect = viewport.getBoundingClientRect();
        const hitNode = document.elementFromPoint(t.clientX, t.clientY)?.closest?.('[id^="node-el-"]');
        if (!hitNode && now - lastTapTime < 320 && Math.hypot(t.clientX - lastTapX, t.clientY - lastTapY) < 40) {
          lastTapTime = 0;
          const anchor = applyZoomAnchored(t.clientX - rect.left, t.clientY - rect.top);
          if (anchor) {
            const target = state.zoomLevel < 1.15 ? 1.4 : 0.8;
            setZoomAnchored(target, anchor);
          }
        } else {
          lastTapTime = now;
          lastTapX = t.clientX;
          lastTapY = t.clientY;
        }
      }, { passive: true });
    }

    // Bottom-sheet swipe-to-dismiss: vertical drag on the sheet handle area
    // translates the sheet, releasing past a threshold closes it.
    function initSheetSwipeDismiss() {
      const popover = document.getElementById('node-popover');
      const handle = document.getElementById('sheet-drag-handle');
      if (!popover || !handle) return;
      let startY = 0;
      let dy = 0;
      let dragging = false;

      handle.addEventListener('touchstart', (e) => {
        if (!isMobileLayout()) return;
        dragging = true;
        dy = 0;
        startY = e.touches[0].clientY;
        popover.style.transition = 'none';
      }, { passive: true });

      handle.addEventListener('touchmove', (e) => {
        if (!dragging) return;
        dy = Math.max(0, e.touches[0].clientY - startY);
        popover.style.transform = `translateY(${dy}px)`;
        if (dy > 10) e.preventDefault();
      }, { passive: false });

      const endDrag = () => {
        if (!dragging) return;
        dragging = false;
        popover.style.transition = '';
        if (dy > 70) {
          popover.style.transform = '';
          unpinNodePopover();
        } else {
          popover.style.transform = '';
        }
        dy = 0;
      };
      handle.addEventListener('touchend', endDrag, { passive: true });
      handle.addEventListener('touchcancel', endDrag, { passive: true });
    }

    // First paint on phones: fit-friendly zoom and scroll the first track column
    // into view instead of leaving it hidden in the desktop-oriented left padding.
    function initMobileInitialView() {
      if (!isMobileLayout()) return;
      if (!state._mobileInitApplied) {
        state._mobileInitApplied = true;
        state.zoomLevel = 0.8;
        applyZoom();
      }
      const viewport = document.getElementById('storyline-viewport');
      if (!viewport) return;
      const { startTrackX, rulerWidth } = getResponsiveLayout();
      const z = state.zoomLevel;
      const targetLeft = Math.max(0, startTrackX * z - rulerWidth - 24);
      viewport.scrollLeft = targetLeft;
      syncLeftRulerPosition();
    }

    // ============================================================================
    // 13. INITIALIZATION SEQUENCE
    // ============================================================================
    window.addEventListener('DOMContentLoaded', () => {
      initStoryMetadata();
      initSpoilerDropdown();
      mountStaticIcons();
      initCharacterRoster();
      renderAll();
      initSceneryEffects();
      initTouchGestures();
      initSheetSwipeDismiss();
      initMobileInitialView();

      const sortedNodes = getSortedNodes();
      initEraMasterCardObserver(sortedNodes);

      // Viewport scroll & window resize synchronization for Header Track Filters and Fixed Ruler
      const viewport = document.getElementById('storyline-viewport');
      if (viewport) {
        viewport.addEventListener('scroll', () => {
          hideNodePopover();
          syncTrackHeadersPosition();
          syncLeftRulerPosition();
        });
      }
      window.addEventListener('resize', () => {
        renderAll();
        if (state.analyticsOpen) {
          renderDramaticAnalytics();
        }
      });

      if (window.ResizeObserver) {
        const vpObserver = new ResizeObserver(() => {
          syncTrackHeadersPosition();
          syncLeftRulerPosition();
        });
        const vp = document.getElementById('storyline-viewport');
        if (vp) vpObserver.observe(vp);
      }
    });
  </script>
</body>
</html>
'''

def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEMPLATE_HTML)
    print(f"Successfully built {OUT_PATH} ({len(TEMPLATE_HTML)} chars)")

if __name__ == "__main__":
    main()
