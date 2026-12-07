# TC-PRO-046 — Phiên hết hạn giữa chừng rồi bấm "Lưu" không lưu dữ liệu
- **Story/AC**: US-902-AC1
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Một phần
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Security, @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001. Cách làm phiên hết hạn không phụ thuộc chính sách thời gian: xóa cookie/token phiên bằng DevTools (Application, Clear site data) sau khi nhập form.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập đủ dữ liệu hợp lệ vào form | Không có lỗi |
| 2 | Xóa token/cookie phiên trong DevTools (giả lập hết phiên) | Trang chưa đổi |
| 3 | Bấm "Lưu" | Không hiện "Đã lưu hồ sơ"; request trả 401; chuyển sang trang đăng nhập |
| 4 | Đăng nhập lại bằng `qa.user01@example.com` / `Seed#902-ok`, mở hồ sơ | Họ tên vẫn `Le Van Goc` (không lưu khi chưa xác thực); form có giữ lại dữ liệu đã nhập hay không: Chờ Q-11 (AC không nêu, không tính pass/fail) |

## Ghi chú
- Thời gian hết phiên không có trong AC nên không dùng giá trị cụ thể; giả lập bằng xóa token. Q-11 (giữ dữ liệu sau đăng nhập lại) ghi tại `open-questions.md`. `PUT /api/profile (giả định)`.
