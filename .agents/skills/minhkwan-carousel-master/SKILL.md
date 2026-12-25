---
name: minhkwan-carousel-master
description: Master Orchestrator Skill điều phối toàn bộ quy trình sản xuất Instagram Carousel 2K HD (@minhkwan) theo hệ thống nhận diện thương hiệu độc quyền của Minh Kwan. Kết nối đồng bộ 4 chuyên môn sâu (1) Tâm lý học hành vi & Copywriting tập trung 60% vào Hook Bìa, (2) Thiết kế thị giác & Hệ thống nhân vật 16-pixel AI, (3) Hệ thống 3 Định Dạng Post (Format 1: Tool/How-to/Ranking, Format 2: Contrast/Energy Bars, Format 3: 1-Slide Cheat Sheet), và (4) Engine tự động hóa CLI All-in-One theo ngày (content/YYYY-MM/DD/).
---

# Minh Kwan Carousel Master Orchestrator Skill

Master Skill đóng vai trò **nhạc trưởng điều phối toàn bộ quy trình sản xuất nội dung Instagram Carousel** chất lượng cao, chuẩn 2K HD độc quyền cho **Minh Kwan (@minhkwan)**.

> [!IMPORTANT]
> **YÊU CẦU TIÊN QUYẾT — ĐỌC TÀI LIỆU CHIẾN LƯỢC & HỆ THỐNG CONTENT**:
> Trước khi nghiên cứu, lên ý tưởng, viết kịch bản, thiết kế hoặc xuất bản bất kỳ nội dung nào, **BẮT BUỘC PHẢI ĐỌC** tài liệu nền tảng:
> `D:\Work\Marketing\Post & Carousel\post-automation\docs\Hệ thống Content.docx` *(hoặc đường dẫn `post-automation/docs/Hệ thống Content.docx`)*
> 
> **Mục đích bắt buộc**:
> 1. **Hiểu rõ về tác giả & thương hiệu**: Định vị của Minh Kwan (@minhkwan) & TailorFlow (*"Build practical systems. Simplify business operations"* — xây dựng hệ thống năng suất cá nhân gắn liền với vận hành kinh doanh thực tế, tinh gọn cho Solo Founder).
> 2. **Nắm vững chiến lược kinh doanh & khách hàng mục tiêu**: Phục vụ Solo Founder, Solopreneur, Freelancer, Small Business đang cần số hóa, CRM và tự động hóa; bám sát 4 Trụ cột nội dung (Personal Productivity 40%, Personal to Business Systems 30%, Business Workflows 20%, AI-Assisted Building 10%).
> 3. **Tuân thủ các nguyên tắc Content cốt lõi**:
>    - *Công thức nền tảng*: 1 Người xem → 1 Vấn đề/Tình huống → 1 Luận điểm → 1 Bằng chứng → 1 Kết luận → 1 Hành động (CTA).
>    - *Cụ thể quan trọng hơn hoa mỹ*: Loại bỏ từ ngữ sáo rỗng ("bùng nổ doanh số", "tối ưu hóa quy trình"), thay bằng tình huống, con số và hành động có thể quan sát/kiểm chứng.
>    - *Storytelling First & 28 cách dựng chuyện cho Tech AI & Business*: Dẫn dắt bằng trở ngại thực tế, không bịa đặt số liệu ảo, phân định rõ ràng giữa thực tế và giả định.
>    - *Micro-copy cho Slide Carousel*: Mỗi slide 1 ý chính, câu ngắn gọn, súc tích, dễ đọc lướt trên màn hình di động.

---

## 1. Hệ Sinh Thái Kỹ Năng Chuyên Sâu (Skill Architecture)

