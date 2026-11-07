# QUY TRÌNH VẬN HÀNH CHUẨN (WORKFLOW SOP)

Tài liệu này định nghĩa quy trình 5 bước để sản xuất một bài đăng Instagram Carousel 2K HD hoàn chỉnh theo hệ thống độc quyền của **Minh Kwan (@minhkwan)**.

---

## Tổng quan Quy trình (SOP Overview)

```mermaid
flowchart TD
    A["Bước 1: Chọn Chủ Đề & Ý Tưởng"] --> B["Bước 2: Soạn Kịch Bản Storyboard"]
    B --> C["Bước 3: Duyệt Kịch Bản [APPROVED]"]
    C --> D["Bước 4: Lưu Trữ Nhân Vật Riêng Cho Bài Post<br/>assets/characters/posts/<post_id>/"]
    D --> E["Bước 5: Render 2K HD Tự Động<br/>output/posts/YYYY-MM/DD/"]
```

---

## Chi tiết Từng Bước Thực Thi

### Bước 1: Khởi Tạo Ý Tưởng & Chọn Người Nổi Tiếng Cho Bìa Hook
- Xác định góc nhìn tâm lý học và 8 nhóm đối tượng khách hàng mục tiêu.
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
  `post-automation/assets/characters/posts/<post_id>/`
- Nhân vật và con mèo phải đúng chuẩn thiết kế 16-pixel art mẫu của Minh Kwan từ `assets/characters/` (`sample 1.png` đến `sample 8.png`).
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
