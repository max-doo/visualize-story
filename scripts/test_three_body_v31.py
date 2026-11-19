#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Visual Regression & Interactive Feature Test for Three-Body SOP V3.1 Application.
Uses exact selectors verified in visual_test.py.
"""

import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

def test_three_body_v31():
    out_dir = Path("visual_reports/three_body_v31")
    out_dir.mkdir(parents=True, exist_ok=True)

    html_path = Path("test_outputs/three_body/storyline.html").resolve()
    print(f"Opening {html_path}...")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()

        console_errors = []
        page.on("console", lambda msg: console_errors.append(f"[{msg.type}] {msg.text}") if msg.type == "error" else None)
        page.on("pageerror", lambda exc: console_errors.append(f"[pageerror] {exc}"))

        page.goto(f"file:///{html_path}")
        page.wait_for_timeout(1500)

        # 1. Main Canvas Initial View
        page.screenshot(path=str(out_dir / "01_three_body_canvas_initial.png"))
        print("Captured 01_three_body_canvas_initial.png")

        # 2. Open Chapter Companion Drawer (LOD 3 - Prose mode)
        print("Opening Chapter Companion drawer...")
        page.click("#btn-chapter-companion")
        page.wait_for_timeout(600)
        page.screenshot(path=str(out_dir / "02_companion_lod3_prose.png"))
        print("Captured 02_companion_lod3_prose.png")

        # 3. Switch to Structure Beat mode in Companion
        print("Switching to Beat mode in Companion...")
        page.click("#mode-btn-beat")
        page.wait_for_timeout(500)
        page.screenshot(path=str(out_dir / "03_companion_lod3_beat.png"))
        print("Captured 03_companion_lod3_beat.png")

        # 4. Switch to LOD 1 (全书宏观)
        print("Switching to LOD 1...")
        page.click("#lod-btn-1")
        page.wait_for_timeout(500)
        page.screenshot(path=str(out_dir / "04_companion_lod1.png"))
        print("Captured 04_companion_lod1.png")

        # 5. Switch to LOD 2 (分卷篇章)
        print("Switching to LOD 2...")
        page.click("#lod-btn-2")
        page.wait_for_timeout(500)
        page.screenshot(path=str(out_dir / "05_companion_lod2.png"))
        print("Captured 05_companion_lod2.png")

        # Close companion
        page.evaluate("toggleChapterCompanion()")
        page.wait_for_timeout(300)

        # 6. Open DIMENSION-5 Whole-Book Dossier
        print("Opening DIMENSION-5 Whole-Book Dossier...")
        page.click("#btn-book-dossier")
        page.wait_for_timeout(600)
        page.screenshot(path=str(out_dir / "06_dossier_dim2_controlling_idea.png"))
        print("Captured 06_dossier_dim2_controlling_idea.png")

        # Tab Dim 1: Context & Genesis
        page.click("#tab-btn-dim1")
        page.wait_for_timeout(400)
        page.screenshot(path=str(out_dir / "07_dossier_dim1_genesis.png"))
        print("Captured 07_dossier_dim1_genesis.png")

        # Tab Dim 3: Poetics & Totems
        page.click("#tab-btn-dim3")
        page.wait_for_timeout(400)
        page.screenshot(path=str(out_dir / "08_dossier_dim3_poetics.png"))
        print("Captured 08_dossier_dim3_poetics.png")

        # Tab Dim 4: Character Constellation
        page.click("#tab-btn-dim4")
        page.wait_for_timeout(400)
        page.screenshot(path=str(out_dir / "09_dossier_dim4_characters.png"))
        print("Captured 09_dossier_dim4_characters.png")

        # Tab Dim 5: Refiguration & Guide
        page.click("#tab-btn-dim5")
        page.wait_for_timeout(400)
        page.screenshot(path=str(out_dir / "10_dossier_dim5_guide.png"))
        print("Captured 10_dossier_dim5_guide.png")

        # Close dossier
        page.evaluate("closeBookDossierModal()")
        page.wait_for_timeout(300)

        # 7. Open Dramatic Analytics Dashboard
        print("Toggling Dramatic Analytics Dashboard...")
        page.click("#btn-dramatic-analytics")
        page.wait_for_timeout(700)
        page.screenshot(path=str(out_dir / "11_dramatic_analytics_waveform.png"))
        print("Captured 11_dramatic_analytics_waveform.png")

        # Hover on a circle to show tooltip
        circles = page.locator("#analytics-svg circle")
        circle_count = circles.count()
        print(f"Dramatic Analytics circles count: {circle_count}")
        assert circle_count == 16, f"Expected 16 chapters in analytics waveform, found {circle_count}"

        # Hover on point 10 (Ch 10: 咒语应验与雪地执剑)
        circles.nth(9).hover()
        page.wait_for_timeout(400)
        tooltip_text = page.locator("#analytics-tooltip").inner_text()
        print(f"Tooltip text: '{tooltip_text.strip()}'")
        page.screenshot(path=str(out_dir / "12_analytics_point_hover_ch10.png"))
        print("Captured 12_analytics_point_hover_ch10.png")

        # Close analytics
        page.click("#btn-dramatic-analytics")
        page.wait_for_timeout(300)

        # 8. Test Bidirectional Jump from Popover & Node to Companion
        print("Testing Popover & Node Click -> Companion jump...")
        first_node = page.locator(".node-card-pill").first
        first_node.hover()
        page.wait_for_timeout(500)
        page.screenshot(path=str(out_dir / "13_node_popover_with_chapter_jump.png"))
        print("Captured 13_node_popover_with_chapter_jump.png")

        # Click the node to directly open sidebar and focus companion card
        first_node.click()
        page.wait_for_timeout(800)
        page.screenshot(path=str(out_dir / "14_jumped_to_companion_drawer.png"))
        print("Captured 14_jumped_to_companion_drawer.png")

        # Close companion
        page.evaluate("toggleChapterCompanion()")
        page.wait_for_timeout(300)

        # 9. Test Spoiler Masking at Chapter 6
        print("Testing Spoiler Masking at Chapter 6...")
        page.select_option("#spoiler-select", "6")
        page.wait_for_timeout(600)
        page.screenshot(path=str(out_dir / "15_spoiler_masked_canvas_ch06.png"))
        print("Captured 15_spoiler_masked_canvas_ch06.png")

        page.click("#btn-chapter-companion")
        page.wait_for_timeout(500)
        page.screenshot(path=str(out_dir / "16_spoiler_masked_companion.png"))
        print("Captured 16_spoiler_masked_companion.png")

        browser.close()

        print("\nAll interactive tests completed!")
        if console_errors:
            print(f"⚠️ Console errors ({len(console_errors)}):")
            for err in console_errors:
                print(f"  {err}")
        else:
            print("🎉 Zero console errors! 100% clean runtime execution.")

if __name__ == "__main__":
    test_three_body_v31()
