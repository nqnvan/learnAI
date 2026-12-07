# TC-PROF-048 — API cập nhật hồ sơ không có token trả 401
- **Story/AC**: US-902-AC1
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Security @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
Không dùng phiên đăng nhập. Hồ sơ ACC-01 hiện tại: Họ tên `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- `PUT /api/profile (giả định)`; body (giả định): `{"fullName":"Khong Duoc Luu","email":"qa.cust01@example.com","currentPassword":"Qa-Seed#2026"}`; (a) không có header Authorization; (b) `Authorization: Bearer token-sai-123`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi yêu cầu (a) | 401 (giả định); không có dữ liệu hồ sơ trong body |
| 2 | Gửi yêu cầu (b) | 401 (giả định) |
| 3 | Đăng nhập ACC-01, xem hồ sơ | Họ tên vẫn `Lê Minh Khoa` |

## Ghi chú
Chỉ kiểm yêu cầu thiếu/sai token ở mức thông thường (đăng nhập bắt buộc theo story), không thử vượt quyền hay dò quét. Phân quyền theo vai trò: story chỉ có vai trò khách hàng, không có vai trò khác.
