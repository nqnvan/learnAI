# Review Test Case — Smoke execution set Quản lý kho (30 TC), UAT v1.12.0.153 — Vòng 2: qa-manager
- **Ngày**: 2026-12-06 | **Reviewer**: qa-manager | **Kết luận**: **Approved** cho **30/30 TC** smoke trong `2026-12-06-lead-review.md` mục 5 (#1–#30). Hai bước chuẩn bị P1 (TC-SOUT-025 bước 3 = IN-X) và P2 (TC-TYP-003 bước 1–2 = TY-OUT) được duyệt **chỉ làm bước chuẩn bị**; TC-SOUT-025 vẫn là TC P2 `In Review`, không tính kết quả.
- **Phạm vi review**: rà nhanh theo rủi ro, không soát lỗi vụn (qa-lead đã kiểm toàn bộ số học ở vòng 1). Đã đối chiếu `test-strategy.md`, `test-plan.md`, `open-questions.md` (Q-03, Q-06, Q-10, Q-11, Q-21..Q-23), `test-data/realistic-dataset.md` (DS), và đọc trực tiếp các TC rủi ro cao nhất: TC-SOUT-014, TC-SOUT-027, TC-SCOPE-003, TC-SOUT-025.
- **Các TC còn lại của bộ 67 P1 `Approved (lead)` ngoài smoke**: chưa duyệt vòng 2 (giữ `Approved (lead)`), không chạy trong phiên này trừ danh sách "Nếu còn thời gian" — muốn chạy phải duyệt bổ sung.

## Checklist
- [x] Mỗi AC P1 trọng tâm có TC positive + negative — tồn (SIN-003..007 / SOUT-014, 027), Approve/Cancel (SOUT-006 / SOUT-008, RET-003), phạm vi (SCOPE-002 / SCOPE-003)
- [x] Boundary — avail. = (SOUT-017, SOUT-014 b1), +1 (SOUT-014 b2, SOUT-015), toàn bộ tồn (SOUT-027)
- [x] Bước rõ ràng, làm lại được — thứ tự cố định, bảng số kỳ vọng sau từng ST (lead mục 5.1/5.2)
- [x] Dữ liệu cụ thể — DS đủ số lượng/hạn/mô tả cho từng phiếu
- [x] Không trùng lặp gây lãng phí — quan sát FEFO/hết hạn đã gộp vào #11, #21 thay cho SOUT-011/012
- [x] Ưu tiên theo rủi ro — 30/30 là P1, phủ đủ 4 rủi ro Cao của strategy
- [x] Ứng viên automation — không áp dụng đợt này (A-08)
- [x] Phân quyền cơ bản — SCOPE-002 (cô lập M1/M2), SCOPE-003 (route guard group, chỉ đọc)
- [x] (Vòng 2) Phù hợp test strategy, đủ độ sâu theo rủi ro — xem bảng dưới

## Đối chiếu rủi ro (strategy) → smoke set
| Rủi ro / mục tiêu strategy | TC smoke | Đủ? |
|---|---|---|
| R-02 Lệch đối soát (INV-1, 2, 6 pass/fail; INV-7, 8 Chờ Q-10) | #4–#9 (CP1), #18–#19 (CP2), #27–#28 (CP3), #16–#18 RET | Đủ. ITM-A, ITM-S hoàn toàn độc lập Q-10 → cho kết luận pass/fail chắc chắn về O-03 trên dữ liệu sạch; ITM-C tách đúng phần Chờ Q-10 |
| R-03 Vượt tồn / batch hết hạn / FEFO (O-05, O-12, O-13) | #11 (thứ tự batch), #15 (O-12), #21–#22 (lô hết hạn), #23–#24 (biên), #29 (tranh chấp) | Đủ. FEFO/hết hạn là "Nghi vấn — chờ proposal" (A-11, Q-11) theo strategy |
| Approve/Cancel, double-approve (INV-3, 4, 5) | #12–#14, #17–#18, #20, #26, #29 | Đủ |
| Phạm vi dữ liệu / route guard (O-21) | #10, #30 | Đủ ở mức quan sát; kỳ vọng Chờ Q-21/Q-22, chỉ "không hiện dữ liệu M1/M2" là pass/fail |
| Stock In: Total, số phiếu, trùng số giữa merchant (O-07) | #4–#8, #10 | Đủ cho smoke; validation Expiry (SIN-011) và trùng số trong cùng merchant (SIN-013) ở danh sách "Nếu còn thời gian" — chấp nhận |
| O-03 đọc lại coca 1 (chỉ đọc) | STK-008 — "Nếu còn thời gian" | Chấp nhận: kết luận O-03 chính dựa trên item sạch theo strategy |

## Đối chiếu ủy quyền (Q-06, Q-03)
- Mọi thao tác ghi trong 30 TC là tạo supplier/type/item/phiếu `QA-AUTO` và Approve/Cancel trên merchant-demo-1/2 — **nằm trong phần Q-06 đã cho phép**. Không TC nào bật/tắt Inventory Support, sửa Access Level/User, Reset Sold Count, sửa slot/Notification.
- Merchant List ở entry: chỉ xem, không bấm toggle — đúng Q-06.
- TC-SCOPE-003: chỉ đọc, dán nguyên URL phiếu do QA tạo, không đổi ID, không Save/Submit — đúng quy tắc quan sát API của strategy, không phải security test (Q-03 vẫn chặn). Nếu thấy dữ liệu ngoài phạm vi → dừng và báo chủ văn phòng.
- Payload XSS, TYP-004 b4/b7 đã bị loại khỏi smoke (Blocked) — đồng ý với qa-lead.

## Xử lý điểm qa-lead để lại
| Điểm | Quyết định |
|---|---|
| Test plan dùng TC-RECON / `QA-AUTO-RECON-A` / module TC-SO, TC-SI, TC-GRP, không khớp bộ TC thực tế | **Đã cập nhật `test-plan.md`**: thêm mục "Ánh xạ kịch bản plan → bộ TC thực tế" (bảng ánh xạ của qa-lead, đã kiểm lại). Số lượng trong kịch bản plan (100/70/65…) là minh họa; **số kỳ vọng chính thức là DS mục 5 + lead-review mục 5.1/5.2**. Không đổi phạm vi, không đổi tiêu chí |
| Strategy Entry yêu cầu `04-qa/test-data/data-log.md` | **Chấp nhận** `04-qa/test-data/data-log.md` (Điều phối viên tạo) làm nhật ký dữ liệu chính thức, với điều kiện có đủ cột theo strategy: thời điểm, tài khoản (vai trò), merchant, số phiếu, item, số lượng, trạng thái cuối. DS mục 6 chỉ còn là bảng tra số phiếu kỳ vọng. Điều kiện vào: file phải tồn tại **trước #1**; chốt ở bước dọn dẹp. qa-manager không sửa file này |
| demo01 là tài khoản test (Should) | Giữ là điều kiện entry; chưa xác nhận → **không chạy #11 trở đi**, báo chủ văn phòng |

## Nhận xét chi tiết
| TC | Vấn đề | Đề xuất | Mức |
|---|---|---|---|
| Chung (DS mục 1) | Tên item/supplier/type dùng `QA-AUTO ` (dấu cách) thay vì tiền tố `QA-AUTO-` của strategy; Description các phiếu đúng `QA-AUTO-` | Chấp nhận: vẫn tìm được bằng "QA-AUTO", không vi phạm Q-06. Không đổi tên giữa chừng (item tạo xong không sửa) | Ghi nhận |
| TC-SOUT-025 (chuẩn bị P1) | TC P2 còn `In Review`; smoke chỉ dùng bước 3 (Purchase In ITM-X 10) | Duyệt riêng bước 3 làm chuẩn bị; bước 1–2 có thể quan sát nhưng không tính kết quả | Ghi nhận |
| TC-SOUT-014 → TC-SOUT-027 | SOUT-027 cần "không phiếu Pending chứa ITM-X"; nếu SOUT-014 b6 tạo được phiếu vượt tồn thì phải Cancel trước | Người chạy kiểm danh sách Stock Out không còn Pending ITM-X trước #29 (SOUT-014 b6 đã có Cancel) | Should |
| TC-SOUT-027 | Bước 4–5 có thể Approve phiếu vượt tồn trên ITM-X | Chỉ ITM-X (sandbox) — chấp nhận; kết quả thành công/tồn âm = Critical, dừng chuỗi, chụp bằng chứng | Ghi nhận |
| TC-STK-005, TC-STK-003 | Giá trị COCA phụ thuộc Q-10 (RET, phiếu Cancelled trong ledger) | Đúng strategy: phần INV-1 và C1 pass/fail ngay; 297/291 và Δ ghi "Chờ Q-10" | Ghi nhận |
| Phát hiện lệch ở ITM-A / ITM-S, hoặc Stock ≠ Σ Rem | — | Bug **High** (không gắn "Nghi vấn"); Rem âm / trừ 2 lần = **Critical**; ghi kèm phép tính + số phiếu | Ghi nhận |

## Trạng thái sau review
- 30 TC smoke (#1–#30): `Approved` (qa-manager, 2026-12-06) — đã cập nhật dòng "Trạng thái review" trong từng file TC.
- Điều kiện vào khối thực thi: (1) data-log.md tồn tại; (2) version v1.12.0.153; (3) 3 tài khoản đăng nhập được; (4) M1, M2 bật Inventory Support (chỉ xem); (5) demo01 xác nhận là tài khoản test.

## Lịch sử
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Review vòng 2 smoke set 30 TC; Approved; cập nhật test-plan (ánh xạ TC-RECON, data-log) | qa-manager |
