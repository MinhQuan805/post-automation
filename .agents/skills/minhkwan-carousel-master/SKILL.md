---
name: minhkwan-carousel-master
description: Master Orchestrator Skill điều phối toàn bộ quy trình sản xuất Instagram Carousel 2K HD (@minhkwan) theo hệ thống nhận diện thương hiệu độc quyền của Minh Kwan. Kết nối đồng bộ 4 chuyên môn sâu (1) Tâm lý học hành vi & Copywriting, (2) Thiết kế thị giác & Hệ thống nhân vật 16-pixel AI, (3) Engine tự động hóa & Quản lý thư mục All-in-One theo ngày (content/YYYY-MM/DD/), và (4) Chiến lược Bìa Hook Người nổi tiếng.
---

# Minh Kwan Carousel Master Orchestrator Skill

Master Skill đóng vai trò **nhạc trưởng điều phối toàn bộ quy trình sản xuất nội dung Instagram Carousel** chất lượng cao, chuẩn 2K HD độc quyền cho **Minh Kwan (@minhkwan)**.

---

## 1. Hệ Sinh Thái 4 Kỹ Năng Chuyên Sâu (Skill Architecture)

```mermaid
graph TD
    Master[Minh Kwan Carousel Master Orchestrator] --> Skill1[1. post-copywriting-psychology<br/>Tâm lý học hành vi & Copywriting tương phản]
    Master --> Skill2[2. post-visual-design<br/>Hệ màu, Typography, Nhân vật 16-Pixel AI & Logo]
    Master --> Skill3[3. celebrity-hook-curator<br/>Slide 1 Bìa Hook & Chân dung người nổi tiếng]
    Master --> Skill4[4. post-automation-engine<br/>CLI Engine, Temp Hygiene & Xuất bản YYYY-MM/DD/]
```

1. **`post-copywriting-psychology`**:
   - **Tập trung 60% vào chất lượng nội dung Script (Hook Slide 1)**: Slide 1 quyết định 80% tỷ lệ dừng lướt tin (Stop-rate). Dành 60% chất xám để tôi luyện tiêu đề, câu từ bẻ gãy nhận thức và insight đắt giá.
   - **Thiết kế đồ họa phân bổ đồng đều**: Toàn bộ các slide từ bìa đến nội dung và CTA đều được đầu tư thẩm mỹ chỉn chu, đồng bộ và chuyên nghiệp ngang nhau.
   - Khai thác insight tâm lý học hành vi sâu sắc.
   - Công thức tương phản: *"Họ không mua [Vật lý X]. Họ mua [Cảm xúc Y]."*
   - **Đa dạng số lượng slide**: Tuyệt đối không cứng nhắc luôn luôn làm 10 slide. Linh hoạt từ **3 đến 10 slide** tùy chủ đề và độ sâu tự nhiên của ý tưởng:
     * **Dạng siêu cô đọng / Micro-insight (3 – 4 slides)**: 1 Bìa Hook + 1–2 insight sắc bén + 1 CTA. Cực kỳ hiệu quả cho viral, punchy framework, tỷ lệ xem hết (Completion Rate) gần như 100%.
     * **Dạng hành động / So sánh công cụ (5 – 7 slides)**: Phù hợp so sánh 3–5 công cụ, quy trình tinh gọn, đạt tỷ lệ lưu bài và completion rate cao (> 75%).
     * **Dạng chuyên sâu / Case Study toàn diện (8 – 10 slides)**: Phù hợp bóc tách sâu nhiều góc nhìn, blueprint kinh doanh toàn diện, kích thích lưu bài (Save Rate).
   - **Quy tắc đạo đức**: Tuyệt đối không dùng từ "chúng" khi nói về trẻ em (thay bằng "Trẻ con", "Tụi nhỏ").
2. **`post-visual-design`**:
   - Quản lý canvas 2K HD (`2148 x 2700 px`), font Google Mali chuẩn tiếng Việt.
   - Nền kem vintage `#F4ECE1`, chữ than đen `#1C1917`, accent cam đất `#A53F29` có gạch chân 16px.
   - Subtitle to rõ 115pt, tự động ngắt dòng thông minh (Smart Word-Wrap), Dynamic Vertical Balance chống chạm viền và không che đầu nhân vật.
   - **Hệ thống nhân vật 16-Pixel Art độc quyền & AI Contextual Generation**: Mỗi bài post ưu tiên dùng AI sinh tư thế và hành động mới mẻ, sống động phù hợp nội dung từng slide (dựa trên ảnh tham chiếu `sample-character` của Minh Kwan & mèo xám). Cái nào tái sử dụng được thì dùng, nhưng luôn đề cao sự sáng tạo bối cảnh mới.
   - **Nguyên tắc logo**: Chỉ dùng logo chính hãng từ kho `D:\Work\Marketing\Icon` hoặc tự động tải chính thức từ Wikimedia/Simple Icons. Tuyệt đối KHÔNG tự code/sinh SVG icon giả lập.
3. **`celebrity-hook-curator`**:
   - Tuyển chọn người nổi tiếng (Jonah Hill, Steve Jobs, Elon Musk, Sam Altman...) cho Slide 1 Bìa Hook để tạo Pattern Interrupt.
   - Hỗ trợ linh hoạt 3 dạng layout Hook bìa:
     * **Bìa Đơn (Single Celeb)**: Chân dung cao 1120px, tiếp đất trên baseline divider line `y = 2485`.
     * **Bìa Đôi (Duo Celebs)**: 2 Celebs đối ứng hai bên (như Leonardo DiCaprio ném tiền/nâng ly & Elon Musk mặc vest) căn trục dọc cân đối.
     * **Bìa Trio (Cover Trio - Olli Rasmussen style)**: 2 Celebs kiệt xuất ở hai bên (cao ~600-640px) + Nhân vật Pixel Art của Minh Kwan ở chính giữa trung tâm (nhỏ gọn ~480-520px). Cả 3 nằm chính giữa khoảng không gian giữa Khối Tiêu Đề và Chân Trang (Vertical Mid-Zone Centering), có khoảng cách thở ~200px rõ ràng giữa các nhân vật.
