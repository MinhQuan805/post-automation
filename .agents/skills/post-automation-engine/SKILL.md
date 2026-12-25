---
name: post-automation-engine
description: Hướng dẫn kỹ thuật vận hành CLI post-automation, cấu hình JSON dữ liệu, render ảnh 2K HD tự động theo hệ thống độc quyền của Minh Kwan (@minhkwan), quản lý thư mục xuất bản theo chuẩn năm-tháng/ngày (output/posts/YYYY-MM/DD/), cô lập nhân vật theo post (assets/characters/posts/<post_id>/), và thư mục cách ly nháp (temp/). Bao gồm các lệnh CLI, xử lý lỗi font UTF-8, định dạng ảnh palette, smart word-wrap, dynamic vertical balance và kiểm tra chất lượng kết xuất.
---

# Post Automation Engine Skill (Minh Kwan Pipeline Operations)

Skill hướng dẫn **vận hành hệ thống kỹ thuật, cấu hình tham số, kết xuất đồ họa tự động và quản lý file hệ thống** của bộ công cụ `post-automation` độc quyền của **Minh Kwan (@minhkwan)**.

> [!NOTE]
> **TÀI LIỆU CHIẾN LƯỢC NỀN TẢNG**: Mọi nội dung dữ liệu được đưa vào engine kết xuất phải tuân thủ nghiêm ngặt tài liệu `D:\Work\Marketing\Post & Carousel\post-automation\docs\Hệ thống Content.docx` *(hoặc `post-automation/docs/Hệ thống Content.docx`)* về độ dài câu từ (micro-copy), tính chuẩn xác và văn phong thương hiệu.

---

## 1. Cấu trúc Thư mục Chuẩn (All-in-One Content & Structured Temp)

```text
post-automation/
├── configs/
│   ├── settings.json                 # Cấu hình canvas 2K, font, màu sắc, storage
│   └── TEMPLATE_STORYBOARD.md        # Kịch bản markdown mẫu
├── assets/                           # TÀI NGUYÊN DÙNG CHUNG CỐ ĐỊNH (KHÔNG XÓA)
│   ├── celebrities/                  # Chân dung người nổi tiếng đã tách nền (_cutout.png)
│   ├── characters/                   # Kho mascot 16-pixel art độc quyền (@minhkwan & mèo)
│   ├── fonts/                        # Font Mali hỗ trợ tiếng Việt
│   └── icons/                        # Icon follow & save
├── content/                          # NỘI DUNG CHÍNH (ALL-IN-ONE THEO NGÀY)
│   └── YYYY-MM/
│       └── DD/                       # Thư mục duy nhất chứa toàn bộ bài viết ngày đó:
│           ├── post.json             # Cấu hình kịch bản dữ liệu
│           ├── caption.txt           # Bài đăng đa kênh ngắn gọn (< 500 ký tự chuẩn Threads)
│           ├── YYYY-MM-DD-1.png      # Slide 1 (Bìa Hook 2K HD)
│           ├── YYYY-MM-DD-2.png      # Slide 2
│           ├── ...
│           └── YYYY-MM-DD-10.png     # Slide 10 (CTA)
├── temp/                             # THƯ MỤC CÁCH LY NHÁP (XÓA ĐỊNH KỲ GIẢI PHÓNG BỘ NHỚ)
│   └── YYYY-MM/
│       └── DD/
│           ├── drafts/               # Bản render thử nghiệm, mockup so sánh bố cục
│           └── cutouts/              # File ảnh tách nền 1 lần, ảnh tải về nháp
├── src/
│   ├── renderer.py                   # Engine vẽ ảnh 2K HD Minh Kwan Style
│   ├── captions.py                   # Bộ tạo bài đăng ngắn gọn nguyên bản 100%
│   └── utils.py                      # Chuyển đổi màu hex, phân tích đường dẫn ngày tháng
├── sunday_scheduler.py               # Lập lịch xoay vòng 10 chủ đề tự động vào Chủ Nhật
└── generate.py                       # CLI chính thực thi kết xuất toàn bộ bài post
```

---

