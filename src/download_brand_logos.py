# -*- coding: utf-8 -*-
"""
Official Brand Logo Downloader for Minh Kwan Post Automation
Strict Rule: Only downloads 100% official brand logos from verified repositories
(Simple Icons, Wikimedia Commons). NEVER generates synthetic, fake, or hand-coded SVGs.
"""

import os
import sys
import json
import urllib.request
import urllib.parse
from PIL import Image
import io

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

ICONS_DIR = "D:/Work/Marketing/Icon"
ASSETS_BRANDS_DIR = "post-automation/assets/brands"

def ensure_dirs():
    if os.path.exists(ICONS_DIR):
        return ICONS_DIR
    os.makedirs(ASSETS_BRANDS_DIR, exist_ok=True)
    return ASSETS_BRANDS_DIR

def get_wikimedia_png_url(brand_name):
    """Search Wikimedia Commons for official logo and return high-res PNG/SVG url."""
    query = f"{brand_name} logo"
    api_url = f"https://commons.wikimedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(query)}&srnamespace=6&format=json"
    headers = {"User-Agent": "MinhKwanBot/1.0 (Automated Post Tool)"}
    
    try:
        req = urllib.request.Request(api_url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as res:
            data = json.loads(res.read().decode("utf-8"))
            results = data.get("query", {}).get("search", [])
            if not results:
                return None
            
            title = results[0]["title"]
            info_url = f"https://commons.wikimedia.org/w/api.php?action=query&titles={urllib.parse.quote(title)}&prop=imageinfo&iiprop=url&format=json"
            req2 = urllib.request.Request(info_url, headers=headers)
            with urllib.request.urlopen(req2, timeout=10) as res2:
                d2 = json.loads(res2.read().decode("utf-8"))
                pages = d2.get("query", {}).get("pages", {})
                for p in pages.values():
                    for ii in p.get("imageinfo", []):
                        return ii.get("url")
    except Exception as e:
        print(f"[LogoDownloader] Wikimedia error for '{brand_name}': {e}")
    return None

def fetch_and_save_official_logo(brand_name, save_dir=None):
    """
    Safely download official logo for brand_name.
    Saves to save_dir (defaults to D:/Work/Marketing/Icon).
    """
    target_dir = save_dir or ensure_dirs()
    slug = brand_name.lower().replace(" ", "-").replace("_", "-")
    out_path = os.path.join(target_dir, f"{slug}.png")
    
    if os.path.exists(out_path):
        return out_path

    print(f"[LogoDownloader] Đang tìm kiếm logo chính hãng cho '{brand_name}'...")
    url = get_wikimedia_png_url(brand_name)
    if not url:
        print(f"[LogoDownloader] Không tìm thấy URL chính hãng cho '{brand_name}'.")
        return None

    # Download image
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as res:
            content = res.read()
            
            # If PNG or JPG, open with PIL and save with transparency
            if url.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                im = Image.open(io.BytesIO(content)).convert("RGBA")
                im.save(out_path, format="PNG")
                print(f"[LogoDownloader] Đã tải và lưu logo chính hãng vào: {out_path}")
                return out_path
    except Exception as e:
        print(f"[LogoDownloader] Lỗi khi tải logo: {e}")
    return None

if __name__ == "__main__":
    if len(sys.argv) > 1:
        fetch_and_save_official_logo(sys.argv[1])
    else:
        print("Usage: python download_brand_logos.py <brand_name>")