4. **`post-automation-engine`**:
   - Vận hành CLI: `python post-automation/generate.py --post <id>.json`.
   - Vùng nháp cách ly: `post-automation/temp/YYYY-MM/DD/` (drafts & cutouts, an toàn xóa định kỳ).
   - Quản lý thư mục All-in-One: `content/YYYY-MM/DD/` (chứa trọn gói: post.json, caption.txt, và ảnh cuối).
   - Lập lịch tự động Chủ Nhật 9h00: xoay vòng 10 chủ đề kinh doanh/công nghệ.

---

## 2. Quy Trình Vận Hành Chuẩn 5 Bước (Standard Operating Procedure)

```mermaid
flowchart LR
    A["Bước 1<br/>Lên Ý Tưởng & Hook"] --> B["Bước 2<br/>Soạn Storyboard"]
    B --> C["Bước 3<br/>User Duyệt [APPROVED]"]
    C --> D["Bước 4<br/>Chuẩn Bị Nhân Vật & JSON"]
    D --> E["Bước 5<br/>Render 2K HD Tự Động"]
```

### Bước 1: Khởi tạo & Định vị Chủ đề
- Chọn 1 trong 10 chủ đề chiến lược: CRM, Startup, Business, Hệ thống kinh doanh, Bán Hàng, Công cụ quản lý, AI Agent, AI, Công nghệ, Business Blueprint.
- Chọn người nổi tiếng phù hợp từ `post-automation/assets/celebrities/` cho Slide 1.

### Bước 2: Soạn Kịch bản Duyệt trước (Drafting Storyboard)
- Tạo file nháp: `post-automation/content/YYYY-MM/DD/storyboard.md` (hoặc `temp/YYYY-MM/DD/drafts/storyboard.md`).
- **Linh hoạt số lượng slide (3 – 10 slide)** tùy độ sâu của chủ đề:
  - Slide 1: Bìa Hook (Title + Accent + Người nổi tiếng: Leonardo DiCaprio, Elon Musk, Steve Jobs...).
  - Slide 2 đến Slide N-1: Các cặp tương phản ngữ cảnh + thương hiệu + body copy (linh hoạt 1 đến 8 slide nội dung, không gượng ép).
  - Slide N: CTA (Follow kênh + Minh Kwan & mèo xám).
- Quản lý logo: Kiểm tra trong `D:\Work\Marketing\Icon`. Nếu thiếu, tự động tải asset chính hãng 100% từ nguồn chính thống (Wikimedia Commons, Simple Icons). TUYỆT ĐỐI KHÔNG tự viết code hay sinh SVG giả tạo.

### Bước 3: Duyệt Kịch bản (Human in the Loop)
- Trình kịch bản cho Minh Kwan duyệt câu chữ, nhịp điệu và ý tưởng hình ảnh.
- Khi người dùng đồng ý, chuyển trạng thái sang `[APPROVED]`.

### Bước 4: Chuẩn Bị Nhân Vật Riêng & Chuyển Đổi Dữ Liệu JSON
1. Tạo file cấu hình kịch bản: `post-automation/content/YYYY-MM/DD/post.json`.
2. **AI Sinh Nhân Vật Mới Theo Ngữ Cảnh**:
   - Sử dụng AI sinh động tác, biểu cảm và đạo cụ mới cho từng slide (ví dụ: ôm laptop, cầm tách cà phê, chỉ tay lên biểu đồ tăng trưởng, mèo đội mũ tốt nghiệp...).
   - BẮT BUỘC truyền ảnh mẫu gốc `sample 1` đến `sample 8` để giữ đúng nhận diện Minh Kwan & mèo xám.
   - Tái sử dụng mẫu có sẵn nếu hoàn toàn phù hợp, nhưng luôn khuyến khích sáng tạo dáng mới.
   - Tách nền và lưu vào: `post-automation/assets/characters/posts/<post_id>/` hoặc `temp/YYYY-MM/DD/cutouts/`.

### Bước 5: Thực thi Engine Kết Xuất & Bàn Giao Đa Nền Tảng (Execution & Delivery)
- Mở terminal và chạy lệnh:
  ```bash
  python post-automation/generate.py
  ```
- Kết quả được xuất trọn gói vào một thư mục ngày duy nhất (All-in-One):
  ```text
  post-automation/content/YYYY-MM/DD/
  ├── post.json                # Cấu hình kịch bản dữ liệu của bài
  ├── caption.txt              # 1 MẪU ĐĂNG CHUNG DUY NHẤT (<500 ký tự chuẩn Threads/IG/TikTok/FB)
  ├── YYYY-MM-DD-1.png         # Slide 1 (Bìa Hook)
  ├── YYYY-MM-DD-2.png         # Slide 2
  ├── ...
  └── YYYY-MM-DD-10.png        # Slide 10 (CTA Follow)
  ```
- Bàn giao ngay file bài đăng `caption.txt` đi kèm thư mục ngày để người dùng chỉ cần copy 1 lần và dán lên mọi kênh mạng xã hội.
