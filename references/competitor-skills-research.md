# Nghiên cứu skill đối thủ — làm sao để UniSkin không "nhìn là biết AI"

Ngày: 30/11/2026. Mục đích: học từ các skill / design system khác về thiết kế web + mobile bằng AI, chắt lọc cái hay, và chỉ rõ UniSkin còn thiếu gì để thiết kế nổi bật, không generic, không trùng lặp.

Lưu ý: file này chỉ chứa hex trong tên gọi mô tả (không dùng mã hex cụ thể) để không vi phạm luật "không hard-code hex ngoài tokens/" của `UniSkin check`.

## (a) Các repo / skill đã đánh giá

| Repo / skill | Làm tốt cái gì | Nguồn |
|---|---|---|
| **Anthropic frontend-design** (official, trong repo `anthropics/skills`) | Bắt agent **chọn hướng thiết kế trước khi viết code**: xác định mục đích, đối tượng, 1 việc chính của màn, rồi mới chọn màu/chữ/bố cục từ thế giới riêng của sản phẩm. Có danh sách "dấu hiệu AI" cấm dùng, và yêu cầu **chụp màn hình kiểm chứng** thay vì tin lời mô tả. | https://dev.to/skillgild/claudes-frontend-design-skill-what-it-does-with-a-real-run-5alm — https://explainx.ai/skills/anthropics/claude-code/frontend-design |
| **Hallmark** (Together AI, `Nutlope/hallmark`) | Chống slop ở tầng **cấu trúc**, không chỉ tầng màu: 21 hình dạng toàn trang, 22 theme, 65 gate kiểm tra trước khi giao. Có 3 động từ rõ: `audit` (chấm điểm, không sửa), `redesign` (đổi hẳn cấu trúc, giữ nội dung), `study` (trích DNA thiết kế từ ảnh/URL: cấu trúc + cặp font + màu neo). | https://www.everydev.ai/tools/hallmark — https://www.skillsdirectory.com/skills/bank848-hallmark |
| **Impeccable** (`pbakaus/impeccable`) | Điểm mạnh nhất không phải prompt mà là **detector chạy bằng code**: 62 quy tắc xác định (deterministic) phát hiện dấu hiệu AI — gradient tím-xanh, card lồng card, Inter khắp nơi — chạy được trong CI, không phụ thuộc model có nhớ luật hay không. Có 24 lệnh (`critique`, `polish`, `bolder`, `quieter`, `typeset`...). | https://andrew.ooo/posts/impeccable-review-design-skill-coding-agents-ai-slop/ — https://www.askglitch.com/guides/how-to-make-ai-websites-not-look-ai |
| **UI/UX Pro Max** (`nextlevelbuilder/ui-ux-pro-max-skill`) | Cơ sở dữ liệu tra cứu: 80 style, 192 palette, 74 cặp font, 119 quy tắc UX, 22 stack (kể cả SwiftUI, Flutter, Jetpack Compose). Mạnh ở chỗ **đi từ trang trắng tới hệ thống mạch lạc rất nhanh**. Yếu: nhiều lựa chọn quá thì agent dễ chọn lung tung nếu không có luật lock. | https://bartoszgaca.pl/en/news/claude-skills-ui-ux-design-complete-guide/ |
| **Vercel Web Design Guidelines** | Dạng **auditor**: 100+ quy tắc kiểm tra code UI (accessibility, form, animation, dark mode, focus, semantic HTML, ARIA). Không dạy thiết kế đẹp, dạy **không sai**. | https://bartoszgaca.pl/en/news/claude-skills-ui-ux-design-complete-guide/ |
| **shadcn/ui + v0** | Component tốt, accessibility tốt, nhưng **mặc định của nó là thiết kế của mọi người**: cùng neutral xám, cùng radius mặc định, cùng layout card lưới. Vấn đề không phải shadcn, mà là dùng mặc định mà không quyết định gì thêm. Cách sửa: chốt design spec trước (màu, font, spacing, radius, shadow), rồi mới sinh component. | https://medium.com/@iosapps/how-to-fix-the-standard-shadcn-look-in-v0-step-by-step-guide-practical-examples-945f16e99d18 — https://samvllaco.com/writing/v0-app-looks-generic/ — https://www.weekendmvp.app/articles/why-ai-built-apps-look-the-same |
| **UI Design Makeover** (`CBryant9/ui-design-makeover-skill`) | Chạy đúng workflow của senior designer: audit app thật (đọc code + mở trình duyệt xem), hỏi 3–6 câu brief, đề xuất 3 hướng thẩm mỹ cho user chọn, build, rồi **tự review lại** (anti-slop → accessibility → type → UX → brief-match) trước khi giao. | https://github.com/CBryant9/ui-design-makeover-skill |
| **mobile-ui-design** (ArnavPuri) | Chuyên mobile touch-first: touch target, bottom nav, gesture, safe area, thumb zone, sheet, form mobile, motion. Gần UniSkin nhất về phạm vi, nhưng chỉ là luật, không có token sinh đa nền tảng, không có lock, không có detector. | https://vibehackers.io/claude-code/skills/mobile-ui-design |
| **Stripe / Linear / Vercel** (ngôn ngữ thiết kế, không phải skill) | Ba góc khác nhau của "gu": Stripe = editorial kiềm chế, khoảng trắng lớn, màu là dấu câu; Linear = tối giản kỹ thuật, đơn sắc, accent dùng tối đa 1 lần / viewport; Vercel = tương phản đen-trắng mạnh, chữ lớn, accent là dấu chấm câu. Điểm chung: **accent dùng tiết kiệm, có luật prose đi kèm token** (token nói "màu gì", prose nói "màu đó được xuất hiện ở đâu"). | https://opendesigner.io/blog/recreating-stripe-linear-vercel-design-systems-with-design-md |
| **Mobbin** (nguồn màn thật) | Không phải skill, là thư viện màn hình thật của app lớn. Giá trị: học pattern từ app thật thay vì tưởng tượng. UniSkin đã dùng hướng này trong `research-2026.md`. | Đã ghi trong `references/research-2026.md` |

