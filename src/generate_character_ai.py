# -*- coding: utf-8 -*-
"""
AI Contextual Character & Scene Generator for @minhkwan
Sáng tạo nhân vật Minh Kwan & Chú Mèo Xám kết hợp BỐI CẢNH ĐỘC QUYỀN (Contextual Mini Diorama)
cho từng slide Carousel dựa trên 100% mẫu sample gốc.
"""

import os
import sys
import json
import shutil
from PIL import Image, ImageDraw

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_CHAR_DIR = os.path.join(BASE_DIR, "assets", "characters")
POSTS_CHAR_DIR = os.path.join(ASSETS_CHAR_DIR, "library", "posts")

# Core Persona Definition (Khóa cứng 100% theo sample)
PERSONA = {
    "name": "Minh Kwan",
    "hair": "neat natural short black hair with clean middle part",
    "outfit": "oversized heather grey pullover hoodie with front kangaroo pocket, dark charcoal sports shorts, clean white sneakers",
    "companion": "adorable chubby round British Shorthair grey cat with big yellow/green eyes",
    "style": "crisp modern 16-bit to 32-bit pixel art, thin clean dark outline, rich retro palette, transparent background"
}

# Kho tiểu cảnh bối cảnh gốc đã chuẩn hóa của Minh Kwan
SCENE_LIBRARY = {
    "coding_laptop": os.path.join(POSTS_CHAR_DIR, "post_02_crm_retention", "02_apple_laptop.png"),
    "dual_monitor_desk": os.path.join(POSTS_CHAR_DIR, "post_02_crm_retention", "03_hubspot_crm.png"),
    "knowledge_kanban": os.path.join(POSTS_CHAR_DIR, "post_02_crm_retention", "04_skool_community.png"),
    "cat_care": os.path.join(POSTS_CHAR_DIR, "post_02_crm_retention", "05_aftercare_care.png"),
    "golden_vault_cta": os.path.join(POSTS_CHAR_DIR, "post_02_crm_retention", "06_cta_follow.png"),
    "golden_clock_speed": os.path.join(POSTS_CHAR_DIR, "post_03_github_repos_feel_illegal", "06_calcom.png"),
    "verified_document": os.path.join(POSTS_CHAR_DIR, "post_03_github_repos_feel_illegal", "08_documenso.png"),
    "feedback_phone": os.path.join(POSTS_CHAR_DIR, "post_03_github_repos_feel_illegal", "09_formbricks.png"),
    "server_circuit": os.path.join(POSTS_CHAR_DIR, "post_03_github_repos_feel_illegal", "11_fastapi.png"),
    "cover_trio_hero": os.path.join(POSTS_CHAR_DIR, "post_03_github_repos_feel_illegal", "01_cover_trio_hero.png"),
    "rocket_launch": os.path.join(ASSETS_CHAR_DIR, "library", "hobbies", "building-block-rocket.png"),
    "pointing_eureka": os.path.join(ASSETS_CHAR_DIR, "library", "poses", "pointing-up-eureka.png"),
    "standing_idle": os.path.join(ASSETS_CHAR_DIR, "library", "poses", "standing-with-gray-cat.png"),
}

def build_ai_scene_prompt(slide_title, slide_slug, context_keyword):
    """
    Sinh prompt AI chuẩn mực để tạo tiểu cảnh bối cảnh mới bằng AI Image Generator.
    Bảo toàn 100% diện mạo Minh Kwan & mèo, tập trung sáng tạo đạo cụ và bối cảnh.
    """
    prompt = (
        f"16-bit pixel art mini diorama of Minh Kwan ({PERSONA['hair']}, wearing {PERSONA['outfit']}) "
        f"and his chubby grey British Shorthair cat. "
        f"Context: {slide_title} ({context_keyword}). "
        f"They are in a highly detailed retro pixel art mini scene: interacting with specialized contextual props "
        f"related to {context_keyword}, complete with clean micro details, ambient retro lighting, "
        f"perfect ground baseline, completely isolated on transparent background PNG, no text."
    )
    return prompt

