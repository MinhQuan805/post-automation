# QUY TRÌNH VẬN HÀNH CHUẨN (WORKFLOW SOP)

Tài liệu này định nghĩa quy trình 5 bước để sản xuất một bài đăng Instagram Carousel 2K HD hoàn chỉnh theo hệ thống độc quyền của **Minh Kwan (@minhkwan)**.

---

## Tổng quan Quy trình (SOP Overview)

```mermaid
flowchart TD
    A["Bước 1: Chọn Chủ Đề & Ý Tưởng"] --> B["Bước 2: Soạn Kịch Bản Storyboard"]
    B --> C["Bước 3: Duyệt Kịch Bản [APPROVED]"]
    C --> D["Bước 4: Lưu Trữ Nhân Vật Riêng Cho Bài Post<br/>assets/characters/library/posts/<post_id>/"]
    D --> E["Bước 5: Render 2K HD Tự Động<br/>output/posts/YYYY-MM/DD/"]
```

---

## Chi tiết Từng Bước Thực Thi

Với Format 2, chọn biểu đồ, sơ đồ tư duy hoặc bảng trong [thư viện visual](../assets/visuals/README.md) khi slide cần diễn giải dữ liệu hoặc quan hệ. Ghi mã preset và dữ liệu của bài vào `graphic`.

### Nhánh Format 4 — Hai lựa chọn

