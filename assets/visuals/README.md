# Thư viện visual Minh Kwan

Tra mã trong [catalog.json](catalog.json) hoặc mở ảnh xem trước theo nhóm. Các preset có sẵn dữ liệu minh họa để xem bố cục. Khi viết bài dựa trên số liệu thực tế, điền số liệu của bài vào trường `items`.

Các mẫu dùng nét mảnh, góc bo vừa phải, màu đất nung và font Mali. PNG xem trước có nền trong suốt. Đường viền và màu nền cục bộ dùng để mô tả chính thành phần giao diện, ví dụ trạng thái được chọn của button. Cả cụm visual đặt trực tiếp lên nền slide.

| Nhóm | Mã preset và ảnh xem trước | Phù hợp khi |
| --- | --- | --- |
| Biểu đồ thanh | [`time-allocation`](library/charts/time-allocation.png) · [`conversion-stages`](library/charts/conversion-stages.png) | So sánh lượng thời gian, tỷ lệ hoặc giá trị cùng đơn vị |
| Sơ đồ tư duy | [`brand-positioning`](library/mind-maps/brand-positioning.png) · [`agent-components`](library/mind-maps/agent-components.png) | Tách một khái niệm thành các nhánh |
| Bảng | [`before-after`](library/tables/before-after.png) · [`decision-checklist`](library/tables/decision-checklist.png) | Đối chiếu tiêu chí hoặc trình bày câu hỏi cần kiểm tra |
| Timeline | [`launch-roadmap`](library/timelines/launch-roadmap.png) · [`customer-onboarding`](library/timelines/customer-onboarding.png) | Đặt các mốc theo thứ tự thời gian |
| Quy trình | [`lead-handoff`](library/processes/lead-handoff.png) · [`content-workflow`](library/processes/content-workflow.png) | Cho thấy thứ tự thực hiện và điểm bàn giao |
| Ma trận 2×2 | [`impact-effort`](library/matrices/impact-effort.png) · [`urgency-importance`](library/matrices/urgency-importance.png) | Phân loại theo hai tiêu chí |

## Mẫu dùng chung

Mỗi loại có một preset và một PNG xem trước. Đổi dữ liệu của preset để dùng lại cho bài khác.

| Nhóm | Mã preset và ảnh xem trước |
| --- | --- |
| Biểu đồ mở rộng | [`line-chart`](library/charts/line-chart.png) · [`donut-chart`](library/charts/donut-chart.png) · [`funnel`](library/charts/funnel.png) |
| Nhập liệu và lựa chọn | [`checkbox`](library/form-controls/checkbox.png) · [`radio`](library/form-controls/radio.png) · [`toggle`](library/form-controls/toggle.png) · [`dropdown`](library/form-controls/dropdown.png) · [`input`](library/form-controls/input.png) · [`search`](library/form-controls/search.png) · [`textarea`](library/form-controls/textarea.png) · [`file-upload`](library/form-controls/file-upload.png) · [`password`](library/form-controls/password.png) · [`slider`](library/form-controls/slider.png) |
| Thao tác và bộ lọc | [`button`](library/actions/button.png) · [`segmented-control`](library/actions/segmented-control.png) · [`chip`](library/actions/chip.png) |
| Điều hướng | [`tabs`](library/navigation/tabs.png) · [`navbar`](library/navigation/navbar.png) · [`breadcrumb`](library/navigation/breadcrumb.png) · [`pagination`](library/navigation/pagination.png) · [`stepper`](library/navigation/stepper.png) · [`menu`](library/navigation/menu.png) |
| Hiển thị nội dung | [`list`](library/content/list.png) · [`accordion`](library/content/accordion.png) · [`badge`](library/content/badge.png) · [`kpi`](library/content/kpi.png) · [`quote`](library/content/quote.png) · [`card`](library/content/card.png) · [`avatar`](library/content/avatar.png) |
| Phản hồi và trạng thái | [`alert`](library/feedback/alert.png) · [`toast`](library/feedback/toast.png) · [`tooltip`](library/feedback/tooltip.png) · [`dialog`](library/feedback/dialog.png) · [`empty-state`](library/feedback/empty-state.png) · [`progress`](library/feedback/progress.png) · [`rating`](library/feedback/rating.png) |

Ảnh và trạng thái tải có thêm [carousel](library/media/carousel.png), [gallery](library/media/gallery.png), [spinner](library/feedback/spinner.png), [skeleton](library/feedback/skeleton.png) và [separator](library/content/separator.png).

## Dùng trong Format 2

Đặt `"format": "format_2"` ở cấp bài hoặc slide. Trong slide nội dung, chọn preset bằng `"graphic": "brand-positioning"`. Để dùng bố cục preset với chữ của bài, truyền các trường muốn thay.

