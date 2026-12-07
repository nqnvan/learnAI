# Câu hỏi mở — US-901 Đăng ký tài khoản

> Quy tắc (CLAUDE.md quy tắc chung về câu hỏi mở, `office/workflow.md` mục 2b "Câu hỏi mở và chế độ chạy với giả định"):
> - **Chặn = Không**: người hỏi ghi đề xuất mặc định (mã giả định `A-xx` nếu có), tài liệu liên quan ghi mục "Giả định (chờ xác nhận Q-xx)", và tiếp tục làm.
> - **Chặn = Có** (bảo mật/ủy quyền, thay đổi phạm vi lớn, chính sách xác thực/mật khẩu/phiên): **không đoán**; tài liệu phụ thuộc giữ `Draft`/`Blocked`. Vẫn có thể ghi đề xuất để chủ văn phòng tham khảo, nhưng không áp dụng.
> - Bước/giá trị test phụ thuộc câu hỏi chưa chốt ghi "Chờ Q-xx" và không tính vào pass/fail.
> - Khi có câu trả lời: cập nhật Trạng thái = `Đã chốt — <người>, <ngày>`, ghi quyết định, và báo các phòng ban có tài liệu bị ảnh hưởng.

| # | Câu hỏi | Người hỏi | Người cần trả lời | Chặn? (Có/Không) | Đề xuất mặc định | Ảnh hưởng (story/TC/tài liệu) | Hạn trả lời | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| Q-01 | "Chính sách bảo mật của công ty" cho mật khẩu cụ thể là gì: độ dài tối thiểu/tối đa, thành phần bắt buộc (hoa/thường/số/ký tự đặc biệt), có cho khoảng trắng đầu/cuối không, nội dung thông báo lỗi? | qa-test-designer | Chủ văn phòng | Có | Không áp dụng giá trị nào (chính sách xác thực, không đoán) | US-901-AC4; TC-REG-027 đến TC-REG-032 (Draft/Blocked); bước chuẩn bị "mật khẩu hợp lệ" ở mọi TC tạo tài khoản | 2026-12-13 | Mở |
| Q-02 | Email có được trim khoảng trắng đầu/cuối không, và "duy nhất" có phân biệt hoa/thường không? | qa-test-designer | Chủ văn phòng | Không | A-02: trim đầu/cuối rồi mới kiểm; không phân biệt hoa/thường (`QA@x.com` trùng `qa@x.com`) | TC-REG-021, TC-REG-023 | 2026-12-13 | Mở |
| Q-03 | Nội dung thông báo lỗi chính xác khi: thiếu email, email sai định dạng, email quá 100 ký tự, thiếu mật khẩu, ảnh sai định dạng, ảnh quá 2 MB? Chỉ AC2 có câu chữ ("Email đã được sử dụng"). | qa-test-designer | BA | Không | A-03: lỗi hiển thị cạnh trường tương ứng; câu chữ ghi nhận khi BA chốt, trong lúc chờ chỉ kiểm vị trí lỗi và việc không tạo tài khoản | Các TC negative email/ảnh/mật khẩu | 2026-12-13 | Mở |
| Q-04 | "Tối đa 2 MB" là 2.097.152 byte (MiB) hay 2.000.000 byte? | qa-test-designer | BA | Không | A-04: 2.097.152 byte (đúng 2.097.152 chấp nhận, 2.097.153 từ chối) | TC-REG-004 (TC-REG-003 và TC-REG-005 đúng với cả hai cách hiểu) | 2026-12-13 | Mở |
| Q-05 | Kiểm định dạng ảnh theo đuôi hay theo nội dung? File 0 byte đuôi .png và đuôi chữ hoa `.PNG` xử lý thế nào? | qa-test-designer | BA | Không | A-05: kiểm theo nội dung thật; file 0 byte bị từ chối; `.PNG` chấp nhận | TC-REG-008, TC-REG-009, TC-REG-010 | 2026-12-13 | Mở |
| Q-06 | Đặc tả API sau khi tech design duyệt: mã lỗi validation 400 hay 422, mã trùng email 409, gửi ảnh dạng multipart hay base64, URL trang chào mừng, đường dẫn trang đăng ký? | qa-test-designer | dev-manager | Không | A-06: 201 thành công, 409 trùng email, 422 sai validation, multipart; tất cả đang ghi "(giả định)" | TC-REG-034 đến TC-REG-040 và bước kiểm chuyển trang | 2026-12-13 | Mở |
