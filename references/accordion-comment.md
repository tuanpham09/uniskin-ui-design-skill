# Nội dung gập/mở + Đánh giá + Bình luận — Accordion, Collapsible, Rating, Comment

> Tuấn chốt 01/12/2026 ~00:58. File luật thiết kế cho 4 thành phần nhóm "Bố cục & khác"
> trong `references/components-catalog.md` (§6.3 Accordion, §6.4 Collapsible,
> §6.7 Rating, §6.8 Comment) — trước đây ⏳ chưa có style, agent chỉ làm theo
> luật Global chung. Từ file này, 4 thành phần có style riêng để user chọn sẵn
> trên UniSkin Setup (mục Thành phần, bước 5); **nếu user không chọn, agent
> dùng style 1 (mặc định) của từng thành phần** — không hỏi lại từng lần.
>
> Gọi nhanh (đề xuất): `UniSkin accordion`, `UniSkin collapsible`,
> `UniSkin rating`, `UniSkin comment`. Chọn style sẵn:
> `UniSkin components accordion=<số> collapsible=<số> rating=<số> comment=<số>`
> → ghi vào lock block `components` (parent tổng hợp vào `setup.py` /
> `check.py` sau; file này chỉ định nghĩa luật, không sửa script).

## 0. Luật chung cho cả 4 thành phần (đọc trước)

- **Chỉ dùng token đã lock** (`--uniskin-*`): màu, radius, spacing, shadow,
  font. Cấm hard-code hex/px lẻ. Đổi style toàn app thì 4 thành phần đổi theo.
- **Icon chỉ Lucide** (ChevronDown, Star, MessageCircle, ThumbsUp, Send,
  Flag, MoreHorizontal...). Cấm emoji làm icon, cấm ký tự Unicode làm icon
  (★, ♥, ✓, →, …) — riêng Rating dùng icon Lucide `Star`, **không** dùng ký
  tự ★ gõ tay.
- **Contrast ≥ 4.5:1** cho mọi chữ đọc được; icon trạng thái và viền tương tác
  ≥ 3:1 (WCAG 2.2 AA). Chữ phụ (muted) vẫn phải ≥ 4.5:1 trên nền của nó —
  không được "mờ cho đẹp" rồi rớt contrast.
- **Touch target ≥ 44×44pt iOS / 48×48dp Android**, khoảng cách giữa 2 target
  chạm được ≥ 8. Icon hiển thị có thể 20–24, nhưng vùng chạm phải đủ 44/48
  (padding vô hình quanh icon).
- **Motion 150–300ms**, easing hệ thống (emphasized). Mở/gập, đổi sao,
  hiện bình luận mới: 200–250ms. **Tôn trọng Reduce Motion**: khi bật,
  tắt animation hoàn toàn — nội dung đổi ngay tức thì, không fade, không trượt.
- **Typography**: tiêu đề mục 17pt iOS / 16sp Android trở lên, chữ nội dung
  ≥ 16sp, chữ phụ (ngày giờ, số lượt) tối thiểu 12–13, không dùng chữ < 12
  cho nội dung đọc được. Không khóa cỡ chữ — hỗ trợ Dynamic Type / zoom 200%.
- **Không truyền thông tin chỉ bằng màu**: trạng thái mở/đóng, đã chọn/chưa
  chọn, lỗi — luôn có thêm dấu hiệu thứ 2 (icon xoay, chữ, viền, độ đậm).
- **Accessibility**: mọi thành phần thao tác được bằng bàn phím (Tab + Enter/
  Space), có label cho VoiceOver/TalkBack (VD "Mở mục Câu hỏi thường gặp",
  "Đánh giá 4 trên 5 sao"), focus visible, thứ tự focus theo logic đọc.
- **Mỗi thành phần chỉ 1 điểm nhấn** trong màn chứa nó; còn lại lùi xuống,
  khoảng trắng lớn, đơn giản nhẹ nhàng (xem §5 Chống AI hóa).

---

## 1. Accordion — Mở/gập từng mục trong một nhóm

Nhóm các mục có tiêu đề + nội dung ẩn; bấm tiêu đề thì mở nội dung của mục đó.
Dùng cho FAQ, điều khoản, chi tiết sản phẩm, nhóm cài đặt, câu hỏi khảo sát.

### 1.1. Chuẩn thiết kế