```mermaid
graph TD
    Master[Minh Kwan Carousel Master Orchestrator] --> Skill1[1. post-copywriting-psychology<br/>60% Năng lực tập trung vào Hook Bìa & Insight sắc bén]
    Master --> Skill2[2. post-visual-design<br/>Hệ màu, Typography, 16-Pixel Art Mascot, Icon Row & Energy Bars]
    Master --> Skill3[3. celebrity-hook-curator<br/>Slide 1 Bìa Hook: Celeb Trio / Duo / Top Logo & Icons]
    Master --> Skill4[4. post-automation-engine<br/>CLI Engine, Auto-Screenshot, All-in-One YYYY-MM/DD/]
```

---

## 2. Hệ Thống 3 Định Dạng Post (Three Post Formats System)

Toàn bộ hệ sinh thái hỗ trợ **3 định dạng bài viết chính thức**, được khai báo trực tiếp trong `post.json` qua thuộc tính `"format"` (ở cấp độ bài viết hoặc từng slide):

### Format 1: Bằng Chứng Thị Giác, Công Cụ, How-To & Bảng Xếp Hạng (Visual Proof, Tools, Steps & Ranking)
*(Trước đây gọi là format 2 / Tham chiếu `sample/format 1`)*
- **Mục đích**: Chia sẻ kiến thức thực chiến, hướng dẫn từng bước, công cụ số 1, repos mã nguồn mở đột phá, case study teardown.
- **5 Nhóm nội dung cốt lõi**:
  1. **Top Công Cụ / GitHub Repos**: Giới thiệu phần mềm SaaS, open-source repos (chụp trang GitHub, hero section website).
  2. **How-To / Step-by-Step Tutorial**: Quy trình hướng dẫn từng bước (`Step 1: Setup Agent`, `Step 2: Connect DB`...).
  3. **Ranking / Bảng Xếp Hạng**: Xếp hạng công cụ tốt nhất theo tiêu chí cụ thể (`#1 Cursor AI`, `#2 Windsurf`...).
  4. **Bóc tách Case Study (UX/UI & Business Funnel)**: Soi màn hình landing page, checkout, onboarding của Stripe, Notion...
  5. **Data Charts / Báo cáo Thị trường**: Biểu đồ phân tích tài chính, thị phần AI từ Statista, Bloomberg...
- **Cấu trúc Slide Nội Dung chuẩn**:
  1. **Title số thứ tự & Tên chủ đề**: (Ví dụ `1. Superpowers`, `Step 1: Setup Prompt`, `Top 1: Twenty CRM`) kèm đường gạch chân cam đất.
  2. **Screenshot Box (Tự động chụp & bo góc)**:
     - Kích thước chuẩn: `1860 x 1050 px`, bo tròn góc `radius = 35px`, đổ bóng Gaussian blur 20px tách nền sang trọng.
     - **Cơ chế chụp tự động**: Tự dùng Playwright chụp URL web/GitHub theo chế độ `desktop` (laptop view) hoặc `mobile`.
  3. **Subtitle / Dòng mô tả cô đọng**: Dòng text bên dưới ảnh (font `Mali-SemiBold`, 92pt) giải thích giá trị cốt lõi.
  4. **Nhân vật Minh Kwan Mini Sáng Tạo & Tiểu Cảnh Bối Cảnh (Contextual Mini Diorama)**:
     - Chiều cao mini `~480 - 520px`, tiếp đất tự nhiên trên vạch chân trang, không lấn át ảnh sản phẩm.
     - **BẮT BUỘC có bối cảnh & đạo cụ phong phú (Contextual Scene / Mini Diorama)**: Tuyệt đối không để nhân vật đứng đơn điệu một mình lặp lại. Từng slide phải có tiểu cảnh ăn khớp với chủ đề:
       * *Code / Lập trình / Cursor*: Ngồi thảm tròn dệt gõ laptop Apple phát sáng, bàn trà điện thoại, mèo ngủ cuộn tròn.
       * *Skills / Plugins / Notion*: Ngồi ghế lười hạt xốp cam, sổ tay ghi chép, kệ sách tri thức 3 tầng, mèo đội nón cử nhân, bảng Kanban dán note rực rỡ.
       * *Tự động hóa / Make / Vận hành*: Bàn làm việc 2 màn hình biểu đồ dữ liệu, ly cà phê bốc khói, mèo trên nóc case PC.
       * *Database / Connectors / API*: Ngồi cạnh vi mạch server chip xanh lá lấp lánh.
       * *Tốc độ / Calendar*: Minh Kwan cầm đồng hồ vàng lấp lánh kiểm soát thời gian, mèo đeo nơ đỏ.
       * *Phản hồi / Khảo sát / Nhu cầu*: Cầm điện thoại rạng rỡ, tin nhắn feedback nổ bay quanh, mèo nhảy mừng.
       * *Hợp đồng / Security*: Giơ tay Eureka với văn bản hợp đồng số đóng dấu xanh verified.
       * *Scale / Vercel*: Lắp ráp bệ phóng tên lửa vệ tinh nhiều tầng.
       * *CTA / Giá trị*: Ngồi tự tin bên rương kho báu vàng đầy ắp, chìa khóa vàng khổng lồ, mèo đội vương miện giơ biển Follow!

