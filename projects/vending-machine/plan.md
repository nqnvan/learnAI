# Kế hoạch — vending-machine: Đánh giá & kiểm thử Quản lý kho
- **Ngày lập**: 2026-12-06
- **PM**: pm
- **Tham chiếu**: `00-brief.md`, `open-questions.md`, `00-exploration/`
- **Lưu ý quy trình**: Đây là dự án **đánh giá hệ thống có sẵn** → bỏ qua bước 3 (Tech design), 6b (review delta — trừ khi STYL cung cấp tài liệu API), 7 (Phát triển) trong `office/workflow.md`. Bug chuyển cho nhà cung cấp qua chủ văn phòng (Q-05).

## 1. Các bước, đầu ra, gate

| # | Bước | Người phụ trách | Đầu ra | Gate để sang bước sau | Phụ thuộc |
|---|---|---|---|---|---|
| 0 | Khám phá UI (chỉ đọc) | Điều phối viên | `00-exploration/*.md` | Xong (2026-12-06) | — |
| 1 | Khởi tạo đánh giá | `pm` | `00-brief.md`, `plan.md`, `open-questions.md` (Q-01..Q-09) | Phạm vi in/out, tiêu chí thành công rõ | Bước 0 |
| 2 | Yêu cầu dựng ngược | `ba` | `01-requirements/prd.md`, `01-requirements/stories/US-*.md` (AC Given/When/Then), quy tắc nghiệp vụ BR-xx, câu hỏi nghiệp vụ Q-10+ | Mỗi story có AC; mọi quy tắc suy ra gắn nhãn "(suy ra từ UI — chờ Q-01)"; không còn câu hỏi **chặn** trên story Must (câu không chặn chạy với giả định) | Bước 1 |
| 3 | Chiến lược test | `qa-manager` | `04-qa/test-strategy.md` (loại test, ma trận vai trò, chiến lược dữ liệu test & dọn dẹp, tiêu chí vào/ra, định nghĩa severity "Nghi vấn — chờ proposal") | QA Manager duyệt; xác nhận perf/sec/pentest = không (chờ Q-03) | Bước 2 |
| 4 | Kế hoạch test | `qa-lead` | `04-qa/test-plan.md` (phân công, lịch, môi trường, tài khoản theo vai trò — không ghi mật khẩu) | Đủ người/vai trò/dữ liệu | Bước 3 |
| 5 | Viết test case | `qa-test-designer` | `04-qa/test-cases/TC-<module>-*.md` (module: ITEM, SUP, SI, SO, RET, MER, PERM, SLOT, TXN, NOTI, GRP, RECON) + `04-qa/test-data/` | 100% AC phủ; mỗi O-01..O-20 có ít nhất 1 TC kiểm chứng; bước phụ thuộc câu hỏi ghi "Chờ Q-xx" | Bước 4 |
| 6 | Review test case | `qa-lead` → `qa-manager` (`/tc-review vending-machine`) | `04-qa/reviews/*.md` | Trạng thái `Approved` | Bước 5 |
| 7 | Thực thi | `qa-manual-tester` (3 vai trò) | `04-qa/execution/run-<ngày>.md`, `04-qa/bugs/BUG-*.md`, nhật ký dữ liệu `04-qa/test-data/data-log.md` | 100% Must, ≥ 90% Should đã chạy; mọi bug có bằng chứng và trỏ TC | Bước 6 |
| 8 | Báo cáo chất lượng | `qa-manager` | QA sign-off / tóm tắt chất lượng (trong `04-qa/`) | Số liệu pass/fail/blocked, bug theo severity, đối soát tồn kho | Bước 7 |
| 9 | Báo cáo đánh giá + Go/No-Go | `pm` (+ `qa-manager`, `ba`) (`/release-gate vending-machine`) | `05-release/go-no-go.md` (khuyến nghị nghiệm thu, rủi ro chấp nhận, khoảng trống phạm vi) | Quyết định có lý do; mọi kết luận phụ thuộc proposal ghi rõ | Bước 8 |

Song song: câu hỏi mở được cập nhật liên tục; khi Q-01 (proposal) có câu trả lời → BA đối chiếu lại story, TC thay đổi đi qua review delta (tương tự 6b).

## 2. Kế hoạch trong ngày 2026-12-06 (theo Q-07: đầy đủ, lập plan trong hôm nay)

| Bước | Nội dung | Điều kiện / phạm vi | Trạng thái |
|---|---|---|---|
| P1 | Khảo sát tài khoản group `grouptest`: merchant và machine được cấp (Q-06) | Ghi trạng thái ban đầu của mọi cài đặt trước khi đổi | Xong: 1 merchant (Pulse VM v16), 2 máy (1121, 1352) |
| P2 | Bật Inventory Support trên merchant của group (nếu chưa bật), tạo dữ liệu tiếng Anh `QA-AUTO` | Hoàn nguyên sau test | Xong (đã hoàn nguyên) |
| P3 | Phân quyền & phạm vi dữ liệu: admin / group / merchant (Q-22, Q-23) | Dùng `grouptest`, `pulsemode01`; thiếu thì hỏi chủ văn phòng (Q-08) | Một phần: phạm vi dữ liệu + Q-23 PASS; ma trận 10 quyền chưa (cần Access Level/User) |
| P4 | Ảnh hưởng tới tính năng khác: Item Management, máy/slot, Reset All Sold Count, Notification, Service Log | Chỉ merchant/machine của group; hoàn nguyên | Chờ |
| P5 | Chạy các TC còn lại (~80) theo ưu tiên rủi ro; cập nhật `results.md` và `bug-list.md` | Dữ liệu nhập bằng tiếng Anh | Chờ |
| P6 | Báo cáo cập nhật + khuyến nghị theo tiêu chí Q-04 (Go khi không còn bug mở, mọi tính năng rõ ràng) | Nhóm B/C còn chờ trả lời | Chờ |
| — | App mobile/terminal (Q-02) | **Chừa lại**, làm đợt sau | Hoãn |

