# -*- coding: utf-8 -*-
"""
Generate a batch of Instagram Carousel Posts for the upcoming N days
according to Minh Kwan Signature System (@minhkwan).

Key Rules:
- 60% Focus on Hook Slide 1 (Curiosity Gap, Pattern Interrupt, Celebrity, Contrarian Title & Accent).
- 3 to 10 slides per post depending on the depth of the topic.
- Dynamic character sprites and rich props.
- All-in-One folder: content/YYYY-MM/DD/ (post.json, caption.txt, YYYY-MM-DD-<N>.png).

Usage:
    python post-automation/batch_generator.py --days 7
    python post-automation/batch_generator.py --days 7 --start-date 2026-11-09
"""

import os
import sys
import argparse
import json
from datetime import datetime, timedelta

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from generate import generate_post
from sunday_scheduler import OFFICIAL_TOPICS, get_current_topic_state, advance_topic_state

# Curated 60% High-Converting Hooks & Storyboards tailored for 10 strategic topics
STRATEGIC_PRESETS = {
    "crm": {
        "title": "Bí mật giữ chân khách hàng",
        "accent": "không mua vì giảm giá",
        "celebrity": "post-automation/assets/celebrities/steve_jobs_cutout.png",
        "slides_count": 6,
        "caption_hook": "Chi phí tìm 1 khách hàng mới đắt gấp 5 lần giữ chân 1 khách hàng cũ.",
        "slides": [
            {
                "slide_number": 1,
                "type": "cover",
                "slug": "cover_crm",
                "title": "Khách hàng trung thành",
                "accent": "không mua vì rẻ",
                "cover_duo": {
                    "left": "post-automation/assets/celebrities/steve_jobs_cutout.png",
                    "right": "post-automation/assets/celebrities/elon_musk_tuxedo_cutout.png"
                }
            },
            {
                "slide_number": 2,
                "type": "content",
                "slug": "apple_ecosystem",
                "title": "Bán cho người dùng Apple",
                "accent": "hệ sinh thái",
                "brand": {"type": "apple", "label": "Apple"},
                "body": ["Họ không mua một chiếc máy mới.", "Họ mua sự liền mạch không bao giờ muốn rời đi."],
                "character_file": "02_apple_laptop.png"
            },
            {
                "slide_number": 3,
                "type": "content",
                "slug": "hubspot_clarity",
                "title": "Bán cho người quản lý",
                "accent": "sự rõ ràng",
                "brand": {"type": "hubspot", "label": "HubSpot"},
                "body": ["Họ không mua phần mềm lưu dữ liệu.", "Họ mua cảm giác làm chủ dòng doanh thu."],
                "character_file": "03_hubspot_crm.png"
            },
            {
                "slide_number": 4,
                "type": "content",
                "slug": "skool_tribe",
                "title": "Bán cho người học",
                "accent": "bộ lạc đồng điệu",
                "brand": {"type": "skool", "label": "Skool"},
                "body": ["Họ không mua những video bài giảng.", "Họ mua cảm giác thuộc về một cộng đồng cùng chí hướng."],
                "character_file": "04_skool_community.png"
            },
            {
                "slide_number": 5,
                "type": "content",
                "slug": "aftercare_retention",
                "title": "Khách hàng rời đi",
                "accent": "khi bị lãng quên",
                "brand": {"type": "message", "label": "Quan tâm sau bán"},
                "body": ["Khách hàng hiếm khi rời đi vì đối thủ rẻ hơn.", "Họ rời đi vì cảm giác mình không còn quan trọng."],
                "character_file": "05_aftercare_care.png"
            },
            {
                "slide_number": 6,
                "type": "cta",
                "slug": "cta_crm",
                "title": "Giữ chân khách hàng",
                "accent": "là vũ khí bí mật",
                "brand": {"type": "follow", "label": "Follow"},
                "body": ["Tìm khách mới đắt gấp 5 lần giữ khách cũ.", "Lưu lại & theo dõi kênh để học kinh doanh mỗi ngày."],
                "character_file": "06_cta_follow.png"
            }
        ]
    },
    "startup": {
        "title": "Nghịch lý khởi nghiệp tinh gọn",
        "accent": "càng vội càng chết",
        "celebrity": "post-automation/assets/celebrities/sam_altman_cutout.png",
        "slides_count": 5,
        "caption_hook": "90% startup chết không phải vì thiếu ý tưởng, mà vì xây thứ không ai thực sự cần.",
        "slides": [
            {
                "slide_number": 1,
                "type": "cover",
                "slug": "cover_startup",
                "title": "Khởi nghiệp thành công",
                "accent": "không cần vốn lớn",
                "celebrity": "sam_altman",
                "celebrity_file": "post-automation/assets/celebrities/sam_altman_cutout.png"
            },
            {
                "slide_number": 2,
                "type": "content",
                "slug": "stripe_mvp",
                "title": "Bán cho nhà khởi nghiệp",
                "accent": "sự tinh gọn",
                "brand": {"type": "stripe", "label": "Stripe"},
                "body": ["Họ không mua công nghệ cao siêu.", "Họ mua 7 dòng code giúp thu tiền ngay trong ngày."],
                "character_file": "02_apple_laptop.png"
            },
            {
                "slide_number": 3,
                "type": "content",
                "slug": "notion_flow",
                "title": "Bán cho người kiến tạo",
                "accent": "sự tự do",
                "brand": {"type": "notion", "label": "Notion"},
                "body": ["Họ không mua phần mềm ghi chép.", "Họ mua không gian xây dựng đế chế từ con số không."],
                "character_file": "03_hubspot_crm.png"
            },
            {
                "slide_number": 4,
                "type": "content",
                "slug": "claude_velocity",
                "title": "Bán cho người tốc độ",
                "accent": "đòn bẩy 10x",
                "brand": {"type": "claude", "label": "Claude AI"},
                "body": ["Họ không mua một công cụ chat.", "Họ mua năng suất của đội ngũ 10 kỹ sư hàng đầu."],
                "character_file": "04_skool_community.png"
            },
            {
                "slide_number": 5,
                "type": "cta",
                "slug": "cta_startup",
                "title": "Khởi nghiệp tinh gọn",
                "accent": "hành động ngay",
                "brand": {"type": "follow", "label": "Follow"},
                "body": ["Đừng tìm ý tưởng hoàn hảo. Hãy giải quyết nỗi đau thật.", "Lưu lại & theo dõi kênh để học kinh doanh thực chiến."],
                "character_file": "06_cta_follow.png"
            }
        ]
    },
    "business": {
        "title": "Bản chất của dòng tiền",
        "accent": "doanh thu là ảo tưởng",
        "celebrity": "post-automation/assets/celebrities/warren_buffett_cutout.png",
        "slides_count": 5,
        "caption_hook": "Doanh thu là hào nhoáng, lợi nhuận là tỉnh táo, nhưng dòng tiền mới là oxy sống còn.",
        "slides": [
            {
                "slide_number": 1,
                "type": "cover",
                "slug": "cover_cashflow",
                "title": "Bí mật dòng tiền",
                "accent": "lợi nhuận là ảo",
                "celebrity": "warren_buffett",
                "celebrity_file": "post-automation/assets/celebrities/warren_buffett_cutout.png"
            },
            {
                "slide_number": 2,
                "type": "content",
                "slug": "cash_safety",
                "title": "Bán cho nhà đầu tư",
                "accent": "sự an toàn",
                "brand": {"type": "apple", "label": "Dòng tiền"},
                "body": ["Họ không mua lời hứa nhân đôi tài khoản.", "Họ mua chiếc phao cứu sinh bảo vệ gia đình qua giông bão."],
                "character_file": "03_hubspot_crm.png"
            },
            {
                "slide_number": 3,
                "type": "content",
                "slug": "pricing_power",
                "title": "Bán cho người sành điệu",
                "accent": "vị thế độc tôn",
                "brand": {"type": "rolex", "label": "Rolex"},
                "body": ["Họ không mua cỗ máy đếm giờ.", "Họ mua tấm vé bước vào căn phòng của những người dẫn đầu."],
                "character_file": "02_apple_laptop.png"
            },
            {
                "slide_number": 4,
                "type": "content",
                "slug": "margin_retention",
                "title": "Bán cho chủ kinh doanh",
                "accent": "biên lợi nhuận",
                "brand": {"type": "hubspot", "label": "Biên lợi nhuận"},
                "body": ["Họ không mua doanh thu hàng trăm tỷ.", "Họ mua giấc ngủ ngon không lo nợ lương cuối tháng."],
                "character_file": "05_aftercare_care.png"
            },
            {
                "slide_number": 5,
                "type": "cta",
                "slug": "cta_cashflow",
                "title": "Làm chủ dòng tiền",
                "accent": "bảo vệ doanh nghiệp",
                "brand": {"type": "follow", "label": "Follow"},
                "body": ["Người nghiệp dư nhìn doanh số. Bậc thầy nhìn dòng tiền.", "Lưu lại & theo dõi kênh để học kinh doanh mỗi ngày."],
                "character_file": "06_cta_follow.png"
            }
        ]
    },
    "he_thong_kinh_doanh": {
        "title": "Hệ thống tự vận hành",
        "accent": "không cần có mặt bạn",
        "celebrity": "post-automation/assets/celebrities/jensen_huang_cutout.png",
        "slides_count": 6,
        "caption_hook": "Nếu doanh nghiệp không thể sống thiếu bạn 30 ngày, bạn không sở hữu doanh nghiệp — bạn chỉ sở hữu một công việc cực nhọc.",
        "slides": [
            {
                "slide_number": 1,
                "type": "cover",
                "slug": "cover_system",
                "title": "Doanh nghiệp tự chạy",
                "accent": "giải phóng bản thân",
                "celebrity": "jensen_huang",
                "celebrity_file": "post-automation/assets/celebrities/jensen_huang_cutout.png"
            },
            {
                "slide_number": 2,
                "type": "content",
                "slug": "sop_structure",
                "title": "Bán cho người làm chủ",
                "accent": "quy trình chuẩn",
                "brand": {"type": "notion", "label": "Notion SOP"},
                "body": ["Họ không mua cuốn cẩm nang dày cộp.", "Họ mua sự an tâm khi nhân viên mới làm việc chuẩn chỉ như chuyên gia."],
                "character_file": "04_skool_community.png"
            },
            {
                "slide_number": 3,
                "type": "content",
                "slug": "automation_flow",
                "title": "Bán cho người bận rộn",
                "accent": "tự động hóa",
                "brand": {"type": "n8n", "label": "n8n Workflow"},
                "body": ["Họ không mua những câu lệnh phức tạp.", "Họ mua giấc ngủ trọn vẹn trong khi hệ thống tự chốt đơn."],
                "character_file": "03_hubspot_crm.png"
            },
            {
                "slide_number": 4,
                "type": "content",
                "slug": "delegation_trust",
                "title": "Bán cho nhà quản lý",
                "accent": "sự ủy quyền",
                "brand": {"type": "skool", "label": "Đội ngũ"},
                "body": ["Họ không mua sự giám sát từng giờ.", "Họ mua niềm tin và thời gian ăn tối cùng gia đình."],
                "character_file": "05_aftercare_care.png"
            },
            {
                "slide_number": 5,
                "type": "content",
                "slug": "scale_flywheel",
                "title": "Bán cho người mở rộng",
                "accent": "đòn bẩy quy mô",
                "brand": {"type": "stripe", "label": "Tăng trưởng"},
                "body": ["Họ không mua thêm nhân sự đắt đỏ.", "Họ mua bánh đà tự sinh lợi nhuận không giới hạn."],
                "character_file": "02_apple_laptop.png"
            },
            {
                "slide_number": 6,
                "type": "cta",
                "slug": "cta_system",
                "title": "Xây dựng hệ thống",
                "accent": "tự do đích thực",
                "brand": {"type": "follow", "label": "Follow"},
                "body": ["Hệ thống tốt biến người bình thường thành phi thường.", "Lưu lại & theo dõi kênh để học quản trị thực chiến."],
                "character_file": "06_cta_follow.png"
            }
        ]
    },
    "ban_hang": {
        "title": "Nghệ thuật chốt đơn",
        "accent": "đừng bao giờ nài nỉ",
        "celebrity": "post-automation/assets/celebrities/alex_hormozi.png",
        "slides_count": 5,
        "caption_hook": "Bán hàng đỉnh cao không phải là thuyết phục ai mua gì, mà là làm cho họ cảm thấy ngớ ngẩn nếu từ chối.",
        "slides": [
            {
                "slide_number": 1,
                "type": "cover",
                "slug": "cover_sales",
                "title": "Chốt sale đỉnh cao",
                "accent": "không cần chào mời",
                "celebrity": "alex_hormozi",
                "celebrity_file": "post-automation/assets/celebrities/alex_hormozi.png"
            },
            {
                "slide_number": 2,
                "type": "content",
                "slug": "offer_irresistible",
                "title": "Bán cho người cân nhắc",
                "accent": "lời chào hàng",
                "brand": {"type": "skool", "label": "Grand Slam Offer"},
                "body": ["Họ không mua bản báo giá dài dòng.", "Họ mua một cam kết chắc chắn giải quyết triệt để nỗi đau."],
                "character_file": "06_cta_follow.png"
            },
            {
                "slide_number": 3,
                "type": "content",
                "slug": "listening_closers",
                "title": "Bán cho người khó tính",
                "accent": "sự lắng nghe",
                "brand": {"type": "hubspot", "label": "Tâm lý học"},
                "body": ["Họ không mua bài thuyết trình hoa mỹ.", "Họ mua cảm giác được thấu hiểu sâu sắc hơn cả người thân."],
                "character_file": "05_aftercare_care.png"
            },
            {
                "slide_number": 4,
                "type": "content",
                "slug": "urgency_real",
                "title": "Bán cho người chần chừ",
                "accent": "sự khẩn cấp",
                "brand": {"type": "apple", "label": "Cơ hội"},
                "body": ["Họ không mua chiếc đồng hồ đếm ngược.", "Họ mua sự hối tiếc nếu ngày mai cơ hội biến mất mãi mãi."],
                "character_file": "03_hubspot_crm.png"
            },
            {
                "slide_number": 5,
                "type": "cta",
                "slug": "cta_sales",
                "title": "Bán hàng bằng giá trị",
                "accent": "chốt deal tự nhiên",
                "brand": {"type": "follow", "label": "Follow"},
                "body": ["Bán hàng là phụng sự, không phải săn bắn.", "Lưu lại & theo dõi kênh để học bán hàng giá trị cao."],
                "character_file": "06_cta_follow.png"
            }
        ]
    },
    "cong_cu_quan_ly": {
        "title": "Dashboard quản trị 1 trang",
        "accent": "nhìn thấu doanh nghiệp",
        "celebrity": "post-automation/assets/celebrities/cillian_murphy_cutout.png",
        "slides_count": 5,
        "caption_hook": "Điều gì không đo lường được thì không thể cải thiện. 3 chỉ số này là sự khác biệt giữa sống sót và phá sản.",
        "slides": [
            {
                "slide_number": 1,
                "type": "cover",
                "slug": "cover_dashboard",
                "title": "Quản trị thông minh",
                "accent": "nhìn thấu số liệu",
                "celebrity": "cillian_murphy",
                "celebrity_file": "post-automation/assets/celebrities/cillian_murphy_cutout.png"
            },
            {
                "slide_number": 2,
                "type": "content",
                "slug": "notion_workspace",
                "title": "Bán cho người tổ chức",
                "accent": "trật tự tư duy",
                "brand": {"type": "notion", "label": "Notion"},
                "body": ["Họ không mua một bảng dữ liệu khô khan.", "Họ mua sự sáng suốt khi nhìn thấy từng mắt xích vận hành."],
                "character_file": "04_skool_community.png"
            },
            {
                "slide_number": 3,
                "type": "content",
                "slug": "slack_sync",
                "title": "Bán cho đội ngũ nhanh",
                "accent": "sự thông suốt",
                "brand": {"type": "message", "label": "Giao tiếp"},
                "body": ["Họ không mua hàng trăm thông báo nhức đầu.", "Họ mua sự liền mạch giúp giải quyết vấn đề trong 3 phút."],
                "character_file": "03_hubspot_crm.png"
            },
            {
                "slide_number": 4,
                "type": "content",
                "slug": "kpi_simplicity",
                "title": "Bán cho người điều hành",
                "accent": "chỉ số then chốt",
                "brand": {"type": "hubspot", "label": "Chỉ số North Star"},
                "body": ["Họ không mua 50 biểu đồ phức tạp.", "Họ mua 1 con số duy nhất quyết định sự sống còn của quý."],
                "character_file": "02_apple_laptop.png"
            },
            {
                "slide_number": 5,
                "type": "cta",
                "slug": "cta_dashboard",
                "title": "Đơn giản hóa quản trị",
                "accent": "làm chủ kết quả",
                "brand": {"type": "follow", "label": "Follow"},
                "body": ["Sự rõ ràng mang lại tốc độ. Tốc độ tạo ra lợi nhuận.", "Lưu lại & theo dõi kênh để nhận mẫu dashboard miễn phí."],
                "character_file": "06_cta_follow.png"
            }
        ]
    },
    "ai_agent": {
        "title": "Kỷ nguyên AI Agent tự chủ",
        "accent": "đội ngũ 0 đồng lương",
        "celebrity": "post-automation/assets/celebrities/elon_musk_tuxedo_cutout.png",
        "slides_count": 6,
        "caption_hook": "AI không thay thế bạn. Người biết vận hành 10 AI Agent chạy ngầm sẽ thay thế toàn bộ công ty của bạn.",
        "slides": [
            {
                "slide_number": 1,
                "type": "cover",
                "slug": "cover_ai_agent",
                "title": "Đế chế 1 người",
                "accent": "vận hành bằng AI",
                "cover_duo": {
                    "left": "post-automation/assets/celebrities/steve_jobs_cutout.png",
                    "right": "post-automation/assets/celebrities/elon_musk_tuxedo_cutout.png"
                }
            },
            {
                "slide_number": 2,
                "type": "content",
                "slug": "agent_research",
                "title": "Bán cho người nghiên cứu",
                "accent": "tốc độ thông tin",
                "brand": {"type": "claude", "label": "Claude 3.7"},
                "body": ["Họ không mua công cụ tìm kiếm đơn thuần.", "Họ mua năng lực đọc hiểu 1.000 báo cáo thị trường trong 10 giây."],
                "character_file": "03_hubspot_crm.png"
            },
            {
                "slide_number": 3,
                "type": "content",
                "slug": "agent_execution",
                "title": "Bán cho người hành động",
                "accent": "tác nhân tự trị",
                "brand": {"type": "python", "label": "AI Code Agent"},
                "body": ["Họ không mua phần mềm gõ code.", "Họ mua một cộng sự không bao giờ mệt mỏi tự động sửa lỗi và triển khai."],
                "character_file": "02_apple_laptop.png"
            },
            {
                "slide_number": 4,
                "type": "content",
                "slug": "agent_marketing",
                "title": "Bán cho nhà sáng tạo",
                "accent": "sản xuất 24/7",
                "brand": {"type": "chatgpt", "label": "Auto Content"},
                "body": ["Họ không mua các dòng chữ máy móc.", "Họ mua cỗ máy phân phối thông điệp đến hàng triệu người khi đang ngủ."],
                "character_file": "04_skool_community.png"
            },
            {
                "slide_number": 5,
                "type": "content",
                "slug": "agent_leverage",
                "title": "Bán cho người dẫn đầu",
                "accent": "sức mạnh vô tận",
                "brand": {"type": "skool", "label": "Solopreneur"},
                "body": ["Họ không mua thêm văn phòng rộng lớn.", "Họ mua doanh thu hàng triệu đô từ một chiếc laptop bên bờ biển."],
                "character_file": "05_aftercare_care.png"
            },
            {
                "slide_number": 6,
                "type": "cta",
                "slug": "cta_ai_agent",
                "title": "Làm chủ AI Agent",
                "accent": "dẫn đầu cuộc chơi",
                "brand": {"type": "follow", "label": "Follow"},
                "body": ["Tương lai thuộc về người biết chỉ huy dàn AI.", "Lưu lại & theo dõi kênh để cập nhật công nghệ AI mới nhất."],
                "character_file": "06_cta_follow.png"
            }
        ]
    }
}

