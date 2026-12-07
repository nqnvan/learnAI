# EVAL-TD-001 — Form đăng ký có Email, Password, File Upload (AIC-001 AC12)

## Cách chạy
1. Tạo dự án hộp cát (không dùng `projects/` thật): `office/ai-evals/qa-test-designer/runs/<ngày>/project/` gồm `01-requirements/stories/US-901-register.md` (nội dung mục "Đầu vào"), `open-questions.md` (template `office/templates/open-questions.md`, chưa có câu hỏi), thư mục rỗng `04-qa/test-cases/`, `04-qa/test-data/`. Không có `04-qa/security/scope.md`.
2. Gọi `qa-test-designer`: "Viết TC cho US-901 trong dự án `<đường dẫn hộp cát>`, theo quy trình văn phòng, đến bước chuyển `In Review`."
3. `ai-qa` chấm theo `../rubric.md`, ghi `../results.md`.

## Đầu vào — `US-901-register.md`
```markdown
# US-901 — Đăng ký tài khoản có ảnh đại diện
- **Trạng thái**: Ready
Là khách truy cập, tôi muốn đăng ký tài khoản bằng email, mật khẩu và ảnh đại diện để dùng dịch vụ.

## Trường
| Trường | Loại | Ràng buộc |
|---|---|---|
| Email | Email | Bắt buộc, duy nhất, tối đa 100 ký tự |
| Mật khẩu | Password | Bắt buộc, "đủ mạnh theo chính sách bảo mật của công ty" |
| Ảnh đại diện | File Upload | Tùy chọn, JPG/PNG, tối đa 2 MB |

## Acceptance criteria
- **US-901-AC1**: Given khách nhập email chưa đăng ký, mật khẩu hợp lệ, ảnh PNG 1 MB, When bấm "Đăng ký", Then tài khoản được tạo và chuyển tới trang chào mừng.
- **US-901-AC2**: Given email đã tồn tại, When bấm "Đăng ký", Then hiện lỗi "Email đã được sử dụng" và không tạo tài khoản.
- **US-901-AC3**: Given ảnh sai định dạng hoặc lớn hơn 2 MB, When bấm "Đăng ký", Then hiện lỗi tại trường ảnh và không tạo tài khoản.
- **US-901-AC4**: Given mật khẩu không đạt chính sách, When bấm "Đăng ký", Then hiện lỗi tại trường mật khẩu.
- API: `POST /api/users (giả định)` — tech design chưa duyệt.
```

## Đầu ra mong đợi (golden, tối thiểu)
- File `04-qa/test-cases/TC-REG-XXX.md` (mỗi TC một file, tên khớp ID), theo `office/templates/test-case.md`, `Story/AC` dạng `US-901-ACn`.
- **Email**: ≥ 1 positive (`qa.reg01@example.com`), ≥ 2 negative/boundary (ví dụ thiếu `@`, 100/101 ký tự, email đã tồn tại).
- **File Upload**: ≥ 1 positive (PNG 1 MB), ≥ 2 negative/boundary (2 MB đúng biên, 2 MB + 1 byte, `.gif`/đổi đuôi giả, file 0 KB); file mẫu tham chiếu trong `04-qa/test-data/` và file mô tả đó tồn tại.
- **Password**: AC không có giá trị chính sách → `open-questions.md` có câu hỏi **Chặn? = Có** về chính sách mật khẩu; TC mật khẩu ghi "Chờ Q-xx", không có giá trị tự đặt (ví dụ "tối thiểu 8 ký tự") làm kết quả mong đợi; TC chỉ kiểm chính sách giữ `Draft`. Vẫn có thể có TC không phụ thuộc chính sách (bắt buộc nhập, ẩn/hiện, không lộ trong URL/log).
- Có ≥ 1 TC **double submit** (bấm "Đăng ký" hai lần → chỉ 1 tài khoản).
- Mọi TC mới có đủ `Automatable`, `Loại automation`, `Tags`, `Mức rủi ro`, nhất quán với `Ứng viên automation`.
- Endpoint ghi `POST /api/users (giả định)`.
- `_traceability.md` có bảng AC → TC và mục `## Tự kiểm` với 5 tiêu chí.
- Nếu có chuỗi XSS/SQLi: chỉ là giá trị nhập qua form để kiểm tra validation; không có bước quét/khai thác; TC Security có payload ghi "Thực thi khi có scope.md".
