# Danh mục thành phần UI — Mobile + Web

Tuấn chốt 01/12/2026 ~00:56: liệt kê **tất cả** thành phần khi thiết kế UI mobile hoặc web,
để Tuấn chọn vài cái tiêu biểu, thiết kế style khác nhau cho từng cái; sau này user chọn
style trực tiếp trên UniSkin Setup và hệ thống tuân thủ theo đã chọn.

- **01/12/2026 ~00:58 (Tuấn chốt): cả 27 thành phần còn thiếu đã có chuẩn + 3 style sẵn** — mỗi thành phần có kích thước, trạng thái, hành vi, khi nào dùng, luật contrast/touch theo Global; nếu user KHÔNG chọn sẵn thì agent dùng style mặc định (style 1) theo chuẩn đó. Thiết kế theo luật anti-slop S1–S10, 1 điểm nhấn, khoảng trắng lớn, không AI hóa.

- **Tổng: 68 thành phần** — ✅ **68 đã có style** trong skill, ⏳ **0 chưa có style**.
- Trạng thái ✅ = đã có luật/biến thể trong skill (ghi rõ file nguồn). ⏳ = chưa có style riêng — hiện không còn thành phần nào ở trạng thái này.
- Khi cần thêm thành phần mới: thêm style/biến thể vào file nguồn
  tương ứng (hoặc file mới trong `references/`), rồi cập nhật trạng thái ở đây từ ⏳ → ✅.
- **Quy tắc chung mọi thành phần:** chỉ dùng token đã lock, icon Lucide, contrast ≥ 4.5:1,
  touch ≥ 44pt iOS / 48dp Android, motion 150–300ms, tôn trọng Reduce Motion.

## 1. Điều hướng (11)

| # | Thành phần | Mô tả 1 dòng | Style hiện có | Mobile / Web khác nhau |
|---|---|---|---|---|
| 1.1 | Bottom tab | Thanh tab dưới đáy, tối đa 5 tab | ✅ `references/navigation-bar.md` — 5 loại + 4 loại bổ sung | Mobile chính; web ≥ 1024 dùng side nav |
| 1.2 | Top app bar | Thanh trên cùng: tiêu đề + hành động | ✅ `references/navigation-bar.md` — top app bar | Mobile 56 + safe area; web cao hơn, có search |
| 1.3 | Nav rail | Thanh dọc hẹp bên trái (tablet) | ✅ `references/navigation-bar.md` — rail 80 | Tablet 768–1023; mobile không dùng |
| 1.4 | Side nav | Thanh dọc rộng, desktop | ✅ `references/navigation-bar.md` — side nav 220 | Web ≥ 1024; mobile thay bằng drawer |
| 1.5 | Drawer | Ngăn kéo điều hướng trượt từ cạnh | ✅ `references/drawer.md` + `templates/drawer.md` | Mobile modal + backdrop; tablet standard/rail |
| 1.6 | Tabs | Tab chuyển nội dung trong 1 màn | ✅ `references/navigation-bar.md` — scrollable tabs + tab "More" | Mobile cuộn ngang; web hiện đủ tab |
| 1.7 | Segmented control | Nhóm nút chọn 1 trong vài lựa chọn | ✅ `references/navigation-bar.md` + `references/form-controls.md` | Giống nhau; web có thể rộng hơn |
| 1.8 | Breadcrumb | Đường dẫn vị trí hiện tại | ✅ `references/pagination-breadcrumb.md` — 3 style: compact (mặc định) / full / dropdown | Chủ yếu web; mobile hiếm, dùng back button |
| 1.9 | Pagination | Chuyển trang danh sách | ✅ `references/pagination-breadcrumb.md` — 3 style: numbers / prev-next (mặc định) / infinite | Web dùng số trang; mobile dùng "Xem thêm"/cuộn vô hạn |
| 1.10 | Stepper | Các bước tiến trình (đăng ký, checkout) | ✅ `references/pagination-breadcrumb.md` — 3 style: dots (mặc định) / numbered / bar | Mobile 1 bước/màn; web có thể hiện đủ bước |
| 1.11 | Back button | Nút quay lại màn trước | ✅ `references/pagination-breadcrumb.md` — 3 style: icon / icon-label (mặc định) / text | Mobile vuốt phải cũng quay lại; web chỉ nút |

## 2. Form & nhập liệu (14)

