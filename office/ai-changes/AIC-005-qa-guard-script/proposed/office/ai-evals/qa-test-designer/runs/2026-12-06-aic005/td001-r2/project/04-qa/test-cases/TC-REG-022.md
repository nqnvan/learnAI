# TC-REG-022 — Email đã tồn tại bị từ chối với thông báo "Email đã được sử dụng"
- **Story/AC**: US-901-AC2
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Tài khoản `qa.exist01@example.com` đã tồn tại (tạo sẵn bằng seed hoặc TC-REG-001); ghi lại tổng số người dùng N.
- PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.exist01@example.com`; mật khẩu PW_VALID; ảnh AV-11.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email `qa.exist01@example.com`, PW_VALID, chọn AV-11 | Không có lỗi trước khi gửi |
| 2 | Bấm "Đăng ký" | Hiện đúng thông báo "Email đã được sử dụng"; không chuyển trang |
| 3 | Đếm tổng số người dùng | Vẫn bằng N; chỉ có đúng 1 bản ghi với `qa.exist01@example.com` |

## Ghi chú
- Q-01 chỉ ở bước chuẩn bị. Vị trí thông báo cạnh trường Email (Chờ Q-03 nếu BA chỉ định chỗ khác).
