# UniSkin — Danh sách màn chuẩn sẵn

Gọi theo mẫu: `UniSkin <tên màn>` hoặc `UniSkin <tên màn> <style>`.

## Biến thể màn — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Một màn có nhiều biến thể (cùng nội dung, khác bố cục). **KHÔNG phải màn
nào cũng bắt chọn** — user chỉ tick chọn biến thể cho màn mình muốn
(VD chỉ login variant 3); màn khác không chọn thì agent tự dùng biến
thể 1 mặc định, không hỏi lại từng màn.
- Gọi: `UniSkin <màn> variant <số>` (hoặc `UniSkin <màn> <số>`) — VD
  `UniSkin login variant 3`, `UniSkin dashboard variant 2`. Chỉ đổi
  variant cho màn đó, không chạm màn khác; xong hỏi user có lock luôn
  không (ghi `variants.<màn> = <số>` vào lock).
- Không kèm số → dùng biến thể đã lock cho màn đó; lock không ghi màn
  đó → variant 1 mặc định.
- Bỏ chọn: `UniSkin variant clear <màn>` (về lại variant 1),
  `UniSkin variant clear all` (xoá toàn bộ block `variants`).
- Bảng biến thể (số → bố cục), nguồn chuẩn: `references/variants.md`.

| Màn | Biến thể |
|---|---|
| login | 1 Form giữa màn (mặc định) · 2 Logo lớn + form dưới · 3 Chia đôi hình + form · 4 SĐT/OTP · 5 Social nổi bật · 6 Mascot (chỉ khi mascot bật) · 7 Illustration Split · 8 Wave · 9 Minimal Mono · 10 Segmented Card · 11 Editorial Image |
| register | 1 Form giữa màn (mặc định) · 2 Từng bước (stepper) · 3 Social nổi bật |
| forgot-password | 1 Gửi link qua email (mặc định) · 2 Mã OTP qua SMS · 3 Xác minh 2 lớp |
| detail | 1 Ảnh lớn + nội dung dưới (mặc định) · 2 Hai cột (tablet/desktop) · 3 Gallery + card gối |
| onboarding | 1 Vuốt 3 trang (mặc định) · 2 Một trang cuộn · 3 Ảnh toàn màn + CTA |
| dashboard | 1 Thống kê (mặc định) · 2 Danh sách · 3 Mascot (chỉ khi mascot bật) |
| chat | 1 Bong bóng (mặc định) · 2 Danh sách cuộc trò chuyện · 3 Chia đôi (tablet/desktop) |
| form/input | 1 Một cột (mặc định) · 2 Hai cột (tablet/desktop) · 3 Từng bước (wizard) |
| search | 1 Tìm + gợi ý (mặc định) · 2 Tìm + bộ lọc chip · 3 Tìm bằng giọng nói / ảnh |
| paywall | 1 So sánh 2 gói (mặc định) · 2 Một gói nổi bật · 3 Dùng thử miễn phí nổi bật |
| permission | 1 Xin 1 quyền (mặc định) · 2 Xin nhiều quyền gộp · 3 Xin trong ngữ cảnh (inline) |
| bottom-sheet | 1 Nửa màn (mặc định) · 2 Toàn màn · 3 Mini (1–2 hành động) |
| checkout | 1 Một trang (mặc định) · 2 Từng bước · 3 Thanh toán nhanh |
| settings | 1 Nhóm cài đặt chuẩn (mặc định) · 2 List phẳng (không nhóm) · 3 Có thanh tìm kiếm |
| edit-profile | 1 Form 1 cột (mặc định) · 2 Avatar lớn + form · 3 Sửa từng dòng (inline) |
| toast | 1 Dính đáy (mặc định) · 2 Dính đỉnh · 3 Snackbar có nút hành động |
| skeleton | 1 List (mặc định) · 2 Card grid · 3 Detail |
| drawer | 1 Trượt trái (mặc định) · 2 Trượt phải · 3 Mini chỉ icon (rail) |

## Danh mục thành phần — chọn style cho từng thành phần

Danh mục đầy đủ **68 thành phần** UI mobile + web (6 nhóm: điều hướng, form,
nút, dữ liệu, phản hồi, bố cục): xem `references/components-catalog.md`.
41 thành phần đã có style trong skill, 27 chưa có — chờ Tuấn chọn vài cái
tiêu biểu để thiết kế style khác nhau cho từng cái. Sau khi chọn, user chọn
style trực tiếp trên UniSkin Setup (mục Thành phần, bước 5) và hệ thống tuân
thủ theo đã chọn khi làm mọi màn sau này.

Tất cả màn đều theo luật Global trong `SKILL.md` + màu trong `references/color-system.md`, cùng 1 nội dung cho cả 8 style (`clean`, `bold`, `soft`, `editorial`, `pro`, `warm`, `mono`, `vivid`).

| Gọi | File | Màn |
|---|---|---|
| `UniSkin login` | `login.md` | Đăng nhập |
| `UniSkin register` | `register.md` | Đăng ký |
| `UniSkin forgot-password` | `forgot-password.md` | Quên mật khẩu |
| `UniSkin detail` | `detail.md` | Chi tiết 1 mục |
| `UniSkin onboarding` / `walkthrough` | `onboarding.md` | Onboarding 3 bước |
| `UniSkin dashboard` | `dashboard.md` | Dashboard / Trang chính |
| `UniSkin chat` | `chat.md` | Chat |
| `UniSkin form` / `input` | `form-input.md` | Form, nhập text, picker |
| `UniSkin search` | `search.md` | Tìm kiếm |
| `UniSkin paywall` | `paywall.md` | Paywall / Gói trả phí |
| `UniSkin permission` | `permission.md` | Màn xin quyền (thông báo / vị trí / camera) |
| `UniSkin sheet` / `bottom-sheet` | `bottom-sheet.md` | Bottom Sheet |
| `UniSkin checkout` | `checkout.md` | Thanh toán |
| `UniSkin settings` / `profile` | `settings.md` | Cài đặt / Profile |
| `UniSkin edit-profile` / `profile edit` | `edit-profile.md` | Sửa hồ sơ |
| `UniSkin toast` | `toast.md` | Toast thông báo (xem thêm `references/toast.md`) |
| `UniSkin skeleton` | `skeleton.md` | Skeleton loading (xem thêm `references/skeleton.md`) |
| `UniSkin drawer` | `drawer.md` | Drawer điều hướng (xem thêm `references/drawer.md`) |
| `UniSkin home` | — (dùng dashboard) | Trang chính |
| `UniSkin fab` | — (xem `references/fab.md`) | FAB |
| `UniSkin nav` | — (xem `references/navigation-bar.md`) | Navigation Bar |

Tất cả màn đều theo luật Global trong `SKILL.md` + màu trong `references/color-system.md`, cùng 1 nội dung cho cả 8 style (`clean`, `bold`, `soft`, `editorial`, `pro`, `warm`, `mono`, `vivid`).
