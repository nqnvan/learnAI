# TC-REG-005 — Email 101 ký tự (max+1) bị từ chối
- **Story/AC**: US-901-AC1
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-05 (101 ký tự): chữ `l` lặp 64 lần + `@` + chữ `d` lặp 24 lần + `.example.com` (`04-qa/test-data/email-strings.md`)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập EM-05 vào Email, nhập mật khẩu hợp lệ (Chờ Q-01) | Ô Email hiển thị giá trị (hoặc bị chặn gõ ở ký tự thứ 100 nếu UI giới hạn) |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường Email; ở lại trang đăng ký; DB không có user với EM-05 |

## Ghi chú
- `POST /api/users (giả định)` gửi trực tiếp email 101 ký tự → mã 4xx, không 5xx (mã cụ thể Chờ Q-04).
