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
        hy_path = os.path.abspath("test_outputs/hundred_years/timeline.html")
        print(f"Navigating to hundred_years: {hy_path}")
        page.goto(f"file:///{hy_path}")
        page.wait_for_timeout(1500)
        page.screenshot(path="visual_reports/02_hundred_years_initial.png")

        # 3. Generated Three-Body
        tb_path = os.path.abspath("test_outputs/three_body/timeline.html")
        print(f"Navigating to three_body: {tb_path}")
        page.goto(f"file:///{tb_path}")
        page.wait_for_timeout(1500)
        page.screenshot(path="visual_reports/03_three_body_initial.png")

        # 4. Generated Shawshank
        ss_path = os.path.abspath("test_outputs/shawshank/timeline.html")
        print(f"Navigating to shawshank: {ss_path}")
        page.goto(f"file:///{ss_path}")
        page.wait_for_timeout(1500)
        page.screenshot(path="visual_reports/04_shawshank_initial.png")

        # 5. Generated Long Season
        ls_path = os.path.abspath("test_outputs/long_season/timeline.html")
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

        browser.close()

    print("\nVisual testing complete!")
    print(f"Total console errors logged: {len(console_errors)}")
    for err in console_errors:
        print("  Error:", err)

if __name__ == "__main__":
    run_visual_tests()
