# Test Plan — vending-machine: Đánh giá nhanh Quản lý kho (UAT, v1.12.0.153)
- **Tác giả**: qa-manager (soạn thay qa-lead cho đợt đánh giá nhanh) | **Duyệt**: qa-manager
- **Ngày**: 2026-12-06
- **Trạng thái**: `Approved` (qa-manager, 2026-12-06)
- **Tham chiếu**: `04-qa/test-strategy.md`, `01-requirements/prd.md`, `01-requirements/stories/`, `open-questions.md`

## Phạm vi đợt này (story)
| Ưu tiên | Story | Trọng tâm | Module TC | O-xx kiểm chứng | Phụ thuộc câu hỏi |
|---|---|---|---|---|---|
| **P1** | US-11 Stock History & đối soát | Chuỗi đối soát INV-1..8 trên `QA-AUTO-RECON-A`; đọc lại O-03 trên coca 1 (chỉ đọc) | TC-RECON | O-03, O-06 | AC-11-06/07 (phần RET)/08: **Chờ Q-10** |
| **P1** | US-10 Warehouse Stock | Σ Rem = Warehouse Stock sau mỗi bước; hiển thị batch/hạn | TC-RECON, TC-ITEM | O-05 | AC-10-09: Chờ Q-10 |
| **P1** | US-06 Operator Return (web) | Tạo RET trên web (nếu form cho phép), Pending → Approve / Cancel, tác động tồn | TC-RET | O-09 | AC-06-03/07/09: Chờ Q-10; AC-06-08: Chờ Q-21 |
| **P1** | US-08 Batch selection | Nhiều batch khác hạn, batch hết hạn, FEFO, biên avail. (=, +1), 2 SO Pending tranh cùng batch | TC-SO | O-05, O-12, O-13, O-20 | Kỳ vọng FEFO/hết hạn theo A-11 → bug "Nghi vấn" |
| **P1** | US-09 Approve/Cancel Stock Out | Tác động tồn ở Pending/Approve/Cancel; Approve 2 lần; Approve khi tồn đã thiếu; không thao tác lại phiếu Completed/Cancelled | TC-SO | O-09, O-18 | AC-09-12: Chờ Q-21; AC-09-13 (tự duyệt): Chờ Q-23 |
| **P1** | US-02 / US-03 Stock In | Tạo SI Purchase In nhiều dòng; Total = Carton × UPC + Loose; Expiry quá khứ / = ngày nhập; số phiếu tự sinh; nhập tay trùng số giữa demo-1/demo-2 và trong cùng merchant | TC-SI | O-02, O-07, O-14, O-17 | A-12, A-13, A-27 (không chặn) |
| **P1** | US-14 Phạm vi dữ liệu (quan sát) | Với **tài khoản group/merchant hiện có**: route guard 4 màn kho bằng URL, status API quan sát được, dữ liệu trả về có/không; mở URL chi tiết phiếu `QA-AUTO-` của demo-2 | TC-GRP | O-10, O-21, O-22 | Kỳ vọng AC-14-02..07: **Chờ Q-22** (ghi quan sát, không pass/fail) |
| P2 | US-07 Stock Out tạo phiếu | Withdraw/Write Off/type tùy biến, Operator bắt buộc / "— None —" (chạy kèm P1) | TC-SO | O-15 | A-14 |
| P2 | US-05 Danh sách/lọc/chi tiết Stock In | Lọc theo merchant, type, status, ngày, item; hiển thị Remaining | TC-SI | O-04, O-06, O-18 | A-25 |
| P2 | US-01 Supplier | Tạo/sửa supplier `QA-AUTO-`, dùng trên SI | TC-SUP | O-19 | A-26 |
| P2 | US-04 Type tùy biến | Tạo type IN/OUT `QA-AUTO-`, độ dài, trùng tên | TC-SI/TC-SO | O-08 | A-20 |
| P2 | US-15 Hồi quy Item | Tạo item `QA-AUTO-`, Edit (Description "undefined"), xóa item còn tồn (chỉ item QA) | TC-ITEM | O-11 | A-18 |
| P2 | US-16 (phần chỉ đọc) | Xem Machine Slots / Transactions của máy demo — không sửa | TC-SLOT, TC-TXN | — | Phần sửa: Blocked (Q-06) |
| P3 | Nội dung/UI | Ghi nhận khi đi qua | TC-UI | O-01, O-02, O-16..O-18 | — |
| P3 | I-08, I-09 smoke | Validator Program chọn item, Machine list | TC-SLOT | — | — |

