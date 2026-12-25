# Claude dựng game. Bắt đầu từ một vòng chơi.

**[DRAFT] · Format 1 · 6 slide · @minhkwan**

Cho creator và người làm sản phẩm muốn thử ý tưởng game bằng Claude. Mở bằng demo Unreal đang được bàn luận, sau đó hướng dẫn dựng một game 2D chạy trên trình duyệt. Khi sản xuất, dùng ảnh chụp kết quả chạy thử của game 2D và ghi tên model thực tế dùng để tạo bản thử.

## Hook bìa

- **Đề xuất** — “Thấy Claude dựng game?” / “Thử làm một vòng chơi”
- “Muốn thử làm game với AI?” / “Bắt đầu bằng màn chơi 20 giây”
- “Một file HTML” / “Bạn làm được game gì?”

Logo Claude trên đỉnh, nhấn cam đất vào “một vòng chơi”. Hàng icon Unreal, tay cầm, HTML, trình duyệt và đồng hồ. Dario Amodei và Jensen Huang hai bên, Minh Kwan và mèo xám ở giữa cạnh máy arcade.

## Phân cảnh

| Slide | Chữ trên slide | Ảnh chụp và tiểu cảnh |
| --- | --- | --- |
| 1 · Bìa | **Thấy Claude dựng game?**<br>**Thử làm một vòng chơi** | Bố cục bìa như trên. |
| 2 · Demo đang được bàn luận | **Một bản thử lấy cảm hứng từ Gears of War**<br>Clip cho thấy nhân vật núp sau vật chắn và giao chiến. | Ảnh chụp bài thảo luận và một khung hình công khai, ghi nguồn. Minh Kwan tua video, mèo chỉ vào vật chắn. |
| 3 · 1. Viết luật chơi | **Né vật rơi trong 20 giây**<br>Chạm vật rơi là thua. Hết giờ là thắng. | Ảnh chụp prompt: “Tạo game 2D trong một file HTML, không dùng thư viện. Dùng hai phím mũi tên để di chuyển trái/phải. Né vật rơi trong 20 giây. Va chạm thì thua, sống đủ 20 giây thì thắng. Có nút Chơi lại.” Minh Kwan vẽ ba ô chơi, thắng, thua. Mèo giữ đồng hồ. |
| 4 · 2. Mở game lên chơi | **Lưu thành `game.html`**<br>Mở trên máy tính và chơi một lượt. | Ảnh chụp trình duyệt với nhân vật, vật rơi và đồng hồ đếm ngược. Minh Kwan đặt tay lên bàn phím, mèo chạm phím mũi tên. |
| 5 · 3. Thử đổi một luật | **Thắng ở giây thứ 10 thì sao?**<br>Đổi thời gian rồi chơi lại để xem nhịp có còn vui. | Hai ảnh chụp của cùng bản thử ở chế độ 20 giây và 10 giây. Minh Kwan gạt công tắc thời lượng, mèo giữ hai thẻ giờ. |
| 6 · CTA | **Bạn muốn thử game gì?**<br>Viết 3 dòng: người chơi làm gì, thắng khi nào, thua khi nào. | Minh Kwan đặt tấm thẻ ba dòng cạnh tay cầm, mèo ôm bookmark. |

## Caption

Một clip dựng game bằng Claude Fable 5.2 đang được bàn luận trên Reddit. Nếu clip khiến bạn muốn tự thử, hãy chọn một luật chơi đủ nhỏ để mở lên và chơi ngay.

Ở ví dụ này, bạn né vật rơi trong 20 giây. Sau lượt đầu, đổi thành 10 giây và chơi lại. Hai lượt đó giúp bạn trả lời một câu cụ thể: vòng chơi nên kết thúc sớm hơn hay cần thêm thời gian để người chơi bắt nhịp?

Bạn sẽ chọn né vật rơi, hứng đồ hay chạy mê cung cho bản thử đầu tiên?

#minhkwan #claude #gamedev #aicoding #prototyping

## Tín hiệu và nguồn

- Bài demo trên r/singularity ghi nhận 1.378 điểm và 388 bình luận trong bản tổng hợp ngày 10/11. Đây là số liệu tại thời điểm ghi nhận. [Luồng thảo luận trên Reddit](https://www.reddit.com/r/singularity/comments/1xs1y29/claude_fable_52_built_a_playable_gears_of_war/) · [Bản tổng hợp tương tác](https://github.com/liyedanpdx/reddit-ai-trends/blob/main/reports/latest_report_en.md)
- Anthropic công bố Claude Fable 5.2 ngày 9/11. [Thông báo của Anthropic](https://www.anthropic.com/claude-fable-and-mythos-5-2)