---

### Format 2: Nhận Diện Thương Hiệu, Tâm Lý Tương Phản & Thanh Năng Lượng Pixel Art (Brand Insight, Contrast & Energy Bars)
*(Trước đây gọi là format 1 / Tham chiếu `sample/format 2`)*
- **Mục đích**: Bẻ gãy tư duy kinh doanh thông thường, chia sẻ bài học định vị thương hiệu, so sánh kỳ vọng vs thực tế (Hype vs Reality).
- **Cấu trúc Slide Nội Dung**:
  1. **Title lớn trên cùng**: (`Mali-Bold`, ~150pt)
  2. **Accent keyword**: Có gạch chân màu cam đất 16px.
  3. **Logo thương hiệu chính hãng**: Ở giữa (từ kho `Icon/` hoặc Simple Icons) HOẶC:
  4. **Thanh Năng Lượng 16-Pixel Art (Energy Bars / Progress Bars)**:
     - Vẽ biểu đồ cột ngang phong cách retro 16-pixel (`draw_pixel_bar`).
     - So sánh chỉ số (Ví dụ: `Hype: 92%` màu đỏ gạch vs `Reality: 25%` màu xanh dương).
  5. **Câu đối lập tâm lý**: Hai dòng đúc kết sắc bén ("Họ không mua [Vật lý X]. Họ mua [Cảm xúc Y].").
  6. **Nhân vật Pixel Art Minh Kwan & Mèo Xám**: Kích thước lớn (`~780px`) tiếp đất vững vàng trên baseline divider.

---

### Format 3: Tóm Tắt 1 Slide Cô Đọng (Single High-Impact Slide / Tech Stack Cheat Sheet)
*(Tham chiếu `sample/format 3`)*
- **Mục đích**: Bài đăng siêu cô đọng, **chỉ có đúng 1 slide nội dung chính** (lâu lâu có thể thêm 1 slide CTA cuối), tối đa hóa tỷ lệ **Save bài (Save Rate)**.
- **Nội dung lý tưởng**: Full Stack AI Tech Stack, Bảng tóm tắt công cụ theo phân loại (Coding, DB, Auth, Payments, Hosting), Lộ trình 1 trang (One-page Roadmap).
- **Cấu trúc Slide**:
  1. **Title & Subtitle trên cùng**: Tên bảng tổng hợp (Ví dụ: `Full Stack Tech Stack 2026`).
  2. **Category + Pill Badges**: Danh mục bên trái (`Mali-Bold`, 80pt) + Pill badge bo góc màu sắc nổi bật bên phải (`Mali-SemiBold`, 72pt).
  3. Mật độ thông tin cao, căn lề thẳng hàng, không có chi tiết thừa, cực kỳ dễ đọc trên màn hình di động.

---

