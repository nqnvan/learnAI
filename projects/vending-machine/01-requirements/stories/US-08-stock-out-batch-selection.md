# US-08 — Stock Out: chọn batch, kiểm tra không vượt tồn, hạn dùng (FEFO)
- **Ưu tiên**: Must
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-14, BR-15, BR-16; hộp thoại Add Item / Batch Selection của Stock Out; US-07, US-09, US-10; O-05, O-12, O-13, O-20

## Story
Là **nhân viên kho**, tôi muốn **chọn lô hàng cần xuất với gợi ý theo hạn dùng và bị chặn khi xuất quá tồn** để **xuất hàng còn hạn trước, không xuất hàng hết hạn đi bán và không làm tồn kho âm**.

## Acceptance Criteria
- **AC-08-01** [Quan sát]: Given đã chọn merchant When Add Item và tìm "coca 1" Then trả các item tên chứa chuỗi (có thể gồm coca 2/3/4 — O-20, theo thiết kế); chỉ item của merchant đã chọn.
- **AC-08-02** [Quan sát]: Given chọn item When mở Batch Selection Then liệt kê các batch Remaining > 0 của item với Batch No., Exp, Rem/avail.; hiển thị tổng "avail." của item.
- **AC-08-03** [Giả định A-11]: Given item có batch Exp 2026-12-20, 2026-12-10, không hạn, cùng hạn 2026-12-10 nhập 2 ngày khác nhau When mở Batch Selection Then thứ tự gợi ý: 2026-12-10 (nhập sớm trước) → 2026-12-10 (nhập sau) → 2026-12-20 → không hạn (FEFO). Hiện O-13 không theo thứ tự này.
- **AC-08-04** [Giả định A-11]: Given nhập Required Quantity Q mà không chọn batch tay When hệ thống tự phân bổ Then phân bổ theo thứ tự FEFO ở AC-08-03, dồn hết batch đầu rồi mới sang batch kế.
- **AC-08-05** [Giả định A-11]: Given Type = Withdraw (hoặc OUT tùy biến) và có batch Exp < hôm nay When mở Batch Selection Then batch hết hạn hiển thị nhãn "Expired", không chọn được, không tính vào "avail." để xuất (O-13 hiện cho chọn).
- **AC-08-06** [Giả định A-11]: Given Type = Write Off When mở Batch Selection Then batch hết hạn chọn được và được gợi ý đầu tiên.
- **AC-08-07** [Yêu cầu hiển nhiên; O-12]: Given avail. = 274 When nhập Required Quantity 300 Then báo lỗi ngay "Quantity exceeds available stock (274)" (hoặc tương đương), nút Add bị vô hiệu; nếu UI vẫn cho Add thì Submit phải bị chặn với cùng lỗi. Không phiếu nào được tạo với số vượt tồn.
- **AC-08-08** [Yêu cầu hiển nhiên]: Given batch B có avail. 13 When phân bổ 14 vào B Then báo lỗi tại dòng B.
- **AC-08-09** [Giả định A-27]: Given Required Quantity = 0, âm, thập phân hoặc chữ When Add Then báo lỗi.
- **AC-08-10** [Giả định A-16]: Given SO-1 `Pending` đã giữ 50 từ batch B (Rem 59) When lập SO-2 Then avail. của B = 9; chọn 10 → báo lỗi.
- **AC-08-11** [Giả định A-16]: Given SO-1 bị Cancel When lập SO-2 Then avail. của B trở lại 59.
- **AC-08-12** [Giả định A-27]: Given cùng một item thêm 2 lần trên một phiếu When Add lần 2 Then hệ thống gộp với dòng có sẵn hoặc báo trùng; tổng phân bổ không vượt avail.
- **AC-08-13** [Giả định A-30]: Given trong lúc đang lập phiếu, người khác đã Approve SO làm Remaining của B giảm When Submit Then hệ thống kiểm tra lại tồn phía server và báo lỗi nếu không đủ.
- **AC-08-14** [Quan sát]: Given item không còn batch nào Remaining > 0 When chọn item Then hiển thị avail. 0 và không cho thêm.

## Quy tắc nghiệp vụ
- BR-14 không vượt avail.; BR-15 FEFO; BR-16 hết hạn.

## Dữ liệu / trường thông tin
| Trường | Kiểu | Bắt buộc | Ràng buộc |
|---|---|---|---|
| Item | lookup | Có | Item của merchant, avail. > 0 |
| Required Quantity | integer | Có | 1 ≤ Q ≤ avail. item (A-27) |
| Allocation (Batch, Qty) | list | Có | Σ Qty = Required Quantity; 0 < Qty ≤ avail. batch; batch hết hạn chỉ cho Write Off (A-11) |

## Yêu cầu phi chức năng
- Hiệu năng: mở Batch Selection ≤ 1 s với ≤ 100 batch/item (A-30).
- Toàn vẹn: kiểm tra tồn ở server khi Submit và khi Approve (BR-20).

## Giả định (chờ xác nhận Q-xx)
- (A-11) FEFO; batch hết hạn chỉ cho Write Off — chờ Q-11
- (A-16) Giữ chỗ cho SO Pending — chờ Q-16
- (A-27) Ràng buộc số; gộp dòng trùng — chờ Q-27
- (A-30) Kiểm tra tồn phía server — chờ Q-30

## Câu hỏi mở
- Q-11, Q-16, Q-27, Q-30 — Chặn: Không

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
