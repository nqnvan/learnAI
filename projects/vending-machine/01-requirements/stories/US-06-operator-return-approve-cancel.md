# US-06 — Operator Return (RET): Pending → Approve/Cancel, kèm Write Off
- **Ưu tiên**: Must
- **Trạng thái**: **Draft** — chặn bởi Q-10 (ngữ nghĩa Quantity của Operator Return / Write Off). Suy ra từ UI — chờ đối chiếu proposal Q-01.
- **Liên quan**: PRD BR-13, BR-18, BR-19, BR-21; Stock In list (RET-…); quyền P-08 Manage Van Return Receipts; US-05, US-10, US-11, US-17; O-03, O-09

## Story
Là **quản lý kho**, tôi muốn **duyệt hoặc hủy phiếu hàng operator trả về từ máy/xe, tách phần hàng hỏng thành Write Off** để **chỉ hàng còn bán được mới quay lại tồn kho và phần hỏng được ghi nhận hủy**.

## Acceptance Criteria
- **AC-06-01** [Quan sát]: Given chọn Type = Operator Return trên form Stock In (hoặc phiếu RET đến từ app — US-17) When Submit hợp lệ Then tạo phiếu số `RET-yyyyMMdd-nnnn` với Status `Pending`, hiển thị trong danh sách Stock In có nút Approve / Cancel.
- **AC-06-02** [Giả định A-16]: Given phiếu RET `Pending` When xem Warehouse Stock và Stock History của item Then tồn kho chưa thay đổi (chưa có dòng nào có hiệu lực).
- **AC-06-03** [Chờ Q-10]: Given phiếu RET `Pending` gồm item I, số lượng trả về R, Write Off W When người có quyền Manage Van Return Receipts bấm Approve và xác nhận Then Status → `Completed`; Warehouse Stock của I thay đổi đúng **[giá trị kỳ vọng chờ Q-10: R − W hay R]**; Stock History có dòng Operator Return và dòng Write Off với Quantity **[chờ Q-10]**; batch được tạo/cộng vào **[chờ Q-10: batch mới theo số RET hay trả về batch gốc]**.
- **AC-06-04** [Quan sát + Giả định A-16]: Given phiếu RET `Pending` When bấm Cancel và xác nhận Then Status → `Cancelled`; tồn kho không đổi; nút Approve/Cancel biến mất.
- **AC-06-05** [Giả định A-24]: Given phiếu RET `Completed` hoặc `Cancelled` When mở danh sách/chi tiết hoặc gọi API approve/cancel Then không có hành động; API trả lỗi trạng thái không hợp lệ; tồn không đổi.
- **AC-06-06** [Giả định A-30]: Given hai người cùng bấm Approve một phiếu RET When gần như đồng thời Then chỉ một lần có hiệu lực; tồn kho không bị cộng hai lần.
- **AC-06-07** [Chờ Q-10]: Given W > R hoặc W âm When Submit phiếu RET Then báo lỗi (nếu W là phần của R) — quy tắc chờ Q-10.
- **AC-06-08** [Chờ Q-21 ở US-13]: Given người dùng không có quyền Manage Van Return Receipts When xem phiếu RET Pending Then không thấy Approve/Cancel; gọi API bị từ chối.
- **AC-06-09** [Chờ Q-10]: Given dữ liệu coca 1 / merchant-demo-2 (O-03) When QA tính lại tồn từ Stock History theo công thức chốt ở Q-10 Then kết quả bằng Warehouse Stock (274); nếu không bằng → bug High.
- **AC-06-10** [Giả định A-12]: Given phiếu RET có Expiry Date When Approve Then batch trả về mang hạn dùng đó (hoặc hạn dùng của batch gốc — chờ Q-10).

## Quy tắc nghiệp vụ
- BR-18, BR-19 (quan sát Pending/Approve/Cancel).
- BR-13, BR-21 — ngữ nghĩa số lượng RET/Write Off và dòng ledger: **chờ Q-10**.

## Dữ liệu / trường thông tin
| Trường | Kiểu | Bắt buộc | Ràng buộc |
|---|---|---|---|
| Merchant, Type (= Operator Return), Date, Time, Description | như US-02 | | |
| Operator / người trả hàng | lookup user | Chờ Q-10/Q-14 | Chưa quan sát trên form |
| Item | lookup | Có | Item của merchant |
| Returned Quantity (R) | integer | Có | > 0 (chờ Q-10) |
| Write Off Quantity (W) | integer | Không | 0 ≤ W ≤ R? (chờ Q-10) |
| Expiry Date | date | Chờ Q-10 | |

## Yêu cầu phi chức năng
- Toàn vẹn: Approve nguyên tử, idempotent (A-30).
- Bảo mật / phân quyền: P-08; tự duyệt phiếu của mình chờ Q-23.

## Giả định (chờ xác nhận Q-xx)
- (A-16) RET Pending không tác động tồn; tác động khi Approve — chờ Q-16
- (A-24) Completed/Cancelled bất biến — chờ Q-24
- (A-30) Approve idempotent — chờ Q-30

## Câu hỏi mở
- **Q-10 — Chặn: Có** (công thức tồn của RET/Write Off; nguyên nhân lệch 31 ở O-03)
- Q-15, Q-16, Q-24, Q-30 — Chặn: Không
- Q-02 (RET đến từ app/van) — Chặn: Có cho US-17; không chặn phần web của story này
- Q-21, Q-23 — Chặn: Có (thuộc US-13)

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Draft — chờ Q-10) | ba |
