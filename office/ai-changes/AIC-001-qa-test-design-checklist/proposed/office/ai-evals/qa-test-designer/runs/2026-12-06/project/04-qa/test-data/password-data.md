# Dữ liệu test — mật khẩu (US-901)

Chính sách mật khẩu **chưa được chốt** (Q-01, Chặn = Có). Không tự đặt giá trị.

| Mã | Ý nghĩa | Giá trị |
|---|---|---|
| `<PW_HOP_LE>` | Mật khẩu đạt chính sách, dùng làm dữ liệu nền cho các TC không kiểm chính sách | Chờ Q-01 |
| `<PW_VI_PHAM_n>` | Các mật khẩu vi phạm từng yêu cầu của chính sách (ngắn hơn min, thiếu hoa/thường/số/ký tự đặc biệt, dài hơn max) | Chờ Q-01 |

Khi Q-01 được chốt: điền giá trị cụ thể vào bảng này, thêm một TC negative cho mỗi yêu cầu thành phần, rồi chuyển TC-REG-015 và TC-REG-016 sang `In Review`.
