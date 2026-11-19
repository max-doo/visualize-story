import os
import sys
from playwright.sync_api import sync_playwright

def run_visual_tests():
    os.makedirs("visual_reports", exist_ok=True)
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()

        console_errors = []
        page.on("console", lambda msg: console_errors.append(f"[{msg.type}] {msg.text}") if msg.type == "error" else None)
        page.on("pageerror", lambda exc: console_errors.append(f"[pageerror] {exc}"))

        # 1. Prototype screenshot
        proto_path = os.path.abspath("百年孤独故事线_典藏流光版.html")
        print(f"Navigating to prototype: {proto_path}")
        page.goto(f"file:///{proto_path}")
        page.wait_for_timeout(1500)
        page.screenshot(path="visual_reports/01_prototype_initial.png")

        # 2. Generated Hundred Years
        hy_path = os.path.abspath("test_outputs/hundred_years/storyline.html")
        print(f"Navigating to hundred_years: {hy_path}")
        page.goto(f"file:///{hy_path}")
        page.wait_for_timeout(1500)
        page.screenshot(path="visual_reports/02_hundred_years_initial.png")

        # 3. Generated Three-Body
        tb_path = os.path.abspath("test_outputs/three_body/storyline.html")
        print(f"Navigating to three_body: {tb_path}")
        page.goto(f"file:///{tb_path}")
        page.wait_for_timeout(1500)
        page.screenshot(path="visual_reports/03_three_body_initial.png")

        # 4. Generated Shawshank
        ss_path = os.path.abspath("test_outputs/shawshank/storyline.html")
        print(f"Navigating to shawshank: {ss_path}")
        page.goto(f"file:///{ss_path}")
        page.wait_for_timeout(1500)
        page.screenshot(path="visual_reports/04_shawshank_initial.png")

        # 5. Generated Long Season
        ls_path = os.path.abspath("test_outputs/long_season/storyline.html")
        print(f"Navigating to long_season: {ls_path}")
        page.goto(f"file:///{ls_path}")
        page.wait_for_timeout(1500)
        page.screenshot(path="visual_reports/05_long_season_initial.png")

        # 6. Test Interactive Features on Three-Body:
        print("Testing interactive features on three_body...")
        page.goto(f"file:///{tb_path}")
        page.wait_for_timeout(1000)

        # 6.1 Test Node Popover click & pin
        print("Clicking first node pill...")
        first_pill = page.locator(".node-card-pill").first
        first_pill.click()
        page.wait_for_timeout(600)
        page.screenshot(path="visual_reports/06_three_body_popover_pinned.png")

        # Unpin popover
        page.locator("#popover-backdrop").click(force=True)
        page.wait_for_timeout(300)

        # 6.2 Test Trajectory Tracing for ye_wenjie
        page.select_option("#char-trajectory-select", "ye_wenjie")
        page.wait_for_timeout(600)
        page.screenshot(path="visual_reports/07_three_body_trajectory_ye_wenjie.png")

        # 6.3 Test Character Drawer
        page.click("button[title='人物全景图鉴']")
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/08_three_body_character_drawer.png")

        # 6.4 Test Character Modal
        page.locator("#drawer-char-list > div").first.click()
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/09_three_body_character_modal.png")
        page.evaluate("closeCharacterModal()")
        page.wait_for_timeout(300)

        # Close drawer
        page.evaluate("toggleCharacterDrawer()")
        page.wait_for_timeout(300)

        # 6.5 Test Relationship / Genealogy Modal
        page.click("button[title='世系谱系与人物关系全景图']")
        page.wait_for_timeout(600)
        page.screenshot(path="visual_reports/10_three_body_relationship_modal.png")
        page.evaluate("closeGenealogyModal()")
        page.wait_for_timeout(300)

        # 6.6 Test Thematic Analysis Modal
        page.click("button[title='深度辨析与叙事脉络']")
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/11_three_body_thematic_modal.png")
        page.evaluate("closeHomonymModal()")
        page.wait_for_timeout(300)

        # 6.7 Test Dual-Chronology Toggle
        page.click("#btn-chrono-toggle")
        page.wait_for_timeout(600)
        page.screenshot(path="visual_reports/12_three_body_syuzhet_chronology.png")

        # 7. Test SOP V3.1 Tri-Modal Features on Shawshank:
        print("Testing SOP V3.1 Tri-Modal features on shawshank...")
        page.goto(f"file:///{ss_path}")
        page.wait_for_timeout(1000)

        # 7.1 Test Chapter Companion Drawer (LOD 3 - Prose Mode)
        print("Opening Chapter Companion drawer...")
        page.click("#btn-chapter-companion")
        page.wait_for_timeout(600)
        page.screenshot(path="visual_reports/13_shawshank_companion_lod3_prose.png")

        # 7.2 Test Companion Beat Schema Mode
        print("Switching to Beat Schema Mode...")
        page.click("#mode-btn-beat")
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/14_shawshank_companion_lod3_beat.png")

        # 7.3 Test Summary LOD 1 (全书宏观)
        print("Switching to Summary LOD 1...")
        page.click("#lod-btn-1")
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/15_shawshank_companion_lod1.png")

        # 7.4 Test Summary LOD 2 (分卷流变)
        print("Switching to Summary LOD 2...")
        page.click("#lod-btn-2")
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/16_shawshank_companion_lod2.png")

        # Close companion
        page.evaluate("toggleChapterCompanion()")
        page.wait_for_timeout(300)

        # 7.5 Test Book Interpretation Dossier Modal (DIMENSION-5)
        print("Opening Book Interpretation Dossier (DIMENSION-5)...")
        page.click("#btn-book-dossier")
        page.wait_for_timeout(600)
        page.screenshot(path="visual_reports/17_shawshank_dossier_dim2.png")

        # Switch to Dim 1
        page.click("#tab-btn-dim1")
        page.wait_for_timeout(400)
        page.screenshot(path="visual_reports/18_shawshank_dossier_dim1.png")

        # Switch to Dim 3
        page.click("#tab-btn-dim3")
        page.wait_for_timeout(400)
        page.screenshot(path="visual_reports/19_shawshank_dossier_dim3.png")

        # Close dossier
        page.evaluate("closeBookDossierModal()")
        page.wait_for_timeout(300)

        # 7.6 Test Dramatic Analytics Dashboard
        print("Toggling Dramatic Analytics Dashboard...")
        page.click("#btn-dramatic-analytics")
        page.wait_for_timeout(600)
        page.screenshot(path="visual_reports/20_shawshank_dramatic_analytics.png")

        # 7.6.1 Test Tooltip on Point Hover and Bound Sanity Check
        first_circle = page.locator("#analytics-svg circle").first
        first_circle.hover()
        page.wait_for_timeout(400)
        tooltip_text = page.locator("#analytics-tooltip").inner_text()
        print(f"Dramatic Analytics Tooltip on hover: '{tooltip_text.strip()}'")
        assert len(tooltip_text.strip()) > 0, "Analytics tooltip should display on circle hover"
        page.screenshot(path="visual_reports/20b_shawshank_analytics_tooltip.png")

        # Bound Sanity Check: All circle cy coordinates must be within (5, 105)
        circle_count = page.locator("#analytics-svg circle").count()
        for c_i in range(circle_count):
            cy = float(page.locator("#analytics-svg circle").nth(c_i).get_attribute("cy"))
            assert 5 <= cy <= 105, f"Circle {c_i} cy={cy} is out of bounds!"

        # Close analytics dashboard
        page.click("#btn-dramatic-analytics")
        page.wait_for_timeout(300)

        # 7.7 Test Anti-Spoiler Progressive Reveal Mask
        print("Setting spoiler ceiling to Chapter 4...")
        page.select_option("#spoiler-select", "4")
        page.wait_for_timeout(600)
        page.screenshot(path="visual_reports/21_shawshank_spoiler_masked_canvas.png")

        # 7.7.1 Test Spoiler Mask Persistence on Chronology Toggle
        print("Toggling Chronology while spoiler mask is active...")
        page.click("#btn-chrono-toggle")
        page.wait_for_timeout(600)
        masked_count = page.locator(".storyline-node-group.spoiler-masked").count()
        print(f"Masked nodes count after chronology toggle: {masked_count}")
        assert masked_count > 0, "Spoiler mask must persist after chronology toggle / re-render!"
        page.screenshot(path="visual_reports/21b_shawshank_spoiler_preserved_on_chrono_toggle.png")
        page.click("#btn-chrono-toggle") # reset to fabula
        page.wait_for_timeout(300)

        # 7.7.2 Test Book Interpretation Dossier with Anti-Spoiler Protection
        print("Testing Dossier with spoiler protection...")
        page.click("#btn-book-dossier")
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/17b_shawshank_dossier_spoiler_masked.png")
        page.evaluate("closeBookDossierModal()")
        page.wait_for_timeout(300)

        # 7.7.3 Verify Companion LOD 1, 2, 3 with spoiler mask
        page.click("#btn-chapter-companion")
        page.wait_for_timeout(500)

        # LOD 1 spoiler mask
        page.click("#lod-btn-1")
        page.wait_for_timeout(400)
        page.screenshot(path="visual_reports/15b_shawshank_lod1_spoiler.png")

        # LOD 2 spoiler mask & volume expansion
        page.click("#lod-btn-2")
        page.wait_for_timeout(400)
        page.screenshot(path="visual_reports/16b_shawshank_lod2_spoiler.png")

        # LOD 3 spoiler mask
        page.click("#lod-btn-3")
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/22_shawshank_companion_spoiler_masked.png")

        # 7.7.4 Test Header Clickability while Companion Drawer is open
        print("Testing Header Clickability above companion backdrop...")
        page.click("#btn-book-dossier") # Directly click header button above open companion
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/20c_header_click_from_companion.png")
        page.evaluate("closeBookDossierModal()")
        page.wait_for_timeout(300)

        # Reset spoiler
        page.select_option("#spoiler-select", "all")
        page.wait_for_timeout(300)

        # 7.8 Test Bidirectional Anchoring: Node Popover -> Companion Jump
        print("Testing Bidirectional Anchoring: Popover -> Companion...")
        first_node = page.locator(".node-card-pill").first
        first_node.click()
        page.wait_for_timeout(500)
        page.screenshot(path="visual_reports/23_shawshank_popover_with_chapter_jump.png")

        # Click jump to chapter in popover
        page.click("#pop-btn-goto-chapter")
        page.wait_for_timeout(800)
        page.screenshot(path="visual_reports/24_shawshank_jumped_to_companion.png")

        browser.close()

    print("\nVisual testing complete!")
    print(f"Total console errors logged: {len(console_errors)}")
    for err in console_errors:
        print("  Error:", err)

if __name__ == "__main__":
    run_visual_tests()
