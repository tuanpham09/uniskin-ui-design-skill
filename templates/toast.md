# Template: Toast — `UniSkin toast`

Xem quy chuẩn đầy đủ ở `references/toast.md`. Tóm tắt để agent dùng nhanh:

- 1 lúc 1 toast, dính đáy, cách mép 16, hiện 3s tự mất, vuốt để đóng.
- 4 loại: success (Check), error (AlertCircle), info (Info), warning (AlertTriangle) — icon Lucide, không emoji.
- Nền đậm, chữ trắng, contrast ≥ 4.5:1, không chỉ phân biệt bằng màu.
- Có undo thì dùng snackbar, không thì toast thuần.
- Error nghiêm trọng thì dùng Dialog, không dùng toast.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin toast variant <số>` (hoặc `UniSkin toast <số>`). Không kèm số → dùng biến thể đã lock cho toast; lock không ghi toast → variant 1. Chỉ đổi variant cho toast, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Dính đáy (mặc định) | 1 lúc 1 toast, dính đáy, cách mép 16, hiện 3s tự mất, vuốt để đóng — vị trí chuẩn, ít che nội dung |
| 2 | Dính đỉnh | Toast hiện ở đỉnh màn, dưới status bar, hiện 3s tự mất — dùng khi đáy màn đang có nút chính/tab bar, tránh che nút quan trọng |
| 3 | Snackbar có nút hành động | Toast dạng snackbar: chữ + 1 nút hành động (VD "Hoàn tác"), hiện 5s — dùng khi hành động vừa làm cần cho user huỷ lại (VD đã xoá 1 mục) |