| Thuộc tính | Chuẩn |
|---|---|
| Chiều cao dòng tiêu đề | Tối thiểu 48 (mobile) / 56 (web), đủ chứa tiêu đề 1–2 dòng + icon chevron |
| Tiêu đề | 17pt iOS / 16sp Android, weight 600, màu text token, căn trái, tối đa 2 dòng |
| Nội dung mở | Body 16sp, line-height 1.5, padding 16, màu text token; link bên trong dùng token primary + gạch chân khi hover (web) |
| Icon mở/gập | Lucide `ChevronDown` 20–24, màu muted; xoay 180° khi mở trong 200ms; vùng chạm ≥ 44/48 |
| Khoảng cách | Giữa các mục 0 (kiểu dòng chia) hoặc 8–12 (kiểu card); padding ngang màn 16 |
| Trạng thái mở | Icon xoay + nội dung hiện; tiêu đề có thể đậm hơn — không đổi màu tiêu đề thành primary (tránh "mọi thứ đều nổi bật") |
| Trạng thái đóng | Chỉ hiện tiêu đề + chevron hướng xuống |
| Hover (web) | Nền dòng đổi sang surface-muted nhẹ, không đổi màu chữ |
| Focus | Viền focus visible 2px primary quanh dòng tiêu đề, đủ contrast 3:1 |
| Tắt (disabled) | Tiêu đề màu muted + chevron mờ 50%, không bấm được, không focus được; ghi rõ lý do tắt nếu cần (VD "Cần đăng nhập để xem") |
| Trạng thái tải | Nội dung đang tải thì hiện skeleton đúng bố cục nội dung, tối đa 3s |
| Lỗi | Nội dung tải lỗi thì hiện dòng lỗi (icon Lucide `AlertCircle` + chữ + nút "Thử lại"), không chỉ đỏ màu |
| Hành vi mở | Bấm tiêu đề hoặc chevron đều mở; bấm lại thì đóng. Phím Enter/Space mở/đóng; phím mũi tên lên/xuống di chuyển giữa các tiêu đề (web) |
| Motion | Mở/gập 200–250ms, chiều cao nở dần; Reduce Motion → mở ngay, không animation |
| Số mục | Tối đa 7 mục trong 1 nhóm; nhiều hơn thì chia nhóm hoặc dùng tìm kiếm/lọc |
| Nội dung | Nội dung thật, không lorem; mỗi mục trả lời đúng 1 ý, không nhồi 3–4 ý vào 1 mục |

**Khi nào dùng:** nội dung dài cần thu gọn (FAQ, chính sách, mô tả chi tiết),
user chỉ cần đọc 1–2 mục trong nhiều mục, màn mobile cần tiết kiệm chiều dọc.

**Khi nào KHÔNG dùng:**
- Nội dung bắt buộc phải đọc hết (điều khoản bắt buộc, cảnh báo an toàn) —
  hiện thẳng, không giấu sau accordion.
- Chỉ có 1 mục duy nhất — dùng Collapsible (§2), không dùng Accordion 1 mục.
- Nội dung cần so sánh song song 2 mục — accordion giấu nội dung nên không
  so sánh được; dùng 2 cột (web) hoặc list phẳng.
- Mục chứa form cần nhập — form trong accordion dễ bị user bỏ sót; đưa form
  ra màn riêng hoặc dùng stepper.

### 1.2. Style sẵn — 3 style, chọn 1 (mặc định: 1)

**Style 1 — "Dòng chia viền dưới" (mặc định).** Nhóm phẳng, các mục chỉ phân
cách bằng viền dưới 1px (token `listRow`/`divider`); không card, không bóng,
không nền riêng. Tiêu đề trái, chevron phải. Đây là style gọn và ít "AI" nhất:
giống ruled list trong tạp chí, khoảng trắng thở, nội dung là điểm nhấn.
Dùng cho: FAQ, chính sách, cài đặt, trang chi tiết sản phẩm.

**Style 2 — "Card gập".** Mỗi mục là 1 card riêng (viền full 1px token `card`,
radius theo style đã lock, bóng theo `shadow.mode` của lock; `shadow off` thì
phẳng hoàn toàn), cách nhau 8–12. Tiêu đề trong card, nội dung mở ra ngay
trong card đó. Card đang mở có viền đậm hơn 1 nấc (width 2 hoặc primary ở
mức 3:1) — chỉ 1 card mở được nhấn viền, các card còn lại lùi xuống.
Dùng cho: nhóm mục cần tách rõ ràng (gói dịch vụ, câu hỏi theo chủ đề),
màn có ít mục (3–5).

**Style 3 — "Chỉ 1 mục mở".** Hành vi khác 2 style trên: **mở mục này thì
tự đóng mục đang mở** (exclusive — 1 mục mở tại 1 thời điểm). Hình thức giống
style 1 (dòng chia viền dưới) nhưng thêm dòng chữ nhỏ dưới tiêu đề nhóm
("Chọn 1 mục để xem") và mục đang mở có nền surface-muted rất nhẹ để phân
biệt. Dùng cho: wizard hỏi đáp từng bước, FAQ mà đáp án dài (mở 2 đáp án
cùng lúc sẽ cuộn rất dài), onboarding từng bước.
Khác nhau cốt lõi: style 1 và 2 cho mở nhiều mục cùng lúc; style 3 chỉ cho
1 mục mở — chọn theo hành vi, không chọn theo "nhìn đẹp hơn".

### 1.3. Mobile vs web

| Điểm | Mobile | Web |
|---|---|---|
| Chiều cao dòng tiêu đề | 48 tối thiểu | 56, có hover nền |
| Chevron | Chạm cả dòng để mở (vùng chạm = cả dòng) | Hover hiện nền dòng; vẫn bấm cả dòng |
| Nội dung dài | Cuộn trong màn chính, không cuộn riêng trong mục | Có thể giới hạn chiều cao nội dung + cuộn trong mục nếu đáp án rất dài |
| Số mục mở cùng lúc (style 1, 2) | Khuyến khích user tự đóng mục cũ; không ép | Giống mobile |
| Bàn phím | Không cần | Mũi tên lên/xuống di chuyển giữa các tiêu đề; Home/End nhảy đầu/cuối |

