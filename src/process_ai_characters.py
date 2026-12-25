# -*- coding: utf-8 -*-
"""
Process AI Generated Character JPEGs into Clean Transparent PNG Cutouts
"""
import os
import sys
import glob
from rembg import remove, new_session
from PIL import Image

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

BRAIN_DIR = r"C:\Users\MINH QUAN\.gemini\antigravity\brain\5b017638-3094-4df7-8f1c-fd792392cd77"
POST_10_CHARS = r"post-automation\content\2026-11\10\characters"
POST_11_CHARS = r"post-automation\content\2026-11\11\characters"
ASSETS_CHARS = r"post-automation\assets\characters"

os.makedirs(POST_10_CHARS, exist_ok=True)
os.makedirs(POST_11_CHARS, exist_ok=True)

MAPPINGS = {
    # Post 1 (AI Tools)
    "minh_kwan_zen_chess": (POST_10_CHARS, "02_claude.png"),
    "minh_kwan_chatgpt_orb": (POST_10_CHARS, "03_chatgpt.png"),
    "minh_kwan_cursor_laptop": (POST_10_CHARS, "04_cursor.png"),
    "minh_kwan_lovable_lego": (POST_10_CHARS, "05_lovable.png"),
    "minh_kwan_notebooklm_podcast": (POST_10_CHARS, "06_notebooklm.png"),
    "minh_kwan_higgsfield_director": (POST_10_CHARS, "07_higgsfield.png"),
    "minh_kwan_cta_rocket": (POST_10_CHARS, "08_cta.png"),
    
    # Post 2 (Brand Psychology)
    "minh_kwan_porsche_bomber": (POST_11_CHARS, "02_porsche.png"),
    "minh_kwan_starbucks_armchair": (POST_11_CHARS, "03_starbucks.png"),
    "minh_kwan_rolex_watch": (POST_11_CHARS, "04_rolex.png"),
    "minh_kwan_nike_runner": (POST_11_CHARS, "05_nike.png"),
    "minh_kwan_volvo_shield": (POST_11_CHARS, "06_volvo.png"),
    "minh_kwan_notion_cubes": (POST_11_CHARS, "07_notion.png"),
    "minh_kwan_cta_value_laurel": (POST_11_CHARS, "08_cta.png"),
}

def process_all():
    session = new_session("u2netp")
    jpg_files = glob.glob(os.path.join(BRAIN_DIR, "*.jpg"))
    print(f"Found {len(jpg_files)} total jpg files in brain directory.")
    
    processed = 0
    for jf in jpg_files:
        fn = os.path.basename(jf)
        matched_key = None
        for k in MAPPINGS:
            if k in fn:
                matched_key = k
                break
        
        if not matched_key:
            continue
            
        target_dir, out_fn = MAPPINGS[matched_key]
        out_path = os.path.join(target_dir, out_fn)
        asset_copy_path = os.path.join(ASSETS_CHARS, f"{matched_key}.png")
        
        if os.path.exists(out_path):
            continue
            
        print(f"Processing cutout for: {fn} -> {out_fn}")
        try:
            im = Image.open(jf)
            if max(im.size) > 1200:
                im.thumbnail((1200, 1200), Image.Resampling.LANCZOS)
                
            cutout = remove(im, session=session)
            alpha = cutout.split()[-1]
            bbox = alpha.point(lambda x: 255 if x > 15 else 0).getbbox()
            if bbox:
                cutout = cutout.crop(bbox)
                
            cutout.save(out_path, "PNG")
            cutout.save(asset_copy_path, "PNG")
            print(f"  [Saved] {out_path} ({cutout.size})")
            processed += 1
        except Exception as e:
            print(f"  [Error] {fn}: {e}")
            
    print(f"Finished processing. Newly processed: {processed} images.")

if __name__ == "__main__":
    process_all()
