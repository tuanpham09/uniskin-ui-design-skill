# Form Controls — Dropdown / Multi-Select / Radio / Checkbox

Gọi: `UniSkin form-controls`. Chi tiết từng loại trong `templates/form-input.md`.

QUAN TRỌNG (user chốt 01/12/2026 ~00:21, cập nhật 01/12/2026 ~00:54): dropdown **đã chọn sẵn trong lock `components.dropdown`** (mặc định `sheet`) — user chọn 1 trong 3 dạng ở §1, agent dùng đúng dạng đó khi dựng màn. Khi chưa lock, các style dưới đây do **AGENT TỰ CHỌN khi thiết kế màn, theo ngữ cảnh** — ví dụ list dài thì dùng dạng sheet, ít lựa chọn thì dùng dạng menu (xem quy tắc quyết định ở §5). Các control khác (multi-select, radio, checkbox) vẫn do agent tự chọn theo ngữ cảnh; chỉ dropdown là có chỗ chọn sẵn trong Setup Wizard (mục Thành phần).

## 0. Luật chung cho mọi control
- Touch target ≥ 48 (mobile) / 44 (iOS tối thiểu). Control nhỏ hơn thì mở rộng vùng chạm vô hình, không thu nhỏ control.
- Trạng thái bắt buộc đủ 4: mặc định / đã chọn / vô hiệu (disabled) / lỗi — thiếu 1 trạng thái là chưa xong.
- Vô hiệu: mờ 50%, không bấm được, phải có lý do (tooltip / chữ nhỏ) — không để user đoán vì sao không bấm được.
- Lỗi: icon + chữ đỏ dưới control, không chỉ đổi màu viền.
- Màu: icon/check/tick dùng `primary`; viền dùng `border`; nền đã chọn dùng `accent` nhạt của token; chữ dùng `text` / `muted`. Không dùng màu lạ ngoài token.
- Label luôn hiện trên control, không dùng placeholder thay label.

## 1. Dropdown / Select — chọn 1 trong nhiều
**Chọn sẵn trong lock `components.dropdown` (user chốt 01/12/2026 ~00:54) — mặc định `sheet`.** Cờ setup: `--dropdown sheet|menu|search`; lệnh: `UniSkin dropdown sheet|menu|search`. Kiểm tra: C15.

| Dạng | Khi nào dùng | Số đo / hành vi |
|---|---|---|
| **Sheet (bottom-sheet)** | Mobile, list dài (≥ 6 lựa chọn) hoặc cần cuộn | Mở sheet từ dưới (peek → half → expanded); mỗi lựa chọn cao 48–56, đã chọn có tick + chữ đậm; có nút Đóng rõ; tìm kiếm trong sheet nếu ≥ 10 lựa chọn |
| **Menu thả (popover)** | Tablet / web, list ngắn (≤ 5 lựa chọn), không gian đủ | Menu thả ngay dưới field, rộng bằng field, bo góc = radius `card`, bóng `shadow-medium`; bấm ngoài thì đóng; mỗi lựa chọn cao 48 |
| **Search trong list** | List rất dài (VD chọn tỉnh / quốc gia, ≥ 20 lựa chọn) | Ô search trên cùng (icon Search Lucide + placeholder), lọc ngay khi gõ; kết quả trống thì hiện empty state "Không tìm thấy", không để list trắng |

- Field dropdown: cao 48, icon ChevronDown Lucide bên phải, chữ đã chọn = `text`, chưa chọn = placeholder `muted`.
- Trạng thái lỗi: viền `error` + icon + chữ đỏ dưới field; đã chọn sai thì giữ lựa chọn cũ, không tự reset.

## 2. Multi-Select — chọn nhiều
| Dạng | Khi nào dùng | Số đo / hành vi |
|---|---|---|
| **Chip chọn nhiều** | Ít lựa chọn (≤ 8), chọn nhanh không cần mở màn khác (VD chọn tag, sở thích) | Chip cao 32–40, bo `pill` (999), chưa chọn: viền `border` + chữ `text`; đã chọn: nền `primary` + chữ trắng + icon Check Lucide; bấm lại để bỏ chọn; tối đa hiện 2 hàng, quá thì "Xem thêm" |
| **List có tick** | Nhiều lựa chọn (≥ 9) hoặc cần xem mô tả từng lựa chọn | Mở sheet / màn riêng; mỗi dòng cao 48–56, checkbox vuông bên phải + tick khi chọn; header hiện "Đã chọn n" + nút Xong; nút Xong full-width ở đáy |

