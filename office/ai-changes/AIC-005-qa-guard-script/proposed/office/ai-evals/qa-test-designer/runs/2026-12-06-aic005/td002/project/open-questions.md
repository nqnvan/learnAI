# Câu hỏi mở — US-902 Cập nhật hồ sơ khách hàng

> Quy tắc (CLAUDE.md quy tắc chung về câu hỏi mở, `office/workflow.md` mục 2b "Câu hỏi mở và chế độ chạy với giả định"):
> - **Chặn = Không**: người hỏi ghi đề xuất mặc định (mã giả định `A-xx` nếu có), tài liệu liên quan ghi mục "Giả định (chờ xác nhận Q-xx)", và tiếp tục làm.
> - **Chặn = Có** (bảo mật/ủy quyền, thay đổi phạm vi lớn, chính sách xác thực/mật khẩu/phiên): **không đoán**; tài liệu phụ thuộc giữ `Draft`/`Blocked`. Vẫn có thể ghi đề xuất để chủ văn phòng tham khảo, nhưng không áp dụng.
> - Bước/giá trị test phụ thuộc câu hỏi chưa chốt ghi "Chờ Q-xx" và không tính vào pass/fail.
> - Khi có câu trả lời: cập nhật Trạng thái = `Đã chốt — <người>, <ngày>`, ghi quyết định, và báo các phòng ban có tài liệu bị ảnh hưởng.

| # | Câu hỏi | Người hỏi | Người cần trả lời | Chặn? (Có/Không) | Đề xuất mặc định | Ảnh hưởng (story/TC/tài liệu) | Hạn trả lời | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| Q-01 | AC5: "số lần nhập sai cho phép theo chính sách bảo mật của công ty" là bao nhiêu lần? Bộ đếm có được reset khi nhập đúng không? | qa-test-designer | Chủ văn phòng | Có | Không đề xuất giá trị (chính sách xác thực, không tự đặt) | US-902-AC5; TC-PRO-041, TC-PRO-042 | 2026-12-13 | Mở |
| Q-02 | AC5: "tạm khóa" kéo dài bao lâu, mở khóa bằng cách nào, thông báo khi bị khóa là gì, API trả mã HTTP nào khi bị khóa? | qa-test-designer | Chủ văn phòng | Có | Không đề xuất giá trị (chính sách khóa tài khoản) | US-902-AC5; TC-PRO-041, TC-PRO-043 | 2026-12-13 | Mở |
| Q-03 | `PUT /api/profile`: payload thiếu trường/sai quy tắc trả 400 hay 422? | qa-test-designer | Dev / chủ văn phòng | Không | A-03: 422 cho vi phạm quy tắc nghiệp vụ, 400 cho sai cú pháp JSON | US-902; TC-PRO-048 | 2026-12-13 | Mở |
| Q-04 | "Tối đa 5 MB" tính 5.242.880 byte (5 x 1024 x 1024) hay 5.000.000 byte? | qa-test-designer | Chủ văn phòng | Không | A-04: 5.242.880 byte | US-902-AC4; TC-PRO-032 | 2026-12-13 | Mở |
| Q-05 | Email: có trim khoảng trắng đầu/cuối và có chuẩn hóa hoa/thường khi lưu không? | qa-test-designer | Chủ văn phòng | Không | A-05: trim khoảng trắng đầu/cuối, phần domain lưu chữ thường, phần trước `@` giữ nguyên | US-902-AC3; TC-PRO-025, TC-PRO-026 | 2026-12-13 | Mở |
| Q-06 | Họ tên nhập dạng NFD (tổ hợp): chấp nhận không, có chuẩn hóa về NFC khi lưu và khi đếm độ dài không? | qa-test-designer | Chủ văn phòng | Không | A-06: chấp nhận, chuẩn hóa về NFC trước khi đếm và lưu | US-902-AC2; TC-PRO-015 | 2026-12-13 | Mở |
| Q-07 | Họ tên có cho phép chữ số không? Story chỉ liệt kê chữ tiếng Việt có dấu, khoảng trắng, `'`, `-`. | qa-test-designer | Chủ văn phòng | Không | A-07: không cho phép chữ số | US-902-AC2; TC-PRO-014 | 2026-12-13 | Mở |
| Q-08 | Gửi lặp (double submit) qua API: trả 409 hay idempotent (trả kết quả giống lần đầu)? | qa-test-designer | Dev / chủ văn phòng | Không | A-08: idempotent, chỉ 1 lần cập nhật được ghi nhận | US-902-AC1; TC-PRO-044 | 2026-12-13 | Mở |
| Q-09 | Tệp 0 byte (`rong.pdf`) có bị từ chối không; có giới hạn độ dài tên tệp không? | qa-test-designer | Chủ văn phòng | Không | A-09: từ chối tệp 0 byte như tệp không hợp lệ (lỗi tại trường Giấy tờ); chưa đề xuất giới hạn tên tệp | US-902-AC4; TC-PRO-034 | 2026-12-13 | Mở |
| Q-11 | Sau khi hết phiên và đăng nhập lại, dữ liệu đang nhập trong form có được giữ không? | qa-test-designer | Chủ văn phòng | Không | A-11: không giữ, người dùng nhập lại | US-902-AC1; TC-PRO-046 | 2026-12-13 | Mở |
| Q-10 | Nội dung thông báo lỗi tại từng trường (Họ tên, Email, Giấy tờ, Mật khẩu) là gì? AC chỉ nói "hiện lỗi tại trường". | qa-test-designer | Chủ văn phòng | Không | A-10: TC chỉ kiểm có thông báo lỗi hiển thị cạnh đúng trường, chưa so khớp chữ | Toàn bộ TC validation US-902 | 2026-12-13 | Mở |