### TC Blocked (không chạy đợt này)
| Phạm vi | Lý do | Trạng thái |
|---|---|---|
| US-12 bật/tắt Inventory Support (mọi AC thao tác toggle; AC-10-07) | Q-06 chưa cho phép | `Blocked (Q-06)` |
| US-13 ma trận 10 quyền WAREHOUSE + ITEM (cần sửa/tạo Access Level & User) | Q-06 chưa cho phép; thiếu tài khoản (Q-08); kỳ vọng chờ Q-21 | `Blocked (Q-06, Q-21)` |
| US-13 AC-13-08 / US-09 AC-09-13 tách bạch nhiệm vụ | Câu hỏi chặn | `Chờ Q-23` (admin tự duyệt phiếu QA vẫn xảy ra trong TC-RECON — chỉ ghi quan sát) |
| US-14 luồng kho với group/merchant **có** merchant bật kho | Không có tài khoản; không được bật kho cho merchant khác (Q-06) | `Blocked (Q-06, Q-08)`; kỳ vọng `Chờ Q-22` |
| US-16 Reset All Sold Count, sửa Capacity/Alert Level, Notification Setting | Q-06 chưa cho phép | `Blocked (Q-06)` |
| US-17 luồng app Operator/Terminal/Van; RET/Write Off sinh từ app; Stock Sync | Ngoài phạm vi | `Blocked (Q-02)` |
| Perf / Security / Pentest / Automation | Chờ ủy quyền và quyết định | `Không thực hiện (Q-03, Q-08)` |

## Kịch bản đối soát chính (TC-RECON, merchant-demo-2, item `QA-AUTO-RECON-A`)
Mỗi bước: chụp Warehouse Stock, Rem từng batch, Stock History **trước và sau**; ghi số phiếu vào data-log.

| Bước | Thao tác | Kỳ vọng tồn | Bất biến |
|---|---|---|---|
| 0 | Tạo item `QA-AUTO-RECON-A` | 0, ledger rỗng | INV-1 |
| 1 | SI Purchase In: B1 = 4 carton × 10 + 10 loose = 50, Exp +30 ngày; B2 = 30, Exp +10 ngày; B3 = 20, không Expiry | 100 (B1 50, B2 30, B3 20) | INV-1, 2, 6 |
| 2 | SO Withdraw 30 (chọn B2) → Pending | 100 (A-16) | INV-3 |
| 3 | Approve SO bước 2 | 70; B2 = 0 | INV-1, 3, 6 |
| 4 | SO Write Off 5 (B1) → Approve | 65 | INV-1, 3, 6 |
| 5 | SO Withdraw 10 (B3) → Cancel | 65 | INV-4; ledger: Chờ Q-10 (INV-7) |
| 6 | SO-X Withdraw 20 từ B3 (Pending) + SO-Y Withdraw 20 từ B3 (Pending nếu hệ thống cho) → Approve X, rồi Approve Y | Sau X: 45, B3 = 0; Y phải bị từ chối, B3 không âm | INV-5 (bug Critical nếu Rem âm) |
| 7 | Approve 2 lần liên tiếp / bấm Submit 2 lần trên một phiếu nhỏ | Chỉ trừ 1 lần | INV-5 |
| 8 | Biên avail.: nhập Required = avail. (OK) và avail. + 1 (phải chặn khi Add/Submit/Approve) | Không xuất vượt | INV-5 (O-12) |
| 9 | RET Operator Return (web) R = 8, W = 2 nếu form cho phép → Approve; tạo thêm RET khác → Cancel | Ghi số thực tế | INV-1 (pass/fail); INV-8: Chờ Q-10 |
| 10 | Cuối chuỗi: tính Σ ledger vs Warehouse Stock vs Σ Rem | Lệch = 0 cho phần không phụ thuộc Q-10 | Tổng hợp |

