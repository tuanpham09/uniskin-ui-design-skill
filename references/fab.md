# FAB — Floating Action Button: style + hiệu ứng

Gọi: `UniSkin fab`, `UniSkin fab expand`, `UniSkin fab drag`.

## 1. Chuẩn chung (áp cho mọi style, mọi platform)
- Kích thước: FAB chính 56×56, mini FAB 40×40. Touch target tối thiểu 48, vùng chạm của FAB chính là 56.
- Vị trí mặc định: góc phải dưới, cách mép phải 16, cách bottom nav / safe area 16. Không che nội dung quan trọng, không che CTA chính của màn.
- Icon: 1 icon Lucide duy nhất, size 24, màu on-primary trên nền primary. Cấm emoji / icon text.
- Màu: lấy từ token global `--uniskin-primary` / `UniSkinColors.primary`. Đổi token thì FAB đổi theo.
- Elevation / bóng: theo style đã lock, không tự thêm bóng nặng.
- 1 màn tối đa 1 FAB. Không đặt 2 FAB cùng lúc.
- Accessibility: FAB phải có label ("Tạo mới", "Thêm"), VoiceOver / TalkBack đọc được. Khi mở menu con, focus đi vào nút con đầu tiên, bấm ra ngoài / bấm FAB lại thì đóng.

## 2. Các style FAB (theo style đã lock)
| Style | Hình | Hiệu ứng mở |
|---|---|---|
| clean | Tròn 56, primary primary (token) | Fade + scale 200ms |
| bold | Tròn 56, primary primary của bold (token), bóng đậm | Spring, nảy nhẹ |
| soft | Tròn 56, primary primary của soft (token), blur nhẹ | Slide-up 250ms |
| editorial | Vuông bo 4, đen text của editorial (token) | Fade 300ms, không bóng |
| pro | Tròn 56, navy primary của pro (token), nhỏ gọn | Fade 150ms |

- Extended FAB (nút dài có chữ): chỉ dùng khi action chính cần chữ, VD "+ Tạo mới". Khi cuộn xuống thì thu lại thành tròn, cuộn lên thì mở ra.

## 3. FAB mở rộng — Speed Dial
Nhấn FAB → hiện 3 nút nhỏ phía trên, xếp dọc, mỗi nút có icon + label.
- Thứ tự: nút gần FAB nhất hiện cuối cùng, stagger 50ms mỗi nút, tổng ≤ 250ms.
- Mini FAB 40, label dạng pill nhỏ bên trái nút, chữ ≥ 12, contrast ≥ 4.5:1.
- Icon chính xoay 45 độ thành dấu X khi mở (rotate 200ms), bấm lại thì đóng.
- Có backdrop mờ nhẹ sau lưng, bấm backdrop thì đóng. Không cho bấm xuyên qua backdrop.
- Tối đa 3 action con. Quá 3 thì không dùng FAB nữa, dùng Bottom Sheet.
- Đóng khi: bấm FAB lại, bấm backdrop, bấm 1 action con, hoặc vuốt xuống.

## 4. FAB kéo thả được — Draggable FAB
- Kéo: chạm giữ FAB rồi kéo, FAB đi theo ngón tay, có hiệu ứng nhỏ lại 90% khi đang kéo.
- Thả: FAB tự dính vào mép gần nhất (trái / phải), cách mép 16, không dính giữa màn, không dính lên trên che header.
- Khi đang kéo thì tắt hiệu ứng mở menu con. Thả xong mới được bấm mở.
- Không kéo FAB ra khỏi màn, không kéo đè lên bottom nav. Vị trí sau khi kéo chỉ lưu trong phiên dùng, mở app lại thì về vị trí mặc định góc phải dưới, trừ khi user đã lưu vị trí trong settings.
- Trên web: kéo bằng chuột, giống mobile. Không dùng FAB draggable cho action quan trọng duy nhất của màn (vì user có thể kéo nó đi mất).

## 5. Hiệu ứng di chuyển nhỏ (micro-motion)
- Nhấn: scale 95% trong 100ms rồi về 100%.
- Mở menu: mini FAB bay lên từ vị trí FAB chính, không xuất hiện đột ngột.
- Đóng menu: bay ngược về FAB chính rồi biến mất.
- Tôn trọng Reduce Motion: nếu user bật giảm chuyển động thì tắt stagger / bay, chỉ fade nhanh 100ms.
- Mọi hiệu ứng ≤ 300ms, theo motion token của style đã lock.

## 6. Agent làm như thế nào khi user gọi
- `UniSkin fab` → FAB đơn, style theo lock.
- `UniSkin fab expand` / `UniSkin fab 3` → speed dial 3 nút, hỏi user 3 action là gì nếu chưa rõ.
- `UniSkin fab drag` → FAB kéo thả được, kèm luật dính mép.
- `UniSkin fab extended` → FAB dài có chữ.
- Không tự thêm FAB nếu màn đã có CTA chính full-width ở dưới — 1 màn chỉ có 1 action chính nổi bật nhất.

## 7. Các dạng FAB chọn sẵn (lock `components.fab`, user chốt 01/12/2026 ~00:54)
**Mặc định: `single`.** Cờ setup: `--fab single|speed-dial|extended|draggable`; lệnh: `UniSkin fab single|speed-dial|extended|draggable` (ghi vào lock `components.fab`, rồi chạy `generate_tokens.py` + `UniSkin check` (C15)). Đổi dạng FAB không đổi style, palette hay các thành phần khác.

| Dạng (giá trị lock) | Khi nào dùng | Số đo / hành vi |
|---|---|---|
| `single` (mặc định) | 1 action chính duy nhất của màn (VD tạo mới, thêm) | FAB tròn 56×56, icon Lucide 24, nền primary, bấm là làm luôn |
| `speed-dial` | 2–3 action liên quan (VD tạo bài / tải ảnh / quét) | Bấm FAB → tối đa 3 nút mini 40 phía trên, stagger 50ms, icon chính xoay 45 độ thành X, có backdrop mờ |
| `extended` | Action chính cần chữ để rõ nghĩa (VD "+ Tạo mới") | FAB dài có icon + chữ, cuộn xuống thu lại thành tròn 56, cuộn lên mở ra |
| `draggable` | User hay che nội dung, cần dời FAB đi chỗ khác | Kéo thả tự do, thả dính mép trái/phải gần nhất cách mép 16, không che header hay bottom nav; không dùng cho action quan trọng duy nhất của màn |
