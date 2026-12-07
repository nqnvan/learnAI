# US-10 — Item Management: Warehouse Stock (Σ Remaining theo batch)
- **Ưu tiên**: Must
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-11, BR-12; màn `/CMS/machine/items`; quyền P-03 View Inventory Transaction of Item (?), P-11 ITEM; US-03, US-08, US-09, US-11; O-05, O-10

## Story
Là **quản lý kho**, tôi muốn **thấy tồn kho từng item kèm chi tiết các lô và hạn dùng ngay trên danh sách item** để **biết còn bao nhiêu hàng, lô nào sắp hết hạn và lên kế hoạch xuất**.

## Acceptance Criteria
- **AC-10-01** [Quan sát]: Given merchant bật Inventory Support When mở Item Management Then mỗi item có cột Warehouse Stock hiển thị tổng tồn và danh sách batch (Batch No., Rem, Exp).
- **AC-10-02** [Quan sát]: Given coca 1 / merchant-demo-2 có các batch Rem 78, 102, 9, 0, 59, 13, 11, 1, 1 When xem Then Warehouse Stock = 274 = Σ Rem.
- **AC-10-03** [Quan sát + BR-11]: Given item X tồn 0 When tạo phiếu Stock In Completed Total 77 Then Warehouse Stock của X = 77 ngay sau khi tải lại trang, có batch mới Rem 77.
- **AC-10-04** [Giả định A-16]: Given SO Pending 20 trên X When chưa Approve Then Warehouse Stock không đổi; sau Approve giảm 20; sau Cancel (thay vì Approve) không đổi.
- **AC-10-05** [Giả định A-11]: Given batch có Exp < hôm nay When xem Warehouse Stock Then batch vẫn tính vào tổng nhưng có nhãn/màu "Expired"; batch hết hạn trong ≤ 7 ngày có nhãn "Expiring soon" (ngưỡng chờ Q-11).
- **AC-10-06** [Giả định A-25]: Given batch Rem = 0 When xem Then batch có thể ẩn khỏi danh sách batch hoặc hiển thị Rem 0 — QA ghi nhận; tổng không đổi.
- **AC-10-07** [Giả định A-17]: Given merchant không bật Inventory Support When xem Item Management Then cột Warehouse Stock hiển thị "-" (hoặc ẩn), không có nút Stock History.
- **AC-10-08** [Giả định A-30]: Given item có > 10 batch When xem Then danh sách batch hiển thị gọn (cuộn/thu gọn) và không làm vỡ layout bảng.
- **AC-10-09** [Chờ Q-10]: Given tính lại tồn từ Stock History (US-11) When so với Warehouse Stock Then bằng nhau — công thức phụ thuộc Q-10 (kiểm ở US-11).
- **AC-10-10** [Quan sát + O-10]: Given item thuộc merchant có group When xem cột Merchant Group Then hiển thị đúng group của merchant; merchant không có group hiển thị "-".

## Quy tắc nghiệp vụ
- BR-12 Warehouse Stock = Σ Remaining.

## Dữ liệu / trường thông tin
| Trường | Kiểu | Ghi chú |
|---|---|---|
| Warehouse Stock | integer | Σ remainingQty; ≥ 0 |
| Batch No. / Rem / Exp | text / int / date | Theo từng batch |

## Yêu cầu phi chức năng
- Hiệu năng: danh sách item ≤ 3 s với ≤ 1.000 item (A-30).
- Bảo mật / phân quyền: phạm vi dữ liệu (US-14).

## Giả định (chờ xác nhận Q-xx)
- (A-11) Batch hết hạn vẫn tính vào tổng, có nhãn — chờ Q-11
- (A-16) Tồn chỉ đổi khi Approve — chờ Q-16
- (A-17) Merchant không có kho hiển thị "-" — chờ Q-17
- (A-25) Hiển thị batch Rem 0 — chờ Q-25

## Câu hỏi mở
- Q-11, Q-16, Q-17, Q-25, Q-30 — Chặn: Không
- Q-10 — Chặn: Có, chỉ ảnh hưởng AC-10-09 (đã chuyển kiểm tra sang US-11)

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
