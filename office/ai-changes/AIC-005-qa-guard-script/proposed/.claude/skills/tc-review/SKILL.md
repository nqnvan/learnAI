---
name: tc-review
description: Vòng viết và review test case hai cấp trong phòng QA — QA member viết, QA Lead review vòng 1, QA Manager review vòng 2. Dùng khi cần tạo hoặc duyệt bộ test case cho một dự án/story, hoặc chạy review delta sau khi tech design/OpenAPI được duyệt (đối số `delta`).
argument-hint: <tên-dự-án> [US-XXX ... | delta]
---
# Viết & review test case

Đối số: `$ARGUMENTS`.

1. **qa-test-designer**: viết TC cho các story chỉ định (mặc định: mọi story `Ready` chưa có TC), cập nhật `_traceability.md`.
   - **Kiểm máy (Điều phối viên)**: sau khi `qa-test-designer` xong, chạy `python3 -I tools/qa-guard/qa_guard.py tc projects/<tên>` (quét byte + metadata TC, xem `tools/qa-guard/README.md`). Exit 1 → trả `qa-test-designer` sửa theo danh sách lỗi rồi chạy lại, trước khi giao `qa-lead` (không tính vào 2 vòng review; quá 2 lần chạy lại vẫn lỗi → báo chủ văn phòng). Lỗi ở file không thuộc đợt viết (tồn từ trước) → ghi riêng cho `qa-lead` quyết định giao sửa, không chặn đợt viết và không tính vào 2 lần chạy lại. Chuyển kết quả (Đạt/số lỗi, số cảnh báo) cho `qa-lead` ghi vào file review vòng 1.
2. **qa-lead** – review vòng 1 → `04-qa/reviews/<ngày>-round1.md`.
   - `Changes Requested` → quay lại bước 1 với file review làm đầu vào (tối đa 2 lần; quá 2 lần thì báo chủ văn phòng).
3. **qa-manager** – review vòng 2 → `04-qa/reviews/<ngày>-round2.md`.
   - `Changes Requested` → quay lại bước 1, rồi chỉ QA Manager review lại phần thay đổi.
4. Khi `Approved`: cập nhật trạng thái các TC thành `Approved`, báo cáo: số TC, độ phủ AC, số ứng viên automation, số TC theo `Automatable` (Có / Một phần / Không / chưa có — TC cũ) và theo `Tags`, số TC còn endpoint "(giả định)", số bước "Chờ Q-xx", các nhận xét đáng chú ý.
   - Pilot: Nếu dự án có trong `office/ai-evals/pilots/README.md` (đang pilot) → Điều phối viên ghi một dòng vào `log.md` của pilot (bước, bắt đầu/kết thúc, số vòng, số subagent, chi phí nếu có).

Quy ước khi viết (nhắc qa-test-designer): nếu tech design/OpenAPI chưa duyệt, endpoint ghi "(giả định)"; giá trị phụ thuộc câu hỏi mở chưa chốt ghi "Chờ Q-xx" (không tính pass/fail); dữ liệu dùng chung/Unicode đặt trong `04-qa/test-data/`, ký tự đặc biệt ghi bằng ký hiệu `{U+XXXX}` (không gạch chéo ngược), file tham chiếu phải tồn tại; áp `office/references/qa-test-design-checklist.md` (checklist loại trường, tình huống nâng cao, metadata automation) và chạy cổng tự kiểm 5 tiêu chí (ghi mục `## Tự kiểm` trong `_traceability.md`) trước khi chuyển `In Review`.

## Chế độ delta (sau tech design)
Dùng khi tech design/OpenAPI vừa được duyệt (hoặc thay đổi) mà đã có TC viết với endpoint "(giả định)", hoặc khi một Q-xx được chốt khác đề xuất mặc định. Gọi: `/tc-review <tên-dự-án> delta`.
1. **qa-test-designer**: đọc `02-design/tech-design.md` (+ OpenAPI nếu có), tìm mọi TC có "(giả định)" hoặc tham chiếu Q-xx vừa chốt; cập nhật endpoint/method/trường/bước, bỏ nhãn "(giả định)", ghi thay đổi vào mục Ghi chú của TC, đưa TC về `In Review`. Endpoint trong thiết kế mâu thuẫn AC → ghi `open-questions.md`, không tự sửa AC. Sau đó Điều phối viên chạy `qa_guard.py tc` như bước 1 ở trên trước khi giao `qa-lead`.
2. **qa-lead**: review **chỉ phần thay đổi** → `04-qa/reviews/<ngày>-delta.md` (danh sách TC đổi, trước/sau, kết luận). `Approved` → TC về `Approved`. Chỉ chuyển **qa-manager** nếu thay đổi làm đổi độ phủ AC hoặc phạm vi test.
3. Gate: TC phụ thuộc API chưa qua delta **không được giao thực thi**.