## 3. Chiến Lược Bìa Hook (Slide 1): 60% Năng Lượng Tập Trung Vào Đây

Theo nguyên lý Instagram Carousel, **Slide 1 quyết định 80% tỷ lệ người dùng dừng cuộn (Stop-the-Scroll)**. Toàn bộ kịch bản phải dành **60% nỗ lực** vào việc trau chuốt Hook Bìa.

### Chuẩn Mực Bìa Hook Độc Quyền Minh Kwan (Tham chiếu Mẫu Chuẩn `igexport-De13vXSgID9.jpg`):

```
+-----------------------------------------------------------+
|                      [ TOP LOGO ]                         |  <-- Circular Icon (GitHub, Apple...) y: 180, h: 240
|                                                           |
|             10 GitHub Repos that feel illegal             |  <-- 2 Lines, Highlight Words in Rust/Terracotta
|                                                           |
|        [OpenAI]  [Claude]  [Notion]  [YT]  [X]  [Docker]  |  <-- Clean Horizontal Row of App/Brand Icons
|                                                           |
|                                                           |
|  [CELEB LEFT]             [MASCOT]          [CELEB RIGHT] |  <-- Celeb Trio Layout resting right above baseline
|  (Sam Altman)            (Minh Kwan)        (Dario Amodei)|      Ample breathing room between center & sides
+-----------------------------------------------------------+
| @minhkwan                                       Lưu lại 🔖 |  <-- Symmetrical Footer
+-----------------------------------------------------------+
```