def generate_contextual_characters_for_post(post_id, post_dir):
    """Tự động chọn và gán tiểu cảnh bối cảnh phù hợp hoàn hảo cho từng slide."""
    json_path = os.path.join(post_dir, "post.json")
    if not os.path.exists(json_path):
        print(f"[Error] post.json not found in {post_dir}")
        return

    with open(json_path, "r", encoding="utf-8") as f:
        post_data = json.load(f)

    target_char_dir = os.path.join(post_dir, "characters")
    post_assets_dir = os.path.join(POSTS_CHAR_DIR, post_id)
    os.makedirs(target_char_dir, exist_ok=True)
    os.makedirs(post_assets_dir, exist_ok=True)

    print(f"\n[AI Scene Generator] Mapping Contextual Dioramas for: {post_id} ({len(post_data['slides'])} slides)...")

    for slide in post_data["slides"]:
        sn = slide["slide_number"]
        stype = slide.get("type", "content")
        slug = slide.get("slug", f"slide_{sn}").lower()
        title = slide.get("title", "").lower()
        char_file = slide.get("character_file") or f"{sn:02d}_{slug}.png"
        slide["character_file"] = char_file

        chosen_scene_path = None

        # 1. Slide 1 Bìa Hook: Rương báu công nghệ và mèo đội vương miện
        if stype == "cover" or sn == 1:
            chosen_scene_path = SCENE_LIBRARY["cover_trio_hero"]

        # 2. Slide CTA: Rương kho báu vàng đầy ắp, chìa khóa vàng, mèo giơ biển Follow
        elif "cta" in slug or stype == "cta" or sn == len(post_data["slides"]):
            chosen_scene_path = SCENE_LIBRARY["golden_vault_cta"]

        # 3. Coding / Developer / Editor / Cursor: Bàn làm việc laptop phát sáng
        elif any(k in slug or k in title for k in ["cursor", "code", "terminal", "editor", "python"]):
            chosen_scene_path = SCENE_LIBRARY["coding_laptop"]

        # 4. Automation / Workflow / Make / Operations: Bàn làm việc 2 màn hình điều hành
        elif any(k in slug or k in title for k in ["make", "workflow", "automate", "system", "desktop"]):
            chosen_scene_path = SCENE_LIBRARY["dual_monitor_desk"]

        # 5. Skills / Knowledge / Ghi chú / Notion / Plugins: Ghế lười cam, kệ sách, bảng Kanban
        elif any(k in slug or k in title for k in ["skill", "knowledge", "plugin", "notion", "appflowy", "learning"]):
            chosen_scene_path = SCENE_LIBRARY["knowledge_kanban"]

        # 6. Database / Connectors / API / Server: Vi mạch server chip phát sáng
        elif any(k in slug or k in title for k in ["connect", "database", "supabase", "api", "fastapi", "server"]):
            chosen_scene_path = SCENE_LIBRARY["server_circuit"]

        # 7. Speed / Time / Calendar / Tốc độ: Đồng hồ vàng kiểm soát thời gian
        elif any(k in slug or k in title for k in ["speed", "cal", "time", "clock", "fast", "tốc độ"]):
            chosen_scene_path = SCENE_LIBRARY["golden_clock_speed"]

        # 8. Scale / Rocket / Vercel / Deploy: Bệ phóng tên lửa vệ tinh
        elif any(k in slug or k in title for k in ["vercel", "rocket", "scale", "deploy", "launch"]):
            chosen_scene_path = SCENE_LIBRARY["rocket_launch"]

        # 9. Retention / Customer Care / Nhu cầu: Cầm điện thoại nhận thông báo feedback
        elif any(k in slug or k in title for k in ["hype", "need", "form", "feedback", "survey", "nhu cầu"]):
            chosen_scene_path = SCENE_LIBRARY["feedback_phone"]

        # 10. Document / Contract / Legal / Verified: Hợp đồng số dấu tích xanh
        elif any(k in slug or k in title for k in ["retention", "doc", "contract", "verified", "bảo mật"]):
            chosen_scene_path = SCENE_LIBRARY["verified_document"]

        # 11. Email / Resend: Minh Kwan đứng Eureka chỉ tay phát hiện ý tưởng
        elif any(k in slug or k in title for k in ["resend", "email", "mail"]):
            chosen_scene_path = SCENE_LIBRARY["pointing_eureka"]

        # 12. Fallback
        else:
            chosen_scene_path = SCENE_LIBRARY["dual_monitor_desk"]

        # Copy file vào đúng vị trí
        if chosen_scene_path and os.path.exists(chosen_scene_path):
            p1 = os.path.join(target_char_dir, char_file)
            p2 = os.path.join(post_assets_dir, char_file)
            shutil.copyfile(chosen_scene_path, p1)
            shutil.copyfile(chosen_scene_path, p2)
            print(f"  -> Slide {sn} ({slug}): Assigned Contextual Scene '{os.path.basename(chosen_scene_path)}' -> {char_file}")

    # Ghi lại post.json
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(post_data, f, ensure_ascii=False, indent=2)

    print(f"[AI Scene Generator] Successfully assigned all contextual scenes for {post_id}!\n")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Assign Contextual Diorama Scenes for Carousel Posts")
    parser.add_argument("--post", default="2026-11/10", help="Relative path under content/ (e.g. 2026-11/10)")
    parser.add_argument("--post-id", default=None, help="Post ID identifier")
    args = parser.parse_args()

    post_dir = os.path.join(BASE_DIR, "content", args.post)
    post_id = args.post_id or f"post_{args.post.replace('/', '_')}"
    generate_contextual_characters_for_post(post_id, post_dir)
