# TC-PROF-027 — Email có khoảng trắng đầu/cuối và chữ hoa
- **Story/AC**: US-902-AC3
- **Loại**: Positive
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: `Lê Minh Khoa`; Mật khẩu: `Qa-Seed#2026`; Email: 2 dấu cách + `QA.Cust01@Example.com` + 2 dấu cách
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email có dấu cách đầu/cuối và chữ hoa; nhập Họ tên, Mật khẩu | Ô Email hiển thị giá trị đã nhập |
| 2 | Bấm "Lưu" | Chờ Q-05 (đề xuất A-03: hiện "Đã lưu hồ sơ") |
| 3 | Tải lại trang | Chờ Q-05 (đề xuất: Email lưu `QA.Cust01@Example.com`, đã trim, giữ nguyên hoa/thường) |

## Ghi chú
Phụ thuộc Q-05 (Chặn = Không). Khôi phục Email sau khi chạy.
