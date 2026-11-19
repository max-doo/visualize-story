import asyncio
from playwright.async_api import async_playwright
import os

async def verify():
    output_dir = 'visual_reports/bg_compare'
    os.makedirs(output_dir, exist_ok=True)
    errors = []

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1920, 'height': 1080})

        page.on('console', lambda msg: print(f'[Console] {msg.type}: {msg.text}') if msg.type in ['error', 'warning'] else None)
        page.on('pageerror', lambda err: errors.append(str(err)))

        abs_path = os.path.abspath('storylines/game_background_showcase.html').replace('\\', '/')
        url = f'file:///{abs_path}'
        print(f'Loading {url}')
        await page.goto(url)
        await page.wait_for_timeout(1200)

        # 移动鼠标模拟用户交互
        await page.mouse.move(960, 540)
        await page.wait_for_timeout(600)

        schemes = [
            ('nebula', '1_nebula'),
            ('holo', '2_holo'),
            ('ember', '3_ember'),
            ('parallax', '4_parallax'),
            ('original', '0_original')
        ]

        for s_key, s_name in schemes:
            print(f'Testing and capturing scheme: {s_key} -> {s_name}')
            # 切换方案
            await page.evaluate(f'setScheme("{s_key}")')
            await page.wait_for_timeout(1200)
            
            # 1. 截取带卡片视图
            await page.screenshot(path=f'{output_dir}/scheme_{s_name}_with_cards.png')

            # 2. 隐藏卡片，截取纯背景视图
            await page.evaluate('toggleHudOverlay()')
            await page.wait_for_timeout(600)
            await page.screenshot(path=f'{output_dir}/scheme_{s_name}_pure_bg.png')

            # 恢复卡片
            await page.evaluate('toggleHudOverlay()')
            await page.wait_for_timeout(400)

        await browser.close()

    print('Finished! Console errors encountered:', errors)

if __name__ == '__main__':
    asyncio.run(verify())