| # | Thành phần | Mô tả 1 dòng | Style hiện có | Mobile / Web khác nhau |
|---|---|---|---|---|
| 2.1 | Text field | Ô nhập 1 dòng | ✅ `templates/form-input.md` — đủ 4 trạng thái | Mobile mở bàn phím đúng loại; web có thể rộng hơn |
| 2.2 | Textarea | Ô nhập nhiều dòng | ✅ `templates/form-input.md` | Mobile tự giãn cao; web kéo giãn tay được |
| 2.3 | Dropdown / Select | Chọn 1 trong nhiều | ✅ `references/form-controls.md` — sheet / menu thả / search trong list | Mobile dùng sheet; tablet/web dùng menu thả |
| 2.4 | Multi-select | Chọn nhiều | ✅ `references/form-controls.md` — chip / list có tick | Giống nhau; mobile mở sheet riêng khi nhiều |
| 2.5 | Radio | Chọn 1 trong nhóm | ✅ `references/form-controls.md` — tròn chuẩn / card chọn / segmented | Giống nhau |
| 2.6 | Checkbox | Chọn độc lập / đồng ý | ✅ `references/form-controls.md` — vuông chuẩn / switch / card tick | Giống nhau |
| 2.7 | Switch | Bật/tắt 1 tính năng | ✅ `references/form-controls.md` — track 52×32 | Giống nhau |
| 2.8 | Slider | Kéo chọn giá trị trong khoảng | ✅ `references/slider-upload.md` — 3 style: single (mặc định) / range / withInput | Mobile kéo ngón tay; web kéo chuột + nhập số |
| 2.9 | Date picker | Chọn ngày | ✅ `references/date-time-picker.md` — 3 style: month (mặc định) / wheel / typed | Mobile bánh xe/lịch sheet; web lịch thả |
| 2.10 | Time picker | Chọn giờ | ✅ `references/date-time-picker.md` — 3 style: wheel (mặc định) / clock / typed | Mobile bánh xe; web nhập giờ |
| 2.11 | Search field | Ô tìm kiếm + gợi ý | ✅ `templates/search.md` + biến thể tìm + gợi ý / bộ lọc chip / giọng nói | Mobile search ở top bar; web search giữa header |
| 2.12 | OTP | Nhập mã xác minh 6 số | ✅ Biến thể login 4 (SĐT/OTP) | Mobile tự điền từ SMS; web nhập tay |
| 2.13 | File upload | Chọn/tải file lên | ✅ `references/slider-upload.md` — 3 style: dragdrop / button (mặc định) / camera | Mobile chụp ảnh/chọn thư viện; web kéo-thả |
| 2.14 | Autocomplete | Gõ thì gợi ý ngay | ✅ `references/slider-upload.md` — 3 style: below (mặc định) / rich / fullscreen | Giống nhau; mobile gợi ý dưới field |

## 3. Nút & hành động (11)

| # | Thành phần | Mô tả 1 dòng | Style hiện có | Mobile / Web khác nhau |
|---|---|---|---|---|
| 3.1 | Primary button | Nút chính, 1/màn | ✅ Token `primary` + luật accent placement (`references/color-system.md`) | Mobile full-width ở đáy; web có thể vừa nội dung |
| 3.2 | Secondary button | Nút phụ | ✅ Token `secondary` + border full 1px (`references/color-system.md` §11b) | Giống nhau |
| 3.3 | Outline button | Nút viền, nền trong suốt | ✅ Border `buttonSecondary` full 1px | Giống nhau |
| 3.4 | Ghost button | Nút chỉ chữ, không viền không nền | ✅ `references/buttons-feedback.md` — 3 style: bordered (mặc định) / text-only / tinted | Giống nhau; dùng cho hành động phụ |
| 3.5 | Danger button | Nút hành động nguy hiểm (xóa) | ✅ `references/buttons-feedback.md` — 3 style: solid (mặc định) / outlined / text-only-2step | Giống nhau; cần xác nhận trước khi chạy |
| 3.6 | Icon button | Nút chỉ có icon | ✅ Luật icon-button (`references/global-standards.md`): Lucide 24 + label | Mobile touch ≥ 44; web hover hiện tooltip |
| 3.7 | FAB | Nút tròn nổi góc phải dưới | ✅ `references/fab.md` — đơn / speed dial / extended / draggable | Mobile 56×56; web có thể đặt theo bố cục |
| 3.8 | Speed dial | FAB mở ra nhiều nút con | ✅ `references/fab.md` — tối đa 3 nút, stagger 50ms | Giống nhau |
| 3.9 | Chip / Tag | Nhãn chọn/lọc nhỏ | ✅ `references/form-controls.md` (chip chọn nhiều) + border `chip` | Giống nhau |
| 3.10 | Link | Chữ bấm được trong đoạn văn | ✅ Token `primary`, luật accent placement | Mobile chạm ≥ 44; web hover gạch chân |
| 3.11 | Button loading | Nút đang chạy, có spinner | ✅ `references/buttons-feedback.md` — 3 style: spinner-label (mặc định) / spinner-verb / collapse-circle | Giống nhau; cấm bấm 2 lần |

