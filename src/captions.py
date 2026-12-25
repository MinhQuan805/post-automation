# -*- coding: utf-8 -*-
"""
Concise & Punchy Universal Caption Generator for Minh Kwan (@minhkwan)
Optimized for Threads (under 500 chars), Instagram, TikTok, and Facebook.
Keeps only the core philosophy and hook, omitting slides' internal content.
"""

import os

def generate_omnichannel_captions(post_data, output_dir):
    """
    Generate 1 concise universal caption (caption.txt, BAI_DANG.txt)
    and an omnichannel breakdown (captions.md).
    """
    author = post_data.get("author", "@minhkwan")
    slides = post_data.get("slides", [])

    cover_slide = slides[0] if slides else {}
    if cover_slide.get("type") == "cover":
        c_title = cover_slide.get("title", "")
        c_accent = cover_slide.get("accent", "")
        title_display = f"{c_title} - {c_accent}" if c_title and c_accent else "Khách hàng thực sự mua điều gì từ bạn?"
    else:
        title_display = post_data.get("title", "Khách hàng thực sự mua điều gì từ bạn?")

    # =========================================================================
    # 1 MẪU ĐĂNG CHUNG SÁNG TẠO - NGUYÊN BẢN CHO MỌI NỀN TẢNG (THREADS, IG, TIKTOK, FB)
    # Tối ưu chuẩn Threads (< 500 ký tự), tuyệt đối không copy/dịch rập khuôn
    # LƯU Ý BẮT BUỘC: KHÔNG dùng @minhkwan trong caption (hashtag #minhkwan luon dung dau dong hashtag)
    # (@minhkwan chỉ là dấu hiệu nhận diện trên slide ảnh, không tag trong bài viết)
    # =========================================================================
    if post_data.get("caption"):
        universal_caption = post_data["caption"].strip()
    else:
        universal_caption = """Khách hàng không mua sản phẩm của bạn. Họ mua phiên bản tốt hơn của chính mình khi sở hữu nó.

Nếu lời chào hàng chỉ xoay quanh tính năng và giá, bạn đang buộc họ suy nghĩ bằng logic. Nhưng quyết định rút ví luôn bắt đầu từ cảm xúc và sự tự tôn.

Đừng cố bán món hàng — hãy bán cảm giác họ muốn trở thành.

10 slide này sẽ thay đổi cách bạn định vị sản phẩm.
Lưu lại & theo dõi kênh để nhận bài học thực chiến mỗi ngày.

#kinhdoanh #marketing #startup #ai"""

    # Markdown format
    full_md = f"""# BÀI ĐĂNG HOÀN CHỈNH - {author}
**Chủ đề**: {title_display}
**Định dạng**: Ngắn gọn, súc tích, tối ưu Threads (< 500 ký tự), dùng chung cho IG, TikTok, FB

---

## 🌟 1 MẪU ĐĂNG DUY NHẤT (Copy & Dán Ngay Lên Mọi Nền Tảng)
```text
{universal_caption.strip()}
```

---

## 📌 Ghi Chú Phân Phối Nền Tảng:
- **Threads**: Dưới 350 ký tự (giới hạn 500 ký tự), súc tích, nhịp điệu nhanh.
- **Instagram**: Ngắn gọn, nhường trọn vẹn điểm chạm cho 10 slide ảnh.
- **TikTok**: Gọn gàng trên màn hình điện thoại, dễ đọc lướt.
- **Facebook**: Đánh trúng tâm lý, kích thích lưu bài (Save) và Follow.
"""

    # Lưu duy nhất file caption.txt trực tiếp vào thư mục ngày của bài viết (content/YYYY-MM/DD/)
    universal_path = os.path.join(output_dir, "caption.txt")
    with open(universal_path, "w", encoding="utf-8") as f:
        f.write(universal_caption.strip())

    print(f"[Captions] Đã lưu caption.txt vào thư mục bài viết: {universal_path}")
    return universal_path
