# HỆ THỐNG TỰ ĐỘNG TẠO INSTAGRAM CAROUSEL (@minhkwan)

Hệ thống sản xuất nội dung Instagram Carousel 2K HD tự động theo hệ thống nhận diện thương hiệu độc quyền của **@minhkwan**.

---

## 1. Cấu Trúc Thư Mục Tối Giản & Trực Quan (Simple & Clean Architecture)

Tối ưu theo nguyên tắc **All-in-One theo ngày**, loại bỏ các thư mục rườm rà phân mảnh:

```
post-automation/
├── assets/                  # TÀI NGUYÊN DÙNG CHUNG (Cố định, không xóa)
│   ├── celebrities/         # Chân dung người nổi tiếng chuẩn đã tách nền (Leonardo, Elon Musk, Jobs...)
│   ├── characters/          # Mascot chuẩn (@minhkwan & mèo xám)
│   ├── fonts/               # Font chữ thương hiệu (Mali-Bold, Mali-SemiBold)
│   └── icons/               # Icons dùng chung (follow, save...)
│
├── configs/                 # CẤU HÌNH DÙNG CHUNG
│   ├── settings.json        # Thông số màu sắc, canvas 2148x2700, font sizes
│   └── TEMPLATE_STORYBOARD.md # Kịch bản mẫu để tạo bài đăng mới
│
├── content/                 # NỘI DUNG CHÍNH (ALL-IN-ONE THEO NGÀY)
│   └── YYYY-MM/
│       └── DD/              # Thư mục duy nhất chứa trọn gói bài viết của ngày đó:
│           ├── post.json            # Cấu hình kịch bản dữ liệu
│           ├── caption.txt          # Bài đăng đa kênh ngắn gọn (<500 ký tự chuẩn Threads)
│           ├── YYYY-MM-DD-1.png     # Slide 1 (Bìa Hook 2K HD)
│           ├── YYYY-MM-DD-2.png     # Slide 2
│           ├── YYYY-MM-DD-3.png     # Slide 3
│           ├── ...
│           └── YYYY-MM-DD-10.png    # Slide 10 (CTA)
│
├── src/                     # ĐỘNG CƠ XỬ LÝ (Code lõi dùng chung)
│   ├── renderer.py          # Engine vẽ ảnh 2K HD (Pillow) với Vertical Mid-Zone Centering
│   ├── captions.py          # Trình sinh bài viết ngắn gọn, nguyên bản 100%
│   └── utils.py             # Tiện ích màu sắc, đường dẫn
│
├── temp/                    # VÙNG NHÁP & TẠM THỜI (Xóa định kỳ để giải phóng bộ nhớ)
│   └── YYYY-MM/
│       └── DD/
│           ├── drafts/      # Bản render thử nghiệm, mockup so sánh bố cục
│           └── cutouts/     # File ảnh tách nền 1 lần, ảnh tải về nháp
│
├── generate.py              # CLI điều khiển chính: python generate.py
└── README.md                # Tài liệu quy chuẩn này
```

---

## 2. Quy Chuẩn Đặt Tên File & Bài Viết

1. **Tên file ảnh xuất bản**:
   - Định dạng ngắn gọn: `<YYYY-MM-DD>-<number>.png`
   - Ví dụ ngày 07/11/2026:
     - `2026-11-07-1.png` (Slide Bìa)
     - `2026-11-07-2.png`
     - ...
     - `2026-11-07-10.png` (Slide CTA)
2. **File bài viết**:
   - `caption.txt` nằm trực tiếp ngay trong thư mục ngày: `content/YYYY-MM/DD/caption.txt`.
   - Độ dài < 500 ký tự (chuẩn Threads), 100% nguyên bản, copy-paste được ngay cho Threads, Instagram, TikTok, Facebook.
3. **Thư mục nháp (temp)**:
   - File dùng 1 lần, thử nghiệm, test layout đều lưu vào `temp/YYYY-MM/DD/drafts/` hoặc `temp/YYYY-MM/DD/cutouts/`.
   - Có thể xóa sạch toàn bộ thư mục `temp/` bất kỳ lúc nào mà không làm ảnh hưởng dữ liệu chính.

---

## 3. Lệnh Vận Hành

```bash
# 1. Tự động tìm và xuất bài đăng mới nhất trong content/
python post-automation/generate.py

# 2. Xuất bài cho một ngày cụ thể
python post-automation/generate.py --date 2026-11-07

# 3. Chỉ định trực tiếp file cấu hình
python post-automation/generate.py --post post-automation/content/2026-11/07/post.json
```
