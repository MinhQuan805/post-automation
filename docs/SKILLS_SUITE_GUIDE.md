# BỘ SKILL TỰ ĐỘNG HÓA POST & CAROUSEL (MINH KWAN SKILL SUITE)

Tài liệu này tổng hợp toàn bộ **Bộ 5 Skills chuyên sâu** được thiết kế riêng cho hệ thống `post-automation` độc quyền của **Minh Kwan (@minhkwan)**, tương thích hoàn toàn với cả **Antigravity Customization System** (`.agents/skills/`) và **Claude Skills** (`Claude Skills/`).

---

## 1. Bản Đồ Bộ Skill (The Skill Suite Architecture)

```mermaid
graph TD
    Master["🌟 minhkwan-carousel-master<br/>(Tổng chỉ huy quy trình 5 bước)"]
    
    Skill1["✍️ post-copywriting-psychology<br/>• Tâm lý học hành vi & Cognitive Dissonance<br/>• Công thức tương phản 2 dòng<br/>• Không dùng từ 'chúng' cho trẻ em<br/>• Soạn kịch bản storyboard duyệt trước"]
    
    Skill2["🎨 post-visual-design<br/>• Canvas 2K HD (2148 x 2700 px)<br/>• Hệ màu: Kem vintage (#F4ECE1) & Đỏ cam (#A53F29)<br/>• Tỷ lệ chữ to & nhân vật 780px cân đối<br/>• Subtitle to 115pt tự động ngắt dòng thông minh<br/>• Nguyên tắc logo từ D:\Work\Marketing\Icon"]
    
    Skill3["🎭 celebrity-hook-curator<br/>• Chiến lược Slide 1 Bìa Hook (Pattern Interrupt)<br/>• 11 nhân vật nổi tiếng tách nền sẵn<br/>• Ghép nối người nổi tiếng với chủ đề bài<br/>• Tự động tải Wikipedia API & Rembg u2netp"]
    
    Skill4["⚙️ post-automation-engine<br/>• Vận hành CLI: python generate.py<br/>• Cấu trúc thư mục: output/posts/YYYY-MM/DD/<br/>• Cấu hình JSON bài viết<br/>• Bảng kiểm tra chất lượng trước khi bàn giao"]

    Master --> Skill1
    Master --> Skill2
    Master --> Skill3
    Master --> Skill4
```

---

## 2. Chi Tiết Từng Skill Trong Bộ

### 1. `post-copywriting-psychology`
- **Tài liệu nền tảng bắt buộc**: Bắt buộc đọc `post-automation/docs/Hệ thống Content.docx` (`D:\Work\Marketing\Post & Carousel\post-automation\docs\Hệ thống Content.docx`) để nắm vững toàn bộ chiến lược thương hiệu (@minhkwan & TailorFlow), nguyên tắc content nền tảng và văn phong trước khi viết.
- **Mục tiêu**: Xây dựng nội dung chạm đúng tâm lý tiềm thức khách hàng.
- **Công thức cốt lõi**:
  - Dòng 1: `Bán cho [Đối tượng]`
  - Dòng 2: `[Từ khóa cảm xúc / vị thế]` (đỏ cam, gạch chân)
  - Body 1: `Họ không mua [Sản phẩm / Tính năng vật lý].`
  - Body 2: `Họ mua [Cảm giác / Sự chuyển hóa / Vị thế xã hội].`
- **Nguyên tắc đạo đức & từ ngữ**: Tuyệt đối **không dùng từ "chúng"** cho trẻ em (thay bằng `Trẻ con`, `Tụi nhỏ`).
- **File skill**:
  - `.agents/skills/post-copywriting-psychology/SKILL.md`
  - `Claude Skills/post-copywriting-psychology/SKILL.md`

