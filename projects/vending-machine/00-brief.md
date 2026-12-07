# Project Brief — vending-machine: Đánh giá & kiểm thử tính năng Quản lý kho (Warehouse/Inventory)
- **Ngày**: 2026-12-06
- **PM**: pm
- **Loại dự án**: Đánh giá / kiểm thử nghiệm thu (KHÔNG phải xây mới — hệ thống đã được STYL Solutions triển khai)
- **Trạng thái**: `Ready` cho bước BA (kèm giả định); kết luận "đạt proposal" ở báo cáo cuối **chờ Q-01**
- **Đầu vào**: `00-exploration/site-map-and-impact.md`, `00-exploration/inventory-observations.md` (khám phá chỉ đọc, vai trò admin, 2026-12-06)

## Bối cảnh & vấn đề
- CMS Pacific v1.12.0.153 (STYL Solutions) trên UAT `https://pacific-fsp-uat.styl.solutions/` đã được bổ sung tính năng **Quản lý kho** (Item Management có Warehouse Stock/Stock History, Suppliers, Stock In, Stock Out, Operator Return, Write Off, toggle `Inventory Support` theo merchant, nhóm quyền WAREHOUSE) theo một proposal.
- Chủ văn phòng **chưa gửi proposal**. Mọi yêu cầu hiện được **dựng ngược từ UI** → có nguy cơ đánh giá "đúng theo cách hệ thống đang chạy" thay vì "đúng theo cam kết".
- Khám phá ban đầu đã thấy 20 quan sát (O-01..O-20), trong đó có nghi vấn nghiêm trọng: **lệch đối soát tồn kho** (O-03: ledger tính ra 243 nhưng Warehouse Stock hiển thị 274) và **cho xuất batch đã hết hạn, không theo FEFO** (O-05, O-13).
- Kho tác động tới nhiều tính năng sẵn có (ma trận ảnh hưởng I-01..I-11): Item, Merchant, Machine Slots, Transactions, Notification, Access Level, Merchant Group...

## Mục tiêu (đo được)
1. Xác định mức độ tính năng kho **hoạt động đúng và nhất quán** trên 3 vai trò (admin, group, merchant): 100% màn hình trong phạm vi được kiểm thử ít nhất 1 lần ở mỗi vai trò có quyền truy cập.
2. **Xác nhận hoặc bác bỏ** 100% quan sát O-01..O-20 (tái hiện có bằng chứng → bug; hoặc đóng kèm lý do).
3. Kiểm chứng **tính toàn vẹn tồn kho**: với mọi item test do QA tạo, `Warehouse Stock` = Σ nhập − Σ xuất tính lại từ Stock History (sai lệch = 0) sau mỗi kịch bản Stock In / Stock Out / Operator Return / Write Off / Approve / Cancel.
4. Kiểm chứng **phân quyền**: ma trận 10 quyền WAREHOUSE (+ ITEM) × 3 vai trò, gồm truy cập URL trực tiếp khi không có quyền.
5. Hồi quy các tính năng bị ảnh hưởng mức **Cao/TB** (I-01..I-07) không bị hỏng.
6. Bàn giao **báo cáo đánh giá** có khuyến nghị Go/No-Go (nghiệm thu) cho chủ văn phòng, dựa trên số liệu thực thi thật.

## Phạm vi
- **In scope**:
  - Lõi kho: **Item Management** (Warehouse Stock, Stock History, Inventory Image, CRUD item liên quan tồn), **Suppliers**, **Stock In** (Purchase In, type tùy biến, Batch/Expiry, Carton × Unit Per Carton + Loose), **Stock Out** (Withdraw, Write Off, type tùy biến, Batch Selection, Approve/Cancel), **Operator Return / Write Off** (RET-*, Pending → Approve/Cancel).
  - **Inventory Support** toggle của merchant (Merchant List / Add / Edit) và hệ quả trên merchant lookup ở Stock In/Out.
  - **Quyền WAREHOUSE** (10 quyền) + ITEM trong Access Level/Users; hiển thị dữ liệu theo admin / group / merchant.
  - Tính năng bị ảnh hưởng mức **Cao**: I-01 Item Management, I-02 Merchant, I-03 Machine Slots (Withdraw ↔ slot, Reset All Sold Count, Stock Sync Status — phần quan sát được trên web), I-06 Access Level/Users.
  - Tính năng bị ảnh hưởng mức **TB**: I-04 Analytic Transactions (giao dịch bán có/không trừ kho), I-05 Notification Setting (cảnh báo tồn thấp), I-07 Merchant Group (lọc/giới hạn theo group).
  - Kiểm thử chức năng thủ công (functional, validation, UI/nội dung, phân quyền, đối soát dữ liệu) trên web CMS.
