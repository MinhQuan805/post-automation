---
name: post-visual-design
description: Quy chuẩn thiết kế thị giác, hệ thống typography, màu sắc, tỷ lệ bố cục và quản lý tài nguyên đồ họa cho bài post Instagram Carousel 2K HD của Minh Kwan (@minhkwan). Hướng dẫn chi tiết về canvas 2148x2700, 3 định dạng bố cục (Format 1: Tool/How-to/Ranking, Format 2: Contrast/Energy Bars, Format 3: 1-Slide Cheat Sheet), Bìa Hook Celeb Trio (Celeb Trái + Mascot Giữa + Celeb Phải + Top Logo + Icon Row), thanh năng lượng 16-pixel art, và quy tắc đối xứng chân trang 220px.
---

# Post Visual Design Skill (Minh Kwan Design System)

Skill quản lý toàn diện **nguyên tắc thiết kế thị giác, hệ thống nhận diện thương hiệu, bố cục không gian, quy chuẩn sinh nhân vật AI và tài nguyên đồ họa** cho Instagram Carousel độc quyền của **Minh Kwan (@minhkwan)**.

---

## 1. Thông số Kỹ thuật Canvas (Canvas Specifications)

- **Độ phân giải chuẩn**: **2K Ultra HD** (`2148 x 2700 px`) - Tỷ lệ dọc 4:5 hoàn hảo trên Instagram.
- **Không gian màu (Color Space)**: sRGB (8-bit per channel).
- **Màu nền (Background)**: `#F4ECE1` (RGB: `244, 236, 225`) - Sắc giấy kem cổ điển vintage, ấm áp, không mỏi mắt.
- **Màu chữ chính (Dark Charcoal)**: `#1C1917` (RGB: `28, 25, 23`) - Màu than củi đậm, thân thiện hơn đen thuần `#000000`.
- **Màu nhấn (Brand Accent)**: `#A53F29` (RGB: `165, 63, 41`) - Đỏ cam đất nung, kích thích thị giác mạnh mẽ.
- **Màu đường kẻ sàn (Baseline Divider)**: `#231F20` (RGB: `35, 31, 32`).
- **Màu chú thích phụ thương hiệu (Brand Sub)**: `#736E69` (RGB: `115, 110, 105`).
- **Vị trí Vạch Chân Trang (Baseline Divider Y)**: `y = 2440`, độ dày `5 px`, cách lề hai bên đối xứng `220 px`.

---

## 2. Hệ Thống 3 Định Dạng Bố Cục (Visual Layout Specs)

### A. FORMAT 1: Bằng Chứng Thị Giác, Công Cụ, How-To & Xếp Hạng (Screenshot Box + Mini Mascot)
- **Title số thứ tự & Chủ đề**: `y = 170`, font `Mali-Bold`, cỡ chữ `150pt` (hoặc fit dynamic). Dưới title có gạch chân cam đất 14px.
  - Hỗ trợ: `1. Superpowers`, `Step 1: Setup Prompt`, `Top 1: Twenty CRM`.
- **Screenshot Box (Tự động chụp & bo góc)**:
  - Chiều rộng cố định: `1860 px`. Chiều cao tiêu chuẩn: `1050 px`.
  - Vị trí bắt đầu: `y = 490`.
  - Bo góc mềm mại: `radius = 35 px`.
  - Đổ bóng Gaussian blur tách nền: offset Y +12px, độ mờ blur `20 px`, alpha `65/255`.
- **Subtitle / Body bên dưới ảnh**:
  - Vị trí bắt đầu: `y = 490 + 1050 + 70 = 1610`.
  - Font `Mali-SemiBold`, cỡ chữ `92pt`, khoảng cách dòng `120px`. Tối đa 2-3 dòng cô đọng.
