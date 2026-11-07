---
name: post-visual-design
description: Quy chuẩn thiết kế thị giác, hệ thống typography, màu sắc, tỷ lệ bố cục và quản lý tài nguyên đồ họa cho bài post Instagram Carousel 2K HD của Minh Kwan (@minhkwan). Hướng dẫn chi tiết về canvas 2148x2700, tỷ lệ chữ to rõ ràng, subtitle 115pt tự động ngắt dòng thông minh (Smart Word-Wrap), dynamic vertical balance chống che chữ, nhân vật 16-pixel art độc quyền (Minh Kwan & mèo xám), quy trình AI sinh nhân vật có ảnh tham chiếu (Image-to-Image), và nguyên tắc nghiêm ngặt về việc sử dụng logo từ D:\Work\Marketing\Icon.
---

# Post Visual Design Skill (Minh Kwan Design System)

Skill quản lý toàn diện **nguyên tắc thiết kế thị giác, hệ thống nhận diện thương hiệu, bố cục không gian, quy chuẩn sinh nhân vật AI và tài nguyên đồ họa** cho Instagram Carousel độc quyền của **Minh Kwan (@minhkwan)**.

---

## 1. Thông số Kỹ thuật Canvas (Canvas Specifications)

- **Độ phân giải chuẩn**: **2K Ultra HD** (`2148 x 2700 px`) - Tỷ lệ dọc 4:5 hoàn hảo trên Instagram.
- **Không gian màu (Color Space)**: sRGB (8-bit per channel).
- **Màu nền (Background)**: `#F4ECE1` (RGB: `244, 236, 225`) - Sắc giấy kem cổ điển vintage, tạo cảm giác xúc giác ấm áp và không gây mỏi mắt.
- **Màu chữ chính (Dark Charcoal)**: `#1C1917` (RGB: `28, 25, 23`) - Màu than củi đậm, thân thiện hơn đen thuần `#000000`.
- **Màu nhấn (Brand Accent)**: `#A53F29` (RGB: `165, 63, 41`) - Đỏ cam đất nung, kích thích sự chú ý thị giác mạnh mẽ.
- **Màu đường kẻ sàn (Baseline Divider)**: `#231F20` (RGB: `35, 31, 32`).
- **Màu chú thích phụ thương hiệu (Brand Sub)**: `#736E69` (RGB: `115, 110, 105`).

---

## 2. Hệ thống Typography & Kích thước chữ (Type Scale)

Toàn bộ hệ thống sử dụng font chữ **Google Font Mali** kết hợp phong cách Comic bo tròn, hỗ trợ đầy đủ 100% tiếng Việt UTF-8 không lỗi font:

| Thành phần | Font chữ | Cỡ chữ (Font Size) | Màu sắc | Vị trí Y (trên Canvas 2700) |
| :--- | :--- | :---: | :--- | :---: |
| **Title (Ngữ cảnh)** | `Mali-Bold.ttf` | **150 pt** | `#1C1917` | `y = 240` (Slide thường) / `620` (Slide bìa) |
| **Accent (Từ khóa)** | `Mali-Bold.ttf` | **225 pt** | `#A53F29` | `y = 440` (Slide thường) / `860` (Slide bìa) |
| **Underline (Gạch chân)** | N/A (Solid Line) | Độ dày **16 px** | `#A53F29` | Căn dưới chân Accent + 25px |
| **Brand Sub-label** | `Mali-Bold.ttf` | **70 pt** | `#736E69` | Dưới Logo Brand + 190px |
| **Subtitle / Body (2 dòng)** | `Mali-SemiBold.ttf` | **115 pt (Rất to)** | `#1C1917` | `y = 1200`, spacing: `155px` |
| **Subtitle / Body (3 dòng)** | `Mali-SemiBold.ttf` | **112 pt** | `#1C1917` | `y = 1100`, spacing: `145px` |
| **Subtitle / Body (4 dòng)** | `Mali-SemiBold.ttf` | **105 pt** | `#1C1917` | `y = 1040`, spacing: `130px` |
| **Footer Text** | `Mali-SemiBold.ttf` | **58 pt** | `#1C1917` | `y = 2542` (Góc trái: `@minhkwan`, góc phải: `Lưu lại` + Bookmark, cách viền trái/phải ngang nhau 220px đối xứng hoàn hảo) |
 
