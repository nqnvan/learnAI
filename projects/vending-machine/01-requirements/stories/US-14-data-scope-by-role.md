# US-14 — Phạm vi dữ liệu kho theo vai trò admin / group / merchant
- **Ưu tiên**: Must
- **Trạng thái**: **Draft** — chặn bởi Q-22 (phạm vi dữ liệu theo vai trò). Suy ra từ UI — chờ đối chiếu proposal Q-01.
- **Liên quan**: PRD BR-29; I-06, I-07; mọi màn kho; O-10

## Story
Là **người dùng thuộc một merchant hoặc một merchant group**, tôi muốn **chỉ thấy và thao tác dữ liệu kho trong phạm vi của mình** để **dữ liệu tồn kho, giá nhập, nhà cung cấp của merchant khác không bị lộ hoặc bị sửa nhầm**.

## Acceptance Criteria
- **AC-14-01** [Quan sát]: Given tài khoản admin When mở Stock In, Stock Out, Suppliers, Item Management Then thấy dữ liệu mọi merchant; bộ lọc Merchant Group/Merchant liệt kê mọi group/merchant.
- **AC-14-02** [Chờ Q-22]: Given tài khoản vai trò group G When mở các màn kho, dropdown Merchant, bộ lọc Merchant Group Then **[chờ Q-22: chỉ merchant thuộc G]**.
- **AC-14-03** [Chờ Q-22]: Given tài khoản vai trò merchant M When mở các màn kho Then **[chờ Q-22: chỉ dữ liệu M; bộ lọc Merchant/Group bị khóa hoặc ẩn]**.
- **AC-14-04** [Chờ Q-22]: Given user G/M When mở URL chi tiết phiếu, Stock History item, Supplier, hoặc gọi API với id của merchant ngoài phạm vi Then bị từ chối (403/404), không lộ dữ liệu.
- **AC-14-05** [Chờ Q-22]: Given user G/M When tạo phiếu, supplier, type cho merchant ngoài phạm vi qua API Then bị từ chối.
- **AC-14-06** [Chờ Q-22]: Given user G/M When chọn Operator ở Stock Out, item ở Add Item, supplier ở Stock In Then chỉ thấy bản ghi trong phạm vi.
- **AC-14-07** [Chờ Q-22]: Supplier và type tùy biến là theo merchant hay dùng chung trong group — **chờ Q-22/Q-26**.
- **AC-14-08** [Quan sát + O-10]: Given cột Merchant Group ở Item Management When so với cấu hình Merchant Groups Then khớp (O-10: nhiều merchant khác nhau cùng hiển thị "Group A1 - edit" — kiểm tra dữ liệu).

## Quy tắc nghiệp vụ
- BR-29 (chờ Q-22).

## Dữ liệu / trường thông tin
Không có trường mới; áp dụng bộ lọc phạm vi trên mọi truy vấn kho.

## Yêu cầu phi chức năng
- Bảo mật: lọc phạm vi ở server (không chỉ ẩn UI); chống IDOR.

## Giả định (chờ xác nhận Q-xx)
- Không áp dụng giả định — câu hỏi chặn (ủy quyền).

## Câu hỏi mở
- **Q-22 — Chặn: Có**
- Q-26 — Chặn: Không

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Draft — chờ Q-22) | ba |
