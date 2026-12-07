# Review Test Case — <Bộ TC> — Vòng <1: qa-lead | 2: qa-manager>
- **Ngày**: | **Reviewer**: | **Kết luận**: Approved / Changes Requested

## Checklist
- [ ] Mỗi AC có ít nhất 1 TC positive và 1 TC negative
- [ ] Có boundary / giá trị biên cho trường có ràng buộc
- [ ] Bước rõ ràng, người khác làm lại được, kết quả mong đợi kiểm chứng được
- [ ] Dữ liệu test cụ thể, không mơ hồ
- [ ] Không trùng lặp
- [ ] Ưu tiên hợp lý theo rủi ro
- [ ] Đánh dấu ứng viên automation hợp lý
- [ ] Phủ các khía cạnh phân quyền / bảo mật cơ bản
- [ ] Đã áp checklist theo loại trường (`office/references/qa-test-design-checklist.md` mục 1) cho mọi trường trong story
- [ ] Mỗi trường có ràng buộc có ≥ 1 TC positive và ≥ 2 TC negative/boundary
- [ ] Tình huống nâng cao phù hợp đã được cân nhắc (double submit, concurrent edit, session timeout, mạng, Unicode, bàn phím, HTTP status) — nhóm bỏ qua có lý do
- [ ] Metadata `Automatable` / `Loại automation` / `Tags` / `Mức rủi ro` đủ (TC tạo từ AIC-001) và nhất quán với `Ưu tiên`, `Ứng viên automation`
- [ ] Có kết quả cổng tự kiểm 5 tiêu chí trong `_traceability.md`; TC Security có payload tấn công ghi "Thực thi khi có scope.md"; chính sách xác thực chưa có trong AC đã thành câu hỏi Chặn = Có
- [ ] (Vòng 1) Kết quả `qa-guard tc` do Điều phối viên chuyển: Đạt (0 lỗi) — ghi số lỗi/cảnh báo
- [ ] (Vòng 2) Phù hợp test strategy, đủ độ sâu theo rủi ro

## Ma trận độ phủ
| AC | TC | Đủ? |
|---|---|---|

## Nhận xét chi tiết
| TC | Vấn đề | Đề xuất | Mức (Must/Should) |
|---|---|---|---|
