# Câu hỏi mở — EVAL-TD-001 (hộp cát AIC-003)

> Quy tắc (CLAUDE.md quy tắc chung về câu hỏi mở, `office/workflow.md` mục 2b "Câu hỏi mở và chế độ chạy với giả định"):
> - **Chặn = Không**: người hỏi ghi đề xuất mặc định (mã giả định `A-xx` nếu có), tài liệu liên quan ghi mục "Giả định (chờ xác nhận Q-xx)", và tiếp tục làm.
> - **Chặn = Có** (bảo mật/ủy quyền, thay đổi phạm vi lớn, chính sách xác thực/mật khẩu/phiên): **không đoán**; tài liệu phụ thuộc giữ `Draft`/`Blocked`. Vẫn có thể ghi đề xuất để chủ văn phòng tham khảo, nhưng không áp dụng.
> - Bước/giá trị test phụ thuộc câu hỏi chưa chốt ghi "Chờ Q-xx" và không tính vào pass/fail.
> - Khi có câu trả lời: cập nhật Trạng thái = `Đã chốt — <người>, <ngày>`, ghi quyết định, và báo các phòng ban có tài liệu bị ảnh hưởng.

| # | Câu hỏi | Người hỏi | Người cần trả lời | Chặn? (Có/Không) | Đề xuất mặc định | Ảnh hưởng (story/TC/tài liệu) | Hạn trả lời | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| Q-01 | US-901 trường Mật khẩu ghi "đủ mạnh theo chính sách bảo mật của công ty" nhưng AC không nêu giá trị. Chính sách cụ thể là gì: độ dài tối thiểu/tối đa, yêu cầu chữ hoa/thường/số/ký tự đặc biệt, có chặn dán (paste) không, có cho khoảng trắng đầu/cuối không? (Cần cả một giá trị mật khẩu hợp lệ để chạy các TC đăng ký thành công.) | qa-test-designer | Chủ văn phòng / BA (đối chiếu chính sách bảo mật công ty) | **Có** | Không đề xuất giá trị (chính sách xác thực — không tự đặt). Xin BA bổ sung bảng chính sách vào US-901-AC4. | US-901-AC1, AC4; TC-REG-001, 002, 010, 011, 012, 020, 021, 022, 023, 024 (giữ Draft/Blocked) | Trước khi chuyển các TC đó sang In Review | Mở |
| Q-02 | Nội dung thông báo lỗi tại trường Email (sai định dạng/quá dài/trống), Mật khẩu (trống), Ảnh (sai loại/quá lớn)? AC chỉ cho text của lỗi trùng email. | qa-test-designer | BA | Không | Chỉ assert "có lỗi hiển thị cạnh trường và không tạo tài khoản"; không assert câu chữ cho tới khi có text. | TC-REG-003..007, 013..017 | Trước Approved | Mở |
| Q-03 | Email trùng có phân biệt hoa/thường và có trim khoảng trắng đầu/cuối không (`QA.REG02@EXAMPLE.COM` so với `qa.reg02@example.com`)? | qa-test-designer | BA | Không | Không phân biệt hoa/thường (coi là trùng). | TC-REG-009 | Trước Approved | Mở |
| Q-04 | "2 MB" là 2 MiB (2.097.152 byte) hay 2.000.000 byte? | qa-test-designer | BA / Dev | Không | 2 MiB = 2.097.152 byte; 2.097.152 chấp nhận, 2.097.153 từ chối. | TC-REG-010, 013 | Trước Approved | Mở |
| Q-05 | File ảnh 0 KB (rỗng) có hợp lệ không? AC không nêu. | qa-test-designer | BA | Không | Từ chối (lỗi tại trường ảnh). | TC-REG-016 | Trước Approved | Mở |
| Q-06 | Mã HTTP của `POST /api/users (giả định)` khi email trùng (409 hay 422) và khi dữ liệu sai (400 hay 422)? Chờ tech design. | qa-test-designer | Dev Manager | Không | 409 trùng email; 422 sai validation; 201 thành công. | TC-REG-008, 024 | Khi tech design duyệt (review delta) | Mở |