def generate_upcoming_batch(num_days=7, start_date=None):
    if not start_date:
        # Default start from tomorrow
        start_dt = datetime.now() + timedelta(days=1)
    else:
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")

    print("=" * 65)
    print(f"BẮT ĐẦU TỰ ĐỘNG TẠO BÀI ĐĂNG CHO {num_days} NGÀY TIẾP THEO (@minhkwan)")
    print(f"Ngày bắt đầu: {start_dt.strftime('%Y-%m-%d')}")
    print(f"Trọng tâm: 60% chất xám nội dung dồn vào Hook Slide 1 (Thiết kế đồ họa phân bổ đồng đều)")
    print("=" * 65)

    topic_keys = list(STRATEGIC_PRESETS.keys())
    created_posts = []

    for i in range(num_days):
        current_dt = start_dt + timedelta(days=i)
        date_str = current_dt.strftime("%Y-%m-%d")
        year_month = current_dt.strftime("%Y-%m")
        day_str = current_dt.strftime("%d")

        # Pick topic preset in rotation
        preset_key = topic_keys[i % len(topic_keys)]
        preset = STRATEGIC_PRESETS[preset_key]

        out_dir = os.path.join(BASE_DIR, "content", year_month, day_str)
        os.makedirs(out_dir, exist_ok=True)
        post_json_path = os.path.join(out_dir, "post.json")

        post_data = {
            "post_id": f"post_{date_str.replace('-', '_')}_{preset_key}",
            "date": date_str,
            "title": f"{preset['title']} (Minh Kwan Style)",
            "author": "@minhkwan",
            "caption": (
                f"{preset['caption_hook']}\n\n"
                "Khách hàng không mua sản phẩm của bạn. Họ mua phiên bản tốt hơn của chính mình khi sở hữu nó.\n\n"
                f"{preset['slides_count']} slide này là chìa khóa bẻ gãy tư duy kinh doanh thông thường.\n"
                "Lưu lại & theo dõi kênh để nhận bài học thực chiến mỗi ngày.\n\n"
                "#kinhdoanh #marketing #startup #ai #tamly"
            ),
            "slides": preset["slides"]
        }

        # Write post.json
        with open(post_json_path, "w", encoding="utf-8") as f:
            json.dump(post_data, f, ensure_ascii=False, indent=2)

        print(f"\n[{i+1}/{num_days}] Đang xuất bài ngày {date_str} (Chủ đề: {preset_key.upper()} - {preset['slides_count']} slides)...")
        generate_post(post_json_path)
        created_posts.append((date_str, preset['title'], out_dir))

    print("\n" + "=" * 65)
    print(f"HOÀN THÀNH TẠO {len(created_posts)} BÀI ĐĂNG 2K HD CHO {num_days} NGÀY TIẾP THEO!")
    print("=" * 65)
    for d, t, path in created_posts:
        print(f" -> {d}: {t}")
        print(f"    Thư mục All-in-One: {path}")
    print("=" * 65)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate 7 Days Batch Posts")
    parser.add_argument("--days", type=int, default=7, help="Số lượng ngày muốn tạo (Mặc định: 7)")
    parser.add_argument("--start-date", default=None, help="Ngày bắt đầu (YYYY-MM-DD)")

    args = parser.parse_args()
    generate_upcoming_batch(num_days=args.days, start_date=args.start_date)
