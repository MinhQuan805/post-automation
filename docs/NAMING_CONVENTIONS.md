# NGUYÊN TẮC ĐẶT TÊN HỆ THỐNG (NAMING CONVENTIONS)

Tài liệu quy chuẩn toàn bộ nguyên tắc đặt tên cho thư mục, tập tin, tài nguyên đồ họa và dữ liệu kịch bản trong hệ thống `post-automation`.

---

## 1. Nguyên Tắc Cốt Lõi (Core Principles)

- **Định dạng ký tự**: Luôn dùng chữ cái viết thường không dấu (`kebab-case` hoặc `snake_case`), không dùng dấu cách, không ký tự đặc biệt.
- **Mô hình All-in-One theo ngày**: Toàn bộ dữ liệu của bài viết (cấu hình `post.json`, bài đăng `caption.txt`, toàn bộ ảnh cuối) gom trọn gói vào một thư mục ngày duy nhất `content/YYYY-MM/DD/`.
- **Đơn giản hóa tên file ảnh**: Tên ảnh theo ngày tháng cộng số thứ tự `-1`, `-2`, `-3` (Ví dụ: `2026-11-07-1.png`). Không dùng slug dài dòng.

---

## 2. Quy Chuẩn Đặt Tên Thư Mục (Directory Naming)

| Đối tượng | Quy tắc đường dẫn | Mục đích |
| :--- | :--- | :--- |
| **Nội dung chính (All-in-One)** | `content/YYYY-MM/DD/` | Chứa `post.json`, `caption.txt`, ảnh thành phẩm `YYYY-MM-DD-1.png`... |
| **Vùng tạm & nháp (Temp)** | `temp/YYYY-MM/DD/` | Chứa `drafts/` và `cutouts/`. Có thể xóa định kỳ bất cứ lúc nào |
| **Tài nguyên dùng chung (Assets)** | `assets/` | Chứa cố định: `celebrities/`, `characters/`, `fonts/`, `icons/` |
| **Cấu hình dùng chung (Configs)** | `configs/` | Chứa `settings.json`, `TEMPLATE_STORYBOARD.md` |
| **Kho Icon & Logo mở rộng** | `D:\Work\Marketing\Icon\<brand>.png` | Thư mục icon gốc chất lượng cao |

---

## 3. Quy Chuẩn Đặt Tên Tập Tin (File Naming)

### A. Hình ảnh xuất bản (Rendered Slides)
- **Cú pháp**: `<YYYY-MM-DD>-<number>.png`
- **Ví dụ**:
  - `2026-11-07-1.png` (Slide 1 - Bìa Hook)
  - `2026-11-07-2.png` (Slide 2)
  - `2026-11-07-3.png` (Slide 3)
  - ...
  - `2026-11-07-10.png` (Slide 10 - CTA)

### B. Bài đăng đính kèm (Caption)
- **Tên file cố định**: `caption.txt`
- **Vị trí**: Nằm ngay trong thư mục ngày `content/YYYY-MM/DD/caption.txt`.
- **Đặc điểm**: Ngắn gọn (< 500 ký tự), 100% nguyên bản, copy-paste ngay lên Threads, Instagram, TikTok, Facebook.

### C. Dữ liệu bài viết (Post Data)
- **Tên file cố định**: `post.json`
- **Vị trí**: Nằm ngay trong thư mục ngày `content/YYYY-MM/DD/post.json`.