> [!WARNING]
> **QUY TẮC CHU KỲ LUÂN PHIÊN 5 BÀI (THE 5-POST CADENCE RULE) & QUY CHUẨN NHÂN VẬT**:
> 
> Nhằm cân bằng giữa việc xây dựng uy tín thương hiệu cá nhân Founder (@minhkwan), linh hồn thương hiệu (Mascot Pixel Art & Mèo Xám), và hiệu ứng hào quang thu hút người xem từ các nhân vật công nghệ hàng đầu thế giới mà không bị lạm dụng hay nhàm chán:
> 
> 1. **Tần Suất Celeb Chuẩn Mực: Đúng 1 trong 5 bài (20%)**:
>    - Chỉ dành cho đúng **1 bài trong chu kỳ 5 bài** (ưu tiên bài về AI, công nghệ đột phá hoặc hệ thống lớn).
>    - **Bắt buộc dùng Bố Cục Celeb Trio trên Slide 1 (Bìa Hook)**: 2 Celebs 2 bên + 1 Mascot Pixel Art ở trung tâm.
>      * Celeb trái & phải: Chiều cao `720px`, đặt cách lề `100 - 140px` (vd: Sam Altman bên trái & Dario Amodei bên phải).
>      * Mascot ở giữa: Chiều cao `550px`, căn chính giữa `center`.
>      * Cả 3 tiếp đất thanh thoát trên vạch kẻ chân trang (`grounded: true, bottom_offset: 20`), có khoảng thở (breathing room) rõ rệt ~200px giữa nhân vật trung tâm và hai celeb hai bên.
>    - **Đa dạng hóa danh tính, không lặp lại**: Nghiêm cấm lặp lại Steve Jobs hay bất kỳ gương mặt nào liên tiếp. Phải xoay vòng: *Sam Altman, Dario Amodei, Jensen Huang, Elon Musk, Mark Zuckerberg, Warren Buffett...*
> 
> 2. **Chu Kỳ Luân Phiên 5 Bài Chuẩn (Alternating 5-Post Cadence)**:
>    - **QUY TẮC CỨNG CHO SLIDE 1**: **TUYỆT ĐỐI KHÔNG dùng mặt thật Minh Kwan (`me.png`) trên Slide 1**. Slide 1 luôn dùng **Mascot Pixel Art** (`1020px`) hoặc **Celeb Trio** (1/5 bài).
>    - **Slide Cuối (CTA)**: Luân phiên giữa **Mascot Solo CTA (`850px`)** và **Mặt thật Minh Kwan Solo (`1100px`, `bottom_offset: 0`)** (xuất hiện thỉnh thoảng ~2/5 bài để giữ nhận diện cá nhân).
>    * **Bài 1**: Slide 1 = Mascot Solo Hook Lớn (`1020px`) ➔ Slide Cuối (CTA) = Mascot Solo CTA (`850px`).
>    * **Bài 2**: Slide 1 = Mascot Solo Hook Lớn (`1020px`) ➔ Slide Cuối (CTA) = Mặt thật Minh Kwan Solo Lớn (`1100px`, `bottom_offset: 0`).
>    * **Bài 3 (Celeb Trio)**: Slide 1 = Celeb Trio (2 Celebs 720px + Mascot giữa 550px) ➔ Slide Cuối (CTA) = Mascot Solo CTA (`850px`).
>    * **Bài 4**: Slide 1 = Mascot Solo Hook Lớn (`1020px`) ➔ Slide Cuối (CTA) = Mascot Solo CTA (`850px`).
>    * **Bài 5**: Slide 1 = Mascot Solo Hook Lớn (`1020px`) ➔ Slide Cuối (CTA) = Mặt thật Minh Kwan Solo Lớn (`1100px`, `bottom_offset: 0`).
> 
> 3. **Quy Chuẩn Bắt Buộc Về Mặt Thật Minh Kwan (Chỉ dùng cho Slide Cuối CTA)**:
>    - Sử dụng file cutout sạch `post-automation/assets/me.png` (đã upscale 3x Lanczos sắc nét `1332 x 1104 px`).
>    - **100% SOLO ĐỘC LẬP**: Tuyệt đối **KHÔNG** ghép bất kỳ mascot hay mèo nào trên đầu, trên vai hay bên cạnh Minh Kwan. Chỉ giữ duy nhất hình ảnh Minh Kwan.
>    - **Kích thước to lớn, nổi bật**: Chiều cao `character_h: 1100px`, tiếp đất vững chãi trên vạch chân trang (`bottom_offset: 0`), căn giữa (`center`).
> 
> 4. **Quy Chuẩn Khi Không Dùng Celeb (4/5 Bài Viết)**:
>    - Mascot Solo ở Slide 1 (`1020px`) và Mặt thật ở Slide Cuối (`1100px`) đều phải có kích thước lớn để làm chủ toàn bộ không gian thị giác canvas 2K.

### Các Thành Phần Bắt Buộc Của Bìa Hook:
1. **Top Logo**: Logo nền tảng/chủ đề ở đỉnh (e.g. GitHub, Apple, OpenAI, Google) đường kính ~240px, căn giữa.
2. **Hook Title 2 Dòng Có Từ Khóa Nhấn Màu**:
   - Dòng 1: Tên nhóm giá trị (`10 GitHub Repos` với `Repos` màu cam đất `#A53F29`).
   - Dòng 2: Kích thích tò mò / Cấm kỵ (`that feel illegal` với `illegal` màu cam đất `#A53F29`).
3. **Icon Row (Hàng Icon Công Cụ / Thương Hiệu)**:
   - Dãy 5 - 7 icon nhận diện cao (OpenAI, Claude, Notion, YouTube, X, Docker...) kích thước 150px, cách đều 65px.
4. **Bộ Ba Nhân Vật (Celeb Trio Layout)**:
   - **Celeb Trái & Phải**: Chân dung cắt ngực (bust cutout) của các nhân vật quyền lực ngành công nghệ (Sam Altman, Dario Amodei, Steve Jobs, Elon Musk, Jensen Huang...). Chiều cao ~640 - 680px.
   - **Mascot Minh Kwan Ở Trung Tâm**: Nhân vật 16-pixel art độc quyền kích thước mini ~500 - 530px (ôm rương kho báu, ôm laptop gõ phím, cầm chìa khóa vàng...).
   - **Quy tắc căn chỉnh**: Cả 3 nhân vật tiếp đất thanh thoát ngay sát vạch kẻ chân trang (`baseline_y = 2440`, `bottom_offset = 20`). **Phải có khoảng cách thông thoáng (breathing room) giữa nhân vật trung tâm và hai celeb hai bên**.

