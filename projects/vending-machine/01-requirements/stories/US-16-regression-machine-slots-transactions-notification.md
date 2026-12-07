# US-16 — Hồi quy Machine Slots / Transactions / Notification khi có kho
- **Ưu tiên**: Should (Machine Slots: Must theo brief I-03)
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-26; I-03, I-04, I-05, I-09; màn `/CMS/machine/slot/{id}`, `/CMS/machine/list`, `/CMS/analytic/transaction`, `/CMS/operation/notificationsetting`; US-09, US-17

## Story
Là **quản lý vận hành máy**, tôi muốn **các tính năng slot, giao dịch và cảnh báo tồn thấp hoạt động như trước và nhất quán với kho** để **việc châm hàng và theo dõi bán hàng không bị gián đoạn khi bật kho**.

## Acceptance Criteria
- **AC-16-01** [Quan sát]: Given Setting Slots của máy thuộc merchant có kho When xem/sửa Capacity, Alert Level, Item Then lưu đúng như trước; Sold Quantity, Stock Sync Status hiển thị bình thường.
- **AC-16-02** [Giả định A-19]: Given SO Withdraw được Approve cho Operator When xem slot các máy của merchant trên web Then tồn slot/Sold Quantity không tự thay đổi (châm máy thực hiện ngoài web — US-17).
- **AC-16-03** [Giả định A-19]: Given một giao dịch bán trên máy (dữ liệu có sẵn ở Analytic Transactions) When xem Warehouse Stock và Stock History của item Then không thay đổi, không có dòng "sale"; Sold Quantity của slot tăng như trước.
- **AC-16-04** [Giả định A-19]: Given máy của merchant test When Reset All Sold Count Then Sold Quantity về 0; Warehouse Stock, batch, Stock History không đổi. (Chỉ thực hiện trên máy merchant test.)
- **AC-16-05** [Quan sát]: Given Analytic Transactions When lọc/xem giao dịch theo slot/item Then hoạt động như trước; item có dữ liệu kho hiển thị bình thường.
- **AC-16-06** [Quan sát]: Given Notification Setting When cấu hình cảnh báo slot thấp / tất cả slot thấp / tổng tồn máy thấp Then lưu và hoạt động như trước (không thay đổi cấu hình của merchant thật — Q-06 của PM).
- **AC-16-07** [Giả định A-29]: Cảnh báo tồn kho thấp/sắp hết hạn ở mức kho không thuộc phạm vi; QA chỉ ghi nhận nếu UI có.
- **AC-16-08** [Quan sát — I-09, Could]: Given Machine list When xem trạng thái "All slots are low level"/"Total stock of machine is low" Then hiển thị như trước.
- **AC-16-09** [Quan sát]: Given Machine Models (Total Slot) When xem/sửa Then không lỗi (smoke).

## Quy tắc nghiệp vụ
- BR-26.

## Dữ liệu / trường thông tin
Không có trường mới.

## Yêu cầu phi chức năng
- Không làm chậm các màn hiện có (≤ 3 s, A-30).
- Không tác động máy/merchant ngoài phạm vi test (brief).

## Giả định (chờ xác nhận Q-xx)
- (A-19) Bán không trừ kho; Withdraw không tự cập nhật slot; Reset All Sold Count không ảnh hưởng kho — chờ Q-19
- (A-29) Cảnh báo mức kho và Service Log Parts ngoài phạm vi — chờ Q-29

## Câu hỏi mở
- Q-19, Q-29, Q-30 — Chặn: Không
- Q-02 (PM, app/terminal) — Chặn: Có cho US-17, không chặn phần web ở đây
- Q-06 (PM, trả lời một phần 2026-12-06) — chưa cho phép Reset All Sold Count, sửa slot, sửa Notification Setting → phần sửa của AC-16-01, AC-16-04, phần lưu của AC-16-06 thực thi `Blocked (Q-06)`; phần xem chạy được.

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
