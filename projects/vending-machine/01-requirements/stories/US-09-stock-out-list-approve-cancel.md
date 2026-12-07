# US-09 — Stock Out: danh sách, chi tiết, Approve/Cancel
- **Ưu tiên**: Must
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-18, BR-19, BR-20, BR-21; màn `/CMS/inventory/sellout/list`; quyền P-06 Can view Sell Out list, P-09 Approve Sell-Out Receipts; US-07, US-08, US-10, US-11; O-09, O-18

## Story
Là **quản lý kho**, tôi muốn **xem các phiếu xuất và duyệt hoặc hủy phiếu đang chờ** để **chỉ những lần xuất hàng đã được kiểm soát mới làm giảm tồn kho**.

## Acceptance Criteria
- **AC-09-01** [Quan sát]: Given có quyền Can view Sell Out list When mở Stock Out Then danh sách phiếu SO-… có phân trang (mặc định 10/trang — O-18), cột ngày, merchant, type, operator, items, status, action.
- **AC-09-02** [Giả định A-25]: Given danh sách When lọc theo số phiếu, Merchant Group, Merchant, Type, Status, khoảng ngày, Item, Operator Then trả đúng kết quả (AND); không có kết quả → trạng thái rỗng.
- **AC-09-03** [Giả định A-25]: Given mở chi tiết SO When xem Then thấy từng item với phân bổ batch (Batch No., Exp, Qty), Operator, Performed By, thời điểm tạo, người/thời điểm Approve hoặc Cancel.
- **AC-09-04** [Quan sát + Giả định A-16]: Given SO `Pending` Withdraw 20 từ batch B (Rem 59) When người có quyền Approve Sell-Out Receipts bấm Approve và xác nhận Then Status → `Completed`; Rem của B = 39; Warehouse Stock của item giảm 20; Stock History thêm dòng Withdraw −20 (hoặc 20 — dấu chờ Q-25) với Receipt # = số SO, Collected By = Operator.
- **AC-09-05** [Quan sát + Giả định A-16]: Given SO `Pending` When bấm Cancel và xác nhận Then Status → `Cancelled`; Remaining/Warehouse Stock không đổi; phần giữ chỗ được giải phóng; Stock History không có dòng hiệu lực cho phiếu này.
- **AC-09-06** [Quan sát]: Given SO Write Off `Pending` When Approve Then tồn giảm đúng số Write Off, Stock History ghi Type = Write Off.
- **AC-09-07** [Quan sát]: Given SO với type OUT tùy biến When Approve Then tồn giảm, Stock History ghi tên type tùy biến.
- **AC-09-08** [Giả định A-16, A-30]: Given tại thời điểm Approve, Rem của batch nhỏ hơn số phân bổ (dữ liệu thay đổi ngoài dự kiến) When Approve Then báo lỗi, phiếu giữ `Pending`, không batch nào bị trừ (nguyên tử).
- **AC-09-09** [Giả định A-30]: Given hai người cùng Approve một SO (hoặc bấm 2 lần) When gần như đồng thời Then chỉ trừ tồn một lần.
- **AC-09-10** [Giả định A-24]: Given SO `Completed` hoặc `Cancelled` When xem/gọi API approve/cancel Then không có nút; API trả lỗi trạng thái không hợp lệ.
- **AC-09-11** [Giả định A-24]: Given cần đảo ngược một SO Completed sai When người dùng muốn sửa Then thực hiện bằng phiếu Stock In type tùy biến (không có chức năng sửa/hủy phiếu Completed).
- **AC-09-12** [Chờ Q-21 ở US-13]: Given người dùng không có quyền Approve Sell-Out Receipts When xem SO Pending Then không thấy Approve/Cancel; gọi API bị từ chối.
- **AC-09-13** [Chờ Q-23 ở US-13]: Người tạo phiếu tự Approve phiếu của mình — kỳ vọng xác định ở US-13.

## Quy tắc nghiệp vụ
- BR-18, BR-19, BR-20, BR-21 (PRD).

## Dữ liệu / trường thông tin
| Trường | Kiểu | Ghi chú |
|---|---|---|
| Status | enum | Pending → Completed / Cancelled |
| approvedBy / approvedAt, cancelledBy / cancelledAt | user / datetime | A-15 |

## Yêu cầu phi chức năng
- Hiệu năng: Approve ≤ 3 s (A-30).
- Toàn vẹn: Approve nguyên tử, idempotent; khóa/kiểm tra phiên bản batch (A-30).
- Bảo mật / phân quyền: P-06, P-09.

## Giả định (chờ xác nhận Q-xx)
- (A-15) Lưu người/thời điểm duyệt — chờ Q-15
- (A-16) Trừ tồn khi Approve, Cancel giải phóng giữ chỗ — chờ Q-16
- (A-24) Completed/Cancelled bất biến — chờ Q-24
- (A-25) Bộ lọc, dấu Quantity trong Stock History — chờ Q-25
- (A-30) Đồng thời — chờ Q-30

## Câu hỏi mở
- Q-15, Q-16, Q-24, Q-25, Q-30 — Chặn: Không
- Q-21, Q-23 — Chặn: Có, chỉ chặn AC-09-12/13 thuộc US-13 (story này không khẳng định giá trị theo vai trò)

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