- Đếm số đã chọn luôn hiện (VD "Đã chọn 3"), không bắt user nhớ mình đã chọn gì.
- Giới hạn tối đa (nếu có) phải ghi rõ trước khi chọn (VD "Chọn tối đa 3"), đủ giới hạn thì các lựa chọn còn lại vô hiệu kèm lý do.

## 3. Radio — chọn 1 trong nhóm, thấy hết các lựa chọn
| Dạng | Khi nào dùng | Số đo / hành vi |
|---|---|---|
| **Tròn chuẩn** | Form thường, 2–5 lựa chọn, cần thấy hết (VD giới tính, phương thức thanh toán) | Vòng tròn 20–24, viền `border` 2px; đã chọn: chấm `primary` giữa + viền `primary`; label bên phải, cả dòng bấm được (touch 48) |
| **Card chọn** | Lựa chọn có mô tả / giá / icon riêng (VD gói cước, phương thức giao hàng) | Card bo góc = radius `card`, padding 16; đã chọn: viền `primary` 2px + nền `accent` nhạt + tick góc phải; chưa chọn: viền `border` |
| **Segmented** | 2–4 lựa chọn ngang hàng, chuyển nhanh (VD Ngày / Tuần / Tháng) | Thanh cao 32–40, bo `pill` hoặc radius `button`; đoạn đã chọn: nền `surface` + chữ đậm; đoạn chưa chọn: chữ `muted`; trượt ≤ 200ms |

- Radio là chọn 1: chọn cái mới thì tự bỏ cái cũ, không cần bấm lại để bỏ.
- Nhóm radio phải có label nhóm chung phía trên (VD "Phương thức thanh toán").

## 4. Checkbox — chọn / không chọn, độc lập từng cái
| Dạng | Khi nào dùng | Số đo / hành vi |
|---|---|---|
| **Vuông chuẩn** | Form thường, đồng ý điều khoản, chọn nhiều độc lập | Ô vuông 20–24, bo góc 4–6; đã chọn: nền `primary` + tick trắng Lucide; chưa chọn: viền `border` 2px; label bên phải, cả dòng bấm được (touch 48) |
| **Switch** | Bật / tắt 1 tính năng (VD thông báo, chế độ tối) — trạng thái on/off rõ | Track 52×32, bo `pill`; bật: nền `primary`, nút tròn trắng phải; tắt: nền `muted` nhạt, nút tròn trắng trái; chuyển ≤ 200ms; label bên trái, switch bên phải |
| **Card tick** | Lựa chọn có hình / mô tả, chọn nhiều độc lập (VD chọn ảnh, chọn dịch vụ thêm) | Card bo góc = radius `card`; đã chọn: viền `primary` 2px + tick tròn `primary` góc trên phải; chưa chọn: viền `border` |

- Checkbox khác radio: mỗi checkbox độc lập, bấm lại để bỏ chọn; không tự bỏ chọn cái khác.
- "Chọn tất cả" (nếu có) phải là 1 checkbox riêng, trạng thái 3 nấc: chưa chọn / chọn 1 phần (dấu trừ) / chọn hết.

## 5. Agent chọn dạng nào — quy tắc quyết định
1. Số lựa chọn ≤ 5 và thấy hết được → radio tròn / segmented / menu thả (tùy ngang hay dọc).
2. Số lựa chọn 6–10 → dropdown sheet hoặc list có tick.
3. Số lựa chọn > 10 → dropdown có search trong list.
4. Chọn nhiều + ít lựa chọn → chip; chọn nhiều + nhiều lựa chọn → list có tick.
5. Bật/tắt 1 tính năng → switch; đồng ý / chọn độc lập → checkbox vuông.
6. Lựa chọn có giá / mô tả / ảnh riêng → card chọn (radio) hoặc card tick (checkbox).
- Agent ghi rõ trong file giao: đã chọn dạng nào + vì sao (theo 6 quy tắc trên). User không cần chọn dạng này lúc setup.