- **Nhân vật Mini Tiếp Đất & Tiểu Cảnh Bối Cảnh (Contextual Mini Diorama)**:
  - Chiều cao mini: `480 - 520 px` (hoặc `620 - 720 px` cho Format 2).
  - Căn chân tiếp đất trên baseline divider (`cy = 2440 - target_h`).
  - **Mỗi slide là một tiểu cảnh bối cảnh độc quyền phong phú**: Bàn làm việc 2 màn hình, kệ sách ghế lười Kanban, vi mạch server chip, đồng hồ vàng kiểm soát tốc độ, rương báu vàng khổng lồ, bệ phóng tên lửa, hợp đồng số dấu tích xanh.
  - Tuyệt đối không để nhân vật đứng trơ trọi lặp lại các động tác cũ. Luôn khóa cứng 100% diện mạo Minh Kwan & chú mèo xám từ sample gốc.

---

### B. FORMAT 2: Nhận Diện Thương Hiệu, Tâm Lý Tương Phản & Thanh Năng Lượng Pixel Art
- **Title & Accent**:
  - Title: `y = 240`, font `Mali-Bold`, `150pt`.
  - Accent: `y = 440`, font `Mali-Bold`, `225pt`, có gạch chân màu cam đất 16px.
- **Biến thể B1 - Logo Thương Hiệu Chính Hãng**:
  - Vị trí: `y = 820`, chiều cao ~160px (tùy tỷ lệ logo), căn giữa tuyệt đối.
  - Ưu tiên lấy từ kho `D:/Work/Marketing/Icon`.
- **Biến thể B2 - Thanh Năng Lượng 16-Pixel Art (Energy Bars / Progress Bars)**:
  - Vị trí bắt đầu: `y = underline_y + 110`.
  - Chiều rộng thanh: `1100 px`, chiều cao: `100 px`.
  - Viền đen retro 16-bit, nền trong trắng, ruột màu khối phẳng (không gradient).
  - Nhãn bên trái (82pt), phần trăm bên phải (82pt).
- **Biến thể B3 - Hệ Thống 30 Đồ Họa Tối Giản Visual-First (Minimalist Graphic Library)**:
  - **Nguyên tắc cốt lõi**: **Visual chỉ làm đúng nhiệm vụ minh họa thị giác**. Tuyệt đối KHÔNG nhét nhiều chữ hay đoạn văn vào trong graphic. Title và Body slide đã đảm nhiệm nội dung. Mỗi element trong visual chỉ chứa **1 - 3 từ khóa ngắn gọn, con số hoặc biểu tượng**.
  - **6 Nhóm với 30 visual component**:
    1. *Tiến trình & Dòng chảy*: `timeline_cards`, `timeline_dots`, `step_flow`, `flywheel`, `branch_split`.
    2. *Đối lập & Cân bằng*: `versus_minimal`, `balance_scale`, `pill_compare`, `priority_pyramid`, `iceberg_minimal`.
    3. *Chỉ số & Đo lường*: `stat_highlight`, `bento_stat_duo`, `speedometer_gauge`, `progress_bar`, `bar_comparison`.
    4. *Cấu trúc & Kiến trúc*: `hub_spoke`, `stack_layers`, `funnel_minimal`, `matrix_2x2`, `radar_target`.
    5. *Giao diện Tinh gọn (Mockups)*: `terminal_minimal`, `chat_bubble_duo`, `kanban_minimal`, `toggle_switch`, `slider_control`.
    6. *Tín hiệu & Huy hiệu*: `status_signal`, `badge_group`, `checklist_minimal`, `notification_pill`, `lock_unlock`.
  - Toàn bộ 30 preset chuẩn đã được cấu hình trong `assets/visuals/catalog.json` (`01-timeline-cards` đến `30-lock-unlock`).
- **Body Copy (Tâm Lý Đối Lập)**:
  - 2 dòng chữ to rõ `115pt`, ngắt dòng cân đối (Smart Word-Wrap), không che đầu nhân vật.
- **Nhân vật Minh Kwan Kích Thước Lớn (Hero Mascot)**:
  - Chiều cao chuẩn: **780 px**, tiếp đất vững chãi trên baseline divider (`y = 2440 - 780 = 1660`).

---

### C. FORMAT 3: Bảng Tóm Tắt 1 Slide Cô Đọng (Single High-Impact Slide / Stack Cheat Sheet)
- **Title & Accent Trên Cùng**:
  - `y = 180`, font `Mali-Bold`, `150pt`.
  - Accent gạch chân: `y = 370`.