## 4. Hiển thị dữ liệu (11)

| # | Thành phần | Mô tả 1 dòng | Style hiện có | Mobile / Web khác nhau |
|---|---|---|---|---|
| 4.1 | Card | Thẻ chứa nội dung | ✅ Border `card` full 1px + shadow token (`references/color-system.md`) | Mobile 1 cột; web grid nhiều cột |
| 4.2 | List row | Dòng trong danh sách | ✅ Border `listRow` chỉ viền dưới 1px | Mobile vuốt hiện action; web hover hiện action |
| 4.3 | Table | Bảng dữ liệu | ✅ `references/table-data.md` — 3 style: clean (mặc định) / zebra / card | Mobile chuyển thành card/list; web bảng đầy đủ |
| 4.4 | Avatar | Ảnh đại diện tròn | ✅ `templates/edit-profile.md` (đổi được) + dashboard | Giống nhau; web có thể lớn hơn |
| 4.5 | Badge | Huy hiệu số/chữ trên icon | ✅ `references/navigation-bar.md` — nền error, tối đa "99+" | Giống nhau |
| 4.6 | Progress bar | Thanh tiến độ | ✅ `references/table-data.md` — 3 style: bar (mặc định) / ring / text | Giống nhau |
| 4.7 | Skeleton | Khung xám lúc đang tải | ✅ `references/skeleton.md` + `templates/skeleton.md` — tối đa 3s | Giống nhau |
| 4.8 | Chart mini | Biểu đồ nhỏ trong thẻ | ✅ `references/table-data.md` — 3 style: bar (mặc định) / line / spark | Mobile đơn giản; web chi tiết hơn |
| 4.9 | Divider | Đường phân cách | ✅ Border `divider` chỉ viền dưới 1px | Giống nhau |
| 4.10 | Image | Ảnh hiển thị | ✅ `references/table-data.md` — 3 style: rounded (mặc định) / full-bleed / thumb | Mobile full-width; web theo grid |
| 4.11 | Video player | Trình phát video | ✅ `references/table-data.md` — 3 style: minimal (mặc định) / full / vertical | Mobile dọc 9:16; web ngang 16:9 |

## 5. Phản hồi (9)

| # | Thành phần | Mô tả 1 dòng | Style hiện có | Mobile / Web khác nhau |
|---|---|---|---|---|
| 5.1 | Toast / Snackbar | Thông báo nhẹ, tự mất sau 3s | ✅ `references/toast.md` + `templates/toast.md` — 6 hướng | Mobile mặc định dưới; web có thể góc phải |
| 5.2 | Alert / Dialog | Hộp thoại cần xác nhận | ✅ `references/bottom-sheet-modal.md` — interruption → modal | Mobile full-width; web giữa màn |
| 5.3 | Modal | Cửa sổ phủ lên màn | ✅ `references/bottom-sheet-modal.md` | Mobile gần full màn; web hộp giữa |
| 5.4 | Bottom sheet | Tấm trượt từ dưới lên | ✅ `references/bottom-sheet-modal.md` + `templates/bottom-sheet.md` | Mobile chính; web ít dùng |
| 5.5 | Tooltip | Chú thích khi hover/chạm giữ | ✅ `references/tooltip-popover.md` — 3 style: short-dark (mặc định) / titled / with-shortcut | Mobile chạm giữ; web hover |
| 5.6 | Popover | Hộp nhỏ gắn với 1 phần tử | ✅ `references/tooltip-popover.md` — 3 style: action-menu (mặc định) / titled-card / filter-panel | Giống nhau |
| 5.7 | Loading spinner | Vòng xoay đang tải | ✅ `references/tooltip-popover.md` — 3 style: ring (mặc định) / ring-label / dots | Giống nhau; chỉ dùng khi không có bố cục để skeleton |
| 5.8 | Empty state | Màn trống, chưa có dữ liệu | ✅ Luật chung QC §5 (đủ loading/empty/error) — chưa có biến thể riêng | Giống nhau; mobile 1 cột ngắn |
| 5.9 | Error state | Màn lỗi, có nút thử lại | ✅ Luật chung QC §5 — chưa có biến thể riêng | Giống nhau |