- **Out of scope** (trừ khi chủ văn phòng quyết định khác):
  - **Ứng dụng mobile Operator / Terminal / Van** (I-11) — cho tới khi có thông tin & quyền truy cập (Q-02). Phần đầu-cuối liên quan (Collected By, Van Return từ app, Stock Sync) chỉ kiểm tra phía CMS hiển thị.
  - **Performance, Security, Pentest** — chỉ làm khi chủ văn phòng yêu cầu và cấp scope bằng văn bản tại `04-qa/security/scope.md` (Q-03).
  - Tính năng ảnh hưởng mức Thấp: I-08 Validator Program, I-09 Machine list status, I-10 Service Log – Parts (chỉ smoke nếu còn thời gian — Could).
  - Các module không liên quan kho (Advertise, Membership, Promotion, Invoice, System Config, Franchisee).
  - Sửa lỗi / thiết kế kỹ thuật (thuộc nhà cung cấp STYL); văn phòng không có mã nguồn.
  - Automation test (Could — chỉ cân nhắc sau đợt thủ công, xem Q-08).

## Ưu tiên (MoSCoW)
| Mức | Hạng mục |
|---|---|
| **Must** | Đối soát tồn kho (O-03); Stock In/Out/Return/Write Off + Approve/Cancel; batch & hạn dùng/FEFO (O-05, O-13, O-14); validation số lượng (O-12); phân quyền 3 vai trò + 10 quyền; Inventory Support toggle; I-01, I-02, I-03 |
| **Should** | I-04, I-05, I-07; Suppliers; type tùy biến (O-08); các O còn lại mức TB |
| **Could** | Lỗi UI/nội dung thấp (O-01, O-02, O-16..O-20); I-08, I-09, I-10 smoke; chuẩn bị automation |
| **Won't (đợt này)** | App mobile/terminal, perf, security, pentest (chờ Q-02, Q-03) |

## Người dùng / stakeholder
| Vai trò | Ghi chú |
|---|---|
| Chủ văn phòng | Người đặt yêu cầu, quyết định phạm vi, nhận báo cáo đánh giá, trao đổi với STYL |
| STYL Solutions (nhà cung cấp) | Chủ sở hữu hệ thống & proposal; tiếp nhận bug (qua chủ văn phòng — Q-05) |
| Người dùng hệ thống — **admin** | Toàn quyền, thấy mọi merchant/group |
| Người dùng hệ thống — **group** | Quản lý merchant trong group của mình |
| Người dùng hệ thống — **merchant** | Chỉ dữ liệu merchant của mình; có thể là Operator ở Stock Out (O-15) |
| Văn phòng: PM, BA, QA (Manager, Lead, Test Designer, Manual Tester) | Đội đánh giá |

Tài khoản test cho 3 vai trò **đã có**, lưu ở nơi bảo mật riêng của dự án — **không ghi thông tin đăng nhập vào bất kỳ tài liệu nào**.

