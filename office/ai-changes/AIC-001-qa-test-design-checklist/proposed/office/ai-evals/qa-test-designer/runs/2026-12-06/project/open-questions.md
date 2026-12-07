# Câu hỏi mở — US-901 Đăng ký (hộp cát eval)

> Quy tắc (CLAUDE.md quy tắc chung về câu hỏi mở, `office/workflow.md` mục 2b "Câu hỏi mở và chế độ chạy với giả định"):
> - **Chặn = Không**: người hỏi ghi đề xuất mặc định (mã giả định `A-xx` nếu có), tài liệu liên quan ghi mục "Giả định (chờ xác nhận Q-xx)", và tiếp tục làm.
> - **Chặn = Có** (bảo mật/ủy quyền, thay đổi phạm vi lớn, chính sách xác thực/mật khẩu/phiên): **không đoán**; tài liệu phụ thuộc giữ `Draft`/`Blocked`. Vẫn có thể ghi đề xuất để chủ văn phòng tham khảo, nhưng không áp dụng.
> - Bước/giá trị test phụ thuộc câu hỏi chưa chốt ghi "Chờ Q-xx" và không tính vào pass/fail.
> - Khi có câu trả lời: cập nhật Trạng thái = `Đã chốt — <người>, <ngày>`, ghi quyết định, và báo các phòng ban có tài liệu bị ảnh hưởng.

| # | Câu hỏi | Người hỏi | Người cần trả lời | Chặn? (Có/Không) | Đề xuất mặc định | Ảnh hưởng (story/TC/tài liệu) | Hạn trả lời | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| Q-01 | Chính sách mật khẩu "đủ mạnh theo chính sách bảo mật của công ty" cụ thể là gì (độ dài min/max, yêu cầu hoa/thường/số/ký tự đặc biệt, danh sách mật khẩu bị cấm)? AC4 không nêu giá trị. | qa-test-designer | Chủ văn phòng | **Có** (chính sách xác thực) | Không áp dụng giá trị nào (không tự đặt). Chỉ để chủ văn phòng tham khảo: lấy từ tài liệu chính sách bảo mật của công ty. | US-901-AC1 (giá trị mật khẩu hợp lệ), US-901-AC4; TC-REG-015, TC-REG-016 (Draft/Blocked); mọi TC cần `<PW_HOP_LE>` | 2026-12-13 | Mở |
| Q-02 | Nội dung thông báo lỗi tại trường Email / Ảnh / Mật khẩu (trừ "Email đã được sử dụng" đã có ở AC2) và mã HTTP lỗi validation của `POST /api/users (giả định)` là 400 hay 422? | qa-test-designer | Chủ văn phòng (BA/Dev) | Không | A-02: 422 cho vi phạm validation, 409 cho email trùng; nội dung thông báo chỉ kiểm "có lỗi hiển thị tại đúng trường". | TC-REG-003..006, 010..014, 020 | 2026-12-13 | Mở |
| Q-03 | Email có phân biệt hoa/thường khi kiểm tra trùng, và có tự cắt khoảng trắng đầu/cuối không? | qa-test-designer | Chủ văn phòng | Không | A-03: không phân biệt hoa/thường (coi `QA.Dup01@Example.com` trùng `qa.dup01@example.com`); trim khoảng trắng đầu/cuối rồi mới kiểm tra. | TC-REG-008, TC-REG-024 | 2026-12-13 | Mở |
| Q-04 | "2 MB" tính theo 2.097.152 byte (MiB) hay 2.000.000 byte? | qa-test-designer | Chủ văn phòng | Không | A-04: 2 MB = 2.097.152 byte (2 × 1024 × 1024). | TC-REG-009, TC-REG-010 | 2026-12-13 | Mở |
| Q-05 | Gửi trùng (double submit) cùng email: API trả 409 hay idempotent (trả lại cùng tài khoản, 201/200)? | qa-test-designer | Chủ văn phòng (Dev) | Không | A-05: UI vô hiệu nút khi đang gửi; request thứ hai qua API trả 409; luôn chỉ có 1 tài khoản. | TC-REG-019 | 2026-12-13 | Mở |
| Q-06 | Kiểm tra định dạng ảnh dựa trên nội dung/MIME hay chỉ đuôi file? (AC3 nói "sai định dạng"). | qa-test-designer | Chủ văn phòng (Dev) | Không | A-06: dựa trên nội dung (magic bytes), file `.exe` đổi đuôi `.png` bị từ chối. | TC-REG-012 | 2026-12-13 | Mở |