### 1.4. Chống AI hóa (S1–S10) — Accordion

- **S1 Visual thesis:** "Danh sách câu hỏi gọn như mục lục sách — chữ là chính,
  viền chỉ để chia dòng." Viết 1 dòng này trước khi dựng.
- **S2 Ban list:** cấm gradient tím→xanh trên tiêu đề mục; cấm card lồng card
  (card mục chứa card nội dung); cấm icon trang trí thừa bên trái mỗi tiêu đề.
- **S3 Accent:** primary chỉ xuất hiện ở tối đa 1 chỗ — link trong nội dung
  đang mở, hoặc viền card đang mở (style 2). Không tô primary lên mọi tiêu đề.
- **S4 Một điểm nhấn:** trong 1 nhóm accordion, điểm nhấn là **nội dung mục
  đang mở**; các tiêu đề còn lại đều là chữ thường, không badge, không màu.
- **S5:** không gradient nền cho mục đang mở — chỉ nền surface-muted phẳng.
- **S6:** không dùng mẫu "hero + 3 card + accordion" giống mọi màn khác;
  accordion đứng một mình trong màn FAQ thì màn đó không cần hero.
- **S7:** câu hỏi + đáp án phải là nội dung thật của sản phẩm; cấm FAQ bịa
  ("Bạn có hài lòng không?" không có đáp án thật).
- **S8:** chụp màn hình kiểm chứng ở 375px: tiêu đề 2 dòng không đẩy chevron
  lệch, nội dung mở không tràn ngang.
- **S9:** font theo cặp đã lock cho style (display + body), không đổi font
  riêng cho accordion.
- **S10:** tự review trước khi giao: đọc to 3 tiêu đề — nếu nghe như 3 câu
  marketing giống nhau thì viết lại.

---

## 2. Collapsible — Thu gọn / mở rộng 1 khối nội dung

Một khối nội dung duy nhất có thể thu gọn và mở rộng (VD đoạn mô tả dài,
chi tiết đơn hàng, phần "Xem thêm"). Khác Accordion ở chỗ: **Collapsible là
1 khối, không phải nhóm nhiều mục**; không có khái niệm "mục đang mở".

### 2.1. Chuẩn thiết kế

| Thuộc tính | Chuẩn |
|---|---|
| Nút thu gọn/mở | Dòng chữ + icon Lucide `ChevronDown` 20 (xoay 180° khi mở); hoặc nút text "Xem thêm / Thu gọn" dùng token primary |
| Vùng chạm nút | ≥ 44×44pt iOS / 48×48dp Android; đặt nút sau đoạn nội dung, không đặt nút quá xa nội dung |
| Nội dung thu gọn | Hiển thị 3 dòng đầu (line-clamp 3), phần còn lại ẩn; **không** dùng hiệu ứng mờ dần (fade) để giấu chữ — chữ bị mờ mà vẫn đọc được nửa vời là lỗi UX; cắt dứt khoát sau dòng 3 + nút "Xem thêm" |
| Nội dung mở | Hiện toàn bộ, line-height 1.5, không giới hạn chiều cao (cuộn theo màn chính) |
| Trạng thái mặc định | Thu gọn nếu nội dung > 3 dòng; hiện thẳng không nút nếu ≤ 3 dòng (đừng thêm nút gập cho nội dung ngắn) |
| Hover (web) | Nút "Xem thêm" gạch chân; chevron không đổi màu |
| Focus | Focus visible quanh nút gập; label đọc được: "Mở rộng mô tả" / "Thu gọn mô tả" |
| Tắt (disabled) | Không có trạng thái tắt riêng — nếu nội dung trống thì **ẩn luôn** khối collapsible, không hiện khối rỗng có nút gập |
| Lỗi | Nội dung tải lỗi → hiện dòng lỗi + "Thử lại", như Accordion §1.1 |
| Hành vi | Bấm nút thì mở/thu; đổi nhãn nút theo trạng thái ("Xem thêm" ↔ "Thu gọn"); cuộn màn giữ nguyên vị trí đọc (không nhảy về đầu khối khi thu gọn — giữ anchor ở dòng đang đọc) |
| Motion | Mở/thu 200–250ms; Reduce Motion → đổi ngay, không animation |
| Lồng nhau | Tối đa 2 cấp lồng (khối trong khối); sâu hơn thì tách thành màn riêng |

**Khi nào dùng:** mô tả dài (sản phẩm, bài viết, hồ sơ), chi tiết đơn hàng,
phần "Đọc thêm" trong form, nội dung phụ mà đa số user không cần đọc hết.

**Khi nào KHÔNG dùng:**
- Nội dung quan trọng với quyết định (giá, phí, điều khoản thanh toán) —
  hiện thẳng, không giấu.
- Có nhiều khối độc lập cần mở riêng — dùng Accordion (§1).
- Nội dung chỉ 1–2 dòng — hiện thẳng, không cần nút gập.
- Nội dung là form nhập — giấu form sau nút gập khiến user bỏ sót field.

### 2.2. Style sẵn — 3 style, chọn 1 (mặc định: 1)