Mốc cũ (M1–M6, ngày 12-06 → 12-23) thay bằng kế hoạch trong ngày trên; phần chờ nhóm C và đợt app mobile xếp vào đợt sau.

## 3. Thứ tự thực thi gợi ý (theo rủi ro)
1. Đối soát tồn kho trên item test mới tạo (RECON) — Stock In → Stock Out → Return/Write Off → Approve/Cancel, tính lại sau mỗi bước.
2. Batch / hạn dùng / FEFO / validation số lượng (O-05, O-12, O-13, O-14).
3. Phân quyền 3 vai trò × 10 quyền, truy cập URL trực tiếp (PERM, GRP).
4. Inventory Support toggle (MER) — **chỉ trên merchant test, chờ Q-06** cho thao tác tắt khi còn tồn/phiếu Pending.
5. Hồi quy I-01, I-03, I-04, I-05.
6. Lỗi UI/nội dung (Could).

## 4. Sổ rủi ro

| ID | Rủi ro | Khả năng | Ảnh hưởng | Hướng xử lý | Người theo dõi | Trạng thái |
|---|---|---|---|---|---|---|
| R-01 | **Thiếu proposal**: yêu cầu dựng ngược từ UI → có thể chấp nhận hành vi sai hoặc báo bug sai; báo cáo không thể kết luận "đúng cam kết" | Cao | Cao | Q-01 (chặn kết luận cuối); BA gắn nhãn mọi quy tắc suy ra; bug nghiệp vụ phân loại "Nghi vấn — chờ proposal"; khi có proposal → đối chiếu lại + review delta | pm, ba | Mở |
| R-02 | **Lệch đối soát tồn kho (O-03)**: Warehouse Stock 274 ≠ ledger 243 (coca 1 / merchant-demo-2) → sai tồn thực tế, sai châm hàng, thất thoát | Cao | Cao | Tái hiện trên dữ liệu sạch QA tạo (không dựa dữ liệu cũ); BA làm rõ ngữ nghĩa Quantity của Operator Return/Write Off (Q-10+); nếu tái hiện → bug High/Critical | qa-manager, ba | Mở |
| R-03 | **Batch hết hạn / không FEFO (O-05, O-13, O-14)**: cho xuất lô hết hạn, tính hàng hết hạn vào tồn khả dụng, cho nhập Expiry ≤ ngày nhập → rủi ro an toàn thực phẩm & pháp lý | Cao | Cao | TC riêng nhóm hạn dùng; câu hỏi quy tắc FIFO/FEFO cho BA; mức severity nâng lên High nếu proposal yêu cầu FEFO/chặn hết hạn | ba, qa-lead | Mở |
| R-04 | **UAT dùng chung**: người khác (STYL, khách hàng) thay đổi dữ liệu/cấu hình giữa chừng làm sai kết quả; hoặc QA vô tình ảnh hưởng dữ liệu người khác; STYL deploy bản mới giữa đợt | TB | Cao | Chỉ merchant test; tiền tố `QA-AUTO-`; nhật ký dữ liệu; chụp số liệu trước/sau mỗi kịch bản; ghi version CMS mỗi lần chạy; thao tác cấu hình chờ Q-06 | qa-lead | Mở |
| R-05 | **App mobile/terminal chưa có** (I-11): Withdraw/Collected By, Van Return, Stock Sync đến từ app → không test được đầu-cuối, có thể bỏ sót lỗi lớn nhất | Cao | Cao | Q-02; báo cáo ghi rõ khoảng trống phạm vi; chỉ test phía CMS | pm | Mở |
| R-06 | Tài khoản test không đủ để kiểm từng quyền WAREHOUSE riêng lẻ (chỉ 3 vai trò) | TB | TB | Q-08: xin tạo access level/user test `QA-AUTO-`; nếu không → chỉ test 3 vai trò, ghi hạn chế | qa-lead | Mở |
| R-07 | Không có kênh báo bug/retest với STYL → bug không được sửa trong đợt, không retest được | TB | TB | Q-05; báo cáo vẫn hoàn thành với trạng thái bug "Mở" | pm | Mở |
| R-08 | Dữ liệu test không xóa được (phiếu Completed không có Delete) → làm "bẩn" UAT, ảnh hưởng tồn kho merchant test | Cao | Thấp | Q-09; dùng item test riêng `QA-AUTO-` để cô lập tồn; Cancel phiếu Pending còn lại khi kết thúc | qa-manual-tester | Mở |
| R-09 | Chưa có hạn chót / tiêu chí Go/No-Go chính thức | TB | TB | Q-04, Q-07; dùng giả định A-04 | pm | Mở |

## 5. Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo kế hoạch ban đầu | pm |