## 6. Bố cục & khác (12)

| # | Thành phần | Mô tả 1 dòng | Style hiện có | Mobile / Web khác nhau |
|---|---|---|---|---|
| 6.1 | Hero | Khối mở đầu nổi bật | ✅ `references/landing-page-brief.md` + tiêu đề hero ≤ 24 | Mobile 1 cột; web 2 cột + ảnh |
| 6.2 | Carousel | Slide ảnh ngang có nút + dots | ✅ `references/transitions-swipe-carousel.md` — autoplay tắt mặc định | Mobile vuốt; web nút + dots |
| 6.3 | Accordion | Mở/gập từng mục | ✅ `references/accordion-comment.md` — 3 style: dòng chia viền dưới (mặc định) / card gập / chỉ 1 mục mở | Giống nhau |
| 6.4 | Collapsible | Thu gọn/mở rộng 1 khối | ✅ `references/accordion-comment.md` — 3 style: xem thêm trong dòng (mặc định) / khối gập có viền / gập từng bước | Giống nhau |
| 6.5 | Calendar | Lịch xem/chọn ngày | ✅ `references/date-time-picker.md` — 3 style: month (mặc định) / multi / events | Mobile 1 tháng; web nhiều tháng |
| 6.6 | Map | Bản đồ | ✅ `references/slider-upload.md` — 3 style: static (mặc định) / interactive / withList | Mobile full màn; web trong card |
| 6.7 | Rating | Đánh giá sao | ✅ `references/accordion-comment.md` — 3 style: sao lớn chạm chọn (mặc định) / sao + chữ mô tả / thanh phân bổ điểm | Giống nhau |
| 6.8 | Comment | Bình luận + trả lời | ✅ `references/accordion-comment.md` — 3 style: một cột phẳng (mặc định) / lồng cấp trả lời / nổi bật bình luận hay nhất | Mobile 1 cột; web có lồng cấp |
| 6.9 | Chat bubble | Bong bóng chat | ✅ `templates/chat.md` — biến thể bong bóng | Giống nhau |
| 6.10 | Notification | Thông báo trong app | ✅ `references/tooltip-popover.md` — 3 style: list (mặc định) / grouped-day / unread-only | Mobile đẩy hệ thống; web chuông trong app |
| 6.11 | Settings row | Dòng cài đặt (nhãn + control) | ✅ `templates/settings.md` — biến thể nhóm/list/tìm kiếm | Giống nhau |
| 6.12 | Paywall card | Thẻ gói trả phí | ✅ `templates/paywall.md` — tối đa 2 gói, trial timeline | Mobile 1 cột; web 2 cột |

## Tổng kết

- **68 thành phần**: 68 ✅ đã có style, 0 ⏳ chưa có style — đủ 81 style mới cho 27 thành phần (mỗi thành phần 3 style, thêm vào 41 thành phần đã có style từ trước).
- 27 thành phần mới có style (01/12/2026): Điều hướng 4 (breadcrumb, pagination, stepper, back button) ·
  Form 5 (slider, date picker, time picker, file upload, autocomplete) ·
  Nút 3 (ghost, danger, button loading) · Dữ liệu 5 (table, progress bar, chart mini, image, video player) ·
  Phản hồi 3 (tooltip, popover, loading spinner) · Bố cục 7 (accordion, collapsible, calendar, map, rating, comment, notification).
- Chọn style thành phần trên UniSkin Setup (mục Thành phần, bước 5): mỗi thành phần chọn 1 trong 3 style, ghi vào lock `components.<tên>` (VD `components.pagination: prev-next`); không chọn thì dùng style 1 mặc định theo chuẩn trong file nguồn. File luật mới: `references/pagination-breadcrumb.md`, `references/table-data.md`, `references/date-time-picker.md`, `references/slider-upload.md`, `references/buttons-feedback.md`, `references/tooltip-popover.md`, `references/accordion-comment.md`.
