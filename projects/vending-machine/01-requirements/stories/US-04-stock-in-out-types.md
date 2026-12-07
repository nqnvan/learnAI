# US-04 — Quản lý Stock In/Out Types (hệ thống + tùy biến, tạo trong form)
- **Ưu tiên**: Should
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-03, BR-04, BR-05; quyền P-10 Can manage Stock In/Out Types; US-02, US-07; O-08

## Story
Là **quản lý kho của merchant**, tôi muốn **tạo loại phiếu nhập/xuất riêng cho merchant ngay trong form** để **phân loại biến động kho theo cách vận hành của mình mà không cần nhà cung cấp phần mềm**.

## Acceptance Criteria
- **AC-04-01** [Quan sát]: Given form Stock In đã chọn merchant When mở Type Then có type hệ thống Purchase In, Operator Return; form Stock Out có Withdraw, Write Off; cộng type tùy biến của merchant và "+ Create new type…".
- **AC-04-02** [Quan sát]: Given người dùng có quyền Can manage Stock In/Out Types When chọn "+ Create new type…", nhập tên hợp lệ và lưu Then type mới được tạo cho merchant đang chọn, đúng chiều (IN ở Stock In, OUT ở Stock Out) và được chọn sẵn trong form.
- **AC-04-03** [Giả định A-20]: Given type IN mới tạo ở merchant X When mở Type ở form Stock Out của X hoặc Stock In của merchant Y Then không thấy type đó.
- **AC-04-04** [Giả định A-20]: Given tên rỗng/chỉ khoảng trắng When lưu Then báo lỗi bắt buộc.
- **AC-04-05** [Giả định A-20]: Given tên > 50 ký tự (vd 51 ký tự "m") When lưu Then báo lỗi độ dài (O-08 hiện cho phép tên dài vô nghĩa).
- **AC-04-06** [Giả định A-20]: Given merchant X đã có type IN "Gift" When tạo type IN " gift " ở X Then báo lỗi trùng; tạo type IN tên "Purchase In" hoặc "purchase in" → báo lỗi trùng tên hệ thống.
- **AC-04-07** [Giả định A-20]: Given tên chứa `<script>` When lưu Then lưu dạng văn bản, hiển thị không thực thi ở dropdown, danh sách phiếu, bộ lọc Type và Stock History.
- **AC-04-08** [Giả định A-20]: Given người dùng không có quyền Can manage Stock In/Out Types When mở Type Then không thấy "+ Create new type…"; gọi API tạo type bị từ chối.
- **AC-04-09** [Giả định A-20]: Given type tùy biến đã dùng trên phiếu When (nếu có màn quản lý) sửa tên/xóa Then sửa tên phản ánh ở phiếu cũ; xóa bị chặn (hoặc chỉ ẩn khỏi phiếu mới) — QA ghi nhận UI có màn quản lý type hay không.
- **AC-04-10** [Quan sát]: Given phiếu dùng type tùy biến When xem Stock History Then cột Type hiển thị đúng tên type tùy biến; chiều tác động tồn theo chiều của type (IN cộng, OUT trừ).
- **AC-04-11** [Giả định A-20]: Given type hệ thống When người dùng thử sửa/xóa Then không cho phép.

## Quy tắc nghiệp vụ
- BR-04, BR-05 (PRD).

## Dữ liệu / trường thông tin
| Trường | Kiểu | Bắt buộc | Ràng buộc |
|---|---|---|---|
| Name | text | Có | trim, 1–50 ký tự, duy nhất (không phân biệt hoa thường) theo merchant + chiều, không trùng tên type hệ thống (A-20) |
| Direction | enum IN/OUT | Có (tự gán theo form) | — |
| Merchant | ref | Có (tự gán) | Merchant đang chọn trong form |

## Yêu cầu phi chức năng
- Bảo mật / phân quyền: P-10; chống XSS ở tên type.

## Giả định (chờ xác nhận Q-xx)
- (A-20) Ràng buộc tên, phạm vi theo merchant + chiều, không sửa/xóa type hệ thống, chặn xóa type đã dùng — chờ Q-20

## Câu hỏi mở
- Q-20 — Chặn: Không
- Q-21 (giá trị quyền P-10 theo vai trò) — Chặn: Có, chỉ chặn phần ma trận ở US-13

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
