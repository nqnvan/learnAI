# US-12 — Merchant: bật/tắt Inventory Support
- **Ưu tiên**: Must
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-01, BR-25; màn `/CMS/merchant/list`, `/CMS/merchant/add`, Edit Merchant; API `merchant/lookup?warehouseSupportOnly=1` (giả định); I-02; US-02, US-07, US-10

## Story
Là **quản trị hệ thống**, tôi muốn **bật hoặc tắt tính năng kho cho từng merchant** để **chỉ merchant đã đăng ký dịch vụ kho mới dùng được Stock In/Out**.

## Acceptance Criteria
- **AC-12-01** [Quan sát]: Given Merchant List When xem Then có cột/toggle Inventory Support cho mỗi merchant phản ánh trạng thái hiện tại.
- **AC-12-02** [Giả định A-17]: Given form Add Merchant When tạo merchant mới Then Inventory Support mặc định Tắt (hoặc theo lựa chọn trên form nếu có); merchant tạo xong với cờ đúng như đã chọn.
- **AC-12-03** [Quan sát]: Given merchant M đang tắt When bật Inventory Support và lưu Then M xuất hiện trong dropdown Merchant ở Stock In Add và Stock Out Add; Item Management của M hiển thị Warehouse Stock.
- **AC-12-04** [Quan sát]: Given merchant M đang tắt When mở dropdown Merchant ở Stock In/Out Then không có M.
- **AC-12-05** [Giả định A-17]: Given M bật, có phiếu `Pending` (RET hoặc SO) When tắt Inventory Support Then bị chặn với thông báo "Merchant has pending stock receipts", cờ giữ nguyên.
- **AC-12-06** [Giả định A-17]: Given M bật, không có Pending nhưng còn tồn > 0 When tắt Then hiện hộp thoại xác nhận nêu tổng tồn; xác nhận → cờ tắt; hủy → cờ giữ nguyên.
- **AC-12-07** [Giả định A-17]: Given M vừa tắt (còn dữ liệu kho) When xem danh sách Stock In/Out với bộ lọc Merchant = M Then phiếu cũ vẫn xem được (chỉ đọc) hoặc bị ẩn — QA ghi nhận; không tạo được phiếu mới cho M kể cả gọi API trực tiếp.
- **AC-12-08** [Giả định A-17]: Given M tắt rồi bật lại When xem Item Management Then Warehouse Stock, batch, Stock History cũ còn nguyên, không bị nhân đôi hay mất.
- **AC-12-09** [Chờ Q-21 ở US-13]: Quyền nào được bật/tắt Inventory Support (admin / group) — kiểm ở US-13.
- **AC-12-10** [Giả định A-17]: Given người dùng mở sẵn form Stock In với M, trong lúc đó M bị tắt When Submit Then server từ chối, báo merchant không hỗ trợ kho.

## Quy tắc nghiệp vụ
- BR-01, BR-25.

## Dữ liệu / trường thông tin
| Trường | Kiểu | Bắt buộc | Ràng buộc |
|---|---|---|---|
| Inventory Support | boolean | Có | Mặc định false (A-17) |

## Yêu cầu phi chức năng
- Bảo mật / phân quyền: chỉ vai trò được phép (chờ Q-21); kiểm tra cờ ở server cho mọi API kho.

## Giả định (chờ xác nhận Q-xx)
- (A-17) Mặc định tắt; chặn khi có Pending; xác nhận khi còn tồn; dữ liệu giữ nguyên; chặn tạo phiếu khi tắt — chờ Q-17

## Câu hỏi mở
- Q-17 — Chặn: Không
- Q-21 — Chặn: Có (chỉ AC-12-09, thuộc US-13)
- Q-06 (PM, trả lời một phần 2026-12-06) — **chưa cho phép bật/tắt Inventory Support trên UAT**: AC-12-02, AC-12-03, AC-12-05..AC-12-08, AC-12-10 viết TC được nhưng thực thi ghi `Blocked (Q-06)`; AC-12-01, AC-12-04 chạy được (chỉ đọc).

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
