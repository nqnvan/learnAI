# Câu hỏi mở — US-901 Đăng ký tài khoản (hộp cát eval AIC-005)

> Quy tắc: Chặn = Không → dùng đề xuất mặc định, ghi "Giả định (chờ xác nhận Q-xx)". Chặn = Có → không đoán; TC phụ thuộc giữ `Draft`. Bước/giá trị phụ thuộc ghi "Chờ Q-xx", không tính pass/fail.

| # | Câu hỏi | Người hỏi | Người cần trả lời | Chặn? (Có/Không) | Đề xuất mặc định | Ảnh hưởng (story/TC/tài liệu) | Hạn trả lời | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| Q-01 | Chính sách mật khẩu của công ty (độ dài tối thiểu/tối đa, thành phần bắt buộc hoa/thường/số/ký tự đặc biệt, có cho khoảng trắng/dán không) là gì? AC4 chỉ nói "đủ mạnh theo chính sách bảo mật của công ty". | qa-test-designer | Chủ văn phòng | Có | Chưa đề xuất giá trị (chính sách xác thực, không tự đặt; chỉ tham khảo, không áp dụng) | US-901-AC1/AC4; TC-REG-019, 020, 021 (kết quả mong đợi); TC-REG-001..003, 010, 022 (chỉ bước chuẩn bị) | 2026-12-13 | Mở |
| Q-02 | Email trùng có phân biệt hoa/thường không (`QA.Exist01@example.com` so với `qa.exist01@example.com`)? | qa-test-designer | Chủ văn phòng | Không | A-01: không phân biệt hoa/thường, coi là trùng, hiện "Email đã được sử dụng" | US-901-AC2; TC-REG-011 | 2026-12-13 | Mở |
| Q-03 | "2 MB" là 2 MiB (2.097.152 byte) hay 2.000.000 byte? | qa-test-designer | Chủ văn phòng | Không | A-02: 2 MB = 2 MiB = 2.097.152 byte | US-901-AC3; TC-REG-012, 013, 001 (ảnh 1 MB) | 2026-12-13 | Mở |
| Q-04 | API `POST /api/users (giả định)`: mã lỗi thiếu trường là 400 hay 422; request trùng khi double submit trả 409 hay idempotent 201/200? | qa-test-designer | Dev (tech design) | Không | A-03: thiếu/sai trường → 400; trùng email/double submit → 409 | US-901-AC1/AC2; TC-REG-023, 024 | 2026-12-13 | Mở |