---

## 3. Quy chuẩn Subtitle To Rõ & Bố Cục Thẳng Đứng Cân Bằng (Dynamic Vertical Balance)

> [!IMPORTANT]
> **QUY TẮC KHÔNG CHẠM VIỀN & KHÔNG CHE CHỮ**:
> 1. **Chiều rộng an toàn**: `max_body_w = 1668 px`. Lề hai bên luôn cách xa biên tối thiểu **240 px** (thực tế từ 240px đến 650px). Chữ tuyệt đối không bao giờ được chạm viền.
> 2. **Tự Động Thu Nhỏ & Ngắt Dòng Cân Xứng (Dynamic Font-Fitting & Balanced Word-Wrap)**: Khi câu dài vượt quá chiều rộng an toàn, hệ thống tự động dò tìm điểm ngắt đôi cân đối tại khoảng trắng giữa câu và tự động hạ kích cỡ font (từ 115pt -> 110pt -> 105pt -> 100pt -> 96pt -> 84pt) đến khi toàn bộ các dòng nằm gọn gàng bên trong vùng an toàn, không bị tràn viền hay mất chữ.
> 3. **Chống che đầu nhân vật**: Khi nội dung có 4 dòng, vị trí bắt đầu được đưa lên cao `y = 1040` với khoảng cách dòng `int(size * 1.28)`, đảm bảo khoảng cách an toàn từ dòng chữ cuối đến đỉnh đầu nhân vật luôn **> 150 px**.

---

## 4. Hệ Thống Nhân Vật 16-Pixel Art Độc Quyền (Minh Kwan & Mèo Xám)

### A. Nhận diện nhân vật gốc (Persona Blueprint)
- **Minh Kwan**: Chàng trai trẻ châu Á, tóc đen dày rẽ ngôi giữa, lông mày rậm đen, mắt chữ nhật pixel anime sáng sủa, nụ cười ấm áp, mặc áo hoodie xám heather grey (có túi kangaroo và dây rút trắng), quần đùi màu than đậm, giày sneaker trắng viền pixel xám.
- **Chú mèo xám British Shorthair**: Thân hình tròn trịa mũm mĩm, lông xám tuyền, tai nhọn có chấm hồng, mắt to đen láy, đuôi cong chữ S.
- **Quy cách đồ họa**: True 16-bit retro sprite, outline viền đen 1-pixel bao bọc khối màu phẳng (cel-shading), không hiệu ứng làm mờ pixel (no anti-aliasing blur), nền trong suốt RGBA.
- **Chiều cao hiển thị**: Chuẩn **780 px** (tiếp đất khít trên baseline divider `y = 2485`). Với cảnh nằm ngang/giường sofa: chiều cao ~650-750px.

### B. Kho mẫu gốc có sẵn (`post-automation/assets/characters/`)
- `sample 1.png`: Ngồi xổm ân cần vuốt ve mèo (Gia đình, Cha mẹ, An tâm, Yêu thương).
- `sample 2.png`: Đứng thẳng quan sát, tự tin (Tổng quan, Kinh doanh).
- `sample 3.png`: Gồng bắp tay trước gương cùng mèo (Sức mạnh, Đàn ông, Gymshark).
- `sample 4.png`: Giơ tay chỉ trời Eureka (Aha moment, Bài học, Insight cốt lõi).
- `sample 5.png`: Cười tươi vẫy tay chào cùng mèo vẫy tay (Slide 10 CTA, Chào đón).
- `sample 6.png`: Cầm gương soi cho bạn nữ lấp lánh (Phụ nữ, Sắc đẹp, Glossier).
- `sample 7.png`: Nằm ngủ thảnh thơi trên giường/sofa ôm mèo (Tiện lợi, Thảnh thơi, Uber Eats).
- `sample 8.png`: Lắp tên lửa Lego cùng em bé đội hộp phi hành gia (Trẻ em, Ước mơ, Lego).

