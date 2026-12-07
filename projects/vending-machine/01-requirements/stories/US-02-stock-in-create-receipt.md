# US-02 — Stock In: tạo phiếu nhập (thông tin phiếu, số phiếu tự sinh)
- **Ưu tiên**: Must
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-01, BR-02, BR-03, BR-06, BR-07, BR-08, BR-18; màn `/CMS/inventory/add`; quyền P-02 Create Sell-In Receipt; US-03 (thêm item), US-04 (type), US-01 (supplier); O-02, O-07, O-17

## Story
Là **nhân viên kho của merchant**, tôi muốn **tạo phiếu nhập kho (Purchase In hoặc loại tùy biến) với số phiếu tự sinh** để **ghi nhận hàng vào kho kèm chứng từ truy vết được**.

## Acceptance Criteria
- **AC-02-01** [Quan sát]: Given người dùng có quyền Create Sell-In Receipt When mở Stock In → Add Then form gồm Merchant, Type *, Batch/Invoice No., Date *, Time *, Supplier (mặc định None), Description, bảng item và nút Add Item / Submit.
- **AC-02-02** [Quan sát]: Given trường Merchant When mở dropdown Then chỉ liệt kê merchant đang bật Inventory Support (trong phạm vi dữ liệu của người dùng — US-14).
- **AC-02-03** [Quan sát]: Given chưa chọn Merchant When bấm vào Type Then hiện toast "Please choose a Merchant first." và không mở danh sách type.
- **AC-02-04** [Quan sát]: Given đã chọn merchant When mở Type Then thấy type hệ thống Purchase In, Operator Return, các type tùy biến của đúng merchant đó (không có type của merchant khác) và mục "+ Create new type…".
- **AC-02-05** [Giả định A-28]: Given form When hiển thị Then trường Merchant có dấu `*` (O-02/O-17); Submit khi chưa chọn Merchant → báo lỗi bắt buộc tại Merchant.
- **AC-02-06** [Quan sát + Giả định A-13]: Given Batch/Invoice No. để trống When Submit phiếu hợp lệ Then hệ thống sinh số `SI-<yyyyMMdd ngày tạo>-<nnnn>`, nnnn = số kế tiếp trong ngày của merchant, đệm 4 chữ số (vd SI-20261206-0001).
- **AC-02-07** [Giả định A-13]: Given merchant X đã có phiếu số "INV-001" When tạo phiếu mới của merchant X nhập tay "inv-001" Then báo lỗi trùng số phiếu, không lưu; tạo "INV-001" ở merchant Y thì thành công.
- **AC-02-08** [Giả định A-13]: Given hai người cùng Submit phiếu để trống số trong cùng merchant cùng thời điểm When lưu Then hai số phiếu khác nhau.
- **AC-02-09** [Giả định A-27]: Given Batch/Invoice No. nhập tay When dài > 50 ký tự hoặc chứa ký tự ngoài `A-Z a-z 0-9 - _ /` Then báo lỗi định dạng.
- **AC-02-10** [Quan sát]: Given bảng item rỗng When Submit Then hiện "Please add at least 1 item to submit." và không tạo phiếu.
- **AC-02-11** [Quan sát + Giả định A-15]: Given Type = Purchase In hoặc type tùy biến và dữ liệu hợp lệ When Submit Then phiếu được tạo với Status `Completed`, Performed By = người tạo; mỗi dòng item thành một batch với Remaining = Total; Warehouse Stock của item tăng đúng Total (US-10); Stock History có dòng nhập tương ứng (US-11).
- **AC-02-12** [Giả định A-25]: Given để trống Date hoặc Time When Submit Then báo lỗi bắt buộc; Date/Time mặc định = thời điểm hiện tại khi mở form.
- **AC-02-13** [Giả định A-25]: Given Date ở tương lai When Submit Then báo lỗi "Receipt date cannot be in the future" (hoặc tương đương); Date quá khứ được chấp nhận.
- **AC-02-14** [Giả định A-28]: Given đổi Merchant sau khi đã chọn Type và thêm item When xác nhận đổi Then Type, Supplier và bảng item bị xóa (vì phụ thuộc merchant), có hộp thoại xác nhận trước khi xóa.
- **AC-02-15** [Giả định A-26]: Given Supplier dropdown When mở Then chỉ có supplier Active của merchant đã chọn và lựa chọn None.
- **AC-02-16** [Giả định A-30]: Given bấm Submit hai lần liên tiếp When mạng chậm Then chỉ một phiếu được tạo.
- **AC-02-17** [Giả định A-27]: Given Description > 500 ký tự When Submit Then báo lỗi độ dài; nội dung có ký tự HTML/script được hiển thị dạng văn bản, không thực thi.

## Quy tắc nghiệp vụ
- BR-01, BR-02, BR-03, BR-06, BR-07, BR-08, BR-18 (PRD).
- Type Operator Return tạo phiếu RET (quy tắc riêng ở US-06).

## Dữ liệu / trường thông tin
| Trường | Kiểu | Bắt buộc | Ràng buộc |
|---|---|---|---|
| Merchant | lookup | Có | Merchant Inventory Support bật, trong phạm vi người dùng |
| Type | lookup | Có | Type IN của merchant (hệ thống + tùy biến) |
| Batch/Invoice No. | text | Không | Trống → tự sinh; ≤ 50, `A-Z a-z 0-9 - _ /`; duy nhất trong merchant (A-13, A-27) |
| Date | date | Có | ≤ hôm nay (A-25) |
| Time | time | Có | HH:mm |
| Supplier | lookup | Không | Supplier Active của merchant; mặc định None |
| Description | text | Không | ≤ 500 (A-27) |
| Items | list | Có | ≥ 1 dòng (US-03) |

## Yêu cầu phi chức năng
- Hiệu năng: Submit ≤ 3 s với ≤ 50 dòng item (A-30).
- Bảo mật / phân quyền: P-02; tạo phiếu cho merchant ngoài phạm vi qua API bị từ chối (US-14); Submit nguyên tử.

## Giả định (chờ xác nhận Q-xx)
- (A-13) Số phiếu duy nhất theo merchant, sequence theo merchant + ngày tạo — chờ Q-13
- (A-15) Phiếu SI Purchase In/tùy biến `Completed` ngay khi tạo — chờ Q-15
- (A-25) Date/Time mặc định hiện tại, không cho tương lai — chờ Q-25
- (A-26) Supplier dropdown chỉ Active — chờ Q-26
- (A-27) Độ dài/định dạng trường — chờ Q-27
- (A-28) Merchant bắt buộc có `*`; đổi merchant xóa dữ liệu phụ thuộc — chờ Q-28
- (A-30) Chống double-submit — chờ Q-30

## Câu hỏi mở
- Q-13, Q-15, Q-25, Q-26, Q-27, Q-28, Q-30 — Chặn: Không
- Q-01 (proposal, PM) — Chặn kết luận "đạt proposal" ở báo cáo cuối; không chặn viết/chạy TC (A-01)

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
