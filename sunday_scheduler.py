# -*- coding: utf-8 -*-
"""
Sunday Carousel Automation Scheduler
Handles weekly recurring post generation for @minhkwan across 10 strategic topics:
1. CRM
2. Startup
3. Business
4. Hệ thống kinh doanh
5. Bán Hàng
6. Công cụ quản lý
7. AI Agent
8. AI
9. Công nghệ
10. Business Blueprint
"""

import os
import sys
import json
from datetime import datetime, timedelta

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(BASE_DIR, "content", "calendar_state.json")

OFFICIAL_TOPICS = [
    {"id": "crm", "name": "CRM & Giữ Chân Khách Hàng", "icon": "hubspot"},
    {"id": "startup", "name": "Startup & Khởi Nghiệp Tinh Gọn", "icon": "business"},
    {"id": "business", "name": "Tư Duy Kinh Doanh & Dòng Tiền", "icon": "business"},
    {"id": "he_thong_kinh_doanh", "name": "Hệ Thống Kinh Doanh & Tự Động Hóa", "icon": "n8n"},
    {"id": "ban_hang", "name": "Bán Hàng & Chốt Deal Giá Trị Cao", "icon": "skool"},
    {"id": "cong_cu_quan_ly", "name": "Công Cụ Quản Lý & Dashboard", "icon": "notion"},
    {"id": "ai_agent", "name": "AI Agent & Tác Nhân Tự Chủ", "icon": "claude"},
    {"id": "ai", "name": "Trí Tuệ Nhân Tạo & Đòn Bẩy 10x", "icon": "chatgpt"},
    {"id": "cong_nghe", "name": "Công Nghệ & Hạ Tầng Số Hiện Đại", "icon": "python"},
    {"id": "business_blueprint", "name": "Business Blueprint & Kiến Trúc Doanh Nghiệp", "icon": "claude"}
]

def get_next_sunday():
    """Calculate the date of the next Sunday (or today if today is Sunday)."""
    today = datetime.now()
    days_ahead = 6 - today.weekday()  # Sunday is weekday 6
    if days_ahead < 0:
        days_ahead += 7
    target_sunday = today + timedelta(days=days_ahead)
    return target_sunday.strftime("%Y-%m-%d")

def get_current_topic_state():
    """Load or initialize topic rotation index."""
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"current_index": 0, "history": []}

def get_next_weekly_topic():
    """Select the next topic in the 10-topic rotation."""
    state = get_current_topic_state()
    idx = state.get("current_index", 0) % len(OFFICIAL_TOPICS)
    topic = OFFICIAL_TOPICS[idx]
    return topic, idx, state

def advance_topic_state(chosen_topic, post_date):
    state = get_current_topic_state()
    state["current_index"] = (state.get("current_index", 0) + 1) % len(OFFICIAL_TOPICS)
    state.setdefault("history", []).append({
        "topic_id": chosen_topic["id"],
        "topic_name": chosen_topic["name"],
        "date": post_date,
        "completed_at": datetime.now().isoformat()
    })
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    next_sun = get_next_sunday()
    topic, idx, _ = get_next_weekly_topic()
    print("=" * 60)
    print(f"LỊCH TỰ ĐỘNG CHỦ NHẬT CHO @minhkwan")
    print("=" * 60)
    print(f"Ngày xuất bản kế tiếp: {next_sun} (Chủ Nhật)")
    print(f"Chủ đề tuần thứ {idx + 1}/10: {topic['name']} (ID: {topic['id']})")
    print(f"Quy chuẩn thư mục xuất bản: post-automation/content/{next_sun[:7]}/{next_sun[8:]}/")
    print("=" * 60)
