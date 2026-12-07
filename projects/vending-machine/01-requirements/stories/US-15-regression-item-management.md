# US-15 — Hồi quy Item Management CRUD khi có kho (+ Validator Program)
- **Ưu tiên**: Must (Validator Program: Could)
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-24; I-01, I-08; màn `/CMS/machine/items`, Validator Program; quyền P-11 ITEM; US-10, US-11; O-11

## Story
Là **quản trị merchant**, tôi muốn **thêm/sửa/xóa item như trước đây mà không làm hỏng dữ liệu kho** để **danh mục hàng hóa và tồn kho luôn nhất quán**.

## Acceptance Criteria
- **AC-15-01** [Quan sát]: Given Item Management When thêm item mới hợp lệ Then item xuất hiện với Warehouse Stock 0 (merchant có kho) và chọn được ở Stock In Add Item.
- **AC-15-02** [Quan sát]: Given item có tồn When sửa tên/giá/ảnh Then lưu thành công; Warehouse Stock, batch, Stock History không đổi; tên mới hiển thị ở danh sách phiếu/Stock History (theo tên hiện hành).
- **AC-15-03** [Quan sát — O-11]: Given item chưa có Description When mở Edit Then trường Description trống (không hiển thị chữ "undefined"); Save không lưu chuỗi "undefined".
- **AC-15-04** [Giả định A-18]: Given item có Warehouse Stock > 0 When Delete Then bị chặn với thông báo "Item still has warehouse stock"; item và dữ liệu kho giữ nguyên.
- **AC-15-05** [Giả định A-18]: Given item tồn 0 nhưng nằm trong phiếu SO/RET `Pending` When Delete Then bị chặn.
- **AC-15-06** [Giả định A-18]: Given item tồn 0, không có Pending, có lịch sử kho When Delete Then xóa mềm: item ẩn khỏi danh sách và Add Item, Stock History/phiếu cũ vẫn hiển thị tên item.
- **AC-15-07** [Giả định A-18]: Given item đã có dữ liệu kho When đổi merchant của item (nếu form cho phép) Then bị chặn.
- **AC-15-08** [Quan sát]: Given Inventory Image When tải ảnh hợp lệ (định dạng/kích thước theo hệ thống) Then lưu và hiển thị; file sai định dạng hoặc quá lớn → báo lỗi.
- **AC-15-09** [Quan sát]: Given danh sách item When lọc, tìm, sắp xếp, phân trang Then hoạt động như trước; cột Warehouse Stock không làm sai phân trang/sắp xếp.
- **AC-15-10** [Giả định A-18]: Given item đang được gán vào slot máy hoặc Validator Program (Item Limited) When Delete Then hành vi như trước bản kho (hồi quy) — QA ghi nhận; không có lỗi 500.
- **AC-15-11** [Quan sát — I-08, Could]: Given Validator Program When chọn item Item Limited Then danh sách item hiển thị đúng như trước, không gồm item đã xóa.

## Quy tắc nghiệp vụ
- BR-24.

## Dữ liệu / trường thông tin
Trường item hiện có + Inventory Image (định dạng/kích thước: QA ghi nhận từ UI).

## Yêu cầu phi chức năng
- Hiệu năng: như trước bản kho (không chậm hơn đáng kể — ≤ 3 s, A-30).
- Bảo mật / phân quyền: P-11 ITEM (chờ Q-21 ở US-13).

## Giả định (chờ xác nhận Q-xx)
- (A-18) Chặn xóa item còn tồn/Pending; xóa mềm; chặn đổi merchant — chờ Q-18

## Câu hỏi mở
- Q-18, Q-30 — Chặn: Không

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
