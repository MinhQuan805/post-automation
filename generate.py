# -*- coding: utf-8 -*-
"""
Main Post Automation Engine for Minh Kwan (@minhkwan)
Architecture:
- All-in-One Content Directory: content/YYYY-MM/DD/ (contains post.json, caption.txt, and 2K HD images)
- Image Naming Standard: YYYY-MM-DD-1.png, YYYY-MM-DD-2.png, ..., YYYY-MM-DD-10.png
- Universal Short Caption: caption.txt (< 500 chars, optimized for Threads/IG/TikTok/FB)
- Temp Directory: temp/YYYY-MM/DD/ for drafts and single-use intermediate cutouts (safe to purge)

Usage:
    python post-automation/generate.py
    python post-automation/generate.py --date 2026-11-07
    python post-automation/generate.py --post post-automation/content/2026-11/07/post.json
"""

import os
import sys
import glob
import argparse
import json
from datetime import datetime

# Ensure UTF-8 console output on Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Add post-automation directory to sys.path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from src.renderer import MinhKwanPostRenderer
from src.utils import parse_date_folder
from src.captions import generate_omnichannel_captions

def load_settings():
    config_path = os.path.join(BASE_DIR, "configs", "settings.json")
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def find_post_data_file(file_or_date_arg=None):
    """
    Find post.json across content/ directory:
    1. Direct file path
    2. Date string (e.g. 2026-11-07 -> content/2026-11/07/post.json)
    3. Auto-detect most recent post.json in content/
    """
    content_root = os.path.join(BASE_DIR, "content")

    if file_or_date_arg:
        # Check direct path
        if os.path.isfile(file_or_date_arg):
            return os.path.abspath(file_or_date_arg)
        
        # Check relative to BASE_DIR or workspace
        p1 = os.path.join(BASE_DIR, file_or_date_arg)
        if os.path.isfile(p1):
            return p1

        # Check date string formats
        # Format 1: 2026-11-07 -> content/2026-11/07/post.json
        parts = file_or_date_arg.replace("\\", "/").split("/")
        if len(parts) == 1 and "-" in parts[0]:
            try:
                dt = datetime.strptime(parts[0], "%Y-%m-%d")
                d_path = dt.strftime("%Y-%m/%d")
                cand = os.path.join(content_root, d_path, "post.json")
                if os.path.exists(cand):
                    return cand
            except Exception:
                pass

        # Check legacy content/posts_data/
        cand_legacy = os.path.join(content_root, "posts_data", file_or_date_arg)
        if os.path.exists(cand_legacy):
            return cand_legacy
        if not cand_legacy.endswith(".json") and os.path.exists(cand_legacy + ".json"):
            return cand_legacy + ".json"

    # Default fallback: scan content/ for newest post.json
    all_json_posts = glob.glob(os.path.join(content_root, "**", "post.json"), recursive=True)
    if not all_json_posts:
        all_json_posts = glob.glob(os.path.join(content_root, "**", "*.json"), recursive=True)

    if all_json_posts:
        all_json_posts.sort(key=os.path.getmtime, reverse=True)
        return all_json_posts[0]

    return None

def generate_post(post_target=None):
    json_path = find_post_data_file(post_target)
    if not json_path or not os.path.exists(json_path):
        print(f"[Lỗi] Không tìm thấy file dữ liệu bài viết (post.json).")
        print(f"Đã tìm kiếm trong: {os.path.join(BASE_DIR, 'content')}")
        sys.exit(1)

    with open(json_path, "r", encoding="utf-8") as f:
        post_data = json.load(f)

    settings = load_settings()
    date_pattern = settings.get("storage", {}).get("date_format", "%Y-%m/%d")
    post_date = post_data.get("date", datetime.now().strftime("%Y-%m-%d"))
    date_subpath = parse_date_folder(post_date, date_pattern)
    post_id = post_data.get("post_id", "post_untitled")

    # Thư mục duy nhất theo ngày: content/YYYY-MM/DD/
    # Chứa cả post.json, caption.txt, và toàn bộ ảnh cuối
    post_day_dir = os.path.join(BASE_DIR, "content", date_subpath)
    os.makedirs(post_day_dir, exist_ok=True)

    # Đảm bảo post.json nằm trong thư mục ngày
    target_json_path = os.path.join(post_day_dir, "post.json")
    if os.path.abspath(json_path) != os.path.abspath(target_json_path):
        with open(target_json_path, "w", encoding="utf-8") as tf:
            json.dump(post_data, tf, ensure_ascii=False, indent=2)

    renderer = MinhKwanPostRenderer()
    slides = post_data.get("slides", [])

    print(f"\n=======================================================")
    print(f"Bắt đầu xuất bài post: '{post_data.get('title', post_id)}'")
    print(f"Ngày xuất bản: {post_date}")
    print(f"Thư mục nội dung (All-in-One): {post_day_dir}")
    print(f"Tổng số slides: {len(slides)}")
    print(f"=======================================================\n")

    post_format = post_data.get("format", "format_1")

    generated_files = []
    for s in slides:
        num = s.get("slide_number", 1)
        # Quy chuẩn tên file ảnh: YYYY-MM-DD-<number>.png (Ví dụ: 2026-11-07-1.png)
        out_fn = f"{post_date}-{num}.png"
        out_path = os.path.join(post_day_dir, out_fn)

        slide_fmt = s.get("format") or post_format
        renderer.render_slide(s, out_path, post_id=post_id, format_type=slide_fmt)
        generated_files.append(out_path)

    print(f"\n[Thành công] Đã tạo xong {len(generated_files)} slide 2K HD tại: {post_day_dir}")

    # Tạo caption.txt đặt ngay trong thư mục ngày
    caption_path = generate_omnichannel_captions(post_data, post_day_dir)
    print(f"[Captions] File bài đăng sẵn sàng tại: {caption_path}\n")

    return generated_files

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Minh Kwan Post Automation Engine")
    parser.add_argument("--post", default=None, help="Đường dẫn file post.json")
    parser.add_argument("--date", default=None, help="Ngày của bài post (YYYY-MM-DD)")

    args = parser.parse_args()
    target = args.post or args.date
    generate_post(target)