### 2. `post-visual-design`
- **Mục tiêu**: Định chuẩn nhận diện thị giác, tỷ lệ không gian và nguyên tắc sử dụng tài nguyên.
- **Thông số chuẩn**:
  - Canvas: `2148 x 2700 px` (2K HD, 4:5 dọc).
  - Màu nền: `#F4ECE1` (Giấy kem ấm vintage).
  - Chữ chính: `#1C1917` (Than đen, font `Mali-Bold` 150pt).
  - Nhấn mạnh: `#A53F29` (Đỏ cam đất, font `Mali-Bold` 225pt + Gạch chân dày 16px).
  - Subtitle: `Mali-SemiBold` 115pt (Rất to rõ), tự động ngắt dòng thông minh (Smart Word-Wrap) khi câu dài để luôn giữ lề an toàn `>= 220px`.
  - Baseline divider: `y = 2485`, dày 5px.
  - Tỷ lệ: Nhân vật 16-pixel art độc quyền chuẩn 780px.
- **Quy tắc Logo & Icon bắt buộc**:
  - Mọi logo thương hiệu lấy từ kho `D:\Work\Marketing\Icon`.
  - **TUYỆT ĐỐI KHÔNG tự ý tạo hay sinh AI logo/icon**.
  - Nếu thiếu: Nhắn ngay cho Minh Kwan để tải về hoặc chụp screenshot cung cấp.
- **File skill**:
  - `.agents/skills/post-visual-design/SKILL.md`
  - `Claude Skills/post-visual-design/SKILL.md`

### 3. `celebrity-hook-curator`
- **Mục tiêu**: Biến Slide 1 thành thỏi nam châm giữ chân người lướt tin (Pattern Interrupt).
- **Kho nhân vật đã tách nền sẵn (`_cutout.png`)**:
  - Bán hàng, chốt sale: Jonah Hill, Alex Hormozi
  - Công nghệ, tương lai: Steve Jobs, Sam Altman, Elon Musk, Jensen Huang
  - Tài chính, đầu tư: Warren Buffett
  - Kỷ luật, phát triển bản thân: Keanu Reeves, Cillian Murphy
  - Sáng tạo nội dung, viral: MrBeast
- **Bố cục Hook**: Chân dung cao 1120px tiếp đất trên baseline, tiêu đề ở Y=620, accent ở Y=860.
- **File skill**:
  - `.agents/skills/celebrity-hook-curator/SKILL.md`
  - `Claude Skills/celebrity-hook-curator/SKILL.md`

### 4. `post-automation-engine`
- **Mục tiêu**: Tự động hóa quá trình xuất bản từ dữ liệu JSON ra ảnh 2K hoàn chỉnh.
- **Cấu trúc thư mục xuất bản**:
  - Đường dẫn: `output/posts/YYYY-MM/DD/` (Ví dụ: `output/posts/2026-11/07/`).
  - Dừng trực tiếp ở ngày (`DD`), không tạo thêm bất kỳ subfolder nào.
  - Tên file: `01_cover_...png`, `02_...png`, ..., `10_cta_...png`.
- **Lệnh thực thi**:
  ```bash
  python post-automation/generate.py --post <post_id>.json
  ```
- **File skill**:
  - `.agents/skills/post-automation-engine/SKILL.md`
  - `Claude Skills/post-automation-engine/SKILL.md`

### 5. `minhkwan-carousel-master`
- **Mục tiêu**: Skill điều phối tổng thể (Master Orchestrator) xâu chuỗi cả 4 kỹ năng trên theo quy trình 5 bước SOP từ khâu lên ý tưởng, soạn kịch bản, duyệt người dùng, nạp dữ liệu đến xuất bản tự động.
- **File skill**:
  - `.agents/skills/minhkwan-carousel-master/SKILL.md`
  - `Claude Skills/minhkwan-carousel-ig/SKILL.md`

---

## 3. Cách Kích Hoạt & Sử Dụng

Khi bạn hoặc Agent thực hiện tác vụ liên quan đến:
- **Viết nội dung**: Agent sẽ tự động kích hoạt `post-copywriting-psychology` để áp dụng công thức tương phản và kiểm tra từ ngữ.
- **Chỉnh sửa visual/logo**: Kích hoạt `post-visual-design` để kiểm tra font, màu sắc, vị trí Y và tra cứu kho `D:\Work\Marketing\Icon`.
- **Chọn bìa Slide 1**: Kích hoạt `celebrity-hook-curator` để chọn người nổi tiếng phù hợp với chủ đề.
- **Render ảnh**: Kích hoạt `post-automation-engine` để kiểm tra JSON và xuất đúng thư mục `năm-tháng/ngày`.
