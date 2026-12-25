# AI agent gửi một email hay hai?

**[DRAFT] · Format 2 · 6 slide · @minhkwan**

Một tình huống giả lập xuyên suốt. Agent gửi email xác nhận cho khách, thao tác đã thành công nhưng màn hình báo hết thời gian chờ. Đối chiếu bước tiếp theo khi gửi lại ngay với bước kiểm tra kết quả lần đầu. Các trạng thái là minh họa.

## Hook bìa

- **Đề xuất** — “AI agent báo lỗi” / “Sao khách nhận 2 email?”
- “Email đã gửi. Màn hình vẫn báo lỗi.” / “AI agent làm gì tiếp?”
- “Demo gửi đúng 1 email” / “Lần chạy lại thì sao?”

Icon phong bì trên đỉnh, nhấn “2 email” bằng cam đất. Hàng icon agent, đồng hồ, hộp thư, làm mới và dấu tick. Sam Altman và Dario Amodei hai bên. Minh Kwan đứng giữa hai phong bì giống nhau, mèo xám nhìn màn hình báo hết thời gian.

| Slide | Chữ trên slide | Đồ họa và tiểu cảnh |
| --- | --- | --- |
| 1 · Bìa | **AI agent báo lỗi**<br>**Sao khách nhận 2 email?** | Một cảnh với thông báo “Hết thời gian chờ” và hai email có cùng tiêu đề. |
| 2 · Hai phía thấy gì? | **Agent**<br>“Chưa nhận phản hồi.”<br>**Khách**<br>“Email đã tới.” | Hai thẻ trạng thái cùng thời điểm. Minh Kwan nhìn màn hình agent, mèo đứng cạnh hộp thư. |
| 3 · Nếu gửi lại ngay | **Agent chạy lại.**<br>Khách nhận thêm một email giống hệt. | Sơ đồ Lần 1 → Email 1, Lần 2 → Email 2. Cả hai cùng mã yêu cầu minh họa. Minh Kwan đếm hai phong bì, mèo cầm số 2. |
| 4 · Nếu kiểm tra được lần đầu | **Tra trạng thái theo mã yêu cầu.**<br>Thấy “Đã gửi” thì dừng. | Bảng trạng thái của cùng mã yêu cầu và một phong bì. Minh Kwan dùng kính lúp tra mã, mèo chặn nút gửi lại. |
| 5 · Nếu vẫn chưa rõ | **Tạm dừng tác vụ.**<br>Đưa vào hàng chờ để người phụ trách kiểm tra. | Hai thẻ “Đã xác nhận” và “Cần kiểm tra”. Minh Kwan gắn thẻ vàng lên hàng chờ, mèo nhìn đồng hồ. |
| 6 · CTA | **Trước khi cho agent gửi thật,**<br>thử làm mất phản hồi ngay sau khi email được gửi. | Minh Kwan ngắt tín hiệu phản hồi giả lập, mèo đếm số email tới trong hộp thư thử. |

## Caption

Khi xem demo agent, mình muốn thấy cả màn hình của người nhận.

Một dòng “thành công” trong hệ thống sẽ dễ đối chiếu hơn nếu đi kèm dấu vết để mở lại đúng tác vụ. Hãy thử cho người khác tìm lại một email agent đã gửi hôm qua.

Bạn sẽ kiểm tra tác vụ nào trước khi giao cho agent?

#minhkwan #aiagents #automation #softwaretesting #ai

## Nguồn kỹ thuật

Cơ chế dùng mã yêu cầu để nhận diện thao tác đã được thực hiện. [Amazon Builders’ Library · Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)