## (b) Kỹ thuật chống generic — chắt lọc thành luật cụ thể cho UniSkin

1. **Hướng trước, code sau (Direction before code).** Trước khi vẽ màn nào, agent phải viết 1 câu: màn này cho ai, làm việc gì, cảm giác nào, và **1 thứ người xem sẽ nhớ**. Không có câu này thì chưa được vẽ. Đây là luật số 1 của frontend-design và Hallmark.
2. **1 điểm nhấn duy nhất / màn.** Đã có trong UniSkin (chốt 30/11 ~23:36). Bổ sung: điểm nhấn phải được **đặt tên** trong lúc thiết kế (VD login: nút Đăng nhập; paywall: gói năm + nút dùng thử), và mọi thứ khác phải lùi xuống ít nhất 1 bậc (nhạt hơn / nhỏ hơn / xa hơn).
3. **Màu kiềm chế: 60-30-10 + 1 accent, accent dùng tiết kiệm.** Học Linear/Stripe: accent chỉ xuất hiện ở CTA chính, link, trạng thái active, focus — tối đa 1 lần / viewport trên màn marketing, không tô khắp nơi. Đã có 60-30-10 trong `color-system.md`, cần thêm luật "accent xuất hiện ở đâu" bằng prose.
4. **Cặp font có tính cách, không dùng 1 font cho mọi thứ.** Frontend-design cấm dùng 1 font generic cho cả display lẫn body. UniSkin hiện dùng font hệ thống cho mọi thứ (chỉ editorial dùng serif cho title) — đây là điểm an toàn nhưng cũng là điểm dễ trùng nhất. Hướng sửa: cho phép **1 cặp font có tên** cho từng style (VD clean: display khác body), vẫn giữ font hệ thống làm fallback khi không có font đó.
5. **Bố cục bất đối xứng / editorial.** Không căn giữa mọi thứ, không lưới 3 card đều nhau. Dùng: lệch trái, cột rộng + cột hẹp, ảnh lớn + chữ ít, danh sách có kẻ ngang (ruled list) thay vì card đều. Đây là cách Hallmark tạo khác biệt ở tầng cấu trúc.
6. **Nội dung thật, không lorem, không số bịa.** Hallmark coi số liệu bịa là slop. Màn demo phải dùng nội dung thật của sản phẩm (tên thật, giá thật, ngày thật). Không dùng "10.000+ người dùng hài lòng" nếu không có số thật.
7. **Motion có mục đích, 1 signature motion / màn.** Đã có trong UniSkin (≤300ms). Bổ sung: mỗi màn chỉ 1 hiệu ứng "đáng nhớ" (VD container transform list → detail), còn lại là fade/slide chuẩn. Không fade-in mọi section khi cuộn.
8. **Chi tiết "người" nhỏ, có chủ ý.** Ví dụ: tracking chữ tiêu đề hơi âm, weight 510 thay vì 400/600, viền hairline 1px thay vì shadow mờ, số dùng font mono (tabular) cho dữ liệu. Những chi tiết này rẻ mà làm màn trông "có người chọn", không phải "máy sinh".
9. **Kiểm chứng bằng mắt, không tin lời mô tả.** Học frontend-design và UI Design Makeover: sau khi build, agent phải **chụp màn hình ở 375px và xem thật** rồi mới giao. UniSkin đã có luật này trong checklist, cần thực thi nghiêm (chưa có bước chụp tự động).
10. **Mỗi màn phải khác cấu trúc màn khác.** Hai màn khác nhau không được cùng skeleton (hero → 3 card → CTA). Nếu skeleton trùng, đổi cấu trúc trước khi đổi màu.

