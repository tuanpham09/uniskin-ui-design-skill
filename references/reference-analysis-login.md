# Phân tích mẫu tham khảo — Màn Login (Tuấn gửi 01/12/2026 ~01:03)

6 ảnh mẫu (ảnh 3 trùng ảnh 5 nên chỉ phân tích 5 mẫu riêng). **Màu sắc,
khung máy, tỉ lệ vùng (illustration/nền sóng/card) đo thật từ file ảnh bằng
code** (PIL: kích thước, màu lấy mẫu theo lưới, khung máy qua cột/hàng
pixel tối, contrast tính theo công thức WCAG 2.2) — không ước bằng mắt.
**Chiều cao input/nút, padding, gap là ước lượng từ ảnh** (so tỉ lệ với
khung máy đã đo), đánh dấu **~**, sai số ±4pt — ảnh mẫu là ảnh chụp màn
hình đã nén, không phải file thiết kế gốc nên không đo chính xác từng px
được. Ảnh gốc: `~/workspace/user/media_library/image/`

## 1. Mẫu A — ASANA teal (Illustration Split)

- **Ảnh:** 1504×1128, 3 máy. Máy đo được 402×~800px (tỉ lệ ~1:2, ≈ 375×812pt).
- **Kiến trúc:** header minh họa (illustration phẳng + 2 nhân vật) chiếm
  ~55% chiều cao màn; card form trắng bo góc lớn **gối lên mép dưới**
  illustration ~24px; form + nút trong card; social Apple/Google 2 nút
  ngang ở đáy card.
- **Cấu trúc thành phần (máy 1 → máy 2 → máy 3):** máy 1 onboarding
  (logo ASANA + tiêu đề + nút Get Started), máy 2 login (tiêu đề trên
  panel teal + card Login), máy 3 sign up (cùng khung, đổi nội dung).
  Login có: tiêu đề "Login" căn giữa 20 semibold, dòng "Don't Have An
  Account? Sign Up", input icon trái (user/mail/lock), Remember Me +
  Forgot Password cùng hàng, nút Login, divider "Or Continue With",
  2 nút social.
- **Màu đo thật:** primary teal **#1EB1BA** (nút #1FBAC3), nền nhạt
  **#E8F6F6 / #D5F3F4**, chữ đen, nút Apple navy **#080B21**,
  nền xám nhạt #F7F8F8.
- **Số đo (~):** padding ngang card 24, gap input 16, nút chính cao ~56
  bo 28 (pill), input cao ~56 bo 12–16, social cao ~48.
- **Điểm nhấn:** đúng 1 — illustration teal nửa trên. Phần còn lại trắng
  + xám nhạt, không tranh chấp.