Cặp FEFO/hết hạn (TC-SO, item `QA-AUTO-FEFO-B`): SI với Receipt Date quá khứ và Expiry đã qua (nếu form cho phép — đồng thời kiểm O-14), một batch hạn gần, một batch hạn xa → mở Batch Selection cho Withdraw và Write Off: ghi thứ tự, avail., có chọn được batch hết hạn không. Nếu form không cho tạo batch hết hạn → chỉ quan sát Batch Selection của coca 1 **không Submit**.

Đối chứng cô lập (merchant-demo-1, item `QA-AUTO-ISO-1`): SI 10 với Batch/Invoice No. nhập tay trùng một số phiếu QA của demo-2 → kiểm tồn/ledger của demo-2 không đổi, item demo-1 không xuất hiện ở lookup khi chọn demo-2 và ngược lại.

### Ánh xạ kịch bản plan → bộ TC thực tế (bổ sung 2026-12-06, review vòng 2)
Bộ TC đã viết không dùng tên TC-RECON / TC-SO / TC-SI / TC-GRP / TC-ITEM và item `QA-AUTO-RECON-A`, `QA-AUTO-FEFO-B`, `QA-AUTO-ISO-1`. Thay vào đó dùng module TC-STK / TC-SOUT / TC-SIN / TC-SCOPE / TC-ITM và item ITM-C, ITM-A, ITM-S, ITM-X (M2), ITM-C1 (M1) theo `04-qa/test-data/realistic-dataset.md` (DS). Số lượng ở bảng kịch bản trên là minh họa; **số kỳ vọng chính thức là DS mục 5 và `reviews/2026-12-06-lead-review.md` mục 5.1/5.2**. Phạm vi, bất biến INV-1..8 và tiêu chí không đổi.

| Plan | Bộ TC thực tế |
|---|---|
| Module TC-RECON / TC-ITEM / TC-SO / TC-SI / TC-GRP | TC-STK (+ chuỗi ST) / TC-ITM / TC-SOUT / TC-SIN / TC-SCOPE |
| Item `QA-AUTO-RECON-A` | ITM-C (COCA), ITM-A (AQUA), ITM-S (SNACK) — ITM-A, ITM-S độc lập Q-10 |
| Bước 0–5 | ST-00..ST-16 (TC-ITM-001, TC-SIN-003..007, TC-STK-002/003, TC-SOUT-005..009) |
| Bước 6 (2 SO tranh cùng batch) | TC-SOUT-027 (trên ITM-X sandbox, một batch X1) |
| Bước 7 (Approve 2 lần) | TC-SOUT-019 |
| Bước 8 (biên avail.) | TC-SOUT-014 / 015 / 017 |
| Bước 9 (RET) | TC-RET-001..003 |
| Bước 10 (tổng hợp) | TC-STK-004 / 005 (CP3) |
| Cặp FEFO/hết hạn, item `QA-AUTO-FEFO-B` | ITM-S (Sn-a hết hạn, Sn-b) — TC-SOUT-005 b1, 016 b1, 010; SOUT-010/011/012 |
| Đối chứng cô lập, `QA-AUTO-ISO-1` (demo-1) | ITM-C1 — TC-SCOPE-002 |
| TC-GRP | TC-SCOPE-003 (group), TC-SCOPE-004 (merchant) |

**Nhật ký dữ liệu**: `04-qa/test-data/data-log.md` (Điều phối viên tạo) được qa-manager chấp nhận là nhật ký chính thức theo strategy (cột: thời điểm, tài khoản/vai trò, merchant, số phiếu, item, số lượng, trạng thái cuối); DS mục 6 chỉ là bảng tra số phiếu kỳ vọng. Thực thi chạy theo **smoke execution set 30 TC** (`reviews/2026-12-06-lead-review.md` mục 5, `Approved` tại `reviews/2026-12-06-manager-review.md`).

## Phân công
| Hạng mục | Agent | Deadline |
|---|---|---|
| Viết TC P1 (TC-RECON, TC-SO, TC-RET, TC-SI, TC-GRP) + `04-qa/test-data/data-log.md` | qa-test-designer | 2026-12-06, trước thực thi |
| Viết TC P2/P3 (TC-SUP, TC-ITEM, TC-SLOT, TC-TXN, TC-UI) | qa-test-designer | 2026-12-06 |
| Review TC vòng 1 | qa-lead | 2026-12-06 |
| Review TC vòng 2 + `Approved` | qa-manager | 2026-12-06 |
| **Thực thi trên trình duyệt** (3 vai trò, chụp bằng chứng, network) | **Điều phối viên** (agent không có trình duyệt) | 2026-12-06 |
| Ghi kết quả `04-qa/execution/run-2026-12-06.md`, bug `04-qa/bugs/BUG-*.md` từ bằng chứng | qa-manual-tester | 2026-12-06 |
| Báo cáo chất lượng / QA sign-off | qa-manager | 2026-12-06 cuối ngày |