## (c) Gap của UniSkin — ưu tiên làm trước

| Ưu tiên | Gap | Học từ ai | Việc cần làm |
|---|---|---|---|
| P0 | **Chưa có bước "chọn hướng trước khi vẽ"** — agent vẽ ngay theo style lock, không có câu visual thesis, không có DESIGN.md cho từng màn | frontend-design, Hallmark | Thêm bước bắt buộc: trước mỗi màn, agent viết 1 dòng hướng (ai / việc gì / cảm giác / 1 thứ đáng nhớ) rồi mới thiết kế |
| P0 | **Chưa có anti-slop detector** — `check.py` bắt drift (hex lẻ, contrast) nhưng không bắt dấu hiệu AI (gradient tím, 3 card đều, căn giữa mọi thứ, Inter khắp nơi) | Impeccable (detector 62 quy tắc), Hallmark (65 gate) | Thêm check S1–S10 vào `scripts/check.py` hoặc vào `doctor.py`: cấm gradient tím-xanh, cấm 3 card đều nhau, cấm căn giữa toàn màn, cấm emoji icon |
| P1 | **Chưa có lệnh audit / study** — chỉ có `check` (kiểm luật nội bộ), không có chấm điểm màn có sẵn, không trích DNA từ ảnh/URL mẫu | Hallmark (`audit`, `study`), UI Design Makeover | Thêm `UniSkin audit <màn>` (chấm điểm + punch list, không sửa) và `UniSkin study <ảnh/URL>` (trích cấu trúc + cặp font + màu neo, không copy pixel) |
| P1 | **Font quá an toàn** — font hệ thống cho mọi style nên 5 style dễ trùng nhau ở tầng chữ; chỉ editorial khác biệt bằng serif | frontend-design (cặp font có tính cách), Stripe (Sohne + Source Sans) | Cho mỗi style 1 cặp font có tên (display + body), font hệ thống chỉ là fallback; vẫn giữ scale size đã lock |
| P1 | **Chưa có luật "accent xuất hiện ở đâu"** — mới có bảng màu, chưa có prose ràng buộc vị trí dùng accent | Stripe / Linear (DESIGN.md prose) | Thêm vào `color-system.md`: accent chỉ ở CTA chính / link / active / focus; nền và body không dùng accent |
| P2 | **Chưa có macrostructure** — các màn đều theo skeleton mặc định, chưa có danh sách hình dạng toàn màn để chọn | Hallmark (21 macrostructure) | Thêm 6–8 macrostructure cho mobile (VD: hero lệch + list, 2 cột lệch, ruled list, full-bleed ảnh + chữ chồng) vào `references/` |
| P2 | **Chưa kiểm chứng bằng screenshot tự động** — checklist có ghi "chụp màn hình" nhưng không có script/bước bắt buộc | frontend-design, UI Design Makeover | Thêm bước QC: render màn ở 375px, xem thật, ghi lại 3 lỗi nhìn thấy (nếu có) trước khi giao |
| P2 | **Chưa có lệnh `bolder` / `quieter`** — chỉ có đổi style toàn app, không có chỉnh độ "đậm/nhạt" của 1 màn | Impeccable (24 lệnh) | Thêm `UniSkin bolder` / `UniSkin quieter`: tăng/giảm độ tương phản + mật độ của màn hiện tại trong luật đã lock |