### C. Quy chuẩn Sinh Nhân Vật Mới bằng AI & Động Học Sáng Tạo (Dynamic & Contextual AI Generation)
Mỗi bài post có một chủ đề và tinh thần riêng, vì vậy **hệ thống ưu tiên sự sáng tạo vượt bậc với hành động sinh động và đạo cụ phong phú** thay vì để nhân vật đứng đơ nhàm chán:

1. **CẤM TƯ THẾ ĐỨNG ĐƠ NHÀM CHÁN (Zero Stiff Standing Poses)**:
   - Tuyệt đối không để nhân vật các slide chỉ đứng thẳng nhìn về phía trước với vài cử chỉ tay đơn điệu.
   - Mỗi slide phải là một **câu chuyện thị giác có hành động rõ rệt**:
     * Ngồi bệt trên thảm phòng khách bên bàn trà / ghế sofa êm ái.
     * Chăm chú gõ phím trên MacBook, cầm ly cafe ấm bốc khói.
     * Đứng trước bảng kính/bảng phấn vẽ biểu đồ doanh thu vút cao, cầm bút laser/thước đo.
     * Đẩy xe đẩy chở đầy ắp các hộp quà tri ân thắt nơ đỏ.
     * Cầm chiếc chìa khóa vàng khổng lồ (Gold Key) mở rương kho báu chứa đầy sự tăng trưởng.
     * Cùng bạn bè quây quần cụng ly ăn mừng, tung pháo hoa giấy.

2. **ĐẠO CỤ PHONG PHÚ & MÔI TRƯỜNG MINI (Rich Props & Mini Scenes)**:
   - Luôn bổ sung các đồ vật bối cảnh đặc trưng của chủ đề vào khung hình (bàn làm việc, ghế sofa, tháp sách vở, máy tính bảng, rương báu, cọc tiền vàng, hộp quà, hoa hồng, xe đẩy, ly cafe...).

3. **MÈO XÁM BRITISH SHORTHAIR CÙNG HÀNH ĐỘNG**:
   - Chú mèo xám lông ngắn mắt to tròn luôn tương tác nhịp nhàng cùng Minh Kwan: nằm cuộn tròn ngủ bên laptop, đeo tai nghe tổng đài chăm sóc khách hàng, đội mũ cử nhân tung pháo hoa, ôm phong bì trái tim, đứng 2 chân giơ biển CTA, ngồi trên nắp rương kho báu...

4. **TÁI SỬ DỤNG THÔNG MINH**:
   - Nếu trong kho tài nguyên nhân vật (`assets/characters/sample-character/` hoặc các post đã có) có sẵn sprite chứa đúng tư thế và đạo cụ phù hợp với slide, hãy ưu tiên tái sử dụng để tối ưu hiệu năng; nếu chưa có hoặc tư thế cũ bị nhàm chán thì bắt buộc dùng subagent AI sinh nhân vật mới.

5. **BẮT BUỘC TRUYỀN ẢNH THAM CHIẾU (Image-to-Image)**:
   - Luôn truyền ít nhất 2 ảnh mẫu gốc `sample-character` của Minh Kwan:
     `["post-automation/assets/characters/sample 1.png", "post-automation/assets/characters/sample 3.png", "post-automation/assets/characters/sample 5.png"]`
   - Phong cách: `16-bit retro pixel art sprite, dark pixel outlines, flat cel-shading, pure solid flat white background #FFFFFF, no shadows, no background clutter`.
   - Lưu ảnh thô vào `post-automation/temp/YYYY-MM/DD/cutouts/`, xử lý tách nền sạch và lưu vào `post-automation/assets/characters/posts/<post_id>/NN_<slug>.png`.

