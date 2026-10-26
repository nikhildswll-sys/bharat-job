import os
import asyncio
import subprocess
from playwright.async_api import async_playwright

async def render():
    os.makedirs('d:/bharat-job/ad_renders', exist_ok=True)
    html_path = f"file:///{os.path.abspath('frontend/ad_promo.html').replace(os.sep, '/')}"

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        # High-res 1080x1920 viewport
        page = await browser.new_page(viewport={'width': 430, 'height': 932}, device_scale_factor=2.5)
        await page.goto(html_path, wait_until='networkidle')

        # Hide top controls and bottom bar for pure video recording
        await page.evaluate("""
            const topBar = document.querySelector('.w-full.max-w-sm.mb-3');
            if (topBar) topBar.style.display = 'none';
            const botBar = document.querySelector('.w-full.max-w-sm.mt-4');
            if (botBar) botBar.style.display = 'none';
            const ctrlBar = document.querySelector('.relative.z-30.p-3.bg-neutral-900\\\\/90');
            if (ctrlBar) ctrlBar.style.display = 'none';
            const container = document.querySelector('.relative.w-full.max-w-\\\\[390px\\\\]');
            if (container) {
                container.style.border = 'none';
                container.style.borderRadius = '0px';
                container.style.maxWidth = '100vw';
                container.style.height = '100vh';
            }
        """)

        # Scene timings matching the 20.48s voiceover
        # Scene 1: 0.0s to 4.2s (4.2s)
        # Scene 2: 4.2s to 8.5s (4.3s)
        # Scene 3: 8.5s to 13.0s (4.5s)
        # Scene 4: 13.0s to 17.0s (4.0s)
        # Scene 5: 17.0s to 20.5s (3.5s)
        # Disable all CSS transitions for instant sharp screenshots
        await page.evaluate("""
            const style = document.createElement('style');
            style.innerHTML = '* { transition: none !important; animation: none !important; }';
            document.head.appendChild(style);
        """)

        scenes = [
            (1, 'scene1'),
            (2, 'scene2'),
            (3, 'scene3'),
            (4, 'scene4'),
            (5, 'scene5')
        ]

        for s_num, s_id in scenes:
            await page.evaluate(f"""() => {{
                document.querySelectorAll('.scene').forEach(el => {{
                    el.classList.remove('active');
                    el.style.opacity = '0';
                    el.style.display = 'none';
                }});
                const target = document.getElementById('{s_id}');
                if (target) {{
                    target.classList.add('active');
                    target.style.opacity = '1';
                    target.style.display = 'flex';
                }}
            }}""")
            await asyncio.sleep(0.4)
            shot_path = f"d:/bharat-job/ad_renders/scene_{s_num}.png"
            await page.screenshot(path=shot_path)
            print(f"Captured scene {s_num} -> {shot_path}")

        await browser.close()

    print("All scene high-res frames captured! Generating MP4 with ffmpeg...")

    # Build ffmpeg command to create smooth 20.48s video with crossfade / sequence
    # Scene 1: 4.2s, Scene 2: 4.3s, Scene 3: 4.5s, Scene 4: 4.0s, Scene 5: 3.5s
    # Total = 20.5s
    concat_file = "d:/bharat-job/ad_renders/concat.txt"
    with open(concat_file, 'w', encoding='utf-8') as f:
        f.write("file 'scene_1.png'\nduration 4.2\n")
        f.write("file 'scene_2.png'\nduration 4.3\n")
        f.write("file 'scene_3.png'\nduration 4.5\n")
        f.write("file 'scene_4.png'\nduration 4.0\n")
        f.write("file 'scene_5.png'\nduration 4.5\n")
        f.write("file 'scene_5.png'\n")

    audio_file = "d:/bharat-job/ad_voiceover.wav"
    output_mp4 = "d:/bharat-job/frontend/rozgarone_ad_short.mp4"

    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_file,
        "-i", audio_file,
        "-vf", "scale=1080:1920",
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-c:a", "libvo_aacenc",
        "-shortest",
        output_mp4
    ]

    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(output_mp4):
        size_mb = os.path.getsize(output_mp4) / (1024 * 1024)
        print(f"[SUCCESS] Generated video: {output_mp4} ({size_mb:.2f} MB)")
    else:
        print("[ERROR] ffmpeg output:", res.stderr)

asyncio.run(render())
