---
name: feature-flow
description: Chạy trọn vòng đời một tính năng qua các phòng ban của My AI Office — yêu cầu, thiết kế, test strategy, test case + review, phát triển, thực thi test, release gate. Dùng khi chủ văn phòng muốn "làm tính năng X" từ đầu đến cuối.
argument-hint: <tên-dự-án> <tính năng hoặc US-XXX>
---
# Feature flow

Đối số: `$ARGUMENTS`. Bạn (phiên chính) là điều phối viên; giao việc bằng subagent, truyền đường dẫn file giữa các bước, không chép lại toàn bộ nội dung.

## Bước 1 — Yêu cầu
Nếu story chưa có hoặc chưa `Ready`: giao **ba**. Gate: AC Given/When/Then đầy đủ.

## Bước 2 — Chạy song song
- **dev-lead** soạn tech design → **dev-manager** duyệt.
- **qa-manager** viết test strategy (đọc story + phần rủi ro của tech design nếu đã có).

## Bước 3 — Test case
Chạy skill `tc-review` (viết → review vòng 1 → review vòng 2), tối đa 2 vòng sửa.
Nếu tech design/OpenAPI chưa được duyệt lúc viết TC: endpoint trong TC ghi "(giả định)".

## Bước 3b — Review delta sau tech design
Khi **dev-manager** duyệt tech design/OpenAPI (hoặc thiết kế đổi sau khi TC đã `Approved`): chạy `tc-review` ở chế độ **delta** — **qa-test-designer** cập nhật endpoint/bước theo thiết kế thật, bỏ nhãn "(giả định)"; **qa-lead** review phần thay đổi → `04-qa/reviews/<ngày>-delta.md`.
Gate: TC phụ thuộc API **không được giao thực thi** (bước 5) khi delta chưa `Approved`. TC chỉ thuộc UI không phụ thuộc endpoint thì không bị chặn.

## Bước 4 — Phát triển
**dev-lead** chia task → **dev-member** làm từng task (các task độc lập có thể giao song song) → **dev-lead** review. Lặp tới khi Approve.
Nếu dự án chưa có code thật (chỉ là tài liệu), ghi rõ và bỏ qua bước 4, 5.

## Bước 5 — Thực thi test (theo test strategy, song song khi được)
- **qa-manual-tester**: chạy TC Approved (TC phụ thuộc API phải đã qua delta ở bước 3b), báo bug. Bước có kết quả mong đợi "Chờ Q-xx" ghi `Blocked (Q-xx)`, không tính pass/fail.
- **qa-automation**: tự động hóa TC ứng viên theo `office/references/qa-automation-standards.md`; thất bại phải phân loại (bug sản phẩm / lỗi test / flaky) trước khi sửa, không sửa assertion để test xanh, tự sửa tối đa 3 vòng/test rồi báo qa-lead.
- **Kiểm assertion (Điều phối viên)**, sau **qa-automation**: chạy `python3 -I tools/qa-guard/qa_guard.py assertions projects/<tên> --expect-sha256 <sha256 qa-lead ghi lần chấp nhận gần nhất>` (lần đầu chưa có thì bỏ tùy chọn). Exit 1 (thay đổi không căn cứ, A12 ảnh chụp bị đổi) **hoặc** exit 0 nhưng có cảnh báo A04/A05/A06/A09/A10/A11 (công cụ in dòng "Cần qa-lead xác nhận") → giao **qa-lead** triage/xác nhận trước khi chấp nhận kết quả PASS của test liên quan. Ảnh chụp chỉ được cập nhật (`--accept`) bởi Điều phối viên sau khi **qa-lead** chấp nhận (lần đầu: khi qa-lead chấp nhận bộ test đầu tiên); qa-lead ghi sha256 mới vào file review.
- **qa-performance**: nếu strategy yêu cầu.
- **qa-security** và **qa-pentest**: chỉ khi `04-qa/security/scope.md` đã được chủ văn phòng xác nhận; nếu chưa, hỏi chủ văn phòng.
Bug → **qa-lead** triage → **dev-lead** → **dev-member** sửa → **qa-manual-tester** verify.

## Bước 6 — Release gate
Chạy skill `release-gate`.

## Báo cáo
Sau mỗi bước gửi chủ văn phòng 2–3 dòng trạng thái. Câu hỏi mở xử lý theo `office/workflow.md` mục 2b: câu không chặn → tiếp tục với giả định đã ghi; dừng lại hỏi khi có câu hỏi mở **chặn** (bảo mật/ủy quyền, phạm vi lớn, chính sách xác thực) hoặc cần quyết định đánh đổi phạm vi.
- Pilot (bước 3, 5): Nếu dự án có trong `office/ai-evals/pilots/README.md` (đang pilot) → Điều phối viên ghi một dòng vào `log.md` của pilot (bước, bắt đầu/kết thúc, số vòng, số subagent, chi phí nếu có). Bước 3 ghi qua `tc-review` (không ghi trùng).