**Style 1 — "Xem thêm trong dòng" (mặc định).** Không khung, không viền,
không card: đoạn văn hiện 3 dòng, dưới cùng là nút text "Xem thêm"
(primary, kèm chevron nhỏ). Mở ra thì hiện đủ đoạn + nút "Thu gọn".
Nhẹ nhất, ít chrome nhất — chữ là nội dung, nút gập chỉ là 1 dòng chữ nhỏ.
Dùng cho: mô tả sản phẩm, bài viết, bình luận dài, hồ sơ người dùng.

**Style 2 — "Khối gập có viền".** Toàn khối nằm trong 1 khung viền full 1px
(token `card`, radius theo lock), có dòng tiêu đề riêng của khối (VD "Chi
tiết đơn hàng") + chevron phải; bấm tiêu đề thì mở/thu cả khối. Khối đang mở
không đổi màu nền — chỉ chevron xoay. Dùng cho: chi tiết đơn hàng, thông tin
giao hàng, nhóm field phụ trong form, phần "Thông số kỹ thuật".

**Style 3 — "Gập từng bước" (progressive disclosure).** Khối mở ra không hiện
hết một lúc mà hiện theo tầng: tầng 1 là tóm tắt 1–2 dòng, bấm "Xem thêm"
hiện tầng 2 (chi tiết), trong tầng 2 có thể có thêm 1 nút gập nhỏ cho tầng 3
(tối đa 2 cấp). Mỗi tầng có nhãn riêng ("Tóm tắt" → "Chi tiết" → "Ghi chú
thêm"). Dùng cho: nội dung rất dài có cấu trúc tầng (hướng dẫn sử dụng,
chính sách bảo hành, bài viết dài), form dài chia tầng.
Khác nhau cốt lõi: style 1 gập 1 đoạn văn phẳng; style 2 gập 1 khối có khung
+ tiêu đề; style 3 gập theo tầng, mở dần từng lớp.

### 2.3. Mobile vs web

| Điểm | Mobile | Web |
|---|---|---|
| Số dòng thu gọn | 3 dòng | 3–4 dòng (màn rộng đọc được nhiều hơn) |
| Nút gập | Chạm cả dòng "Xem thêm" (vùng chạm ≥ 44) | Hover gạch chân; có thể thêm phím tắt không cần thiết |
| Khối có viền (style 2) | Viền full, radius theo lock, padding 16 | Giống mobile; chiều rộng tối đa 640–720, căn trái (không căn giữa toàn khối) |
| Gập từng bước (style 3) | Mỗi tầng mở ra cuộn theo màn chính | Giống mobile; tầng 3 có thể mở thành cột phụ bên phải khi màn ≥ 1024 |

### 2.4. Chống AI hóa (S1–S10) — Collapsible

- **S1:** "Đoạn văn tự thu gọn — nút gập là 1 dòng chữ nhỏ, không phải 1 cái
  hộp trang trí." Viết thesis trước khi dựng.
- **S2:** cấm gradient mờ dần ở cuối đoạn thu gọn (fade mask tím/trắng);
  cấm card lồng card; cấm icon trang trí thừa quanh nút gập.
- **S3:** primary chỉ ở nút "Xem thêm" — không tô màu tiêu đề khối, không
  tô màu nền khối đang mở.
- **S4:** điểm nhấn là nội dung sau khi mở; khi thu gọn, điểm nhấn là 3 dòng
  đầu — không thêm badge "Mới" hay icon nổi bật vào khối.
- **S5:** không gradient nền khối; nền phẳng theo token surface.
- **S6:** không đặt collapsible trong hero 3-card; collapsible sống trong
  màn nội dung, không phải màn quảng cáo.
- **S7:** nội dung thật; cấm đoạn mô tả bịa ("sản phẩm tốt nhất thị trường")
  không có số liệu thật.
- **S8:** chụp 375px: nút "Xem thêm" không bị đẩy xuống xa đoạn văn, không
  tràn ngang khi mở.
- **S9/S10:** font theo lock; tự review: thu gọn rồi mở — nếu user không
  nhận ra nội dung đã mở (vì không có dấu hiệu gì ngoài chevron xoay) thì
  thêm nhãn nút "Thu gọn" rõ ràng.

---

## 3. Rating — Đánh giá sao

Cho user chấm điểm bằng sao (thường 5 sao), có thể kèm chữ mô tả mức điểm
và/hoặc thanh phân bổ điểm. Dùng cho đánh giá sản phẩm, dịch vụ, bài viết,
tài xế, khóa học — cả chiều **nhập** (user chấm) và chiều **hiển thị**
(điểm trung bình).

### 3.1. Chuẩn thiết kế

| Thuộc tính | Chuẩn |
|---|---|
| Sao hiển thị (chỉ đọc) | Icon Lucide `Star` 16–20, sao đã đạt tô màu theo token (primary hoặc màu sao của palette — **lấy từ token, không hard-code vàng**); sao chưa đạt viền (outline) màu muted; khoảng cách giữa các sao 2–4 |
| Sao nhập (chạm chọn) | Icon Lucide `Star` 28–32, **vùng chạm mỗi sao ≥ 44×44pt iOS / 48×48dp Android** (padding vô hình quanh sao); khoảng cách giữa 2 vùng chạm ≥ 8 |
| Nửa sao | Chỉ dùng cho **hiển thị** điểm trung bình (VD 4.5); **không** dùng nửa sao cho nhập — user nhập chỉ chọn sao nguyên (1–5), tránh thao tác khó chạm chính xác |
| Số sao | Mặc định 5; tối đa 5 cho nhập. Hiển thị trung bình có thể kèm số thập phân 1 chữ số (VD "4.5") |
| Chữ mô tả mức điểm | Khi user chọn sao thì hiện nhãn ngay cạnh/bên dưới: 1 "Rất tệ" · 2 "Tệ" · 3 "Bình thường" · 4 "Tốt" · 5 "Rất tốt" — chữ thật theo ngữ cảnh app (VD app giao đồ ăn: 1 "Rất tệ" → 5 "Ngon tuyệt"); nhãn màu text token, không tô màu theo mức điểm |
| Điểm trung bình | Số lớn 28–32 weight 700 + "/5" nhỏ muted + sao hiển thị + tổng lượt đánh giá ("128 đánh giá") — số lượt là số thật, cấm bịa |
| Trạng thái mặc định (nhập) | Chưa chọn sao nào: 5 sao outline muted; có chữ gợi ý "Chạm để đánh giá" (muted, vẫn ≥ 4.5:1) |
| Hover (web) | Di chuột qua sao N thì sao 1→N sáng lên xem trước (preview); rời chuột thì về mức đã chọn (hoặc về trống nếu chưa chọn) |
| Focus | Focus visible quanh từng sao (nhập bằng bàn phím: mũi tên trái/phải đổi sao, Enter/Space chốt); label đọc được "Đánh giá 4 trên 5 sao" |
| Đã chọn | Sao 1→N đã chọn tô đầy; sao còn lại outline; nhãn mức điểm hiện rõ |
| Tắt (disabled) | Sao mờ 50%, không bấm được — dùng khi user chưa đủ điều kiện đánh giá (VD chưa mua hàng); kèm dòng chữ giải thích, không để sao tắt trơ trọi |
| Lỗi | Gửi đánh giá lỗi → toast/dialog lỗi + giữ nguyên sao đã chọn (không reset về trống); cấm bắt user chấm lại từ đầu |
| Hành vi nhập | Chạm sao N = chọn N sao; chạm lại sao đang chọn thì **giữ nguyên** (không về 0 — tránh user vô tình xóa đánh giá); muốn xóa thì có nút "Xóa đánh giá" riêng (ghost button, có xác nhận) |
| Gửi đánh giá | Nút "Gửi đánh giá" chỉ bật khi đã chọn ≥ 1 sao; chưa chọn sao mà bấm gửi thì báo lỗi ngay dưới hàng sao (icon + chữ), không chỉ đỏ sao |
| Motion | Sao sáng lên 150ms khi chạm/chọn; Reduce Motion → đổi trạng thái ngay, không scale sao |
| Nội dung | Không dùng sao làm trang trí (VD 5 sao vàng trên hero để "trông uy tín") khi không có đánh giá thật phía sau — đó là số liệu bịa (S7) |

**Khi nào dùng:** sau khi user dùng xong sản phẩm/dịch vụ, trang chi tiết
cần điểm trung bình, form phản hồi, đánh giá sau đơn hàng/chuyến đi.

**Khi nào KHÔNG dùng:**
- Cần phản hồi chi tiết có chữ — sao một mình không đủ; kèm ô bình luận
  (§4) hoặc câu hỏi cụ thể.
- Chưa có lượt đánh giá thật — không hiện "5 sao" trang trí; hiện "Chưa có
  đánh giá" + nút mời đánh giá.
- Đánh giá 2 chiều phức tạp (VD chấm riêng chất lượng/giá/phục vụ) — dùng
  3 hàng rating nhỏ riêng, mỗi hàng có nhãn, không nhồi vào 1 hàng 5 sao.
- User bắt buộc phải đánh giá mới tiếp tục được — không chặn luồng chính
  bằng rating; để rating ở cuối luồng, bỏ qua được.

### 3.2. Style sẵn — 3 style, chọn 1 (mặc định: 1)

**Style 1 — "Sao lớn chạm chọn" (mặc định).** Hàng 5 sao lớn (28–32, vùng
chạm 44/48) căn trái, dưới là nhãn mức điểm ("Tốt") hiện khi đã chọn.
Không số thập phân, không thanh phân bổ — chỉ sao + 1 dòng chữ. Đơn giản
nhất, chạm dễ nhất trên mobile. Dùng cho: đánh giá sau đơn hàng, phản hồi
nhanh, màn "Bạn thấy dịch vụ thế nào?".

**Style 2 — "Sao + chữ mô tả".** Hàng sao (20–24) + bên phải là chữ mô tả
mức điểm luôn hiện ("4.5 · Rất tốt · 128 đánh giá") + dưới là 1 dòng mô tả
ngắn của mức đang chọn ("Giao nhanh, đóng gói cẩn thận" — chữ thật từ
review, không bịa). Sao và chữ cùng 1 hàng, chữ là điểm nhấn phụ, sao là
điểm nhấn chính. Dùng cho: trang chi tiết sản phẩm/dịch vụ (hiển thị điểm
trung bình), form đánh giá có gợi ý mô tả theo mức điểm.

**Style 3 — "Thanh phân bổ điểm".** Điểm trung bình lớn bên trái ("4.5/5" +
sao nhỏ), bên phải là 5 hàng thanh phân bổ: mỗi hàng gồm số sao (5→1), thanh
ngang (cao 8, bo theo radius token, phần đã đạt tô primary, phần còn lại
surface-muted), số lượt ở cuối hàng ("86"). Bấm 1 hàng thì lọc review theo
mức đó (nếu có list review bên dưới). Dùng cho: trang chi tiết có nhiều đánh
giá, màn tổng quan review, app cần user thấy phân bổ thật (nhiều 5 sao hay
nhiều 1 sao) thay vì chỉ số trung bình.
Khác nhau cốt lõi: style 1 chỉ để **chấm**; style 2 vừa chấm vừa **đọc mô
tả**; style 3 để **xem phân bổ** điểm của cộng đồng.

### 3.3. Mobile vs web

| Điểm | Mobile | Web |
|---|---|---|
| Sao nhập | 28–32, vùng chạm 44/48, căn trái hoặc căn giữa trong form | 24–28, hover preview sao; vùng chạm vẫn ≥ 44 |
| Thanh phân bổ (style 3) | Full chiều rộng, 5 hàng xếp dọc | Chiều rộng tối đa 480, có thể đặt cạnh điểm trung bình (2 cột) |
| Nhãn mức điểm | Dưới hàng sao | Cạnh hàng sao (cùng hàng) |
| Bàn phím | Không cần | Mũi tên trái/phải đổi sao, Enter chốt |

### 3.4. Chống AI hóa (S1–S10) — Rating

- **S1:** "5 sao là 1 câu hỏi, không phải 1 huy hiệu — user chấm xong mới có
  ý nghĩa." Viết thesis trước khi dựng.
- **S2:** cấm 5 sao vàng trang trí trên hero/landing khi không có review thật;
  cấm gradient vàng trên sao; cấm "10.000+ đánh giá 5 sao" bịa.
- **S3:** màu sao lấy từ token (primary hoặc màu sao của palette); không
  thêm màu vàng hard-code ngoài token; primary không xuất hiện thêm ở nút
  khác trong cùng màn rating.
- **S4:** điểm nhấn là **hàng sao đang chấm** (style 1) hoặc **số trung bình
  lớn** (style 3) — chỉ 1 trong 2, không tô đậm cả sao lẫn số lẫn thanh.
- **S5:** không gradient trên thanh phân bổ; thanh phẳng 2 màu token.
- **S6:** không xếp rating vào mẫu "hero + 3 card + CTA"; rating sống ở cuối
  luồng mua/dùng, hoặc trong trang chi tiết.
- **S7:** điểm trung bình + số lượt phải là số thật từ dữ liệu; 0 đánh giá
  thì hiện "Chưa có đánh giá", cấm hiện 5 sao đầy.
- **S8:** chụp 375px: 5 sao nhập không tràn, vùng chạm không chồng lên nhau,
  nhãn mức điểm không bị cắt.
- **S9/S10:** font theo lock; tự review: chấm 1 sao rồi 5 sao — nếu nhãn mức
  điểm không đổi theo mức chọn thì thiếu phản hồi, sửa ngay.

---

## 4. Comment — Bình luận + trả lời

Danh sách bình luận của user, có trả lời lồng cấp, thích, báo cáo, và ô nhập
bình luận mới. Dùng cho bài viết, sản phẩm, video, bài đăng cộng đồng.

### 4.1. Chuẩn thiết kế

| Thuộc tính | Chuẩn |
|---|---|
| Bố cục 1 bình luận | Avatar tròn 32 (mobile) / 40 (web) bên trái; bên phải: tên (weight 600, 15–16) + thời gian (muted, 12–13, VD "2 giờ trước") ở cùng hàng, nội dung bên dưới (body 16sp, line-height 1.5), hàng hành động cuối (Thích · Trả lời · Báo cáo) |
| Avatar | Ảnh thật của user; chưa có ảnh thì vòng tròn token surface-muted + chữ cái đầu tên (không dùng emoji/icon thay avatar) |
| Tên + thời gian | Tên màu text token; thời gian muted nhưng ≥ 4.5:1; không hiện thông tin cá nhân nhạy cảm (SĐT, email) trong bình luận |
| Nội dung | Tối đa hiển thị 4 dòng + "Xem thêm" (dùng Collapsible style 1, §2.2); link trong nội dung dùng primary + gạch chân khi hover (web); không render HTML thô từ user nhập (chống chèn link độc) |
| Hàng hành động | Icon Lucide 18–20 + chữ 13–14: `ThumbsUp` Thích (kèm số lượt, số thật) · `MessageCircle` Trả lời · `Flag` Báo cáo / `MoreHorizontal` menu thêm (Xóa, Sao chép, Ẩn). Vùng chạm mỗi nút ≥ 44/48 |
| Đã thích | Icon `ThumbsUp` tô đầy primary + số lượt đậm hơn; chưa thích thì outline muted — khác nhau bằng cả icon lẫn màu (không chỉ màu) |
| Trả lời lồng cấp | Thụt vào 32 (mobile, tối đa 2 cấp) / 40 (web, tối đa 3 cấp); sâu hơn thì gộp thành "Xem thêm trả lời" + mở thành list phẳng; đường kẻ dọc trái 1px token border nối các cấp (không dùng nền màu khác nhau cho từng cấp) |
| Số trả lời | Dòng "Xem 3 trả lời" (primary, có chevron) — bấm thì mở; mặc định thu gọn khi > 2 trả lời |
| Ô nhập bình luận | Avatar user hiện tại 32 + text field (giống token input, radius theo lock) + nút gửi icon Lucide `Send` 20, vùng chạm ≥ 44/48; nút gửi chỉ bật khi có chữ (chưa gõ thì mờ 50%, không bấm được) |
| Gửi bình luận | Bấm gửi → bình luận mới hiện ngay ở đầu list (optimistic), có trạng thái "Đang gửi…" mờ nhẹ; gửi lỗi thì giữ nội dung trong ô nhập + báo lỗi, không mất chữ user đã gõ |
| Trạng thái trống | Chưa có bình luận: icon `MessageCircle` muted 32 + dòng "Chưa có bình luận — hãy là người đầu tiên chia sẻ" + ô nhập vẫn hiện; không hiện list rỗng trơ trọi |
| Trạng thái tải | Skeleton 3 dòng bình luận (avatar tròn + 2 dòng chữ xám), tối đa 3s |
| Lỗi | Tải lỗi → dòng lỗi + "Thử lại"; gửi lỗi → giữ chữ + báo lỗi (xem trên) |
| Kiểm duyệt | Bình luận vi phạm (spam, công kích, 18+) thì ẩn + hiện "Bình luận đã bị ẩn" cho người đăng; nút Báo cáo luôn có; không hiện nội dung vi phạm cho người khác |
| Sắp xếp | Mặc định: mới nhất lên trước, hoặc "Hay nhất" lên trước (tuỳ style 3); có bộ chọn sắp xếp (Mới nhất / Hay nhất / Cũ nhất) khi list dài |
| Motion | Bình luận mới trượt/fade vào 200ms; mở trả lời 200–250ms; Reduce Motion → hiện ngay |
| Giới hạn | Nội dung tối đa 500 ký tự (hiện đếm ký tự khi còn 50); list tải theo trang 10–20 bình luận, cuộn tới cuối thì "Xem thêm" (không cuộn vô hạn che footer) |

**Khi nào dùng:** bài viết/blog, trang sản phẩm cần hỏi đáp, video, bài đăng
cộng đồng, màn chi tiết có thảo luận.

**Khi nào KHÔNG dùng:**
- Cần chat 2 chiều theo thời gian thực — dùng màn Chat (`templates/chat.md`,
  bong bóng), không dùng Comment.
- Chỉ cần phản hồi 1 chiều (đánh giá sao, khảo sát) — dùng Rating (§3)
  hoặc form, không mở cả khu bình luận.
- Nội dung nhạy cảm cần kiểm duyệt trước — tắt bình luận hoặc bật duyệt tay,
  không để bình luận tự hiện.
- Bình luận là kênh hỗ trợ khách hàng — dùng inbox/hỗ trợ riêng, không để
  user hỏi đơn hàng trong comment công khai (lộ thông tin cá nhân).

### 4.2. Style sẵn — 3 style, chọn 1 (mặc định: 1)

**Style 1 — "Một cột phẳng" (mặc định).** Mọi bình luận xếp 1 cột dọc, không
lồng cấp: trả lời hiện ngay dưới bình luận gốc, chỉ thụt 16 và có dòng chữ
nhỏ "Trả lời @Tên" ở đầu — không thụt sâu nhiều cấp. Phân cách các bình luận
bằng viền dưới 1px (token `listRow`). Đơn giản nhất, đọc nhanh nhất trên
mobile, không lạc cấp. Dùng cho: mọi app mobile, bài viết ngắn, sản phẩm ít
bình luận.

**Style 2 — "Lồng cấp trả lời".** Trả lời lồng thật theo cấp (thụt 32 mobile /
40 web, đường kẻ dọc trái nối cấp, tối đa 2 cấp mobile / 3 cấp web), mỗi cấp
có nút "Xem N trả lời" để mở/thu. Bình luận gốc có thể có nền surface rất
nhẹ để tách khỏi trả lời — chỉ 1 nền nhẹ, không tô màu từng cấp. Dùng cho:
diễn đàn, bài thảo luận dài, web — nơi user cần theo dõi ai trả lời ai.

**Style 3 — "Nổi bật bình luận hay nhất".** Bình luận được nhiều lượt thích
nhất (hoặc được chủ bài viết ghim) hiện ở đầu list trong 1 card riêng: viền
full 1px token `card`, có nhãn nhỏ "Bình luận hay nhất" (icon Lucide
`Pin`/`Award` 14 + chữ 12–13, màu primary) và avatar lớn hơn 1 nấc (40).
Các bình luận còn lại xếp phẳng như style 1. Chỉ **1** bình luận được nổi
bật — không nổi bật 2–3 cái cùng lúc. Dùng cho: bài viết viral, sản phẩm
cần social proof thật, màn chi tiết có review hay.
Khác nhau cốt lõi: style 1 phẳng, đọc nhanh; style 2 lồng cấp, theo dõi
được mạch đối thoại; style 3 có 1 bình luận được ghim nổi bật lên đầu.

### 4.3. Mobile vs web

| Điểm | Mobile | Web |
|---|---|---|
| Bố cục | 1 cột, avatar 32, thụt trả lời tối đa 2 cấp (style 2) | 1 cột rộng tối đa 640–720, avatar 40, thụt tối đa 3 cấp (style 2) |
| Ô nhập | Dính đáy màn khi đang xem bình luận; bàn phím đẩy ô nhập lên, không che field | Ô nhập ở đầu list hoặc cuối list (tuỳ app), không dính đáy |
| Hàng hành động | Icon + chữ ngắn ("Thích", "Trả lời"); menu thêm gom vào `MoreHorizontal` | Giống mobile; hover hiện tooltip tên hành động |
| Bình luận dài | 4 dòng + "Xem thêm" | 4–6 dòng + "Xem thêm" |
| Sắp xếp | Bộ chọn sắp xếp dạng dropdown sheet | Dropdown menu thả ngay trên list |

### 4.4. Chống AI hóa (S1–S10) — Comment

- **S1:** "Khu bình luận là cuộc trò chuyện thật — tên thật, chữ thật, không
  khung trang trí." Viết thesis trước khi dựng.
- **S2:** cấm avatar placeholder gradient tím→xanh; cấm card lồng card (card
  bình luận chứa card trả lời chứa card trả lời); cấm emoji làm nút Thích —
  dùng icon Lucide `ThumbsUp`.
- **S3:** primary chỉ ở tối đa 1 chỗ trong 1 bình luận: nút "Trả lời" đang
  mở, hoặc nhãn "Bình luận hay nhất" (style 3). Không tô primary lên tên,
  số lượt thích và nút gửi cùng lúc.
- **S4:** điểm nhấn là **nội dung bình luận** (style 1, 2) hoặc **1 bình luận
  hay nhất** (style 3) — không tô đậm cả avatar, tên, số like và viền card.
- **S5:** không gradient nền cho bình luận nổi bật; chỉ viền + nhãn nhỏ.
- **S6:** không xếp comment vào mẫu "hero + 3 card + CTA"; khu bình luận
  sống ở cuối màn nội dung, sau nội dung chính.
- **S7:** bình luận hiển thị phải là bình luận thật; cấm bình luận mẫu bịa
  ("Sản phẩm tuyệt vời!" — Nguyễn Văn A) trong màn demo; demo dùng nội
  dung thật của sản phẩm hoặc để trống + empty state.
- **S8:** chụp 375px: avatar + tên + giờ không tràn, hàng hành động không
  chồng lên nhau, ô nhập không bị bàn phím che.
- **S9/S10:** font theo lock; tự review: đọc 5 bình luận liên tiếp — nếu
  không phân biệt được bình luận nào là trả lời của bình luận nào thì đường
  kẻ lồng cấp chưa đủ rõ, sửa trước khi giao.

---

## 5. Checklist chung trước khi giao (cả 4 thành phần)

- [ ] 375px / 768px không tràn; touch ≥ 44/48; contrast ≥ 4.5:1 (đo thật).
- [ ] Chỉ token đã lock, không hex lẻ; icon chỉ Lucide, không emoji/ký tự icon.
- [ ] Motion 150–300ms; Reduce Motion tắt animation; focus visible; dùng
      được bằng bàn phím.
- [ ] Có đủ trạng thái: mặc định / mở / đóng / hover (web) / focus / tắt /
      tải (skeleton ≤ 3s) / lỗi (icon + chữ + thử lại) / trống.
- [ ] Mỗi thành phần chỉ 1 điểm nhấn; khoảng trắng lớn; không gradient
      tím→xanh; không glassmorphism; không radius/shadow đồng nhất cho mọi
      thứ; không "mọi thứ đều nổi bật".
- [ ] Nội dung thật, số liệu thật; không lorem, không số bịa, không sao/
      bình luận trang trí.
- [ ] Style đã chọn (nếu user chọn trên Setup) đúng số trong lock
      `components`; không chọn thì dùng style 1 mặc định — không hỏi lại.

## 6. Ghi chú cho parent (tổng hợp sau — không sửa trong file này)

- Đề xuất lock: `components.accordion` (1 dòng chia viền dưới / 2 card gập /
  3 chỉ 1 mục mở), `components.collapsible` (1 xem thêm trong dòng / 2 khối
  gập có viền / 3 gập từng bước), `components.rating` (1 sao lớn chạm chọn /
  2 sao + chữ mô tả / 3 thanh phân bổ điểm), `components.comment` (1 một cột
  phẳng / 2 lồng cấp trả lời / 3 nổi bật bình luận hay nhất). Mặc định từng
  thành phần = 1 khi lock không ghi.
- Sau khi file này được duyệt: cập nhật `references/components-catalog.md`
  §6.3, §6.4, §6.7, §6.8 từ ⏳ → ✅ (trỏ về file này), và thêm 4 thành phần
  vào Setup bước 5 + `check.py` (C15 mở rộng) — việc của parent, không làm
  trong file này.