```json
{
  "slide_number": 2,
  "type": "content",
  "title": "Một hệ thống CRM",
  "accent": "Bốn phần chính",
  "graphic": {
    "preset": "brand-positioning",
    "center": "CRM",
    "branches": ["Lead", "Lịch hẹn", "Báo giá", "Chăm sóc"]
  },
  "body": ["Mỗi phần trả lời một câu hỏi riêng."],
  "character": "3"
}
```

Bạn cũng có thể điền `type` và dữ liệu trực tiếp trong `graphic`.

Ví dụ, `"graphic": {"preset": "checkbox", "items": ["Lên ý tưởng", "Viết bài"], "checked": [0]}` đánh dấu mục đầu tiên.

| `type` | Dữ liệu |
| --- | --- |
| `bar_chart` | `items` gồm 2–5 cặp `label`, `value` từ 0 trở lên. `max` và `unit` là tùy chọn. |
| `mind_map` | `center` và 2–4 nhãn trong `branches`. |
| `table` | `columns` có 2–3 tiêu đề, `rows` có 1–4 dòng với cùng số ô. |
| `timeline` | `items` gồm 2–4 cặp `when`, `label`. Các mốc cách đều để thể hiện thứ tự. |
| `process` | `items` gồm 2–4 cặp `step`, `label`. Dùng số hoặc mã ngắn cho `step`. |
| `matrix` | `axes` gồm trục ngang rồi trục dọc. `quadrants` gồm 4 nhãn, đọc từ trái qua phải, hàng trên trước. |
| `line_chart`, `donut_chart`, `funnel` | `items` gồm 2–5 cặp `label`, `value` không âm và `unit` tùy chọn. Funnel dùng số giảm dần. Donut cần tổng dương. |
| Checkbox, radio, toggle, dropdown, nút, menu, danh sách và điều hướng | `items` gồm 1–4 nhãn. `selected` là vị trí bắt đầu từ 0. Checkbox dùng `checked` là danh sách vị trí, có thể để trống. |
| Input, search, textarea, upload, password | `label` và `value` là chữ trên ảnh. Với password, điền ký tự che sẵn như `••••••`. |
| Slider, progress, rating | `label` và `value` trong khoảng 0–100. Rating quy đổi về thang 5. |
| Alert, toast, tooltip, dialog, empty state, KPI, quote, card, avatar | `title` và `detail`. Avatar có thể thêm `initials`. |
| Spinner, skeleton, separator | `label` là dòng chữ đi kèm. |
| Carousel, gallery | `items` gồm 2–4 tên ảnh và `selected` là vị trí đang chọn. Hình bên trong minh họa bố cục. |
| [Giao diện có chú thích](library/compositions/annotated-interface.png) | `annotated-interface` nhận `image` và 1–2 `notes`, mỗi note gồm `x`, `y` từ 0 đến 1 và `label`. |
| [Giao diện trước → sau](library/compositions/interface-before-after.png) | `interface-before-after` nhận hai cấu hình `before`, `after` kiểu button, badge, chip hoặc tabs. Có thể đổi `before_label` và `after_label`. |
| [Chỉ số + diễn biến](library/compositions/metric-trend.png) | `metric-trend` nhận `value`, `label`, `items` và `unit` tùy chọn. |

Giữ nhãn và ô bảng trong một dòng ngắn. Khi có `graphic`, slide dành khung chính cho đồ họa. Mascot tối đa 440 px và thu thêm tùy phần chữ. Nếu khoảng trống dưới chữ còn dưới 180 px sau khi chừa lề, slide chỉ hiển thị graphic và chữ. Slide dùng icon hoặc thanh năng lượng có thể tiếp tục dùng `brand` hoặc `energy_bars`.

Thỉnh thoảng có thể dùng slide icon bằng `brand.logo_file`. Logo được căn giữa trong card trắng bo góc 288 × 288 px, với cạnh dài tối đa 200 px. Card áp dụng cho slide icon, còn `graphic` và `energy_bars` nằm trực tiếp trên nền slide.

Để bổ sung mẫu dùng chung, thêm một mã mới vào `catalog.json` với `category`, `best_for` và cấu hình `graphic`. Có thể đặt ảnh xem trước tương ứng dưới `library/<category>/`. Renderer dựng graphic từ dữ liệu JSON của bài.

## Ảnh meme

[Thư viện meme](memes/README.md) ghi nguồn và gợi ý dùng cho từng ảnh. Có thể đưa đường dẫn ảnh vào trường `image` của một cảnh Format 4 hoặc dùng trong bố cục ảnh chú thích.
