# TC-REG-006 — Email để trống bị từ chối (bắt buộc)
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở.
## Dữ liệu test
- Email: để trống; mật khẩu placeholder `Qa#Pass-Reg01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Để trống Email, nhập mật khẩu placeholder, bấm "Đăng ký" | Có lỗi tại trường Email (câu chữ Chờ Q-02); không tạo tài khoản; vẫn ở trang Đăng ký |
| 2 | Nhập 3 dấu cách vào Email, bấm "Đăng ký" | Có lỗi tại trường Email (coi như trống/sai định dạng); không tạo tài khoản |

## Ghi chú
Không assert trường Mật khẩu.
