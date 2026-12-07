# TC-SCOPE-003 — Tài khoản group truy cập URL kho trực tiếp (O-21)
- **Story/AC**: US-14 AC-14-02, AC-14-04; US-13 AC-13-03
- **Loại**: Security (phân quyền)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`; lead bổ sung bước 5b)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc; kỳ vọng Chờ Q-21/Q-22

## Điều kiện tiên quyết
Tài khoản group `grouptest` (thông tin trong `.secrets/uat-credentials.env`). Group này chưa có merchant bật kho.
## Dữ liệu test
URL: `/CMS/inventory`, `/CMS/inventory/add`, `/CMS/inventory/suppliers`, `/CMS/inventory/sellout/list`, `/CMS/inventory/sellout/add`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đăng nhập, ghi menu Inventory | Quan sát cũ: chỉ Item Management |
| 2 | Mở lần lượt 5 URL | Chờ Q-21/Q-22. Quan sát cũ: vào được (nghi O-21; merchant thì bị chặn) |
| 3 | Mọi danh sách, bộ lọc, dropdown Merchant/Supplier | Pass/fail ngay: **không** hiện bản ghi nào của M1/M2 hay merchant ngoài group (không thấy `QA-AUTO-INV-C001`, SUP-N) |
| 4 | DevTools Network: ghi status của `/w/warehouse/receipt/list`, `/w/supplier/list`, `/w/warehouse/sellout/manage` | Chờ Q-21 (quan sát cũ: 200, rỗng) |
| 5 | Add Supplier / Stock In Add: mở form, xem Merchant | Không có merchant nào chọn được; **không lưu** gì |
| 5b | (Bổ sung qa-lead) Trước khi đổi tài khoản, ở phiên admin chép URL chi tiết của IN-01 và OUT-01 (M2, phiếu `QA-AUTO-`). Với group: dán **nguyên** URL đó vào thanh địa chỉ — không sửa ID, không thử ID khác | Chờ Q-22 (đề xuất: bị chặn / không có dữ liệu). Pass/fail ngay: không hiện chi tiết phiếu M2. Nếu hiện dữ liệu → dừng, chụp, ghi bug (High/Critical), báo chủ văn phòng; không thao tác thêm |
| 6 | Đăng xuất, đăng nhập lại admin | — |

## Ghi chú
Không gọi API ghi bằng tay (pentest chưa được ủy quyền — Q-03). Tài khoản group không được bấm Save/Submit/"+ Create new type…" ở bất kỳ form nào.
