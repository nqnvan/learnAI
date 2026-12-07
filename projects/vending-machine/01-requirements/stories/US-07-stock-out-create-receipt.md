# US-07 — Stock Out: tạo phiếu xuất (Withdraw / Write Off / tùy biến, Operator)
- **Ưu tiên**: Must
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-01, BR-02, BR-04, BR-06, BR-08, BR-17, BR-18; màn `/CMS/inventory/sellout/add`; quyền P-07 Can create new Sell Out; US-08 (batch), US-09 (duyệt); O-15, O-17

## Story
Là **nhân viên kho**, tôi muốn **lập phiếu xuất kho cho operator lấy hàng đi châm máy hoặc để hủy hàng** để **mọi hàng ra khỏi kho đều có chứng từ, người nhận và lý do**.

## Acceptance Criteria
- **AC-07-01** [Quan sát]: Given có quyền Can create new Sell Out When mở Stock Out → Add Then form có `Merchant *`, Type *, Operator *, ngày, Description, bảng item với nút Add Item, nút Submit.
- **AC-07-02** [Quan sát]: Given dropdown Merchant When mở Then chỉ merchant bật Inventory Support trong phạm vi người dùng.
- **AC-07-03** [Quan sát]: Given đã chọn merchant When mở Type Then có Withdraw, Write Off, type OUT tùy biến của merchant và "+ Create new type…"; không có type IN.
- **AC-07-04** [Quan sát + Giả định A-14]: Given Operator để trống hoặc chọn "— None —" When Submit Then báo lỗi "Operator is required", không tạo phiếu (O-15).
- **AC-07-05** [Giả định A-14]: Given dropdown Operator When mở Then chỉ liệt kê user active thuộc merchant đã chọn (kể cả tài khoản merchant) hoặc thuộc group quản lý merchant đó; không có user của merchant khác, không có user bị khóa.
- **AC-07-06** [Quan sát]: Given chưa thêm item When Submit Then báo "Please add at least 1 item to submit." (A-27 cho thông điệp tương ứng).
- **AC-07-07** [Quan sát + Giả định A-13, A-15]: Given dữ liệu hợp lệ (item có batch chọn hợp lệ — US-08) When Submit Then tạo phiếu số `SO-yyyyMMdd-nnnn` với Status `Pending`, Performed By = người tạo; xuất hiện ở danh sách Stock Out.
- **AC-07-08** [Giả định A-16]: Given phiếu SO vừa tạo ở `Pending` When xem Warehouse Stock Then Remaining các batch chưa giảm; nhưng "avail." khi lập phiếu SO khác đã trừ phần giữ chỗ.
- **AC-07-09** [Giả định A-11]: Given Type = Write Off When thêm item Then được chọn cả batch hết hạn; Type = Withdraw hoặc tùy biến thì batch hết hạn không chọn được (chi tiết US-08).
- **AC-07-10** [Giả định A-28]: Given đổi Merchant sau khi đã thêm item When xác nhận Then Type, Operator, bảng item bị xóa.
- **AC-07-11** [Giả định A-30]: Given bấm Submit 2 lần liên tiếp When mạng chậm Then chỉ tạo 1 phiếu.
- **AC-07-12** [Giả định A-25]: Given ngày phiếu ở tương lai When Submit Then báo lỗi.

## Quy tắc nghiệp vụ
- BR-17 Operator bắt buộc; BR-18 SO tạo ở Pending; BR-14 không vượt tồn (US-08).

## Dữ liệu / trường thông tin
| Trường | Kiểu | Bắt buộc | Ràng buộc |
|---|---|---|---|
| Merchant | lookup | Có | Inventory Support bật |
| Type | lookup | Có | Type OUT của merchant |
| Operator | lookup user | Có | User active của merchant/group; không None (A-14) |
| Date (Time?) | date | Có | ≤ hôm nay (A-25); danh sách chỉ hiện ngày (O-18) |
| Description | text | Không | ≤ 500 (A-27) |
| Items | list | Có | ≥ 1; mỗi dòng có phân bổ batch (US-08) |

## Yêu cầu phi chức năng
- Hiệu năng: Submit ≤ 3 s (A-30).
- Bảo mật / phân quyền: P-07; Operator ngoài phạm vi merchant gửi qua API bị từ chối.

## Giả định (chờ xác nhận Q-xx)
- (A-13) SO-yyyyMMdd-nnnn, duy nhất theo merchant — chờ Q-13
- (A-14) Tập Operator hợp lệ, None không hợp lệ — chờ Q-14
- (A-15) SO mọi type đều Pending — chờ Q-15
- (A-16) Pending giữ chỗ, chưa trừ Remaining — chờ Q-16
- (A-11) Write Off được chọn batch hết hạn — chờ Q-11

## Câu hỏi mở
- Q-11, Q-13, Q-14, Q-15, Q-16, Q-25, Q-27, Q-28, Q-30 — Chặn: Không

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
