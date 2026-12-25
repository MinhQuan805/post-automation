# Dùng UTM để biết khách vào web từ đâu

**[DRAFT] · Format 1 · 6 slide · @minhkwan**

Cho creator và người làm marketing có một trang đích dùng chung cho nhiều kênh. Bài minh họa một chiến dịch gửi qua email và Instagram organic, với website đã cài GA4. Màn hình báo cáo dùng dữ liệu demo và có nhãn “Minh họa”.

## Hook bìa

- **Đề xuất** — “Email hay Instagram” / “Kênh nào kéo khách vào web?”
- “Cùng một landing page” / “Gắn link để biết khách đến từ đâu”
- “Link trong bio có ai bấm?” / “Đọc nguồn truy cập bằng UTM”

Bìa dùng biểu tượng GA4 ở đỉnh, nhấn cam đất vào “kéo khách vào web”. Hàng icon email, Instagram, link, trình duyệt và biểu đồ. Sundar Pichai bên trái, Mark Zuckerberg bên phải. Minh Kwan và mèo xám ở giữa, nối hai dây màu vào một màn hình.

## Phân cảnh

| Slide | Chữ trên slide | Ảnh chụp và tiểu cảnh |
| --- | --- | --- |
| 1 · Bìa | **Email hay Instagram**<br>**Kênh nào kéo khách vào web?** | Bố cục bìa như trên. |
| 2 · 1. Đặt tên chiến dịch | Dùng cùng một tên cho cả hai link.<br>Ví dụ: `utm_campaign=ra_mat_template` | Ảnh chụp bảng gắn thẻ với hai dòng Email và Instagram. Tô sáng cột campaign giống nhau. Minh Kwan đóng dấu tên chiến dịch, mèo giữ hai thẻ. |
| 3 · 2. Gắn nguồn và kênh | Email: `newsletter / email`<br>Instagram: `instagram / organic_social` | Ảnh chụp trình tạo URL với trường `utm_source` và `utm_medium` được tô sáng, kèm hai URL dẫn đến cùng trang đích. Minh Kwan gắn nhãn vào hai dây, mèo ngồi giữa. |
| 4 · 3. Bấm thử từng link | Bấm từ email thử và từ bio.<br>Kiểm tra đúng trang và URL còn đủ thẻ. | Ảnh chụp trang đích demo sau khi tải, zoom thanh địa chỉ có UTM. Minh Kwan cầm điện thoại, mèo đặt chân lên dấu tick. |
| 5 · 4. Xem báo cáo GA4 | Mở Traffic acquisition.<br>Lọc chiến dịch, xem phiên theo nguồn/kênh. | Ảnh chụp báo cáo minh họa với hai dòng nguồn/kênh và cột Sessions. Ghi chú sản xuất dùng Session campaign để lọc, Session source / medium để đối chiếu. Minh Kwan soi hai dòng bằng kính lúp, mèo giữ thẻ chiến dịch. |
| 6 · CTA | **Sắp đăng chiến dịch mới?**<br>Lưu bài và tạo link riêng cho từng kênh. | Minh Kwan xếp hai thẻ link vào thư mục chiến dịch, mèo ôm bookmark. |

## Caption

Một lỗi dễ bỏ qua khi nhiều người cùng đăng chiến dịch là mỗi người đặt tên theo một kiểu.

`Instagram` và `instagram` có thể thành hai dòng trong báo cáo. Một bảng tên dùng chung giúp bạn đỡ phải ghép số về sau.

Gửi bài này cho người cùng bạn phụ trách chiến dịch tiếp theo.

#minhkwan #analytics #ga4 #utm #digitalmarketing

## Đối chiếu kỹ thuật

- Cách đặt tham số và quy tắc phân biệt chữ hoa, chữ thường. [Google Analytics · URL builders](https://support.google.com/analytics/answer/10917952)
- Vị trí báo cáo và cách đọc chiều dữ liệu cấp phiên. [Google Analytics · Traffic acquisition](https://support.google.com/analytics/answer/12923437)