---

## 4. Cấu Trúc Khai Báo `post.json` Đầy Đủ

```json
{
  "post_id": "post_04_github_repos",
  "format": "format_1",
  "date": "2026-11-10",
  "title": "10 GitHub Repos that feel illegal",
  "slides": [
    {
      "slide_number": 1,
      "type": "cover",
      "top_logo": "github",
      "title_lines": [
        [["10 GitHub ", "#1C1917"], ["Repos", "#A53F29"]],
        [["that feel ", "#1C1917"], ["illegal", "#A53F29"]]
      ],
      "icon_row": ["chatgpt", "claude", "notion", "youtube", "x", "docker"],
      "cover_trio": {
        "left": "post-automation/assets/celebrities/sam_altman_cutout.png",
        "right": "post-automation/assets/celebrities/dario_amodei_cutout.png",
        "center": "post-automation/assets/characters/posts/post_02_crm_retention/06_cta_follow.png",
        "left_h": 680,
        "right_h": 680,
        "center_h": 530,
        "grounded": true,
        "bottom_offset": 20
      }
    },
    {
      "slide_number": 2,
      "type": "content",
      "format": "format_1",
      "slug": "superpowers",
      "title": "1. Superpowers",
      "url": "https://github.com/superpowers/ai",
      "screenshot_mode": "desktop",
      "body": [
        "Biến terminal thành trợ lý lập trình siêu cấp.",
        "Tự động sinh code và sửa lỗi trong 30 giây."
      ],
      "character_file": "01_coding.png"
    },
    {
      "slide_number": 3,
      "type": "content",
      "format": "format_2",
      "slug": "hype_vs_reality",
      "title": "Kỳ vọng vs Thực tế",
      "accent": "Khoảng cách 70%",
      "energy_bars": [
        {"label": "Hype", "value": 92, "color": "#A53F29"},
        {"label": "Reality", "value": 25, "color": "#2D5FAF"}
      ],
      "body": [
        "Họ không cần thêm 1 tính năng AI hào nhoáng.",
        "Họ cần một giải pháp giải quyết dứt điểm vấn đề."
      ],
      "character_file": "02_thinking.png"
    }
  ]
}
```

---

## 5. Quy Trình Sản Xuất 4 Bước Nghiêm Ngặt

1. **Bước 1 - Lập Kế Hoạch & Kịch Bản Hook (60% Thời Gian)**:
   - Nghiên cứu góc nhìn phản trực giác, chọn 2 Celeb đối trọng hoàn hảo cho chủ đề.
   - Viết 3 phương án Hook Title ngắn gọn, mạnh mẽ.
2. **Bước 2 - Chuẩn Bị & Tạo Asset Thị Giác Riêng Biệt (Không Trùng Lặp)**:
   - Tạo nhân vật 16-pixel art mới cho từng slide (lưu vào `characters/` của ngày hôm đó).
   - Chuẩn bị logo chính hãng hoặc ảnh chụp màn hình (tự động Playwright hoặc local).
3. **Bước 3 - Kết Xuất Renderer & Kiểm Tra Trực Quan 2K**:
   - Chạy `renderer.py` xuất ảnh 2148x2700.
   - Kiểm tra đối xứng footer 220px, không tràn viền, text sắc nét.
4. **Bước 4 - Lưu Trữ & Xuất Bản Theo Chuẩn `content/YYYY-MM/DD/`**:
   - Đảm bảo trọn gói bài viết nằm trong thư mục ngày tương ứng kèm `caption.txt` và `post.json`.
