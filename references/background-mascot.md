# Background nhân vật / mascot — hiệu ứng nền có điểm nhấn

Gọi: `UniSkin background mascot` / `UniSkin mascot` — **mặc định TẮT, chỉ bật khi user yêu cầu rõ.** Không có yêu cầu thì thiết kế như bình thường theo quy chuẩn sẵn, không tự thêm nền nhân vật. Ví dụ tham khảo: Mochi Reader — nền tối + mảng màu + mascot tròn vẫy tay chào ở góc, có chuyển động nhẹ (vẫy tay) nhưng ảnh tĩnh không thấy được.

## Luật mới (user chốt 01/12/2026 ~00:42) — agent TỰ TẠO + TỰ CHỌN VỊ TRÍ
Khi user bật mascot, agent KHÔNG dùng một mascot cố định cho mọi app, và KHÔNG phải lúc nào cũng đặt mascot ở cuối màn. Agent phải:
1. **Tự tạo ảnh background nền + link/asset mascot KHÁC NHAU cho phù hợp từng loại app và từng màn** — mascot phải đúng nhân vật / phong cách của app đó (VD app học tiếng Trung: nhân vật / chữ Hán; app bán hàng: nhân vật mua sắm; app sức khỏe: nhân vật vận động). Không bê mascot của app này sang app khác.
2. **Tự chọn vị trí đặt mascot cho hợp lý theo từng màn** — vị trí không cố định; agent quyết theo bố cục màn đó, miễn là không che CTA / chữ / điểm nhấn. Lock ghi `mascot.position`: `auto` (mặc định — agent tự chọn theo màn) hoặc vị trí cụ thể `top-right` / `bottom-right` / `center` / `bottom-left`. User chọn vị trí cụ thể thì agent dùng đúng vị trí đó trên mọi màn; `auto` thì agent được đổi vị trí theo từng màn.

## Quy trình agent chọn mascot (khi mascot=on)
1. **Đọc loại app + màn đang làm** (từ lock: `app` + tên màn) — mascot phải kể đúng câu chuyện của app đó, không phải nhân vật generic.
2. **Tạo/tìm 2 thứ riêng cho app đó:** (a) ảnh background nền — tông màu theo token đã lock, độ tương phản chữ trên nền vẫn ≥4.5:1 (thêm lớp phủ nền nếu cần); (b) link/asset mascot — 1 nhân vật duy nhất / màn, phong cách nhất quán với background (cùng bộ màu, cùng nét vẽ).
3. **Chọn vị trí theo màn** (xem bảng gợi ý dưới) — đặt xong phải kiểm tra: mascot không che input / nút / giá / điểm nhấn, không tranh với CTA. Nếu che thì đổi vị trí khác hoặc làm mờ thêm, không được giữ nguyên vị trí xấu.
4. **Ghi lại lựa chọn vào lock** (`mascot: {enabled, position}`) và ghi chú trong file màn: mascot nào, link/asset nào, đặt ở đâu — để màn sau dùng lại đúng bộ đó, không tạo mascot mới mỗi màn.

## Vị trí gợi ý theo màn (position=auto — agent tự chọn, đây là điểm khởi đầu)
| Màn | Vị trí gợi ý | Vì sao hợp lý |
|---|---|---|
| Login | `top-right` hoặc `center` sau hero | Hero ở giữa, mascot ở góc trên phải chào user; hoặc mờ sau tiêu đề chào mừng, không che form |
| Dashboard | `bottom-right` | Số liệu + thẻ ở trên, góc dưới phải thường trống; mascot nhỏ ở đó không che số chính |
| Chat | `center` phía sau (mờ rất nhẹ) | Bong bóng chat chiếm 2 bên, chỉ còn khoảng giữa phía sau để đặt mascot mờ |
| Settings | `bottom-left` | List cài đặt dài, góc dưới trái ít nội dung quan trọng nhất |
| Onboarding | `center` sau hero | Màn onboarding vốn có hero giữa, mascot là một phần của hero |
| Paywall | `top-right` | Gói + giá là điểm nhấn ở giữa/dưới, mascot góc trên không tranh giá |
| Empty state | `center` | Màn trống, mascot chính là điểm nhấn phụ của màn |
| Form dài / checkout | `bottom-right`, mờ rất nhẹ | Form chiếm hết màn, chỉ góc dưới còn trống sau nút chính |

## Lớp hiển thị — mascot LUÔN ở lớp DƯỚI CÙNG (user chốt 01/12/2026 ~00:42)
Mascot + ảnh background nền là lớp trang trí thấp nhất của màn — **mọi chữ, nút, thẻ, ô nhập đều nằm TRÊN mascot**. Chỗ nào có chữ thì chữ đè lên mascot, chữ vẫn đọc rõ, không bị mascot che hay làm mờ:
- **z-index mascot thấp nhất:** mascot/background ở z-index 0 (lớp nền), nội dung (chữ, nút, thẻ, ô nhập) ở z-index cao hơn. Không có trường hợp nào mascot nằm trên chữ hay nút.
- **Mascot chỉ là nền trang trí mờ phía sau:** opacity thấp, không tranh với nội dung; nếu mascot nổi quá thì giảm opacity, không được tăng độ nổi của chữ để bù.
- **Contrast chữ trên vùng có mascot vẫn ≥4.5:1:** đo contrast trên đúng vùng nền có mascot phía sau (kể cả khi đã có lớp phủ). Nếu mascot làm chữ khó đọc thì **giảm opacity mascot hoặc dời vị trí mascot** — không được đổi màu chữ ra khỏi token, không được để chữ mờ.

## Luật cũ vẫn giữ
- **Tiêu đề không quá to:** tiêu đề chào mừng / hero trên login và paywall dùng tối đa 24 (thay vì 28–32), nhấn bằng weight + khoảng trắng, không nhấn bằng cỡ chữ. Chữ to quá thì màn trông nặng, dù đã nhấn đúng chỗ.
- **Căn giữa có lý do:** center chỉ khi màn có 1 cột nội dung ngắn và điểm nhấn ở giữa (VD login, paywall, empty state). Form dài, list, dashboard thì căn trái. Không center mọi thứ.
- **Mascot background:** nhân vật điểm nhấn của app đặt ở nền, phía sau nội dung, mờ nhẹ, không tranh với CTA và chữ. Tối đa 1 nhân vật / màn, không che input / nút / giá.
- **Chỉ tạo ảnh nền khi user yêu cầu:** mặc định không sinh ảnh nền. Khi user yêu cầu, ảnh nền phải đúng nhân vật / phong cách của app đó, tông màu theo token đã lock, độ tương phản chữ trên nền vẫn ≥4.5:1 (thêm lớp phủ nền nếu cần). Nhân vật có thể có chuyển động nhẹ có lý do (VD vẫy tay chào khi vào màn), tôn trọng Reduce Motion, không chuyển động liên tục gây xao nhãng.
- **Không làm nền thành điểm nhấn thứ 2:** màn vẫn chỉ có 1 điểm nhấn duy nhất (CTA / gói). Nền chỉ là không khí, nếu nền nổi hơn CTA thì phải làm mờ nền thêm.
- **Nhất quán trong 1 app:** cùng 1 app thì mọi màn dùng chung 1 bộ mascot + background đã tạo (cùng nhân vật, cùng phong cách) — chỉ khác vị trí đặt theo màn. Không tạo mascot mới cho từng màn.