## 2. Quy Chuẩn Đường Dẫn & Đặt Tên File

1. **Thư mục bài viết All-in-One**:
   - `post-automation/content/YYYY-MM/DD/` (Ví dụ: `content/2026-11/07/`).
   - Chứa cả `post.json`, `caption.txt` và toàn bộ ảnh cuối.
2. **Quy chuẩn đặt tên file ảnh**:
   - Cú pháp: `<YYYY-MM-DD>-<number>.png`
   - Ví dụ: `2026-11-07-1.png`, `2026-11-07-2.png` ... `2026-11-07-10.png`.
3. **Bài đăng Caption**:
   - `caption.txt` đi cùng thư mục ngày, độ dài < 500 ký tự chuẩn Threads, copy-paste ngay.
4. **Thư mục temp có cấu trúc**:
   - `temp/YYYY-MM/DD/drafts/` và `temp/YYYY-MM/DD/cutouts/` giúp cách ly file nháp.
   - Toàn bộ thư mục `temp/` an toàn 100% để xóa định kỳ.
   - **Chỉ dừng lại ở thư mục Ngày (`DD`)**.
   - **TUYỆT ĐỐI KHÔNG TẠO THÊM SUBFOLDER BÊN TRONG THƯ MỤC NGÀY**.
   - Tên file bên trong: `NN_<slug_mo_ta>.png` (đánh số 2 chữ số: 01, 02, ..., 10).

2. **Cô lập Nhân vật theo Post (`assets/characters/posts/<post_id>/`)**:
   - Mỗi bài post `<post_id>` bắt buộc có 1 thư mục riêng để lưu trữ nhân vật.
   - `MinhKwanPostRenderer` tự động kiểm tra thư mục riêng này trước:
     `assets/characters/posts/<post_id>/<character_file>`
     Nếu tìm thấy sẽ nạp ngay, giúp mỗi bài post hoàn toàn độc lập và không bị xung đột tài nguyên.

3. **Khu Vực Nháp Cách Ly (`temp/`)**:
   - Mọi ảnh thô sinh ra từ AI, ảnh crop thử nghiệm, ảnh trước khi tách nền phải lưu vào: `post-automation/temp/`.
   - Giữ workspace sạch sẽ, không tạo file bừa bãi.

---

## 3. Các Lệnh Vận Hành CLI (Commands Reference)

```bash
# Render bài đăng từ file JSON:
python post-automation/generate.py --post post_01_selling_feelings.json

# Tách nền nhanh bằng Rembg:
python -c "import rembg, PIL.Image; rembg.remove(PIL.Image.open('post-automation/temp/raw.jpg')).save('post-automation/assets/characters/posts/<post_id>/NN_<slug>.png')"

# Chạy lập lịch Chủ Nhật:
python post-automation/sunday_scheduler.py
```

---

## 4. Xử Lý Kỹ Thuật Trong Engine (`renderer.py`)

1. **Subtitle to 115pt & Smart Word-Wrap**:
   - Khi một dòng dài hơn `1708px`, tự động tách đôi câu tại khoảng trắng trung tâm để giữ cỡ chữ 115pt cực to rõ mà vẫn đảm bảo lề hai bên luôn cách xa hơn `240px`.
2. **Dynamic Vertical Balance (Chống che chữ & nhân vật)**:
   - Khi có 4 dòng text: Tự động điều chỉnh `body_size = 105`, `spacing = 130`, `body_y_start = 1040`. Đảm bảo khoảng cách an toàn với đỉnh đầu nhân vật luôn **> 100px**.
   - Khi có 3 dòng text: `body_size = 112`, `spacing = 145`, `body_y_start = 1100`.
   - Khi có 2 dòng text: `body_size = 115`, `spacing = 155`, `body_y_start = 1200`.
3. **Auto-crop Alpha**: Loại bỏ toàn bộ viền trong suốt thừa xung quanh nhân vật và logo trước khi căn giữa vào bố cục.
4. **Palette Mode P to RGBA**: Tự động chuyển đổi các file ảnh Indexed/Palette sang RGBA sắc nét trước khi ghép.
