import asyncio
import os
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw

async def capture_distinct_realms():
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
        await page.wait_for_timeout(1500)

        await page.mouse.move(960, 540)
        await page.wait_for_timeout(600)

        themes = [
            ('macondo', '1_macondo_gold'),
            ('cosmic', '2_three_body_cosmic'),
            ('noir', '3_long_season_noir'),
            ('redemption', '4_shawshank_redemption'),
            ('legend', '5_epic_legend')
        ]

        for t_key, t_name in themes:
            print(f'Capturing distinct theme: {t_key} -> {t_name}')
            await page.evaluate(f'setWorldTheme("{t_key}")')
            await page.wait_for_timeout(1400)

            # 1. 纯背景视图
            await page.evaluate('toggleHudOverlay()')
            await page.wait_for_timeout(800)
            await page.screenshot(path=f'{output_dir}/distinct_{t_name}_pure_bg.png')

            # 2. 带卡片视图
            await page.evaluate('toggleHudOverlay()')
            await page.wait_for_timeout(600)
            await page.screenshot(path=f'{output_dir}/distinct_{t_name}_with_cards.png')

        await browser.close()

    print('Captured all distinct screenshots. Building composite sheets...')
    build_composite(output_dir)

def build_composite(output_dir):
    themes = [
        ('1. 《百年孤独》流金宿命与升空黄花雨 (魔幻现实)', f'{output_dir}/distinct_1_macondo_gold'),
        ('2. 《三体》深空星云与冷光量子星尘 (原方案1硬核科幻)', f'{output_dir}/distinct_2_three_body_cosmic'),
        ('3. 《漫长的季节》工业钢青暮色与升腾碎雪 (时代挽歌)', f'{output_dir}/distinct_3_long_season_noir'),
        ('4. 《肖申克》风暴暗蓝与破晓蔚蓝天光 (破晓救赎)', f'{output_dir}/distinct_4_shawshank_redemption'),
        ('5. 英雄史诗·残阳如血与青铜烽烟 (英雄编年)', f'{output_dir}/distinct_5_epic_legend')
    ]

    w, h = 960, 540
    # 纯背景矩阵
    img_pure = Image.new('RGB', (w * 2, h * 3 + 90), color=(8, 7, 10))
    d_p = ImageDraw.Draw(img_pure)
    d_p.rectangle([(0, 0), (w * 2, 90)], fill=(15, 18, 26))
    d_p.text((40, 32), '5 DISTINCT LITERATURE WORLDS WITH GPU SHADERS & ASCENDING PARTICLES (PURE BG)', fill=(245, 158, 11))

    # 带卡片矩阵
    img_hud = Image.new('RGB', (w * 2, h * 3 + 90), color=(8, 7, 10))
    d_h = ImageDraw.Draw(img_hud)
    d_h.rectangle([(0, 0), (w * 2, 90)], fill=(15, 18, 26))
    d_h.text((40, 32), '5 DISTINCT LITERATURE WORLDS WITH GPU SHADERS & ASCENDING PARTICLES (WITH HUD)', fill=(245, 158, 11))

    positions = [
        (0, 90), (w, 90),
        (0, 90 + h), (w, 90 + h),
        (0, 90 + h * 2)
    ]

    for idx, (label, base_path) in enumerate(themes):
        pos = positions[idx]
        pure_f = f'{base_path}_pure_bg.png'
        hud_f = f'{base_path}_with_cards.png'

        if os.path.exists(pure_f):
            p_img = Image.open(pure_f).resize((w, h), Image.Resampling.LANCZOS)
            img_pure.paste(p_img, pos)
            dp = ImageDraw.Draw(img_pure)
            dp.rectangle([(pos[0], pos[1]), (pos[0] + 520, pos[1] + 46)], fill=(0, 0, 0, 205))
            dp.text((pos[0] + 16, pos[1] + 13), label, fill=(254, 243, 199))

        if os.path.exists(hud_f):
            h_img = Image.open(hud_f).resize((w, h), Image.Resampling.LANCZOS)
            img_hud.paste(h_img, pos)
            dh = ImageDraw.Draw(img_hud)
            dh.rectangle([(pos[0], pos[1]), (pos[0] + 520, pos[1] + 46)], fill=(0, 0, 0, 205))
            dh.text((pos[0] + 16, pos[1] + 13), label, fill=(254, 243, 199))

    img_pure.save(f'{output_dir}/DISTINCT_5_REALMS_PURE.jpg', quality=93)
    img_hud.save(f'{output_dir}/DISTINCT_5_REALMS_HUD.jpg', quality=93)
    print('Generated composite distinct sheets successfully.')

if __name__ == '__main__':
    asyncio.run(capture_distinct_realms())