### D. Bố Cục Bìa Hook Đôi Chuẩn (Cover Duo: 2 Celebs hoặc 1 Celeb + Mascot)
Để bìa Slide 1 thoáng đãng, sang trọng, quyền lực và không bị chen chúc:
- **Lựa chọn kết hợp**: 2 người nổi tiếng đối ứng (Ví dụ: Leonardo DiCaprio bên trái nâng ly chúc mừng & Elon Musk bên phải mặc vest sang trọng) HOẶC 1 Celeb bên trái + Mascot Minh Kwan bên phải.
- **Căn giữa trục dọc (Vertical Mid-Zone Centering)**: Tọa độ Y của các nhân vật được căn **chính giữa khoảng trống giữa Gạch chân Tiêu đề và Vạch kẻ Chân trang (Footer Baseline)** (cách đều trên dưới ~265px). Tuyệt đối **KHÔNG** để nhân vật bị tụt quá thấp xuống đáy footer.
- **Kích thước nhân vật**: Chiều cao chuẩn ~`780 - 800px` (chiếm tỉ lệ vàng cân xứng so với canvas 2700px).
- **Khoảng cách trung tâm**: Chừa khoảng trống an toàn **~300px** ở giữa, tạo cảm giác đối thoại tương tác và thoáng đãng cao cấp.

---

## 5. NGUYÊN TẮC BẮT BUỘC: QUẢN LÝ LOGO & ICON (PHƯƠNG ÁN TỰ ĐỘNG HÓA CHUẨN XÁC)

- **Kho Icon & Logo chính thức**: `D:\Work\Marketing\Icon\` (đã có sẵn 80+ logo chính hãng như Hubspot, Apple, Gymshark, Stripe, Notion, Skool...).
- **Quy trình Tự Động Hóa 3 Tầng khi gặp nhãn hàng mới**:
  1. **Tầng 1 (Kho nội bộ)**: Ưu tiên số 1 luôn là tìm trong `D:\Work\Marketing\Icon\`.
  2. **Tầng 2 (Tải chính thức 100%)**: Nếu chưa có, hệ thống **tự động tải asset chính hãng thật** từ Wikimedia Commons API, Simple Icons CDN hoặc Official Press Kit, tách nền sạch rồi lưu vào `D:\Work\Marketing\Icon\`. Không cần làm phiền người dùng.
  3. **Tầng 3 (Fallback Typography)**: Nếu thương hiệu không có logo dạng biểu tượng độc lập, hiển thị **Typography tên thương hiệu chính hãng bằng font Mali-Bold 70pt** với màu xám chuẩn `#736E69`.

> [!CAUTION]
> **ĐIỀU CẤM KỴ TUYỆT ĐỐI**:
> **NGHIÊM CẤM TỰ Ý VIẾT CODE HOẶC TỰ SINH SVG ICON GIẢ ĐỊNH / CHẾ TÁC TỰ VẼ**.
> Tuyệt đối không dùng code để tự vẽ hình học (paths, circles, rects) giả làm logo. Mọi logo xuất hiện trên slide bắt buộc phải là file ảnh/vector chính hãng 100% của thương hiệu đó.
- **Watermark Footer**: Chữ `@minhkwan` và dòng `Lưu lại` ở footer được căn cách đều lề trái và lề phải ngang nhau (220px) để đảm bảo tỷ lệ đối xứng thị giác tuyệt đối, đồng thời nằm trong vùng an toàn tránh bị che bởi các nút tương tác dọc của TikTok/Instagram Reels. Dòng chữ này chỉ đóng vai trò là dấu hiệu nhận diện thương hiệu độc quyền trên ảnh, tuyệt đối không gắn thẻ (tag) hay gọi tên `@minhkwan` trong caption bài viết.
