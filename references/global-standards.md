# Global UI/UX Standards — Luật bất thành văn

Nguồn gốc duy nhất được chấp nhận. Agent không tự bịa số, không tự nới luật.

## 1. Apple Human Interface Guidelines (HIG)
- Thiết kế cho nội dung, không trang trí thừa. 1 màn = 1 nhiệm vụ chính.
- Touch target tối thiểu 44×44pt. Khoảng cách giữa các target chạm được ≥ 8pt.
- Typography: San Francisco, body 17pt, caption ≥ 11pt. Dùng Dynamic Type, không khóa cỡ chữ.
- Navigation: tab bar tối đa 5 tab, label luôn hiện. Back luôn ở trái trên.
- Motion: ngắn, phản hồi ngay, dùng easing hệ thống. Tôn trọng Reduce Motion.
- Light mode là mặc định trong skill này (mặc định của skill), nhưng phải đủ contrast ở cả 2 mode nếu sau này bật dark.

## 2. Material Design 3 (M3)
- Touch target tối thiểu 48×48dp. FAB / CTA chính đặt trong tầm ngón cái.
- Spacing theo lưới 4dp, section 16/24dp. Radius: small 4, medium 12, large 16–28 tùy component.
- Typography scale: Display / Headline / Title / Body / Label, body 16sp, line-height 1.5.
- Màu: 1 primary + 1 secondary + surface + on-surface, không dùng quá 3 màu accent trên 1 màn.
- Motion: emphasized easing, 200–300ms cho chuyển màn, 150ms cho phản hồi chạm.
- State layer: pressed / hover / focus phải nhìn thấy được, không chỉ đổi màu nhẹ.

## 3. WCAG 2.2 AA
- Contrast: text thường 4.5:1, text lớn (≥18pt / 14pt bold) 3:1, UI component / focus indicator 3:1.
- Không truyền thông tin chỉ bằng màu (error phải có icon + chữ, không chỉ đỏ).
- Focus visible, focus order theo logic đọc. Mọi chức năng làm được bằng bàn phím / VoiceOver / TalkBack.
- Không có nội dung nhấp nháy > 3 lần/giây. Hỗ trợ zoom chữ 200% không vỡ layout.

## 4. Quy tắc chung khi HIG và M3 khác nhau
- Lấy số **lớn hơn / an toàn hơn**: touch 48dp, contrast 4.5:1, motion ≤ 300ms.
- iOS dùng pattern iOS, Android dùng pattern Android, nhưng token màu / spacing / luật contrast giữ chung 1 bộ.
- Khi user yêu cầu trái luật Global (ví dụ nút 30px, chữ 9pt, hiệu ứng 1 giây), agent phải nói rõ vi phạm mục nào và đề xuất phương án đúng luật, không im lặng làm theo.

## 5. Checklist nhanh trước khi giao
375px / 768px không tràn · CTA trong tầm tay · contrast đạt · không emoji-icon · không hard-code token · có đủ loading/empty/error · motion ngắn.

## 6. Chuẩn đo lường rút từ mẫu tham khảo (Tuấn chốt 01/12/2026 ~01:03)

Số đo dưới đây rút từ phân tích 5 mẫu màn login thật (ASANA teal, coral
wave, minimal đen trắng, blue gradient, Legal AI editorial) — chi tiết đo
thật (màu, tỉ lệ, contrast) xem `references/reference-analysis-login.md`.
Khi luật này khác luật cũ thì **số trong mục này thắng cho màn login**,
vì đã đo từ mẫu thật; xung đột đã chốt ghi rõ ở §6b.

### 6a. Số chuẩn
- Padding ngang màn / form: **24**. Gap dọc giữa các field: **16**.
- Input cao: **56**. Nút chính cao: **56**. Nút social cao: **48**.
- Bo góc card form gối lên panel: **24–32**, overlap ~24.
- Panel hình / nền màu: **45–55%** chiều cao màn.
- Tiêu đề màn: **24** (editorial serif: **28** — ngoại lệ duy nhất).
- Contrast nút màu: **≥ 4.5:1 đo thật, không ước bằng mắt**. Mẫu đẹp
  vẫn có thể FAIL (teal sáng 2.61:1, san hô sáng 2.38:1) — khi đó giữ
  họ màu nhưng **đậm tông nút lên cho đủ 4.5:1** (VD teal đậm 5.36:1,
  đỏ san hô đậm 4.83:1), màu sáng chỉ làm nền/mảng trang trí.
- Mỗi màn chỉ 1 điểm nhấn — cả 5 mẫu đều tuân thủ (illustration, sóng,
  nút đen, card trắng, ảnh thật).

### 6b. Xung đột đã chốt (mẫu vs luật cũ — chọn số nào)
1. Mẫu nút màu sáng FAIL contrast → đậm nút lên, giữ họ màu (luật
   WCAG 4.5:1 cao hơn mẫu tham khảo).
2. Mẫu minimal nút chính chỉ ~42–48pt → chuẩn hoá lên **56** (touch
   M3 tối thiểu 48 + nút chính cần nổi bật).
3. Mẫu Wave input chỉ gạch dưới 1px → giữ được, nhưng focus phải có
   indicator 2px + label luôn hiện (WCAG focus visible, không dùng
   placeholder thay label).
4. Mẫu editorial tiêu đề 28 serif → giữ 28, là ngoại lệ; trần hero 24
   không áp cho style editorial.
5. Card gối lên panel (overlap ~24) → giữ, card có bóng nhẹ + bo
   24–32, đúng luật shadow nhẹ của UniSkin.

### 6c. Ảnh là ảnh, UI là UI (Tuấn chốt 01/12/2026 ~01:16)
- Vùng hình của mẫu gốc là **ảnh thật** thì agent phải dùng **ảnh
  thật** (ảnh do user cung cấp, hoặc từ nguồn có bản quyền dùng
  được): illustration, ảnh nền sóng/pattern, ảnh photo tượng/người.
- **CẤM vẽ giả bằng CSS/SVG/shapes** — không vẽ lại illustration,
  sóng, tượng, người, bánh răng, biểu đồ bằng div/border-radius/SVG.
  Vẽ giả là fail, phải sửa trước khi giao.
- Không có ảnh thật thì để **placeholder rõ ràng + ghi chú cần ảnh**,
  không vẽ giả để lấp chỗ trống.
- **Được code:** gradient, mảng màu trơn, bo góc, bóng, viền — những
  thứ vốn là UI. **Cấm vẽ thêm:** họa tiết trang trí (bánh răng,
  vòng tròn, vân topo, người que) bằng CSS/SVG.
- Áp dụng cho biến thể login 7/8/10/11: 7 cần ảnh illustration
  dashboard/task thật; 8 cần ảnh nền sóng/pattern sóng thật; 10 chỉ
  gradient code được, không họa tiết vẽ thêm; 11 cần ảnh photo thật
  (tượng công lý), cấm ảnh AI generic.
