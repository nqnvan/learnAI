# TC-REG-015 — File văn bản đổi đuôi thành .png bị từ chối (đổi đuôi giả)
- **Story/AC**: US-901-AC3
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg15@example.com` chưa có tài khoản.
## Dữ liệu test
- Email `qa.reg15@example.com`; mật khẩu placeholder `Qa#Pass-Reg01`; F-FAKE `fake-image.png` (nội dung văn bản `not an image`, 12 byte, `04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu placeholder, chọn `fake-image.png`, bấm "Đăng ký" | Có lỗi tại trường ảnh vì nội dung/MIME không phải PNG/JPG (câu chữ Chờ Q-02); không có tài khoản `qa.reg15@example.com`; không chuyển trang |
| 2 | Kiểm kho lưu file | Không có file `fake-image.png` được lưu |

## Ghi chú
Dữ liệu là văn bản vô hại, không phải mã thực thi.
