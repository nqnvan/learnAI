# Câu hỏi mở — <tên dự án>

> Quy tắc (CLAUDE.md quy tắc chung về câu hỏi mở, `office/workflow.md` mục 2b "Câu hỏi mở và chế độ chạy với giả định"):
> - **Chặn = Không**: người hỏi ghi đề xuất mặc định (mã giả định `A-xx` nếu có), tài liệu liên quan ghi mục "Giả định (chờ xác nhận Q-xx)", và tiếp tục làm.
> - **Chặn = Có** (bảo mật/ủy quyền, thay đổi phạm vi lớn, chính sách xác thực/mật khẩu/phiên): **không đoán**; tài liệu phụ thuộc giữ `Draft`/`Blocked`. Vẫn có thể ghi đề xuất để chủ văn phòng tham khảo, nhưng không áp dụng.
> - Bước/giá trị test phụ thuộc câu hỏi chưa chốt ghi "Chờ Q-xx" và không tính vào pass/fail.
> - Khi có câu trả lời: cập nhật Trạng thái = `Đã chốt — <người>, <ngày>`, ghi quyết định, và báo các phòng ban có tài liệu bị ảnh hưởng.

| # | Câu hỏi | Người hỏi | Người cần trả lời | Chặn? (Có/Không) | Đề xuất mặc định | Ảnh hưởng (story/TC/tài liệu) | Hạn trả lời | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| Q-01 | | | Chủ văn phòng | Không | A-01: | US-xxx, TC-xxx | YYYY-MM-DD | Mở |
