import asyncio
import os
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw

async def test_storyline():
    output_dir = 'visual_reports/storyline_realms'
    os.makedirs(output_dir, exist_ok=True)
    errors = []

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1920, 'height': 1080})

        page.on('console', lambda msg: print(f'[Console] {msg.type}: {msg.text}') if msg.type in ['error', 'warning'] else None)
        page.on('pageerror', lambda err: errors.append(str(err)))

        abs_path = os.path.abspath('storylines/hundred_years/hundred_years_storyline.html').replace('\\', '/')
        url = f'file:///{abs_path}'
        print(f'Loading Storyline: {url}')
        await page.goto(url)
        await page.wait_for_timeout(2000)

        # 1. 截取升级后默认《百年孤独》流金飞升背景
        print('Capturing Macondo Golden Ascension...')
        await page.screenshot(path=f'{output_dir}/storyline_after_macondo_gold.png')

        # 2. 点击左侧“背景氛围”按钮，切换到《三体》深空星云
        print('Switching to Cosmic Nebula (Three-Body)...')
        await page.evaluate('switchStorylineTheme("cosmic")')
        await page.wait_for_timeout(1500)
        await page.screenshot(path=f'{output_dir}/storyline_after_cosmic_nebula.png')

        # 3. 切换到《漫长的季节》碎雪烟尘
        print('Switching to Long Season Noir...')
        await page.evaluate('switchStorylineTheme("noir")')
        await page.wait_for_timeout(1500)
        await page.screenshot(path=f'{output_dir}/storyline_after_long_season.png')

        # 4. 切换回《百年孤独》，并打开左侧世界观切换浮窗进行状态截图
        print('Opening atmosphere modal...')
        await page.evaluate('switchStorylineTheme("macondo")')
        await page.evaluate('toggleAtmosphereDock()')
        await page.wait_for_timeout(800)
        await page.screenshot(path=f'{output_dir}/storyline_with_modal_open.png')

        await browser.close()

    print('Captured all storyline screenshots. Building comparison sheets...')
    build_storyline_comparison(output_dir)

def build_storyline_comparison(output_dir):
    before_path = f'{output_dir}/1_storyline_before_upgrade.png'
    after_path = f'{output_dir}/storyline_after_macondo_gold.png'
    cosmic_path = f'{output_dir}/storyline_after_cosmic_nebula.png'

    if os.path.exists(before_path) and os.path.exists(after_path):
        img_b = Image.open(before_path)
        img_a = Image.open(after_path)
        w, h = img_b.size

        # 左右分屏对比大图 (1920x1080)
        split_img = Image.new('RGB', (w, h))
        split_x = w // 2

        # 左边截取旧版，右边截取新版
        box_left = (0, 0, split_x, h)
        box_right = (split_x, 0, w, h)
        split_img.paste(img_b.crop(box_left), (0, 0))
        split_img.paste(img_a.crop(box_right), (split_x, 0))

        # 绘制分割线和标签
        d = ImageDraw.Draw(split_img)
        d.line([(split_x, 0), (split_x, h)], fill=(245, 158, 11), width=3)

        d.rectangle([(40, 40), (460, 95)], fill=(0, 0, 0, 210))
        d.text((55, 55), 'BEFORE: 原有简陋散点背景 (死黑无深度)', fill=(244, 63, 94))

        d.rectangle([(split_x + 40, 40), (split_x + 580, 95)], fill=(0, 0, 0, 210))
        d.text((split_x + 55, 55), 'AFTER: 百年孤独流金飞升 (神圣光柱 + 升空黄花金粉)', fill=(245, 158, 11))

        split_img.save(f'{output_dir}/STORYLINE_BEFORE_VS_AFTER_SPLIT.jpg', quality=94)
        print('Saved STORYLINE_BEFORE_VS_AFTER_SPLIT.jpg')

if __name__ == '__main__':
    asyncio.run(test_storyline())