- **⚠️ XUNG ĐỘT CHUẨN:** chữ trắng trên nút teal #1EB1BA chỉ **2.61:1**
  (nút #1FBAC3: 2.37:1) — **FAIL WCAG AA 4.5:1, kể cả chuẩn chữ lớn 3:1**.
  Chữ teal #1EB1BA trên nền nhạt #E8F6F6 chỉ 2.35:1 — chỉ dùng trang trí,
  không làm chữ đọc. Khi áp dụng vào UniSkin: **giữ họ teal nhưng đậm
  nút lên #0E7490 (đo thật 5.36:1, PASS)**; teal sáng chỉ làm nền/mảng
  màu, không làm nền chữ.

## 2. Mẫu B — Coral wave (Wave)

- **Ảnh:** 747×716, 2 máy. Máy đo được ~305×690px.
- **Kiến trúc:** nền sóng (wave) hồng san hô chiếm ~45% trên (đo: vùng
  san hô y 56–384 trên máy cao ~690, tức ~6–54% chiều cao); form trắng
  bo theo đường sóng (mép trên cong), gối lên nền sóng; nút hồng nhạt.
- **Cấu trúc thành phần:** máy 1 Welcome (tiêu đề + mô tả + nút Continue
  tròn có mũi tên), máy 2 Sign in (tiêu đề + gạch dưới đỏ, label Email /
  Password trên input, input **chỉ gạch dưới 1px** không viền hộp,
  Remember Me + Forgot Password, nút Sign in hồng, dòng "Don't have an
  Account? Sign up").
- **Màu đo thật:** san hô **#FF8383 / #FF8483**, nền sóng nhạt #F5A3A1,
  trắng #FFFFFF, chữ đen.
- **Số đo (~):** padding ngang 24, input gạch dưới cao ~52, gap dọc 16,
  nút chính cao ~52 bo 8 (vuông nhẹ, khác hẳn pill của mẫu A),
  đường sóng cong bán kính lớn (~120pt).
- **Điểm nhấn:** đúng 1 — mảng sóng san hô. Form trắng tối giản, không
  bóng, không viền.
- **⚠️ XUNG ĐỘT CHUẨN:** chữ trắng trên nút san hô #FF8383 chỉ **2.38:1**
  — **FAIL 4.5:1**. Chữ san hô trên nền trắng cũng 2.38:1 (chỉ làm gạch
  chân tiêu đề, không làm chữ đọc). Khi áp dụng: **nút đậm lên #D92D20
  (đo thật 4.83:1, PASS)** hoặc #E11D48 (4.70:1, PASS); san hô sáng
  giữ làm nền sóng/trang trí.

## 3. Mẫu C — Minimal đen trắng (Minimal Mono)

- **Ảnh:** 753×722, 2 máy (ảnh gửi trùng 2 lần — chỉ đếm 1 mẫu).
  Máy đo được ~318×674px.
- **Kiến trúc:** nền xám nhạt phẳng toàn màn, không hero, không hình;
  mọi thứ xếp dọc căn giữa: tiêu đề lớn → phụ đề → social → divider
  "or" → form → nút đen.
- **Cấu trúc thành phần:** tiêu đề "Create your account" / "Welcome
  Back" căn giữa 24 semibold + phụ đề xám 1–2 dòng; 2 nút social
  Google/Apple **trắng bo tròn** ngang nhau; divider "or"; label
  trên input (Full Name / Email / Password); input trắng bo 12;
  toggle "I agree to the Terms & Privacy Policy" (máy đăng ký) /
  Remember me + Forgot Password (máy đăng nhập); nút chính **đen
  full-width**; dòng cuối "Already have an account? Sign In".
- **Màu đo thật:** nền **#F6F6F6**, nút đen **#010101**, trắng #FFFFFF,
  xám chữ #666666.
- **Số đo (~):** padding ngang 24, input cao ~56 bo 12, gap dọc 16,
  social cao ~48 bo 24 (pill), nút chính đen cao ~44–48 bo 28
  (đo được ~42pt — **sát ngưỡng tối thiểu 44, xem xung đột dưới**),
  tiêu đề 24.
- **Điểm nhấn:** đúng 1 — nút đen duy nhất trên nền xám nhạt. Không
  màu nào khác tranh chấp (đen/trắng/xám).
- **⚠️ XUNG ĐỘT CHUẨN:** nút chính đo được ~42–48pt — mẫu gốc có thể
  chỉ 44pt (đúng ngưỡng tối thiểu HIG, không dư). UniSkin chuẩn nút
  chính **56** (cao hơn, bấm chắc tay hơn) — khi áp dụng mẫu này thì
  **nâng nút lên 56, không giữ 44**. Contrast: trắng trên đen #010101
  = **20.87:1 PASS**; xám #666666 trên #F6F6F6 ≈ 5.7:1 PASS (chữ phụ).

## 4. Mẫu D — Blue gradient (Segmented Card)

- **Ảnh:** 464×482, 2 máy (ảnh nhỏ, độ phân giải thấp — số đo kém
  chính xác hơn các mẫu khác, sai số ±4pt). Máy ~190×~470px trong ảnh.
- **Kiến trúc:** nền gradient xanh đậm (trên tối → dưới sáng) toàn
  màn; **card trắng bo lớn gối lên**, chiếm ~70% chiều cao; segmented
  Login/Register ở đầu card; form trong card.
- **Cấu trúc thành phần:** tiêu đề trắng trên nền gradient ("Go ahead
  and set up your account", máy 2 "Create your account"); card trắng:
  segmented control 2 tab (Login | Register, tab active xám nhạt),
  input **có icon trái** (mail/lock/user/phone), Remember me +
  Forgot Password, nút Login xanh, divider "Or login with",
  2 nút social Google/Apple.
- **Màu đo thật:** gradient từ navy **#162031** (trên) → xanh sáng
  **#1899E8 / #2D79D5** (dưới); nút chính **#2461DB**; card trắng.
- **Số đo (~):** card bo ~32, padding ngang card 24, segmented cao
  ~44 bo 22 (pill trong), input cao ~48–56 bo 12, nút chính cao
  ~48–56 bo 12.
- **Điểm nhấn:** đúng 1 — card trắng trên nền gradient đậm. Tiêu đề
  trắng là điểm nhấn phụ, không tranh với card.
- **✅ KHÔNG xung đột contrast:** trắng trên nút #2461DB = **5.52:1
  PASS**; trắng trên navy #162031 = 16.34:1 PASS. Đây là mẫu duy
  nhất trong 6 mẫu có nút màu đạt chuẩn WCAG AA ngay từ gốc.
- **Lưu ý:** gradient là nền, không phải điểm nhấn — giữ gradient
  2 tông cùng họ xanh, không thêm màu thứ 3 (đúng luật M3 ≤ 3 màu
  accent/màn). Segmented chỉ dùng khi login/register cùng 1 màn.

## 5. Mẫu E — Legal AI editorial (Editorial Image)

- **Ảnh:** 811×824, 2 máy, nền ngoài #EFEFF0. Máy ~360×800px.
- **Kiến trúc:** máy 1 — **ảnh tượng Nữ thần Công lý toàn màn**
  (full-bleed ~60% trên), tiêu đề serif lớn + mô tả + nút đen đáy;
  máy 2 — màn chính: header (Back + "Hi, Mike" + icon chat),
  tiêu đề câu hỏi lớn, list "Suggested Topics" 3 card, ô nhập chat
  đáy (nút + / Speak / gửi).
- **Cấu trúc thành phần:** tiêu đề "Tell AI Your Legal Issue, Find
  the Right Lawyer." serif ~28 semibold căn giữa; mô tả xám 2 dòng;
  nút đen "Get Started →" full-width bo 28. Màn 2: card chủ đề
  (icon + tiêu đề đậm + mô tả xám), ô nhập bo 16 có 3 nút tròn.
- **Màu đo thật:** nền **#EFEFF0 / #F4F4F4**, tượng xám ấm #5A5149,
  nút đen **#111111**, chữ đen.
- **Số đo (~):** ảnh chiếm ~60% chiều cao máy 1; tiêu đề 28; mô tả
  15–16; nút đen cao ~56 bo 28; card chủ đề bo 16, padding 16,
  gap dọc 12.
- **Điểm nhấn:** đúng 1 — tượng (máy 1) / câu hỏi lớn (máy 2).
  Serif + ảnh thật tạo cảm giác editorial, không giống UI template.
- **✅ Contrast:** trắng trên đen #111111 = **18.88:1 PASS**.
- **⚠️ Lưu ý chống AI-slop:** ảnh phải là **ảnh thật** (tượng, kiến
  trúc, chân dung) — cấm ảnh minh họa AI generic (gradient tím,
  nhân vật 3D bóng bẩy, flat illustration sáo rỗng). Nếu không có
  ảnh thật phù hợp thì dùng biến thể Editorial Image với mảng màu
  trơn + serif, không cố chèn ảnh AI.

## 6. Luật chung rút ra từ 5 mẫu (áp cho mọi biến thể login)

| Quy tắc | Số chuẩn UniSkin | Căn cứ mẫu |
|---|---|---|
| Padding ngang màn/form | **24** | Cả 5 mẫu đều 24 (đo: A 24, B 24, C 24, D 24 trong card, E 24) |
| Input cao | **56** | A ~56, C ~56, D ~48–56, E ~56 (ô chat) |
| Gap dọc giữa các field | **16** | Cả 5 mẫu đều 16 |
| Nút chính cao | **56** | A ~56, B ~52, D ~48–56, E ~56 (chuẩn hoá lên 56) |
| Nút social cao | **48** | A ~48, C ~48, D ~48 |
| Bo góc nút chính | theo style (pill 28 / vuông 8 / 12) | A pill 28, B vuông 8, C pill 28, E pill 28 |
| Bo góc card form | **24–32** (gối lên panel) | A ~24, D ~32 |
| Tiêu đề màn | **24** (hero/editorial: 28) | C 24, E 28 serif |
| Card gối lên panel | **overlap ~24** | A ~24, D card gối lên gradient |
| Panel hình / nền màu | **45–55%** chiều cao màn | A ~55%, B ~45%, E ~60% (ảnh) |
| Điểm nhấn | **đúng 1 / màn** | Cả 5 mẫu đều chỉ có 1 điểm nhấn |
| Contrast nút màu | **≥ 4.5:1** (đo thật, không ước) | Chỉ mẫu D (#2461DB 5.52:1) và nút đen đạt gốc; A (2.61:1) và B (2.38:1) FAIL — phải đậm màu nút khi áp dụng |

## 7. Xung đột với luật UniSkin hiện tại — và cách chọn

| # | Xung đột | Chọn số nào | Lý do |
|---|---|---|---|
| 1 | Mẫu A/B nút màu sáng FAIL contrast (2.61:1 / 2.38:1) | **Đậm nút lên #0E7490 (5.36:1) / #D92D20 (4.83:1)** | Luật Global WCAG 4.5:1 cao hơn mẫu tham khảo; giữ họ màu, chỉ đậm tông |
| 2 | Mẫu C nút chính đo được ~42–48pt, thấp hơn chuẩn UniSkin 56 | **Chuẩn hoá lên 56** | Touch 48 tối thiểu (M3) + nút chính cần nổi bật; 56 là chuẩn đã chốt cho mọi màn |
| 3 | Mẫu B input chỉ gạch dưới 1px (không viền hộp) | **Giữ gạch dưới cho biến thể Wave, nhưng focus phải có indicator 2px + label luôn hiện** | Đúng luật WCAG (focus visible 3:1, label không dùng placeholder thay) — gạch dưới 1px lúc bình thường là được, lúc focus phải rõ |
| 4 | Mẫu E tiêu đề 28 serif, vượt trần hero 24 của UniSkin | **Giữ 28 cho biến thể Editorial** (ngoại lệ như title token 28) | Editorial dùng serif lớn là bản chất của style; trần 24 áp cho tiêu đề chào mừng/hero thường, không áp cho editorial |
| 5 | Mẫu A/D card gối lên panel — card che 1 phần hình | **Giữ, overlap ~24, card có bóng nhẹ + bo 24–32** | Đúng luật shadow nhẹ của UniSkin; overlap tạo chiều sâu mà vẫn 1 điểm nhấn |

## 8. Ánh xạ sang biến thể login (references/variants.md)

- Mẫu A → biến thể **7 Illustration Split**
- Mẫu B → biến thể **8 Wave**
- Mẫu C → biến thể **9 Minimal Mono**
- Mẫu D → biến thể **10 Segmented Card**
- Mẫu E → biến thể **11 Editorial Image**
- Ảnh 3 trùng ảnh 5 (Minimal) — không tạo biến thể riêng.
