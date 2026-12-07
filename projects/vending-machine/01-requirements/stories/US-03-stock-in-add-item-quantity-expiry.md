# US-03 — Stock In: thêm item (Carton/Unit Per Carton/Loose/Total, đơn giá, hạn dùng)
- **Ưu tiên**: Must
- **Trạng thái**: Ready (suy ra từ UI — chờ đối chiếu proposal Q-01)
- **Liên quan**: PRD BR-09, BR-10, BR-11; hộp thoại Add Item của `/CMS/inventory/add`; US-02; US-10; O-14

## Story
Là **nhân viên kho**, tôi muốn **nhập số lượng theo thùng và lẻ cùng hạn dùng cho từng item** để **hệ thống tính đúng tổng số đơn vị và quản lý tồn theo lô/hạn dùng**.

## Acceptance Criteria
- **AC-03-01** [Quan sát]: Given đã chọn Merchant When bấm Add Item Then hộp thoại cho tìm item theo tên/SKU/UPC/EAN, chỉ trả item thuộc merchant đã chọn; hiển thị SKU/UPC/EAN, Item Name, Unit Price, Quantity (Carton), Unit Per Carton, Loose Quantity, Total Quantity, Expiry Date.
- **AC-03-02** [Quan sát + Giả định A-27]: Given Carton = 3, Unit Per Carton = 24, Loose = 5 When nhập xong Then Total Quantity tự hiển thị 77 và không sửa tay được.
- **AC-03-03** [Giả định A-27]: Given Carton = 0, Loose = 10 (Unit Per Carton trống hoặc 0) When thêm Then Total = 10 và được chấp nhận.
- **AC-03-04** [Giả định A-27]: Given Carton > 0 và Unit Per Carton trống/0 When Add Then báo lỗi "Unit Per Carton is required when Quantity (Carton) > 0".
- **AC-03-05** [Giả định A-27]: Given Total = 0 (Carton 0, Loose 0) When Add Then báo lỗi, không thêm dòng.
- **AC-03-06** [Giả định A-27]: Given nhập số âm, số thập phân (1.5), chữ, hoặc > 999.999 vào Carton/Unit Per Carton/Loose When Add Then báo lỗi tại trường, không thêm dòng.
- **AC-03-07** [Giả định A-27]: Given Unit Price When để trống Then dùng giá mặc định của item (nếu có) hoặc 0; nhập âm hoặc > 2 chữ số thập phân → báo lỗi.
- **AC-03-08** [Giả định A-12]: Given Expiry Date để trống When Add và Submit Then batch được tạo không có hạn dùng (hiển thị "-").
- **AC-03-09** [Giả định A-12]: Given Receipt Date = 2026-12-06 When Expiry Date = 2026-12-06 hoặc sớm hơn Then báo lỗi "Expiry date must be after receipt date", không thêm/không Submit (O-14 hiện cho phép — bug nếu A-12 được xác nhận).
- **AC-03-10** [Giả định A-12]: Given Expiry Date = 2026-12-07 When Submit Then batch lưu hạn dùng 2026-12-07.
- **AC-03-11** [Giả định A-27]: Given cùng một item thêm 2 lần với hạn dùng khác nhau When Submit Then tạo 2 batch riêng; thêm 2 lần cùng hạn dùng → hệ thống gộp thành 1 dòng hoặc báo trùng (QA ghi nhận hành vi thực tế — chờ Q-27).
- **AC-03-12** [Quan sát]: Given đã thêm item When sửa hoặc xóa dòng trước khi Submit Then bảng cập nhật đúng; xóa hết dòng → Submit báo "Please add at least 1 item to submit.".
- **AC-03-13** [Quan sát + BR-11]: Given phiếu Completed với dòng Total = 77 When xem Warehouse Stock của item Then xuất hiện batch mới (Batch No. = số phiếu) Rem = 77, Exp = hạn dùng đã nhập.
- **AC-03-14** [Giả định A-27]: Given item thuộc merchant khác (qua API) When Submit Then bị từ chối.

## Quy tắc nghiệp vụ
- BR-09 Total = Carton × Unit Per Carton + Loose; BR-10 hạn dùng; BR-11 tạo batch.

## Dữ liệu / trường thông tin
| Trường | Kiểu | Bắt buộc | Ràng buộc |
|---|---|---|---|
| Item | lookup | Có | Item thuộc merchant của phiếu |
| Unit Price | decimal | Không (A-27) | ≥ 0, tối đa 2 chữ số thập phân |
| Quantity (Carton) | integer | Không | 0–999.999 |
| Unit Per Carton | integer | Có nếu Carton > 0 | 1–999.999 |
| Loose Quantity | integer | Không | 0–999.999 |
| Total Quantity | integer | Tự tính | > 0; = Carton × UPC + Loose |
| Expiry Date | date | Không (A-12) | > Receipt Date |

## Yêu cầu phi chức năng
- Hiệu năng: tìm item trả kết quả ≤ 1 s với ≤ 1.000 item/merchant (A-30).
- Bảo mật / phân quyền: như US-02.

## Giả định (chờ xác nhận Q-xx)
- (A-12) Expiry tùy chọn; nếu có phải > Receipt Date — chờ Q-12
- (A-27) Ràng buộc số, đơn giá, công thức Total, item lặp — chờ Q-27

## Câu hỏi mở
- Q-12, Q-27 — Chặn: Không

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Ready, dựng ngược từ UI) | ba |
