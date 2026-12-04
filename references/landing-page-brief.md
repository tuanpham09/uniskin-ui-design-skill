# Landing Page — Quy trình thiết kế + Bộ câu hỏi QA

Gọi: `UniSkin landing` hoặc `UniSkin brief`. Áp dụng cho web (V3) và cả màn home mobile.

## 1. Quy trình 5 bước — hiệu ứng nào cũng phải có lý do
1. **Visual Thesis (bắt buộc):** 1 dòng — landing này cho ai, làm việc gì, cảm giác nào, 1 thứ người xem sẽ nhớ. Không có dòng này thì chưa được vẽ.
2. **Hỏi brief (mục 2):** hỏi tối đa 12 câu, gom nhóm. Câu nào user không trả lời thì dùng mặc định đã ghi, không hỏi lại lần 2.
3. **Chốt design spec 1 trang:** màu 60-30-10 + accent ở đâu, cặp font display/body, grid, spacing scale, 1 signature motion. Spec này lock trước khi vẽ, giống như lock style.
4. **Vẽ theo spec:** mobile-first 375px → tablet 768 → desktop. Mỗi section chỉ 1 việc.
5. **QA trước khi giao (mục 4):** chụp màn hình thật ở 375px, chạy `UniSkin check` + `UniSkin doctor`, đối chiếu danh sách cấm anti-slop.

## 2. Bộ câu hỏi QA cho user — hỏi hết, không đoán
### A. Mục đích + người xem (quyết định bố cục)
1. Landing này bán / giới thiệu cái gì, và 1 hành động duy nhất user phải làm là gì? (VD: đăng ký, mua, tải app)
2. Người xem là ai, họ đang gặp vấn đề gì, họ cần tin điều gì mới bấm?
3. Có số liệu / bằng chứng thật nào không? (giá thật, số user thật, review thật — không có thì không ghi số)

### B. Nội dung + thứ tự (quyết định section)
4. 3 ý chính phải nói, theo thứ tự quan trọng là gì?
5. Có ảnh / video / screenshot thật của sản phẩm không, hay chỉ có chữ?
6. Có giá / gói / so sánh không? Ghi rõ giá gia hạn nếu có trial.

### C. Cảm giác + phong cách (quyết định hướng, chống trùng lặp)
7. Muốn người xem cảm thấy gì trong 3 giây đầu: tin cậy / vui / sang / chuyên nghiệp / gần gũi?
8. Có thương hiệu / màu / font sẵn phải giữ không, hay làm mới hoàn toàn?
9. Cho 2–3 trang / app mà user thích (không phải để copy, để lấy hướng)? Và 1 trang user ghét vì nhìn "AI"?

### D. Chữ + màu (quyết định pairing)
10. Tiêu đề muốn to và có tính cách (serif / display) hay sạch và trung tính?
11. Màu chính muốn dùng là gì, và màu nào tuyệt đối không dùng?

### E. Chuyển động + hiệu ứng (mỗi hiệu ứng phải có lý do)
12. Có hiệu ứng nào user nhất định muốn không? (VD: hero động, scroll reveal, carousel) — nếu không, mặc định chỉ 1 signature motion, còn lại fade/slide chuẩn ≤300ms.

## 3. Quyết định thiết kế — chữ, màu, spacing, grid, motion
- **Chữ:** 1 cặp display + body có tính cách, không dùng 1 font cho mọi thứ. Scale: display 32 / title 28 / subtitle 20 / body 17 / button 16 / caption 12, line-height 1.4–1.6.
- **Màu:** 60-30-10. 60% nền neutral, 30% surface/section, 10% accent. Accent chỉ ở CTA chính / link / active / focus, tối đa 1 lần / viewport. Contrast text ≥4.5:1, đo thật không ước.
- **Spacing / grid:** base 4, gap 12, section 24. Mobile 1 cột, grid 4 cột; tablet 8 cột; desktop 12 cột. Section cách nhau 24–32, trong section gap 12–16. Không padding lẻ.
- **Motion — mỗi hiệu ứng phải ghi lý do (orient / focus / express / connect):**
  | Hiệu ứng | Lý do được phép | Cấm khi |
  |---|---|---|
  | Container transform (card → detail) | Orient: cho biết đi sâu vào đâu | Dùng cho mọi link |
  | Fade + translate nhẹ khi vào | Focus: dẫn mắt tới CTA | Fade mọi section khi cuộn |
  | Spring / nảy nhẹ (bold/soft) | Express: tính cách vui | Dùng cho app nghiêm túc |
  | Scale 95% khi nhấn | Connect: phản hồi đã bấm | Không có phản hồi gì khác |
- **Bố cục chống trùng:** không hero căn giữa + 2 nút + 3 card đều. Ưu tiên: hero lệch trái + ảnh/screenshot thật bên phải, ruled list thay vì card đều, 1 section full-bleed ảnh + chữ chồng.

## 4. QA trước khi giao — checklist
- [ ] Visual thesis đã viết, 1 điểm nhấn duy nhất đã đặt tên
- [ ] 375px không tràn, 768px không vỡ, CTA trong tầm ngón cái (mobile)
- [ ] Contrast ≥4.5:1, không text sáng trên nền sáng
- [ ] Không có ≥3 dấu hiệu AI trong danh sách cấm (`references/competitor-skills-research.md` mục d)
- [ ] Mỗi hiệu ứng đã ghi lý do; không hiệu ứng nào "cho đẹp"
- [ ] Nội dung thật, không số bịa, không testimonial bịa
- [ ] `UniSkin check` 24/24 PASS, `UniSkin doctor` 0 lỗi chưa xử lý
- [ ] Đã chụp màn hình 375px và xem thật bằng mắt, không chỉ tin mô tả