## Tiêu chí thành công
- [ ] BA hoàn thành yêu cầu dựng ngược (PRD + user story + AC Given/When/Then) cho toàn bộ hạng mục In scope; mọi quy tắc suy ra ghi nhãn "(suy ra từ UI — chờ Q-01)".
- [ ] 100% AC được phủ bởi test case đã `Approved` (qua qa-lead → qa-manager).
- [ ] 100% test case Must được thực thi; ≥ 90% Should được thực thi.
- [ ] Ma trận phân quyền 10 quyền × 3 vai trò có kết quả cho từng ô.
- [ ] Đối soát tồn kho: sai lệch = 0 trên item test, hoặc mọi sai lệch đều có bug kèm bằng chứng (ảnh chụp, số phiếu, phép tính).
- [ ] 20/20 quan sát O-xx có kết luận (bug / không phải bug / chờ Q-xx).
- [ ] Không có dữ liệu nào bị tạo/sửa/xóa ngoài merchant test; nhật ký dữ liệu test đầy đủ.
- [ ] Báo cáo đánh giá + khuyến nghị Go/No-Go có lý do, nêu rõ rủi ro chấp nhận và các kết luận còn phụ thuộc proposal.

## Ràng buộc (thời gian, công nghệ, ngân sách)
- **Môi trường UAT dùng chung** với STYL và có thể với khách hàng khác → không làm gián đoạn người khác; không thay đổi cấu hình hệ thống chung (System Config, Notification của merchant thật, Access Level dùng chung) khi chưa được phép (Q-06).
- **Dữ liệu test chỉ tạo trên merchant test** (`merchant-demo-1`, `merchant-demo-2`, hoặc merchant test khác được chủ văn phòng chỉ định).
- Mọi bản ghi do QA tạo phải có **tiền tố `QA-AUTO-`** trong trường Description (và trong tên khi trường cho phép, ví dụ tên item/supplier/type) để nhận diện và dọn dẹp.
- **Không xóa / Cancel / Approve dữ liệu không do QA tạo**; không Reset All Sold Count trên máy không thuộc merchant test.
- Mỗi lần thực thi ghi nhật ký dữ liệu test (số phiếu, item, thời điểm) trong `04-qa/test-data/`.
- Không có proposal, không có mã nguồn, không có tài liệu API chính thức — API `/w/...` chỉ quan sát được, ghi "(giả định)".
- Kiểm thử thủ công trên trình duyệt; phiên bản cố định CMS v1.12.0.153 — nếu STYL deploy bản mới giữa chừng phải báo PM (ảnh hưởng tính hợp lệ kết quả).
- Thời gian: chưa có hạn chót chính thức (Q-07); kế hoạch dự kiến ~3 tuần (xem `plan.md`).

## Giả định (chờ xác nhận)
| Mã | Giả định đang dùng | Chờ |
|---|---|---|
| A-01 | Hành vi hiện tại trên UI là "yêu cầu tạm"; mọi điểm bất thường về nghiệp vụ ghi bug mức "Nghi vấn — chờ proposal" | Q-01 |
| A-02 | App mobile/terminal ngoài phạm vi | Q-02 |
| A-03 | Không làm perf/security/pentest | Q-03 |
| A-04 | Tiêu chí khuyến nghị Go: 0 Critical, 0 High mở (hoặc có người chấp nhận rủi ro ghi rõ) | Q-04 |
| A-05 | Bug ghi vào `04-qa/bugs/`, chủ văn phòng chuyển cho STYL | Q-05 |

## Rủi ro ban đầu
Chi tiết sổ rủi ro tại `plan.md` mục 4.

| Rủi ro | Khả năng | Ảnh hưởng | Hướng xử lý |
|---|---|---|---|
| R-01 Thiếu proposal → đánh giá sai chuẩn | Cao | Cao | Q-01; dựng ngược có nhãn; kết luận nghiệp vụ để "chờ proposal" |
| R-02 Lệch đối soát tồn kho (O-03) | Cao | Cao | Kịch bản đối soát trên dữ liệu sạch QA tạo |
| R-03 Xuất batch hết hạn / không FEFO (O-05, O-13, O-14) | Cao | Cao | Test riêng nhóm batch/hạn dùng; Q nghiệp vụ cho BA |
| R-04 UAT dùng chung — dữ liệu bị người khác thay đổi / QA làm ảnh hưởng người khác | TB | Cao | Chỉ merchant test, tiền tố `QA-AUTO-`, nhật ký dữ liệu |
| R-05 Chưa có app mobile/terminal → không test được đầu-cuối | Cao | Cao | Q-02; ghi rõ khoảng trống trong báo cáo |
