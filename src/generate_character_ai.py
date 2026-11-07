# -*- coding: utf-8 -*-
"""
AI Character Generator for @minhkwan
Generates custom poses and contextual illustrations of Minh Kwan & Cat
based on the post topic without copying third-party assets.
"""

import os
import sys
import json
from PIL import Image

# Ensure UTF-8 console output on Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_CHAR_DIR = os.path.join(BASE_DIR, "assets", "characters")

# 10 Official Topics Mapping
TOPIC_THEMES = {
    "crm": {
        "title": "Quản trị quan hệ khách hàng (CRM)",
        "action": "analyzing customer journey profile cards on a digital tablet with green growth metrics, while the grey cat is playfully holding a tiny telephone headset",
        "keywords": "customer retention, relationship, LTV, follow-up"
    },
    "startup": {
        "title": "Khởi nghiệp tinh gọn (Startup)",
        "action": "standing next to a glowing rocket launch pad holding a prototype blueprint, while the grey cat is curiously peeking from behind the rocket fins",
        "keywords": "lean startup, MVP, product market fit, iteration"
    },
    "business": {
        "title": "Kinh doanh thực chiến (Business)",
        "action": "holding a golden compass pointing towards a glowing target, with the grey cat sitting on a stack of neatly organized green books",
        "keywords": "cashflow, unit economics, strategy, profit"
    },
    "he_thong_kinh_doanh": {
        "title": "Hệ thống hóa kinh doanh",
        "action": "orchestrating interconnected glowing mechanical gears and automated pipelines that run smoothly, while the grey cat turns a tiny valve",
        "keywords": "SOP, business system, delegation, automation"
    },
    "ban_hang": {
        "title": "Bán hàng & Chốt Sale (Sales)",
        "action": "warmly extending a hand for a firm handshake while holding a signed victory contract, with the grey cat wearing a tiny cute necktie",
        "keywords": "high ticket sales, objection handling, closing deals, trust"
    },
    "cong_cu_quan_ly": {
        "title": "Công cụ quản lý & Năng suất",
        "action": "organizing colorful floating Kanban task cards and milestone dashboards, while the grey cat stamps an approved checkmark on a task",
        "keywords": "dashboard, project management, productivity, Notion"
    },
    "ai_agent": {
        "title": "AI Agent & Tự chủ quy trình",
        "action": "collaborating side-by-side with a friendly glowing mini pixel robot agent holding holographic tools, while the grey cat inspects the robot's antenna",
        "keywords": "autonomous agents, tool calling, multi-agent, workflow"
    },
    "ai": {
        "title": "Trí tuệ nhân tạo (AI)",
        "action": "typing a creative command into a glowing holographic terminal that emits brilliant sparkling ideas, while the grey cat chases a sparkling digital byte",
        "keywords": "generative AI, LLMs, 10x productivity, smart prompts"
    },
    "cong_nghe": {
        "title": "Công nghệ & Hạ tầng hiện đại",
        "action": "connecting glowing modular data blocks into a solid architectural pillar, while the grey cat watches server rack LEDs blink",
        "keywords": "tech stack, modern architecture, scalable systems, API"
    },
    "business_blueprint": {
        "title": "Bản đồ kiến trúc doanh nghiệp (Business Blueprint)",
        "action": "unrolling a grand architectural blueprint map across a drafting table with strategic milestones, while the grey cat rests its paws on a brass ruler",
        "keywords": "business blueprint, roadmap, core model, architecture"
    }
}

def build_character_prompt(topic_key, custom_action=None):
    """
    Build 100% consistent prompt for Minh Kwan & his grey cat
    based on the fixed brand persona.
    """
    topic_info = TOPIC_THEMES.get(topic_key.lower().replace("-", "_"), {})
    action = custom_action or topic_info.get("action", "holding a coffee cup and smiling confidently, while the grey cat sits beside him")

    prompt = (
        "Pixel art full body character of a young Asian man in his early 20s with neat natural black hair and friendly warm expression, "
        "wearing an oversized heather grey hoodie with a front kangaroo pocket, dark charcoal sports shorts, and clean white sneakers. "
        "Beside him is his adorable round chubby British Shorthair grey cat with big expressive eyes. "
        f"They are {action}. "
        "Aesthetic: authentic 16-bit to 32-bit crisp modern pixel art, clean thin black outline, vibrant harmonious pixel palette, "
        "sharp pixels without blur or anti-aliasing artifacts, warm natural lighting, completely isolated on transparent background, "
        "no floor shadows, transparent PNG."
    )
    return prompt

def register_character(char_id, file_name, action_desc, mood="focused, confident", best_for="general"):
    """Register a new character pose into characters.json."""
    registry_path = os.path.join(ASSETS_CHAR_DIR, "characters.json")
    if os.path.exists(registry_path):
        with open(registry_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = {"poses": {}}

    data.setdefault("poses", {})[str(char_id)] = {
        "file": file_name,
        "action": action_desc,
        "mood": mood,
        "best_for": best_for
    }

    with open(registry_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"[AI Character Engine] Registered Character ID '{char_id}' ({file_name}) successfully.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generate Prompts & Manage Minh Kwan AI Character")
    parser.add_argument("--topic", default="crm", choices=list(TOPIC_THEMES.keys()), help="Target weekly topic")
    parser.add_argument("--action", default=None, help="Custom action description")
    args = parser.parse_args()

    prompt = build_character_prompt(args.topic, args.action)
    print("\n" + "=" * 60)
    print(f"CHỦ ĐỀ: {TOPIC_THEMES.get(args.topic, {}).get('title', args.topic)}")
    print("=" * 60)
    print("\n[AI CHARACTER PROMPT]:\n")
    print(prompt)
    print("\n" + "=" * 60)
