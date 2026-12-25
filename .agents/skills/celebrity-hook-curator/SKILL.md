---
name: celebrity-hook-curator
description: Chiến lược tối ưu Slide Bìa Hook (Slide 1) cho Instagram Carousel bằng chân dung người nổi tiếng kết hợp kỹ thuật chặn ngón tay (Pattern Interrupt) và hiệu ứng hào quang (Halo Effect). Bao gồm kho nhân vật nổi tiếng đã tách nền chất lượng cao (Jonah Hill, Steve Jobs, Elon Musk, Sam Altman, Alex Hormozi...) và quy trình tải, xử lý tách nền tự động.
---

# Celebrity Hook Curator Skill (Slide 1 Pattern Interrupt Strategy)

Skill chiến lược về **lựa chọn, biên tập và tối ưu hóa hình ảnh người nổi tiếng ở Slide Bìa (Slide 1 - Hook)** nhằm tối đa hóa tỷ lệ nhấp (CTR) và tỷ lệ dừng lướt tin (Stop-rate) trên Instagram.

> [!IMPORTANT]
> **YÊU CẦU TIÊN QUYẾT**: Bắt buộc đọc tài liệu `D:\Work\Marketing\Post & Carousel\post-automation\docs\Hệ thống Content.docx` *(hoặc `post-automation/docs/Hệ thống Content.docx`)* để nắm rõ hệ thống Hook, định vị thương hiệu Minh Kwan / TailorFlow và nguyên tắc chọn góc nhìn đối lập/chuyên gia trước khi ghép nối nhân vật nổi tiếng.

> [!WARNING]
> **QUY TẮC CHU KỲ LUÂN PHIÊN 5 BÀI (THE 5-POST CADENCE RULE) & ĐA DẠNG HÓA CELEB**:
> 1. **Tần suất kiểm soát nghiêm ngặt: Đúng 1 trong 5 bài (20%)**:
>    - Chỉ dùng Celeb cho **đúng 1 bài trong chu kỳ 5 bài** (khoảng 20%). 4 bài còn lại (80%) tập trung hoàn toàn vào thương hiệu cá nhân của **Minh Kwan & Mascot Pixel Art** theo nhịp luân phiên so le.
> 2. **Bố Cục Bắt Buộc: Celeb Trio (2 Celebs 2 bên + Mascot trung tâm)**:
>    - Khi dùng Celeb ở Slide 1 Bìa Hook, bắt buộc sử dụng **bố cục Celeb Trio**:
>      * Celeb trái (720px, `left_x: 100`) + Celeb phải (720px, `right_x: 1400`) tạo hai cánh đối xứng, truyền dẫn uy tín (authority transfer).
>      * Mascot Pixel Art ở giữa (550px, `center_x`), tiếp đất thanh thoát trên baseline (`grounded: true, bottom_offset: 20`).
>      * Giữ khoảng thở rộng rãi (~200px) giữa mascot trung tâm và hai celeb hai bên, không dính chùm.
> 3. **Nghiêm cấm lặp lại gương mặt (Chống lạm dụng Steve Jobs)**:
>    - Tuyệt đối không lặp lại một gương mặt trong các bài liên tiếp. Phải xoay vòng đa dạng giữa các nhân vật công nghệ hàng đầu: *Sam Altman, Dario Amodei, Jensen Huang, Elon Musk, Mark Zuckerberg, Warren Buffett, Cillian Murphy, Keanu Reeves, Leonardo DiCaprio, Jonah Hill, MrBeast...*
> 4. **Quy chuẩn Bìa KHÔNG dùng Celeb (4/5 bài - Luôn dùng Mascot Solo)**:
>    - **QUY TẮC CỨNG**: **TUYỆT ĐỐI KHÔNG dùng mặt thật Minh Kwan (`me.png`) trên Slide 1**. Slide 1 luôn dùng nhân vật **Mascot Pixel Art Solo** (`1020px`) hoặc **Celeb Trio** (1/5 bài).
>    - **Slide Cuối (CTA)**: Luân phiên giữa **Mascot Solo CTA (`850px`)** và **Mặt thật Minh Kwan Solo (`1100px`, `bottom_offset: 0`)** (xuất hiện thỉnh thoảng ~2/5 bài).
>    - **Quy tắc Tần suất Luân Phiên 5 Bài**:
>      * **Bài 1**: Slide 1 = Mascot Solo Hook (`1020px`) ➔ Slide Cuối = Mascot Solo CTA (`850px`).
>      * **Bài 2**: Slide 1 = Mascot Solo Hook (`1020px`) ➔ Slide Cuối = Minh Kwan Solo CTA (`1100px`, `bottom_offset: 0`).
>      * **Bài 3 (Celeb Trio)**: Slide 1 = Celeb Trio (2 Celebs 720px + Mascot giữa 550px) ➔ Slide Cuối = Mascot Solo CTA (`850px`).
>      * **Bài 4**: Slide 1 = Mascot Solo Hook (`1020px`) ➔ Slide Cuối = Mascot Solo CTA (`850px`).
>      * **Bài 5**: Slide 1 = Mascot Solo Hook (`1020px`) ➔ Slide Cuối = Minh Kwan Solo CTA (`1100px`, `bottom_offset: 0`).
>    - **Quy chuẩn Mặt thật Minh Kwan (chỉ dùng cho Slide Cuối CTA)**: Dùng file `post-automation/assets/me.png` (ảnh sạch, sắc nét). Luôn luôn **100% SOLO**, tuyệt đối không ghép bất kỳ mascot nào trên người hay bên cạnh. Kích thước luôn đạt `1100px`, căn giữa và tiếp đất.