## Lịch trình (2026-12-06)
| Khối | Nội dung |
|---|---|
| 1 | Viết TC P1 → review lead → review manager → `Approved` |
| 2 | Entry check (version, đăng nhập 3 vai trò, demo-1/2 bật kho) → TC-RECON bước 0–5 |
| 3 | TC-RECON bước 6–10, cặp FEFO, đối chứng demo-1 |
| 4 | TC-SI (validation, số phiếu), TC-RET, TC-SO còn lại |
| 5 | TC-GRP với tài khoản group/merchant hiện có (DevTools Network bật) |
| 6 | P2 → P3 theo thời gian còn lại |
| 7 | Dọn dẹp (Cancel Pending QA), chốt data-log, tổng hợp kết quả, báo cáo QA |

Thứ tự trong khối 2–3 là bắt buộc (đối soát trên dữ liệu sạch trước khi có thao tác khác trên item QA). P2/P3 có thể dừng khi hết giờ — ghi `Not run`.

## Môi trường / dữ liệu / tài khoản test
- UAT `https://pacific-fsp-uat.styl.solutions/`, **v1.12.0.153**; Chrome + DevTools.
- Tài khoản (thông tin đăng nhập trong `.secrets/`, **không ghi vào tài liệu**):

| Vai trò | Dùng cho | Hạn chế |
|---|---|---|
| admin | Toàn bộ thao tác tạo/Approve/Cancel trên merchant-demo-1/2 | Là người tạo và duyệt cùng lúc (Q-23) |
| group (hiện có) | TC-GRP: route guard, API status, dữ liệu trả về | Group không có merchant bật kho → không kiểm được luồng kho thật |
| merchant (hiện có) | TC-GRP: chặn `/CMS/noperms?reason=warehouseSupport`, O-22 | Merchant chưa bật kho |

- Dữ liệu: chỉ merchant-demo-2 (chính) và merchant-demo-1 (đối chứng); tiền tố `QA-AUTO-`; nhật ký `04-qa/test-data/data-log.md`; bằng chứng `04-qa/execution/evidence/`.

## Tiêu chí bắt đầu / kết thúc
Theo `04-qa/test-strategy.md` mục Entry / Exit. Riêng đợt này: P1 phải chạy hết (trừ Blocked); P2 ≥ 80%.

## Rủi ro & dự phòng
| Rủi ro | Dự phòng |
|---|---|
| Form web không cho tạo RET / batch hết hạn | Ghi nhận là kết quả; TC-RET/FEFO chuyển sang quan sát dữ liệu cũ (không Submit) |
| Người khác thao tác trên merchant-demo-2 cùng lúc | Chỉ đối soát trên item `QA-AUTO-`; chụp trước/sau từng bước; nghi nhiễu → làm lại trên item mới |
| STYL deploy giữa chừng | Ghi version mỗi khối; đổi version → dừng, báo PM |
| Hết thời gian trong ngày | Cắt P3 rồi P2; P1 không cắt |
| Phát hiện lộ dữ liệu ngoài phạm vi khi quan sát API | Dừng, chụp bằng chứng, báo chủ văn phòng; không khai thác thêm |
| Phiếu Pending sót lại | Bước dọn dẹp khối 7 |

## Giả định (chờ xác nhận)
- A-07 (Q-07): thực thi gói gọn trong 2026-12-06 theo chỉ đạo Điều phối viên — `plan.md` (mốc M3–M5) cần PM cập nhật.
- A-08 (Q-08): chỉ 3 tài khoản hiện có.
- A-09 (Q-09): dọn dẹp như trên.

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo test plan đợt đánh giá nhanh | qa-manager |
| 2026-12-06 | Thêm ánh xạ kịch bản plan → bộ TC thực tế; chấp nhận `data-log.md` làm nhật ký; trỏ smoke set 30 TC (review vòng 2) | qa-manager |
