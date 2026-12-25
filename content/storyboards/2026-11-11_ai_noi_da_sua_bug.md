# AI bảo đã sửa bug. Bấm lại xem.

**[DRAFT] · Format 1 · 6 slide · @minhkwan**

Demo một giỏ hàng giả lập. Khi cập nhật số lượng thất bại, giao diện vẫn hiện “Đã lưu”. Người xem thấy lỗi, yêu cầu gửi cho AI và kết quả của cùng một phép thử trước và sau khi sửa.

## Hook bìa

- **Đề xuất** — “AI bảo đã sửa bug” / “Bấm lại xem.”
- “Màn hình báo ‘Đã lưu’” / “Tải lại thì mất.”
- “Một bug giỏ hàng” / “Một phép thử AI phải vượt qua.”

Icon dấu tick ở đỉnh, nhấn “Bấm lại xem” bằng cam đất. Hàng icon giỏ hàng, con trỏ, tải lại, lỗi và dấu tick. Andrej Karpathy và Jensen Huang hai bên. Minh Kwan và mèo xám ở giữa trước một màn hình báo “Đã lưu”.

| Slide | Chữ trên slide | Ảnh chụp màn hình và tiểu cảnh |
| --- | --- | --- |
| 1 · Bìa | **AI bảo đã sửa bug**<br>**Bấm lại xem.** | Nút lưu hiện dấu tick, con trỏ đang hướng về nút tải lại. |
| 2 · 1. Tái hiện lỗi | **Đổi số lượng từ 1 lên 2.**<br>Màn hình báo đã lưu. Tải lại, giỏ về 1. | Hai khung chụp trước và sau khi tải lại. Ghi chú demo đã bật chế độ giả lập lỗi lưu. Minh Kwan chỉ vào con số, mèo giữ con trỏ. |
| 3 · 2. Đưa AI dấu vết | **“Yêu cầu lưu trả lỗi.**<br>**Vì sao giao diện vẫn báo thành công?”** | Ảnh chụp yêu cầu lỗi bên cạnh thông báo “Đã lưu”. Minh Kwan nối hai thẻ, mèo giữ kính lúp. |
| 4 · 3. Nói rõ hành vi đúng | **Lưu được → Hiện “Đã lưu”.**<br>**Lưu lỗi → Báo lỗi và trả về số cũ.** | Ảnh chụp yêu cầu đưa cho AI với hai kết quả mong đợi. Minh Kwan đặt hai thẻ cạnh màn hình, mèo giữ thẻ đỏ. |
| 5 · 4. Chạy lại cả hai ca | **Giả lập lỗi. Rồi thử lưu thành công.**<br>Tải lại sau mỗi lần và đối chiếu số lượng. | Chụp kết quả ca lỗi giữ số 1 và ca thành công giữ số 2 sau tải lại. Minh Kwan đánh dấu hai dòng, mèo tựa vào bàn phím. |
| 6 · CTA | **Khi AI báo “đã sửa”,**<br>bạn sẽ bấm gì để kiểm tra? | Đặt lại ảnh giỏ hàng và nút tải lại làm điểm kết. |

Ghi chú dựng: ảnh chụp lấy từ demo sau khi chạy đủ hai ca. Nếu chưa có kết quả, giữ slide ở trạng thái minh họa.

## Caption

Một câu báo lỗi đáng giá nhất khi người khác có thể làm nó xuất hiện lại.

Lần tới khi giao bug cho AI, thử ghi thao tác bằng đúng chữ trên nút bấm. Bạn sẽ dễ chạy lại cùng một ca sau khi sửa.

Bạn từng gặp lỗi nào chỉ lộ ra sau khi tải lại trang?

#minhkwan #aicoding #debugging #webdev #softwaretesting
