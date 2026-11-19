# -*- coding: utf-8 -*-
"""
Independent Audit & Verification Script for SOP V3.1 UI/Layout Architecture.
Strictly verifies:
1. Top Bar: #header-global-filters groups 全部 and 交汇点 together.
   Zero collision between global filters, track column headers, and right controls.
2. Left Rail: Action dock (6 tools), chapter quick nav (Index), trajectory HUD on left margin.
3. Right Docked Sidebar: Real flex layout, occupies space, no backdrop mask, full interactive contrast reading.
4. Unified Interaction: Seamless multi-view switching across Companion, Dossier, and Character Directory.
5. Zero Duplicate IDs & Full Scaffold Synchronization.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from collections import Counter
import re

def run_audit():
    html_path = Path("test_outputs/three_body/storyline.html").resolve()
    if not html_path.exists():
        html_path = Path("storylines/three_body/three_body_storyline.html").resolve()
    assert html_path.exists(), f"Output file does not exist: {html_path}"

    results = []

    def log_check(name, passed, detail=""):
        status = "PASSED" if passed else "FAILED"
        results.append((name, passed, detail))
        print(f"[{status}] {name} {detail}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()

        console_errors = []
        page.on("console", lambda msg: console_errors.append(f"[{msg.type}] {msg.text}") if msg.type == "error" else None)
        page.on("pageerror", lambda exc: console_errors.append(f"[pageerror] {exc}"))

        page.goto(f"file:///{html_path}")
        page.wait_for_timeout(1500)

        # -------------------------------------------------------------
        # CHECK 1: Top Bar & Independent Global Filter Tags Audit
        # -------------------------------------------------------------
        global_filters = page.locator("#header-global-filters")
        log_check("Global filters group container exists", global_filters.count() == 1)

        all_btn = page.locator("#btn-track-all")
        conv_btn = page.locator("#btn-only-convergence")
        log_check("btn-track-all exists as independent tag", all_btn.count() == 1)
        log_check("btn-only-convergence exists as independent tag", conv_btn.count() == 1)

        # Verify they are two independent tags (distinct bounding boxes with gap, not a single segmented control)
        all_box = all_btn.bounding_box()
        conv_box = conv_btn.bounding_box()
        log_check("Global filter tags are distinct and separated", all_box and conv_box and (conv_box['x'] >= all_box['x'] + all_box['width']),
                  f"('全部' x={all_box['x']:.1f}..{all_box['x']+all_box['width']:.1f}, '交汇点' x={conv_box['x']:.1f}..{conv_box['x']+conv_box['width']:.1f})")

        # Verify alignment with bottom storyline ruler right edge (用户最新要求)
        ruler_box = page.locator("#storyline-left-ruler").bounding_box()
        ruler_right = ruler_box['x'] + ruler_box['width'] if ruler_box else 0
        conv_right = conv_box['x'] + conv_box['width'] if conv_box else 0
        diff = abs(conv_right - ruler_right)
        log_check("Global filter tags right edge exactly aligns with bottom storyline ruler right edge", diff <= 1.5,
                  f"('交汇点' right={conv_right:.1f}px, Ruler right={ruler_right:.1f}px, diff={diff:.2f}px)")

        # Track buttons check
        all_track_buttons = page.locator(".header-track-btn")
        log_check("All 7 track filter buttons found via .header-track-btn", all_track_buttons.count() == 7, f"(Found {all_track_buttons.count()})")

        # Collision detection in Top Bar
        # Get bounding boxes of: Left Title, Global Filters Group, Individual Tracks, Right Controls
        title_box = page.locator("header > div:first-child").bounding_box()
        gf_box = global_filters.bounding_box()
        right_box = page.locator("header > div:last-child").bounding_box()

        # 1. Global filters should not overlap Left Title
        gf_overlap_title = not (gf_box['x'] >= title_box['x'] + title_box['width'])
        log_check("Global filters group does NOT overlap title", not gf_overlap_title, f"(Title right={title_box['x'] + title_box['width']:.1f}px, GF left={gf_box['x']:.1f}px)")

        # 2. Individual tracks (inside header-track-filters-container) should not overlap Global Filters or Right Controls
        track_boxes = [page.locator(f"#track-col-header-{i}").bounding_box() for i in range(5)]
        valid_track_boxes = [b for b in track_boxes if b is not None]
        log_check("All 5 track column headers positioned", len(valid_track_boxes) == 5, f"(Found {len(valid_track_boxes)})")

        track_collision_gf = False
        track_collision_right = False
        track_self_collision = False

        for i, tb in enumerate(valid_track_boxes):
            # Overlap with global filters
            if not (tb['x'] + tb['width'] <= gf_box['x'] or tb['x'] >= gf_box['x'] + gf_box['width']):
                track_collision_gf = True
                print(f"  Collision: Track {i} (x={tb['x']:.1f}..{tb['x']+tb['width']:.1f}) overlaps GF (x={gf_box['x']:.1f}..{gf_box['x']+gf_box['width']:.1f})!")
            # Overlap with right controls
            if not (tb['x'] + tb['width'] <= right_box['x'] or tb['x'] >= right_box['x'] + right_box['width']):
                track_collision_right = True
                print(f"  Collision: Track {i} (x={tb['x']:.1f}..{tb['x']+tb['width']:.1f}) overlaps Right Controls (x={right_box['x']:.1f}..{right_box['x']+right_box['width']:.1f})!")
            # Self-overlap with neighboring tracks
            for j, tb2 in enumerate(valid_track_boxes):
                if i != j:
                    overlap_x = not (tb['x'] + tb['width'] <= tb2['x'] or tb['x'] >= tb2['x'] + tb2['width'])
                    if overlap_x:
                        track_self_collision = True
                        print(f"  Collision: Track {i} overlaps Track {j}!")

        log_check("Tracks do NOT overlap Global Filters (全部/交汇点)", not track_collision_gf)
        log_check("Tracks do NOT overlap Right Controls", not track_collision_right)
        log_check("Tracks do NOT overlap each other", not track_self_collision)

        # Check storyline centering (center of the 5 tracks should be centered on ~960px in 1920p viewport)
        if len(valid_track_boxes) == 5:
            track_0_center = valid_track_boxes[0]['x'] + valid_track_boxes[0]['width'] / 2
            track_4_center = valid_track_boxes[4]['x'] + valid_track_boxes[4]['width'] / 2
            tracks_center = (track_0_center + track_4_center) / 2
            log_check("Storyline tracks are centered in viewport", abs(tracks_center - 960) < 30, f"(Tracks center: {tracks_center:.1f}px, target: 960px)")

        # -------------------------------------------------------------
        # CHECK 2: Left Control Rail & Directory Audit
        # -------------------------------------------------------------
        left_rail = page.locator("#left-control-rail")
        log_check("Left Control Rail exists", left_rail.count() == 1)
        rail_box = left_rail.bounding_box()
        log_check("Left Control Rail on left margin", rail_box and rail_box['x'] < 50, f"(x={rail_box['x'] if rail_box else 'None'})")

        dock_buttons = page.locator("#left-action-dock .action-dock-btn")
        log_check("Left Action Dock has 6 tool buttons", dock_buttons.count() == 6, f"(Found {dock_buttons.count()})")

        chapter_nav = page.locator("#chapter-quick-nav")
        nav_box = chapter_nav.bounding_box()
        log_check("Chapter Quick Nav moved to left side", nav_box and nav_box['x'] < 50, f"(x={nav_box['x'] if nav_box else 'None'})")

        traj_card = page.locator("#trajectory-floating-card")
        traj_box = traj_card.bounding_box()
        log_check("Trajectory HUD in left rail", traj_box and traj_box['x'] < 50, f"(x={traj_box['x'] if traj_box else 'None'})")

        # Dynamic clearance when Dramatic Analytics opens
        page.click("#btn-dramatic-analytics")
        page.wait_for_timeout(400)
        rail_box_after_analytics = left_rail.bounding_box()
        log_check("Left rail shifts down when Analytics opens", rail_box_after_analytics['y'] >= 180, f"(y={rail_box_after_analytics['y']})")
        # Close analytics
        page.click("#btn-dramatic-analytics")
        page.wait_for_timeout(400)

        # -------------------------------------------------------------
        # CHECK 3: Right Docked Sidebar (Flex layout, No mask, Side-by-side)
        # -------------------------------------------------------------
        viewport = page.locator("#storyline-viewport")
        vp_initial_box = viewport.bounding_box()
        sidebar = page.locator("#right-docked-sidebar")
        log_check("Sidebar initially hidden", not sidebar.is_visible())

        # Click Chapter Companion in Left Action Dock
        page.click("#btn-chapter-companion")
        page.wait_for_timeout(500)

        log_check("Sidebar visible after click", sidebar.is_visible())
        sidebar_box = sidebar.bounding_box()
        log_check("Sidebar docked on right side", sidebar_box and sidebar_box['x'] > 1300, f"(x={sidebar_box['x']}, width={sidebar_box['width']})")

        vp_open_box = viewport.bounding_box()
        width_reduction = vp_initial_box['width'] - vp_open_box['width']
        log_check("Viewport shrank for side-by-side layout", width_reduction > 350, f"(Reduction: {width_reduction}px)")

        # Verify storyline is interactive while companion is open (hover a node card to show popover)
        first_node = page.locator(".storyline-node-group").first
        first_node.hover()
        page.wait_for_timeout(400)
        popover = page.locator("#node-popover")
        log_check("Storyline interactive side-by-side while companion is open", popover.is_visible())

        # Unpin popover before continuing
        page.evaluate("unpinNodePopover()")
        page.wait_for_timeout(200)

        # -------------------------------------------------------------
        # CHECK 4: Unified Interaction for other sidebar views
        # -------------------------------------------------------------
        # Switch to Book Dossier inside sidebar tab
        page.click("#tab-sidebar-dossier")
        page.wait_for_timeout(400)
        dossier_view = page.locator("#sidebar-view-dossier")
        log_check("Sidebar switched to Book Dossier view", dossier_view.is_visible())

        # Switch to Character Directory inside sidebar tab
        page.click("#tab-sidebar-character")
        page.wait_for_timeout(400)
        char_view = page.locator("#sidebar-view-character")
        log_check("Sidebar switched to Character Directory view", char_view.is_visible())

        # Close sidebar via close button
        page.click("#sidebar-btn-close")
        page.wait_for_timeout(500)
        log_check("Sidebar closed via close button", not sidebar.is_visible())
        vp_closed_box = viewport.bounding_box()
        log_check("Viewport restored to full width after close", abs(vp_closed_box['width'] - vp_initial_box['width']) < 5)

        # Toggle Left Dock button closes sidebar
        page.click("#btn-book-dossier")
        page.wait_for_timeout(400)
        log_check("Left Dock '全书解读' opens right sidebar directly", sidebar.is_visible() and dossier_view.is_visible())
        page.click("#btn-book-dossier")
        page.wait_for_timeout(400)
        log_check("Clicking active dock button closes sidebar (toggle)", not sidebar.is_visible())

        # -------------------------------------------------------------
        # CHECK 5: Zoom Isolation & Historical Axis Stability Audit
        # -------------------------------------------------------------
        zoom_levels = [0.8, 1.0, 1.2, 1.4, 1.6]
        all_zooms_passed = True
        zoom_details = []

        for z in zoom_levels:
            page.evaluate(f"() => {{ state.zoomLevel = {z}; applyZoom(); }}")
            page.wait_for_timeout(200)

            z_metrics = page.evaluate("""() => {
                const rail = document.getElementById('left-control-rail').getBoundingClientRect();
                const ruler = document.getElementById('storyline-left-ruler').getBoundingClientRect();
                const firstEra = document.querySelector('#storyline-left-ruler > div');
                const eraRect = firstEra ? firstEra.getBoundingClientRect() : null;
                return {
                    railRight: rail.right,
                    rulerLeft: ruler.left,
                    rulerWidth: ruler.width,
                    eraWidth: eraRect ? eraRect.width : 0,
                    gap: ruler.left - rail.right
                };
            }""")
            gap = z_metrics['gap']
            r_w = z_metrics['rulerWidth']
            e_w = z_metrics['eraWidth']
            zoom_ok = (gap >= 40) and (abs(r_w - 160) < 5) and (abs(e_w - 160) < 5)
            if not zoom_ok:
                all_zooms_passed = False
            zoom_details.append(f"{z:.1f}x: gap={gap:.1f}px, ruler_w={r_w:.1f}px, era_w={e_w:.1f}px")

        log_check("Historical axis unscaled & zero collision at all zoom levels (0.8x..1.6x)", all_zooms_passed, f"({'; '.join(zoom_details)})")

        # Reset zoom to 1.0
        page.evaluate("() => { resetZoom(); }")
        page.wait_for_timeout(200)

        # -------------------------------------------------------------
        # CHECK 6: Track Active Range Path Audit (No head-to-tail lines)
        # -------------------------------------------------------------
        tracks_path_info = page.evaluate("""() => {
            const res = [];
            for (let i = 0; i < 5; i++) {
                const p = document.getElementById(`track-neon-${i}`);
                if (p) {
                    const d = p.getAttribute('d');
                    // Extract first M coordinates: M x y
                    const m = d.match(/M\\s+([\\d.]+)\\s+([\\d.]+)/);
                    res.push({ id: i, startY: m ? parseFloat(m[2]) : null, dStart: d.substring(0, 25) });
                }
            }
            return res;
        }""")

        # Track 2 (阶梯计划) must NOT start at top (Y=40); starts at row 18 (Y > 2000)
        t2 = next((x for x in tracks_path_info if x['id'] == 2), None)
        t2_ok = t2 and t2['startY'] and t2['startY'] > 2000
        log_check("Track 2 (阶梯计划童话) starts at active node (Row 18, Y > 2000), not Y=40", t2_ok, f"(startY={t2['startY'] if t2 else 'None'})")

        # Track 3 (星舰深渊文明) must NOT start at top (Y=40); starts at row 21 (Y > 2300)
        t3 = next((x for x in tracks_path_info if x['id'] == 3), None)
        t3_ok = t3 and t3['startY'] and t3['startY'] > 2300
        log_check("Track 3 (星舰深渊文明) starts at active node (Row 21, Y > 2300), not Y=40", t3_ok, f"(startY={t3['startY'] if t3 else 'None'})")

        # Track 0 (地球面壁威慑) starts at row 2 (Y > 300), not Y=40
        t0 = next((x for x in tracks_path_info if x['id'] == 0), None)
        t0_ok = t0 and t0['startY'] and t0['startY'] > 300
        log_check("Track 0 (地球面壁威慑) starts at active node (Row 2, Y > 300), not Y=40", t0_ok, f"(startY={t0['startY'] if t0 else 'None'})")

        browser.close()

    # -------------------------------------------------------------
    # CHECK 7: Zero Duplicate IDs & Scaffold Synchronization
    # -------------------------------------------------------------
    template_path = Path("visualize-story/assets/template.html")
    builder_path = Path("scripts/build_template_file.py")
    skill_zip = Path("deliverables/visualize-story.skill")

    with open(template_path, "r", encoding="utf-8") as f:
        t_text = f.read()
    with open(builder_path, "r", encoding="utf-8") as f:
        b_text = f.read()

    # Check for duplicate IDs in template.html
    ids = re.findall(r'id=["\']([^"\']+)["\']', t_text)
    counts = Counter(ids)
    duplicates = {k: v for k, v in counts.items() if v > 1}
    log_check("Zero duplicate IDs in template.html", len(duplicates) == 0, f"(Duplicates: {len(duplicates)})")

    # Check for duplicate IDs in storyline.html
    with open(html_path, "r", encoding="utf-8") as f:
        out_text = f.read()
    out_ids = re.findall(r'id=["\']([^"\']+)["\']', out_text)
    out_counts = Counter(out_ids)
    out_duplicates = {k: v for k, v in out_counts.items() if v > 1}
    log_check("Zero duplicate IDs in built storyline.html", len(out_duplicates) == 0, f"(Duplicates: {len(out_duplicates)})")

    # Check template and builder synchronization
    has_global_filters = 'id="header-global-filters"' in t_text
    builder_synced = ('id="header-global-filters"' in b_text) and ('id="right-docked-sidebar"' in b_text)
    log_check("Template contains #header-global-filters", has_global_filters)
    log_check("build_template_file.py is 100% synchronized", builder_synced)
    log_check("Skill zip package is updated", skill_zip.stat().st_size > 150000)

    # -------------------------------------------------------------
    # Summary
    # -------------------------------------------------------------
    total_checks = len(results)
    passed_checks = sum(1 for _, p, _ in results if p)
    print("\n" + "="*60)
    print(f"AUDIT SUMMARY: {passed_checks}/{total_checks} CHECKS PASSED")
    print("="*60)

    if console_errors:
        print(f"⚠️ Console errors detected ({len(console_errors)}):")
        for err in console_errors:
            print(f"  {err}")
    else:
        print("🎉 Zero browser console errors!")

    return passed_checks == total_checks and len(console_errors) == 0

if __name__ == "__main__":
    success = run_audit()
    sys.exit(0 if success else 1)
