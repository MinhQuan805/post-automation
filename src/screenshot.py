"""
Screenshot Engine for Format 2 (Product / Tool Showcase)
Supports automated Playwright browser screenshots:
1. Mobile emulation (iPhone 14 / Pixel 7 view)
2. Desktop view (Laptop 1280x800 or 1440x900 hero section)
3. Direct download if direct image URL
"""

import os
import re
from PIL import Image

def capture_screenshot(url_or_query, output_path, mode="mobile", wait_seconds=3):
    """
    Captures a screenshot of a website or GitHub repo using Playwright.
    mode: 'mobile' (default) or 'desktop' (laptop view focused on hero/top section)
    """
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    
    # If user provided a local image path that already exists
    if os.path.exists(url_or_query):
        im = Image.open(url_or_query)
        im.save(output_path)
        return output_path

    from playwright.sync_api import sync_playwright

    url = url_or_query
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "https://" + url

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        
        if mode == "mobile":
            # Mobile viewport (iPhone 14 Pro style: 393 x 852 or 430 x 932)
            context = browser.new_context(
                viewport={"width": 430, "height": 932},
                user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1",
                is_mobile=True,
                has_touch=True,
                device_scale_factor=2
            )
        else:
            # Desktop/Laptop hero viewport (1440 x 900 or 1280 x 800)
            context = browser.new_context(
                viewport={"width": 1440, "height": 900},
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                device_scale_factor=2
            )

        page = context.new_page()
        try:
            page.goto(url, wait_until="networkidle", timeout=30000)
        except Exception:
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=20000)
            except Exception as e:
                print(f"[Screenshot] Warning: Failed to load {url}: {e}")

        page.wait_for_timeout(wait_seconds * 1000)

        # Take screenshot of the top hero viewport
        page.screenshot(path=output_path, full_page=False)
        context.close()
        browser.close()

    print(f"[Screenshot] Successfully captured ({mode}): {output_path}")
    return output_path

if __name__ == "__main__":
    test_out = "post-automation/temp/sample_twenty_mobile.png"
    capture_screenshot("https://github.com/twentyhq/twenty", test_out, mode="desktop")