Chọn một trục so sánh như tiền, thời gian hoặc thói quen. Soạn hai cảnh cho từng slide, mở bài bằng cặp rõ nhất và kết bằng CTA hai cảnh. Chuẩn bị hai ảnh ngang cho mỗi slide rồi điền dữ liệu và render theo [hướng dẫn Format 4](../README.md#4-format-4--hai-lựa-chọn).

### Bước 1: Khởi Tạo Ý Tưởng & Chọn Người Nổi Tiếng Cho Bìa Hook
- **QUY TẮC TIÊN QUYẾT**: Bắt buộc đọc tài liệu `post-automation/docs/Hệ thống Content.docx` (`D:\Work\Marketing\Post & Carousel\post-automation\docs\Hệ thống Content.docx`) để nắm rõ định vị thương hiệu (@minhkwan / TailorFlow), chân dung khách hàng mục tiêu và toàn bộ nguyên tắc xây dựng Content trước khi lên ý tưởng.
- Xác định góc nhìn tâm lý học và nhóm đối tượng khách hàng mục tiêu theo các trụ cột nội dung của TailorFlow.
- Chọn chân dung người nổi tiếng phù hợp cho Slide 1 Bìa Hook từ `assets/celebrities/`.

### Bước 2: Soạn Kịch Bản & Phương Án Thiết Kế (Drafting Storyboard)
- Tạo file tại: `content/storyboards/YYYY-MM-DD_<post_id>.md`.
- Viết 10 slide theo công thức tương phản 2 dòng:
  - Dòng 1: `Họ không mua [Tính năng/Sản phẩm vật lý].`
  - Dòng 2: `Họ mua [Cảm giác/Sự chuyển hóa/Vị thế].`
  - **NGUYÊN TẮC BẮT BUỘC**: Tuyệt đối **không dùng từ "chúng"** khi nói về trẻ em (thay bằng `Trẻ con`, `Tụi nhỏ`).
- Kiểm tra danh mục icon từ `D:\Work\Marketing\Icon`.

### Bước 3: Duyệt Kịch Bản (Review & Approval)
- User duyệt câu chữ tiếng Việt, nhịp điệu tương phản và sự phù hợp của nhân vật.
- Chuyển trạng thái file kịch bản sang `[APPROVED]`.

### Bước 4: Lưu Trữ Nhân Vật Riêng Cho Bài Post (Dedicated Post Folder)
- **QUY TẮC BẮT BUỘC VỀ TÍNH NGĂN NẮP**:
  Mỗi bài post phải có **1 folder riêng** để lưu trữ toàn bộ hình ảnh nhân vật của bài post đó:
  `post-automation/assets/characters/library/posts/<post_id>/`
- Nhân vật và mèo xám bám tạo hình 16-bit pixel art trong `assets/characters/library/poses/`. Tra các tiểu cảnh đã phân loại trong `assets/characters/README.md`.
- Đặt tên file theo slide: `02_dan_ong.png`, `03_phu_nu.png`, ..., `10_cta.png`.
- Tuyệt đối không để lẫn lộn các file nhân vật ra ngoài thư mục gốc làm rối hệ thống.

### Bước 5: Chuyển Đổi Data & Render Ảnh Tự Động (Automation)
- Lưu thông tin vào file cấu hình: `content/posts_data/<post_id>.json`.
- Mở terminal và thực thi lệnh:
  ```bash
  python post-automation/generate.py --post <post_id>.json
  ```
- Hệ thống tự động:
  - Tạo cấu trúc phân cấp `năm-tháng/ngày`: `output/posts/YYYY-MM/DD/` (dừng ở ngày, không tạo thêm subfolder).
  - Lấy logo thương hiệu trực tiếp từ `D:\Work\Marketing\Icon`.
  - Cắt và căn chỉnh tỷ lệ nhân vật đứng thẳng chân trên đường kẻ sàn.
  - Subtitle to rõ 115pt, tự động ngắt dòng thông minh (Smart Word-Wrap) nếu câu dài để không chạm viền.
  - Xuất trọn bộ 10 slide 2K Ultra HD (2148 x 2700 px).

---

## 6. Quy Tắc Chu Kỳ Luân Phiên 5 Bài (The 5-Post Cadence & Alternating Formats Rule)
Quy trình sản xuất bài đăng áp dụng chu kỳ luân phiên 5 bài để tối ưu nhận diện thương hiệu cá nhân Founder, duy trì sự hấp dẫn thị giác và tránh nhàm chán:

1. **Tần suất Celeb: Đúng 1 trong 5 bài (20%)**:
   - Dùng cho đúng 1 bài (ưu tiên bài chủ đề AI, công nghệ đột phá hoặc hệ thống lớn).
   - Bắt buộc áp dụng bố cục **Celeb Trio**: 2 Celebs 2 bên (`720px`) + 1 Mascot ở giữa (`550px`), tiếp đất trên baseline (`grounded: true, bottom_offset: 20`).
   - Xoay vòng lãnh đạo công nghệ (Sam Altman, Dario Amodei, Jensen Huang, Elon Musk...), tuyệt đối không lặp lại Steve Jobs hay 1 gương mặt liên tục.

2. **Chu kỳ Luân phiên 5 Bài**:
   - **Bài 1 (Lẻ)**: Slide 1 = Mascot Solo Hook (`1020px`) ➔ Slide Cuối (CTA) = Mặt thật Minh Kwan Solo (`1100px`, `bottom_offset: 0`).
   - **Bài 2 (Chẵn)**: Slide 1 = Mặt thật Minh Kwan Solo Hook (`1100px`, `bottom_offset: 0`) ➔ Slide Cuối (CTA) = Mascot Solo CTA (`850px`).
   - **Bài 3 (Lẻ - Celeb Trio)**: Slide 1 = Celeb Trio (2 Celebs 720px + Mascot giữa 550px) ➔ Slide Cuối (CTA) = Mặt thật Minh Kwan Solo (`1100px`).
   - **Bài 4 (Chẵn)**: Slide 1 = Mặt thật Minh Kwan Solo Hook (`1100px`, `bottom_offset: 0`) ➔ Slide Cuối (CTA) = Mascot Solo CTA (`850px`).
   - **Bài 5 (Lẻ)**: Slide 1 = Mascot Solo Hook (`1020px`) ➔ Slide Cuối (CTA) = Mặt thật Minh Kwan Solo (`1100px`, `bottom_offset: 0`).

3. **Quy Chuẩn Mặt Thật Minh Kwan**:
   - Dùng file `post-automation/assets/me.png` (sạch nền, upscale 3x Lanczos sắc nét `1332 x 1104 px`).
   - **100% SOLO ĐỘC LẬP**: Tuyệt đối không ghép mascot hay mèo trên người Minh Kwan.
   - **Kích thước to lớn**: Chiều cao luôn đạt `character_h: 1100px`, tiếp đất (`bottom_offset: 0`), căn giữa (`center`).

4. **Kích Thước Khi Không Dùng Celeb**:
   - Nhân vật luôn có kích thước lớn (Mascot `1020px`, Minh Kwan `1100px`) để làm chủ không gian thị giác canvas 2K.
