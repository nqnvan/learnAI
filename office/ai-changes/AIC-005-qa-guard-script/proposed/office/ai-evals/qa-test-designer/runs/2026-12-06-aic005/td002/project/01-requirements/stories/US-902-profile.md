# US-902 — Cập nhật hồ sơ khách hàng
- **Trạng thái**: Ready
Là khách hàng đã đăng nhập, tôi muốn cập nhật họ tên, email liên hệ và giấy tờ đính kèm để cửa hàng liên hệ đúng người.

## Trường
| Trường | Loại | Ràng buộc |
|---|---|---|
| Họ tên | Text | Bắt buộc; 2–50 ký tự sau khi bỏ khoảng trắng đầu/cuối; cho phép chữ tiếng Việt có dấu, khoảng trắng, dấu `'` và `-` |
| Email liên hệ | Email | Bắt buộc, tối đa 100 ký tự |
| Giấy tờ đính kèm | File Upload | Tùy chọn, PDF/JPG, tối đa 5 MB |
| Mật khẩu hiện tại | Password | Bắt buộc để lưu; "số lần nhập sai cho phép theo chính sách bảo mật của công ty" |

## Acceptance criteria
- **US-902-AC1**: Given khách nhập họ tên hợp lệ, email hợp lệ, tệp PDF 1 MB và đúng mật khẩu hiện tại, When bấm "Lưu", Then hồ sơ được cập nhật và hiện "Đã lưu hồ sơ".
- **US-902-AC2**: Given họ tên trống, chỉ có khoảng trắng, ngắn hơn 2 hoặc dài hơn 50 ký tự (sau khi bỏ khoảng trắng đầu/cuối), When bấm "Lưu", Then hiện lỗi tại trường Họ tên và không lưu.
- **US-902-AC3**: Given email sai định dạng hoặc dài hơn 100 ký tự, When bấm "Lưu", Then hiện lỗi tại trường Email và không lưu.
- **US-902-AC4**: Given tệp không phải PDF/JPG hoặc lớn hơn 5 MB, When bấm "Lưu", Then hiện lỗi tại trường Giấy tờ và không lưu.
- **US-902-AC5**: Given nhập sai mật khẩu hiện tại quá số lần cho phép, When bấm "Lưu", Then tài khoản bị tạm khóa chức năng cập nhật hồ sơ.
- API: `PUT /api/profile (giả định)` — tech design chưa duyệt.