- **Danh Mục (Category) + Pill Badges**:
  - Vị trí bắt đầu: `y = 520`.
  - Khoảng cách dòng: `row_h = 175 px`.
  - Cột trái: Tên danh mục (ví dụ `Agent / Coding`, `Database`, `Backend`), font `Mali-Bold`, `80pt`, lề trái cách viền `250px`.
  - Cột phải: Pill badge bo góc mềm mại (`radius = 30px`, cao `120px`), nền màu nổi bật (xanh dương `#2D5FAF`, xanh lá `#2E7D32`, đỏ gạch `#A53F29`, cam `#E65100`), chữ trắng font `Mali-SemiBold`, `72pt`, căn giữa trong badge.

---

## 3. Quy Chuẩn Slide 1 Bìa Hook: Celeb Trio Layout

Slide 1 là yếu tố quyết định người dùng có dừng lại đọc tiếp hay không. Thiết kế bìa hook phải đạt độ cân đối và chuyên nghiệp tuyệt đối:

```
+-----------------------------------------------------------+
|                      [ TOP LOGO ]                         |  <-- y: 180, h: 240, Căn giữa
|                                                           |
|             10 GitHub Repos that feel illegal             |  <-- y: 620-950, Từ khóa nhấn màu cam đất
|                                                           |
|        [OpenAI]  [Claude]  [Notion]  [YT]  [X]  [Docker]  |  <-- y: 1150-1300, Hàng 5-7 icon (h: 150px)
|                                                           |
|                                                           |
|  [CELEB LEFT]             [MASCOT]          [CELEB RIGHT] |  <-- y: 1740-2420, Tiếp đất sát vạch chân trang
|  (Sam Altman)            (Minh Kwan)        (Dario Amodei)|      Khoảng cách thông thoáng hai bên
+-----------------------------------------------------------+
| @minhkwan                                       Lưu lại 🔖 |  <-- y: 2542, Đối xứng 220px
+-----------------------------------------------------------+
```

### Chi Tiết Kích Thước Bìa Hook:
1. **Top Logo**: Kích thước 240x240px, căn giữa tại `y = 180`.
2. **Hook Title**: Font `Mali-Bold`, cỡ chữ 155pt, tô màu tương phản cho từ khóa kích thích (`Repos`, `illegal`).
3. **Icon Row**: Dãy 5 - 7 icon nhận diện cao, kích thước 150px, khoảng cách giữa các icon 65px, căn giữa toàn bộ hàng.
4. **Bộ Ba Nhân Vật Tiếp Đất (Grounded Celeb Trio)**:
   - **Celeb Trái**: Chân dung cắt ngực (Sam Altman, Steve Jobs...), cao `680 px`, cách lề trái 140px.
   - **Celeb Phải**: Chân dung cắt ngực (Dario Amodei, Elon Musk...), cao `680 px`, cách lề phải 140px.
   - **Mascot Minh Kwan Ở Giữa**: Nhân vật 16-pixel art độc quyền (Minh Kwan ôm rương kho báu, ôm laptop...), cao `530 px` (nhỏ hơn celeb), căn giữa hoàn hảo.
   - **Khoảng cách**: Giữa Mascot và hai Celeb hai bên luôn có khoảng thở thông thoáng tối thiểu **180 - 220 px**, không để nhân vật chạm nhau.
   - Cả 3 nhân vật đều tiếp đất ngay phía trên vạch kẻ sàn (`baseline_y - target_h - 20`).

---

## 4. Quy Chuẩn Chân Trang Đối Xứng Tuyệt Đối (Symmetrical Footer)

- **Vạch kẻ sàn (Baseline Divider)**: Chạy từ `x = 220` đến `x = 1928` (`width = 1708 px`), `y = 2440`, độ dày `5 px`.
- **Góc trái**: Handle `@minhkwan`, font `Mali-SemiBold`, `58pt`, cách mép trái đúng **220 px**.
- **Góc phải**: Text `Lưu lại` + Icon Bookmark (`assets/icons/bookmark.png`, cao `62px`), cách mép phải đúng **220 px**.
- Căn giữa dọc chữ và icon bookmark để tạo sự thăng bằng thị giác tuyệt đối.
