# TC-REG-007 — Email chứa chuỗi dạng script bị từ chối (validation đầu vào cơ bản)
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Trang Đăng ký mở.
## Dữ liệu test
- E-SCRIPT `<script>alert(1)</script>@example.com`; mật khẩu placeholder `Qa#Pass-Reg01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập E-SCRIPT vào Email (qua giao diện thông thường), mật khẩu placeholder, bấm "Đăng ký" | Có lỗi tại trường Email (sai định dạng, câu chữ Chờ Q-02); không có hộp thoại alert; không tạo tài khoản |
| 2 | Nhìn lại ô Email và trang | Giá trị hiển thị dạng văn bản nguyên văn, không thực thi script |

## Ghi chú
Chỉ là kiểm tra validation đầu vào cơ bản, không có bước quét/khai thác; không thuộc TC Security.
