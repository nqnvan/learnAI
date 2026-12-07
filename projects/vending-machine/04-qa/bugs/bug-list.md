# Danh sách bug — Warehouse (vending-machine, UAT CMS v1.12.0.153)

- Một file duy nhất theo Q-05. Chủ văn phòng gửi cho STYL; retest khi chủ văn phòng báo đã deploy.
- Cập nhật: 2026-12-06. Mức độ: Critical / High / Medium / Low. Trạng thái: Open / Fixed / Verified / Closed / Chờ xác nhận.
- Căn cứ quyết định chủ văn phòng: Q-10, Q-11, Q-16, Q-23 (xem `open-questions.md`). Dữ liệu tham chiếu: `04-qa/test-data/data-log.md`, kết quả: `04-qa/execution/results.md`.
- Tiêu chí go-live (Q-04): không còn bug mở và mọi tính năng rõ ràng.

## Bug đang mở

| ID | Mức | Tóm tắt | Các bước tái hiện | Kết quả thực tế | Kết quả mong đợi | Căn cứ | Trạng thái |
|---|---|---|---|---|---|---|---|
| BUG-001 | **High** (đã tái hiện 2 lần: merchant-demo-2 và Pulse VM v16) | Phiếu Stock Out **Pending không giữ chỗ** tồn kho (Q-16: phải giữ chỗ) | 1) Batch còn đúng 10 pcs (item ITM-X, merchant-demo-2). 2) Tạo 2 phiếu Withdraw 10 pcs cùng lô, để Pending. 3) Duyệt phiếu 1, rồi phiếu 2 | Cả 2 phiếu tạo được; "avail." trên form không trừ phần Pending; phiếu 2 chỉ bị từ chối lúc Approve ("Insufficient available stock … possible concurrent depletion") | Phiếu Pending giữ chỗ: phiếu 2 không tạo được hoặc "avail." trừ phần đã giữ (Q-16); chưa trừ/cộng Warehouse Stock tới khi Approve | TC-SOUT-027, ST-08 | Open |
| BUG-002 | Medium | **Collected By** trong Stock History khác danh sách Stock Out | Tạo phiếu Withdraw chọn Operator `demo01`, Approve; so danh sách Stock Out với Stock History | Danh sách: `demo01`; Stock History: người tạo phiếu | Hai nơi cùng một người nhận hàng | results.md (TC-STK-003) | Open |
| BUG-003 | Medium | Edit Item hiện Description là chữ "undefined" | Item Management → Edit item chưa có mô tả | Ô Description hiện "undefined" (có thể lưu thành chuỗi này) | Ô trống | Quan sát item cũ; chưa thử Save | Open — cần thử Save |
| BUG-004 | Medium | Role **group** mở được URL màn kho/chi tiết phiếu dù menu ẩn; API trả HTTP 200 kèm `FSP-ErrorCode 2002` | Đăng nhập `grouptest`, mở `/CMS/inventory/sellin/detail/{id}` hoặc `/CMS/inventory/sellout/edit/{id}` của merchant khác | Trang mở, nội dung rỗng; API 200 + lỗi 2002; không lộ dữ liệu | Route guard theo quyền; API trả 403 | TC-SCOPE-003; merchant mở `/sellin/detail/3307` của merchant khác: UI "Failed to load receipt detail", API 200 + 2002 (không lộ dữ liệu) | Open |
| BUG-005 | Medium | Một item **không thêm được hai lần** vào một phiếu nhập | Stock In Add → thêm cùng item hai lần (hai lô hạn khác nhau) | Bị chặn; phải tạo 2 phiếu | Chờ BA xác nhận (Q-27) | IN-02 | Chờ xác nhận |
| BUG-006 | Low–Medium | Hộp thoại **Change Password** hiện lại mỗi lần tải trang sau khi Skip | Đăng nhập, bấm Skip, tải lại bất kỳ trang | Hộp thoại hiện lại, che nút | Skip được ghi nhớ | Quan sát nhiều lần | Open |
| BUG-007 | Low | Form Stock Out luôn mở với 2 dòng nháp lạ (`coca 1`, `coca 2`) khiến Submit âm thầm thất bại (không toast lỗi) | Mở Stock Out → Add | Có sẵn 2 dòng chưa phân lô; Submit không phản hồi | Form trống; nếu thiếu thông tin thì báo lỗi rõ | results.md | Open |
| BUG-008 | Low | Stock History **không có dấu ±** và dùng tên "Write Off" cho hai nghĩa (hủy trong phiếu RET: không đổi tồn; Write Off ở Stock Out: trừ tồn) | Item có RET kèm Write Off → xem Stock History | Cộng trừ theo tên loại không khớp tồn | Cột chiều (+/−) hoặc ghi chú rõ | Q-10 | Open |
| BUG-009 | Low | Hàng trả về (RET) **mất hạn dùng**; lô RET lên đầu danh sách FEFO | Trả hàng có nhập Expiry, xem batch | Batch RET hiện "Exp: —", luôn đứng đầu khi phân lô | Giữ hạn dùng của lô gốc hoặc yêu cầu nhập hạn | Q-10, Q-11 | Open |
| BUG-010 | Low | Số lượng yêu cầu vượt tồn/âm/0/số lẻ không báo lỗi tại ô nhập; chỉ báo khi bấm Add | Stock Out Add → nhập 1000, −1, 0, 2.5 | Không báo lỗi tại ô | Báo lỗi ngay tại ô | TC-SOUT-015 | Open |
| BUG-011 | Low | Trường Merchant (Stock In/Supplier) bắt buộc nhưng không có dấu `*`; thuật ngữ không thống nhất (Sell-In/Stock In; Van Return/Operator Return) | Xem form Stock In, Supplier; URL `/sellin/…` | Thiếu `*`; hai bộ thuật ngữ | Có `*`; một bộ thuật ngữ (Q-28) | O-02, O-16, O-17 | Open |
| BUG-012 | Low | Số phiếu tự sinh theo ngày tạo (không theo Receipt Date); giờ danh sách ≠ giờ Stock History | So sánh Receipt Date nhập tay với số phiếu và giờ trong Stock History | Lệch | Thống nhất theo Q-25 | O-06 | Chờ xác nhận |
| BUG-013 | Low | Lô quá hạn không có nhãn "Expired" khi chọn lô xuất (xuất lô hết hạn được phép theo Q-11) | Stock Out Add → chọn item có lô hết hạn | Không nhãn | Nhãn Expired / sắp hết hạn (đề nghị) | Q-11 | Đề nghị (cải tiến) |
| BUG-014 | Low | `coca 1` (merchant-demo-2) lệch tồn lịch sử: Warehouse Stock 274 so với 256 sau khi loại Write Off của RET | Item Management → coca 1 → Stock History | Lệch 18 đơn vị, không tái hiện trên dữ liệu sạch | Tồn = Σ sổ | O-03 | Chờ STYL giải thích |
| BUG-015 | Medium | Merchant vừa bật Inventory Support **không có sẵn type hệ thống** (Purchase In, Operator Return, Withdraw, Write Off); dropdown Type chỉ có "+ Create new type…" | Bật Inventory Support cho Pulse VM v16 → Stock In Add / Stock Out Add → mở dropdown Type | Chỉ có "+ Create new type…"; người dùng phải tự tạo type tên "Purchase In"/"Withdraw" — type tự tạo hoạt động khác type hệ thống (Operator không có `*` nhưng Submit vẫn khóa khi Operator = None) | Merchant có đủ type mặc định khi bật kho; hoặc tài liệu hướng dẫn rõ | Quan sát 2026-12-06 (merchant 381) | Open — chờ xác nhận thiết kế |
| BUG-016 | Low | Đổi **Operator** sau khi đã thêm item làm **xóa sạch danh sách item** không cảnh báo (đổi Type thì có cảnh báo) | Stock Out Add → thêm item → đổi Operator | Danh sách item bị xóa | Cảnh báo hoặc giữ item | Quan sát | Open |
| BUG-017 | Low | Operator ở Stock Out type tự tạo không có `*` nhưng chọn "— None —" thì nút Submit bị khóa | Stock Out Add (type Withdraw tự tạo) → Operator = None | Submit khóa, không có thông báo | Thống nhất bắt buộc/tùy chọn (Q-14) | Quan sát | Chờ Q-14 |
| BUG-018 | Low–Medium | Tắt Inventory Support khi **còn tồn (7 pcs)**: không cảnh báo; sau khi tắt, role group vẫn mở được màn Stock Out nhưng danh sách trống | Merchant 381 có tồn → tắt toggle → Apply → mở `/CMS/inventory/sellout/list` | Chỉ hỏi "Do you want to change to unsupported…"; dữ liệu bị ẩn, không cảnh báo | Cảnh báo tồn/Pending; chặn truy cập màn kho (Q-17) | Quan sát | Chờ Q-17 |
| BUG-019 | Low | Cột **Performed By / Requested by** hiện **tên group** ("Merchant Group Test") thay vì người thao tác (`grouptest`) | Tài khoản group tạo Stock In/Out → xem danh sách | Hiện tên group | Hiện tên user thực hiện | Quan sát (RECEIPT QA-AUTO-P-INV001, SO-0001) | Chờ xác nhận |

## Đã đóng / không còn là bug

| ID | Nội dung | Lý do |
|---|---|---|
| (B-01 cũ) | Withdraw/Write Off gán lô hết hạn | Chủ văn phòng cho phép (Q-11); phân lô theo FEFO |
| (O-03) | Tồn không khớp sổ trên dữ liệu sạch | Không tái hiện: Stock = Σ batch = Σ sổ ở CP1/CP2/CP3 |

## Chưa kiểm được (không phải bug)
- App mobile/terminal: tạm chừa lại (Q-02).
- Phân quyền WAREHOUSE chi tiết và phạm vi dữ liệu group/merchant: đang kiểm bằng tài khoản group/merchant được cấp (Q-06, Q-08).
