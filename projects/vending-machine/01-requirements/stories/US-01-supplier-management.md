# US-01 — Quản lý Supplier (danh sách, tạo, sửa, trạng thái)
- **Ưu tiên**: Should
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD mục 3, 4, BR-27; màn `/CMS/inventory/suppliers`; quyền P-04 View Supplier, P-05 Create Supplier; US-02 (chọn Supplier trên phiếu); US-13 (quyền)

## Story
Là **người quản lý kho của merchant**, tôi muốn **xem, tạo, sửa và ngừng sử dụng nhà cung cấp** để **ghi nhận nguồn hàng chính xác trên phiếu nhập Purchase In**.

## Acceptance Criteria
- **AC-01-01** [Quan sát]: Given người dùng có quyền View Supplier When mở menu Inventory → Suppliers Then hiển thị danh sách supplier có phân trang, tìm kiếm theo tên.
- **AC-01-02** [Giả định A-26]: Given đang ở danh sách When lọc theo Merchant Group / Merchant / Status Then chỉ hiển thị supplier khớp điều kiện; không có kết quả → hiển thị trạng thái rỗng ("No data").
- **AC-01-03** [Giả định A-26]: Given người dùng có quyền Create Supplier When nhập Name hợp lệ (kèm các trường tùy chọn) và Save Then supplier được tạo ở trạng thái Active, xuất hiện trong danh sách và trong dropdown Supplier của form Stock In cho đúng merchant.
- **AC-01-04** [Giả định A-26]: Given form tạo/sửa When để trống Name hoặc chỉ nhập khoảng trắng Then không lưu, báo lỗi bắt buộc tại trường Name.
- **AC-01-05** [Giả định A-26]: Given đã có supplier "ABC" trong merchant X When tạo/sửa supplier khác tên "abc " trong merchant X Then báo lỗi trùng tên; cùng tên ở merchant Y thì cho phép.
- **AC-01-06** [Giả định A-26]: Given Name > 100 ký tự, Email sai định dạng, hoặc Phone chứa ký tự ngoài `0-9 + - ( ) khoảng trắng` When Save Then báo lỗi tại trường tương ứng, không lưu.
- **AC-01-07** [Giả định A-26]: Given supplier tồn tại When sửa thông tin và Save Then thay đổi hiển thị trong danh sách; các phiếu Stock In cũ vẫn hiển thị supplier (theo tên hiện hành).
- **AC-01-08** [Giả định A-26]: Given supplier Active When chuyển Inactive Then supplier không còn trong dropdown Supplier của phiếu Stock In mới, nhưng phiếu cũ và Stock History vẫn hiển thị tên supplier; bộ lọc Supplier ở danh sách Stock In vẫn chọn được.
- **AC-01-09** [Giả định A-26]: Given supplier đã được dùng trên phiếu When thử xóa (nếu UI có nút Delete) Then hệ thống chặn xóa và gợi ý chuyển Inactive.
- **AC-01-10** [Quan sát + chờ Q-21 ở US-13]: Given người dùng không có quyền Create Supplier When mở danh sách Then không thấy nút tạo mới; gọi URL/API tạo trực tiếp bị từ chối. (Quyền dùng cho Sửa/Đổi trạng thái xác định ở US-13.)

## Quy tắc nghiệp vụ
- BR-27 (PRD). Supplier là tùy chọn trên phiếu Stock In (mặc định None) [Quan sát].

## Dữ liệu / trường thông tin
| Trường | Kiểu | Bắt buộc | Ràng buộc |
|---|---|---|---|
| Merchant | lookup | Có (A-26) | Merchant có Inventory Support |
| Name | text | Có | trim, 1–100 ký tự, duy nhất trong merchant (không phân biệt hoa thường) (A-26) |
| Contact Name | text | Không | ≤ 100 (A-26) |
| Phone | text | Không | ≤ 20, ký tự `0-9 + - ( )` và khoảng trắng (A-26) |
| Email | text | Không | định dạng email, ≤ 255 (A-26) |
| Address | text | Không | ≤ 255 (A-26) |
| Status | enum | Có | Active (mặc định) / Inactive (A-26) |

## Yêu cầu phi chức năng
- Hiệu năng: danh sách ≤ 3 s với ≤ 1.000 supplier (A-30).
- Bảo mật / phân quyền: P-04/P-05; phạm vi dữ liệu theo vai trò (US-14).

## Giả định (chờ xác nhận Q-xx)
- (A-26) Trường dữ liệu, trạng thái Active/Inactive, tên duy nhất theo merchant, chặn xóa supplier đã dùng — chờ Q-26. Màn Supplier chưa được khám phá chi tiết; AC-01-02..09 cần QA xác nhận UI thực tế trước khi viết bước.

## Câu hỏi mở
- Q-26 — Chặn: Không
- Q-21 (quyền Edit Supplier — O-19) — Chặn: Có, nhưng chỉ chặn US-13; story này không khẳng định quyền nào bảo vệ Sửa.
- Q-01 (proposal, PM) — Chặn kết luận "đạt proposal" ở báo cáo cuối; không chặn viết/chạy TC (A-01)

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
