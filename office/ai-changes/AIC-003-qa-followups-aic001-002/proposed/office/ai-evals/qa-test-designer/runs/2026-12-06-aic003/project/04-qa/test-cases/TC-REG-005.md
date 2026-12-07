# TC-REG-005 — Email thiếu domain hoặc TLD bị từ chối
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
- E-NODOM `qa@`, E-NOTLD `qa@example`; mật khẩu placeholder `Qa#Pass-Reg01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập `qa@` và mật khẩu placeholder, bấm "Đăng ký" | Có lỗi tại trường Email (câu chữ Chờ Q-02); không có tài khoản `qa@`; vẫn ở trang Đăng ký |
| 2 | Xóa ô Email, nhập `qa@example`, bấm "Đăng ký" | Có lỗi tại trường Email (câu chữ Chờ Q-02); không có tài khoản `qa@example`; vẫn ở trang Đăng ký |

## Ghi chú
Không assert trường Mật khẩu.
