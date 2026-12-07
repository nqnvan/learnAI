# US-05 — Stock In: danh sách, bộ lọc, chi tiết
- **Ưu tiên**: Must
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-22, BR-23; màn `/CMS/inventory`; quyền P-01 View Warehouse Receipt; O-04, O-06, O-18

## Story
Là **quản lý kho**, tôi muốn **tìm và xem các phiếu nhập/trả hàng theo nhiều tiêu chí** để **kiểm soát hàng vào kho và xử lý phiếu đang chờ duyệt**.

## Acceptance Criteria
- **AC-05-01** [Quan sát]: Given có quyền View Warehouse Receipt When mở Stock In Then danh sách hiển thị cột Batch No., Receipt Date, Merchant, Merchant Group, Supplier, Performed By, Type, Items (tên + số lượng + hạn dùng), Status, Action; phân trang 20 dòng/trang; hiển thị tổng số phiếu.
- **AC-05-02** [Quan sát]: Given danh sách When lọc theo từng tiêu chí Batch/Invoice No., Merchant Group, Merchant, Type, Status, Receipt Date From/To, Item, Supplier, Operator Then chỉ hiển thị phiếu khớp; kết hợp nhiều tiêu chí là phép AND; xóa bộ lọc trả về danh sách đầy đủ.
- **AC-05-03** [Giả định A-25]: Given Receipt Date From > To When lọc Then báo lỗi khoảng ngày (hoặc không cho chọn); From = To trả phiếu trong ngày đó (bao gồm cả 2 đầu mút).
- **AC-05-04** [Quan sát]: Given lọc Status When chọn Pending / Completed / Cancelled Then chỉ trả phiếu đúng trạng thái; phiếu Pending có nút Approve / Cancel, phiếu khác không có.
- **AC-05-05** [Quan sát]: Given phiếu SI-… và RET-… When xem danh sách Then cả hai cùng xuất hiện ở Stock In, Type tương ứng Purchase In/tùy biến/Operator Return.
- **AC-05-06** [Quan sát + Giả định A-25]: Given phiếu nhập 103 đã xuất 44 When xem danh sách Then cột Items hiển thị Remaining 59 (hành vi hiện tại); màn chi tiết hiển thị cả Received 103 và Remaining 59.
- **AC-05-07** [Quan sát]: Given batch đã xuất hết When xem danh sách Then hiển thị 0 pcs và Status vẫn `Completed` (O-04).
- **AC-05-08** [Giả định A-25]: Given danh sách When mặc định Then sắp xếp theo Receipt Date + Time giảm dần; giờ hiển thị trên danh sách trùng giờ của cùng phiếu trong Stock History (O-06).
- **AC-05-09** [Giả định A-25]: Given bấm vào số phiếu When mở chi tiết Then hiển thị đầy đủ thông tin phiếu, từng dòng item (SKU, tên, Unit Price, Carton, Unit Per Carton, Loose, Total/Received, Remaining, Expiry), người tạo, thời điểm tạo, người và thời điểm Approve/Cancel (nếu có).
- **AC-05-10** [Giả định A-25]: Given không có phiếu khớp bộ lọc When tìm Then hiển thị trạng thái rỗng, không lỗi.
- **AC-05-11** [Chờ Q-22 ở US-14]: Phạm vi phiếu hiển thị theo vai trò group/merchant được kiểm ở US-14.
- **AC-05-12** [Giả định A-25]: Given chuyển trang / đổi số dòng mỗi trang When đang lọc Then giữ nguyên bộ lọc; tổng số bản ghi đúng với bộ lọc.

## Quy tắc nghiệp vụ
- BR-22, BR-23 (PRD).

## Dữ liệu / trường thông tin
| Trường lọc | Kiểu | Ghi chú |
|---|---|---|
| Batch/Invoice No. | text | Tìm chứa (contains), không phân biệt hoa thường (A-25) |
| Merchant Group, Merchant | lookup | Theo phạm vi người dùng |
| Type | lookup | Type IN (hệ thống + tùy biến) |
| Status | enum | Pending, Completed, Cancelled |
| Receipt Date From/To | date | Bao gồm 2 đầu mút |
| Item, Supplier, Operator | lookup | — |

## Yêu cầu phi chức năng
- Hiệu năng: trang đầu ≤ 3 s với ≤ 1.000 phiếu/merchant (A-30).
- Bảo mật / phân quyền: P-01; mở URL chi tiết phiếu của merchant ngoài phạm vi bị chặn (US-14).

## Giả định (chờ xác nhận Q-xx)
- (A-25) Received + Remaining ở chi tiết; sắp xếp; định dạng ngày giờ thống nhất; khoảng ngày bao gồm đầu mút — chờ Q-25

## Câu hỏi mở
- Q-25 — Chặn: Không

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