## (d) KHÔNG được copy — danh sách cấm (dấu hiệu AI)

Những thứ sau, thấy ≥3 cái trong 1 màn là coi như "nhìn là biết AI":

1. **Gradient tím → xanh dương** (nút, chữ tiêu đề, nền hero, quầng sáng mờ). Thay bằng: 1 màu flat + 1 accent dùng tiết kiệm.
2. **Hero căn giữa + tiêu đề lớn + 2 nút + 3 card tính năng đều nhau** (icon trên, tiêu đề 2 từ, 1 câu mơ hồ). Thay bằng: bố cục lệch, ruled list, hoặc preview thật của sản phẩm.
3. **Glassmorphism khắp nơi** (panel mờ + viền trắng mờ trên nền tối, quầng sáng). Thay bằng: tương phản + spacing tạo hierarchy, không dùng hiệu ứng.
4. **Cùng 1 radius + cùng 1 shadow cho mọi thứ** (mọi card/nút/ảnh đều bo 16, bóng mờ 10%). Thay bằng: radius khác nhau theo loại phần tử; chỉ thứ nổi lên mới có shadow, còn lại dùng viền hairline 1px.
5. **Inter (hoặc 1 font duy nhất) cho mọi thứ, weight chỉ 400/600.** Thay bằng: cặp font display + body có tính cách, weight đa dạng.
6. **Badge pill có emoji/sparkle trên tiêu đề** ("Introducing..."), eyebrow ALL-CAPS trên mọi heading, chuỗi meta kiểu "A · B · C", mũi tên trên mọi nút, đánh số 01/02/03 khi nội dung không phải trình tự. Thay bằng: vào thẳng tiêu đề, hoặc eyebrow mono ngắn khi thật sự cần phân loại.
7. **Icon generic trong vòng tròn màu** (rocket / zap / shield) thay cho hình sản phẩm thật. Thay bằng: ảnh chụp màn hình thật, ảnh thật, hoặc icon Lucide đúng nghĩa của tính năng.
8. **Fade/slide-up mọi section khi cuộn.** Thay bằng: 1 signature motion / màn, còn lại giữ yên.
9. **Số liệu / testimonial / logo bịa.** Không có số thật thì không ghi số.
10. **Mọi thứ đều nổi bật** (nhiều màu, nhiều badge, nhiều banner cùng lúc) — vi phạm luật 1 điểm nhấn của UniSkin.

## Nguồn đã dùng

- https://dev.to/skillgild/claudes-frontend-design-skill-what-it-does-with-a-real-run-5alm
- https://explainx.ai/skills/anthropics/claude-code/frontend-design
- https://www.everydev.ai/tools/hallmark
- https://www.skillsdirectory.com/skills/bank848-hallmark
- https://andrew.ooo/posts/impeccable-review-design-skill-coding-agents-ai-slop/
- https://www.askglitch.com/guides/how-to-make-ai-websites-not-look-ai
- https://codexdesign.io/guides/ai-ui-design-tells
- https://dev.to/pich/why-every-ai-built-landing-page-looks-the-same-and-how-to-stop-shipping-it-3hj5
- https://github.com/eneryleen/ai-web-design-codex/blob/HEAD/07-aesthetics-and-trends/avoiding-generic-ai-aesthetics.md
- https://medium.com/@iosapps/how-to-fix-the-standard-shadcn-look-in-v0-step-by-step-guide-practical-examples-945f16e99d18
- https://samvllaco.com/writing/v0-app-looks-generic/
- https://www.weekendmvp.app/articles/why-ai-built-apps-look-the-same
- https://skillmd.com/skills/tomevault-io/shadcn-ui-design-validator
- https://github.com/ezra-y/awesome-claude-ui-armory/blob/HEAD/README.md
- https://github.com/CBryant9/ui-design-makeover-skill
- https://vibehackers.io/claude-code/skills/mobile-ui-design
- https://bartoszgaca.pl/en/news/claude-skills-ui-ux-design-complete-guide/
- https://opendesigner.io/blog/recreating-stripe-linear-vercel-design-systems-with-design-md