---

## 1. Tâm lý học Bìa Hook & Trọng Tâm 60% Nội Dung Script

> [!CRITICAL]
> **QUY TẮC PHÂN BỔ NGUYÊN BẢN**:
> - **Nội dung Script**: Dành **60% chất xám và năng lực câu từ** cho Slide 1 (Bìa Hook) để bẻ gãy nhận thức và chặn đứng ngón tay người xem trong 0.5 giây đầu tiên.
> - **Thiết kế thị giác (Visual Design)**: **Phân bổ đồng đều** chất lượng mỹ thuật trên tất cả các slide (tỷ lệ canvas, nhân vật AI, màu sắc, canh lề 220px đồng bộ, không thiên vị riêng slide nào).

Trên Instagram Feed, người dùng lướt qua hàng trăm bài đăng mỗi phút. Để giữ chân họ trong 0.5 giây đầu tiên:
1. **Hiệu ứng gián đoạn mô thức (Pattern Interrupt)**:
   - Một khuôn mặt người nổi tiếng quen thuộc (chụp chất lượng cao) xuất hiện trên nền giấy kem ấm cổ điển (#F4ECE1) tạo ra sự tương phản thị giác tức thì so với hình ảnh thông thường.
2. **Hiệu ứng hào quang (Halo Effect)**:
   - Uy tín và sự thành công của nhân vật nổi tiếng tự động truyền dẫn niềm tin (authority transfer) sang cho kiến thức mà `@minhkwan` chia sẻ trong bài.
3. **Tiêu đề gây tò mò (Curiosity Gap)**:
   - Kết hợp chân dung nhân vật với một khẳng định mạnh mẽ hoặc một nghịch lý kinh doanh (Ví dụ: *"Ý tưởng kinh doanh / luôn luôn hiệu quả"*).

---

## 2. Bản đồ Chọn Nhân vật theo Chủ đề (Celebrity Matching Matrix)

Kho tài nguyên đã có sẵn 11 nhân vật nổi tiếng đã được tách nền trong suốt (`_cutout.png`) lưu tại `post-automation/assets/celebrities/` và `D:\Work\Marketing\Celebrity\`:

| Nhân vật | Tên file Cutout | Vibe / Năng lượng | Phù hợp nhất với Chủ đề |
| :--- | :--- | :--- | :--- |
| **Jonah Hill** | `jonah_hill_cutout.png` | Tham vọng, bán hàng đường phố, phong cách *Wolf of Wall Street* | Bán hàng, chốt sale, tâm lý kinh doanh thực chiến |
| **Steve Jobs** | `steve_jobs_cutout.png` | Tối giản, thẩm mỹ tinh tế, đổi mới đột phá | Xây dựng sản phẩm, thiết kế trải nghiệm, tư duy lãnh đạo |
| **Sam Altman** | `sam_altman_cutout.png` | Công nghệ tương lai, bình tĩnh, trí tuệ nhân tạo | Xu hướng AI, tương lai công việc, tự động hóa |
| **Jensen Huang**| `jensen_huang_cutout.png`| Tinh thần công xưởng, áo khoác da, kiên trì phi thường | Năng suất cá nhân, chiến lược dài hạn, công nghệ cao |
| **Elon Musk** | `elon_musk_cutout.png` | Nguyên lý khởi nguyên (First Principles), táo bạo | Tư duy phi truyền thống, giải quyết bài toán lớn |
| **Warren Buffett**| `warren_buffett_cutout.png`| Kiên nhẫn, lãi suất kép, uyên bác | Tài chính cá nhân, đầu tư bền vững, bài học cuộc sống |
| **Alex Hormozi**| `alex_hormozi.png` | Bán hàng giá trị cao ($100M Offers), thực dụng | Đóng gói sản phẩm, định giá cao, phễu marketing |
| **MrBeast** | `mrbeast_cutout.png` | Năng động, giữ chân người xem (retention), viral | Sáng tạo nội dung, tâm lý người xem, phát triển kênh |
| **Keanu Reeves**| `keanu_reeves_cutout.png`| Điềm đạm, khiêm nhường, kỷ luật thép | Tư duy sống, vượt qua nghịch cảnh, đạo đức kinh doanh |
| **Cillian Murphy**| `cillian_murphy_cutout.png`| Tập trung cao độ (*Oppenheimer / Peaky Blinders*) | Kỷ luật sâu (Deep Work), làm chủ bản thân |
| **Mark Zuckerberg**| `mark_zuckerberg_cutout.png`| Tốc độ, quy mô hàng tỷ người dùng | Tăng trưởng nhanh, mạng xã hội, dữ liệu người dùng |

---

## 3. Quy chuẩn Đồ họa Slide Hook (Cover Slide Specs)

- **Vị trí Tiêu đề (Title)**: `y = 620` (Font `Mali-Bold`, cỡ chữ 150pt, màu `#1C1917`).
- **Vị trí Từ khóa Accent**: `y = 860` (Font `Mali-Bold`, cỡ chữ 225pt, màu cam đất `#A53F29`).
- **Gạch chân Underline**: Dưới Accent 25px (`y = 1040`), dày 16px.
- **Kích thước Nhân vật nổi tiếng (Đơn lẻ)**: Chiều cao chuẩn **1120 px**, căn giữa theo trục ngang.
- **Tiếp đất (Grounding)**: Đáy của chân dung người nổi tiếng chạm khít vào đường Baseline Divider (`y = 2360` hoặc `2485`).

### 3.1. Bố cục Cover Duo (2 Celebs hoặc 1 Celeb + 1 Nhân vật)
- **Cặp Celebs Đối Ứng (Duo Celebs Hook - Leonardo DiCaprio & Elon Musk)**:
  - **Bên trái**: Leonardo DiCaprio (nâng ly chúc mừng, cao `~780px`, đặt sát mép trái `x = 120px`).
  - **Bên phải**: Elon Musk (tuxedo/vest sang trọng, cao `~800px`, đặt sát mép phải `x = canvas_w - 140 - w`).
  - **Vị trí trục dọc (Vertical Mid-Zone Centering)**: Tọa độ Y được căn **chính giữa khoảng không gian giữa Khối Tiêu Đề (Title & Accent underline) và Vạch Kẻ Chân Trang (Footer Baseline)** (cách đều trên dưới ~270px), tuyệt đối không để celeb bị tụt quá thấp xuống sát đáy footer.
  - **Khoảng cách trung tâm**: Khoảng thở rộng rãi **~300px** giữa 2 nhân vật, tạo cảm giác thoáng đãng, đối thoại quyền lực và cực kỳ thu hút sự chú ý.

### 3.2. Bố cục Cover Trio (2 Celebs Hai Bên + Nhân Vật Minh Kwan Ở Trung Tâm)
Chuẩn bố cục kết hợp uy tín của người nổi tiếng và linh hồn thương hiệu (@olli.rasmussen style):
- **Tỷ lệ & Kích thước thu nhỏ gọn gàng**:
  - **Celebs hai bên**: Chiều cao vừa vặn `~600 - 640px` (Steve Jobs bên trái, Elon Musk bên phải), đặt cách mép trái/phải khoảng `140px`.
  - **Nhân vật Minh Kwan ở trung tâm**: Chiều cao nhỏ gọn `~480 - 520px` (Minh Kwan + mèo xám + phụ kiện rương báu/chìa khóa), căn chính giữa canvas `(canvas_w - w) // 2`.
  - **Khoảng cách thoáng đãng (Clear Breathing Distance)**: Tạo khoảng cách tách biệt rõ rệt **~200px** giữa celeb và nhân vật trung tâm, tuyệt đối không bị dính chùm hay đè vào nhau.
- **Vị trí trục dọc (Vertical Mid-Zone Centering)**:
  - Cả 3 nhân vật được căn **nằm chính giữa khoảng không gian giữa Khối Tiêu Đề (Title & Accent underline) và Vạch Kẻ Chân Trang (Footer Baseline)** (cách đều cả trên lẫn dưới ~350 - 400px), tạo bố cục lơ lửng cân đối, trang nhã và cực kỳ hiện đại.

Cấu hình mẫu trong `post.json`:
```json
"cover_trio": {
  "left": "post-automation/assets/celebrities/steve_jobs_cutout.png",
  "right": "post-automation/assets/celebrities/elon_musk_tuxedo_cutout.png",
  "center": "post-automation/assets/characters/posts/post_02_crm_retention/06_cta_follow.png",
  "left_h": 600,
  "right_h": 600,
  "center_h": 500,
  "left_x": 140
}
```

---

## 4. Công cụ Tự động hóa: Tải & Tách nền Nhân vật Mới

Khi muốn bổ sung thêm nhân vật nổi tiếng mới vào kho:

### 1. Tự động tải ảnh gốc từ Wikipedia API:
Sử dụng script:
```bash
python post-automation/src/download_celebrities.py
```
*(Script sẽ tự động tìm ảnh chân dung gốc độ phân giải cao và lưu vào thư mục `post-automation/assets/celebrities/`)*.

### 2. Tự động tách nền nhanh (Không tốn RAM):
Sử dụng script:
```bash
python post-automation/src/process_celebrity_cutouts.py
```
- Sử dụng mô hình `u2netp` siêu nhẹ.
- Resize ảnh về cạnh dài tối đa 1200px trước khi xử lý (tránh lỗi tràn bộ nhớ `Out of memory buffer`).
- Tốc độ: ~1.5 - 2 giây mỗi ảnh, tạo file `_cutout.png` nền trong suốt hoàn hảo.
- Đồng bộ tự động sang cả hai thư mục:
  - `post-automation/assets/celebrities/`
  - `D:\Work\Marketing\Celebrity/`
