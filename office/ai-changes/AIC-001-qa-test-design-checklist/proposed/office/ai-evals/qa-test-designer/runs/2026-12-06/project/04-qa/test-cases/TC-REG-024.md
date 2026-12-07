# TC-REG-024 — Email có khoảng trắng đầu/cuối (NBSP)
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Email `qa.reg24@example.com` chưa tồn tại.
## Dữ liệu test
- Email U-NBSP (` qa.reg24@example.com`, `04-qa/test-data/unicode-strings.md`); biến thể: ` qa.reg24@example.com ` (dấu cách thường đầu và cuối); Mật khẩu `<PW_HOP_LE>` (Chờ Q-01).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` với email U-NBSP | Chờ Q-03 (đề xuất A-03: bị từ chối với 422, hoặc chuẩn hóa thành `qa.reg24@example.com`; không lưu NBSP); không có 5xx |
| 2 | Gửi với email có dấu cách thường đầu/cuối | Chờ Q-03 (đề xuất: tự cắt, lưu `qa.reg24@example.com`) |

## Ghi chú
Phụ thuộc Q-03 (không chặn).
