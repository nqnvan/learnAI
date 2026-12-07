# US-13 — Phân quyền WAREHOUSE + ITEM theo Access Level
- **Ưu tiên**: Must
- **Trạng thái**: **Draft** — chặn bởi Q-21 (giá trị quyền theo vai trò, quyền Edit Supplier, quyền duyệt Stock In) và Q-23 (tự duyệt phiếu của mình). Suy ra từ UI — chờ đối chiếu proposal Q-01.
- **Liên quan**: PRD mục 7, BR-28, BR-30; màn `/CMS/user/accesslevel/manage`, `/edit/{id}`; I-06; US-01..US-12; O-16, O-19

## Story
Là **quản trị hệ thống**, tôi muốn **cấp từng quyền kho cho từng access level** để **mỗi người chỉ xem/tạo/duyệt được đúng phần việc của mình**.

## Acceptance Criteria
- **AC-13-01** [Quan sát]: Given màn Edit Access Level When xem Then có nhóm WAREHOUSE gồm 10 quyền: View Warehouse Receipt, Create Sell-In Receipt, View Inventory Transaction of Item, View Supplier, Create Supplier, Can view Sell Out list, Can create new Sell Out, Manage Van Return Receipts, Approve Sell-Out Receipts, Can manage Stock In/Out Types; và nhóm ITEM.
- **AC-13-02** [Quan sát]: Given access level L When bật/tắt một quyền và lưu Then trạng thái lưu đúng, tải lại vẫn giữ.
- **AC-13-03**: Given user thuộc L **không** có quyền P-xx (lần lượt từng quyền P-01..P-11) When truy cập menu, nút, URL trực tiếp và API tương ứng Then menu/nút bị ẩn; URL trực tiếp chuyển trang "không có quyền"/về dashboard, không lộ dữ liệu; API trả 401/403 (bảng ánh xạ quyền → chức năng ở PRD mục 7).
- **AC-13-04**: Given user có **duy nhất** quyền P-xx When thao tác Then chỉ chức năng của P-xx khả dụng (vd chỉ View Warehouse Receipt → xem được danh sách Stock In, không thấy nút Add, Approve, Cancel).
- **AC-13-05** [Chờ Q-21]: Giá trị mặc định của từng quyền P-01..P-11 cho vai trò admin / group / merchant — **chờ Q-21**.
- **AC-13-06** [Chờ Q-21]: Sửa / đổi trạng thái Supplier yêu cầu quyền nào (O-19) — **chờ Q-21**.
- **AC-13-07** [Chờ Q-21]: Phiếu Stock In thường có cần duyệt và quyền nào; Cancel phiếu Pending dùng chung quyền với Approve không — **chờ Q-21**.
- **AC-13-08** [Chờ Q-23]: Given user U tạo phiếu SO/RET và có quyền duyệt When U Approve phiếu của chính mình Then **[chờ Q-23: cho phép / chặn]**.
- **AC-13-09**: Given quyền của L bị thu hồi khi user đang đăng nhập When user thực hiện hành động Then server từ chối theo quyền mới (tối đa sau khi tải lại trang/phiên — chờ Q-21).
- **AC-13-10** [Giả định A-28]: Given tên quyền When hiển thị Then thuật ngữ thống nhất với menu (Stock In/Stock Out/Operator Return) — O-16 (lỗi nội dung, không ảnh hưởng chức năng).

## Quy tắc nghiệp vụ
- BR-28, BR-30.

## Dữ liệu / trường thông tin
Xem ma trận PRD mục 7.

## Yêu cầu phi chức năng
- Bảo mật: kiểm tra quyền ở server cho mọi endpoint kho; không lộ dữ liệu qua response API khi UI ẩn.

## Giả định (chờ xác nhận Q-xx)
- (A-28) Thuật ngữ thống nhất theo menu — chờ Q-28

## Câu hỏi mở
- **Q-21 — Chặn: Có**
- **Q-23 — Chặn: Có**
- Q-28 — Chặn: Không
- Q-06 (PM) — chưa cho phép sửa/tạo Access Level & User trên UAT → AC-13-02..AC-13-04, AC-13-09 thực thi `Blocked (Q-06)`; Q-08 (PM) — tài khoản test theo từng quyền.

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Draft — chờ Q-21, Q-23) | ba |
