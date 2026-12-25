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

## 4. Format 4 — Hai lựa chọn

Mỗi slide có hai cảnh xếp dọc. Cảnh trên đưa ra lựa chọn quen thuộc, cảnh dưới đưa ra một cách khác để dùng cùng khoản tiền hoặc thời gian. Mở bài bằng một cặp dễ hiểu và dùng cùng bố cục cho CTA ở cuối. Số slide có thể thay đổi theo nội dung.

Sao chép [mẫu Format 4](configs/TEMPLATE_FORMAT_4.json) thành `content/YYYY-MM/DD/post.json`. Đổi `date`, `post_id`, nội dung và đường dẫn ảnh mẫu trước khi chạy. Mỗi slide có đúng hai phần tử trong `scenes`, theo thứ tự trên rồi dưới.

- `image` là đường dẫn đến ảnh nền của cảnh. Có thể dùng đường dẫn tuyệt đối hoặc đường dẫn từ thư mục `post-automation`. Ảnh được cắt giữa để lấp đầy khung ngang khoảng 1,7:1. Chuẩn bị ảnh chưa gắn chữ và đặt chi tiết chính gần giữa khung.
- `text` là một dòng ngắn cho mỗi cảnh. Renderer đặt chữ trắng trên nền tối dần để giữ độ tương phản.
- `logo` là đường dẫn ảnh tùy chọn, ưu tiên PNG trong suốt. Logo nằm bên trái dòng chữ.

Chạy từ thư mục cha của `post-automation`.

```bash
python post-automation/generate.py --date YYYY-MM-DD
```

## 5. Format 2 — Đồ họa minh họa

Slide nội dung có thể dùng biểu đồ thanh, sơ đồ tư duy hoặc bảng. Thêm `graphic` vào slide để chọn một preset hoặc truyền dữ liệu của bài. Mascot tự thu theo khoảng trống dưới phần chữ. [Xem thư viện visual và mẫu cấu hình](assets/visuals/README.md).
