# Test Strategy — vending-machine: Đánh giá Quản lý kho (CMS Pacific v1.12.0.153, UAT)
- **Tác giả**: qa-manager
- **Ngày**: 2026-12-06
- **Trạng thái**: `Approved` (qa-manager, 2026-12-06). Kết luận "đạt/không đạt proposal" vẫn **chờ Q-01**.
- **Đầu vào**: `00-brief.md`, `plan.md`, `open-questions.md` (Q-01..Q-30), `00-exploration/*.md` (O-01..O-22), `01-requirements/prd.md`, `01-requirements/stories/US-01..US-17`
- **Loại đợt**: đánh giá nhanh hệ thống có sẵn. Không có mã nguồn, không có proposal, không có tài liệu API. Yêu cầu dựng ngược từ UI.

## Mục tiêu chất lượng
1. **Toàn vẹn tồn kho**: trên item test do QA tạo, `Warehouse Stock` = Σ Remaining các batch = giá trị tính tay từ chuỗi phiếu QA đã tạo, **sai lệch = 0** sau mỗi bước. Đây là trọng tâm số 1.
2. **Không xuất vượt tồn, không làm Remaining âm**; ghi nhận hành vi batch hết hạn và thứ tự FEFO (O-05, O-12, O-13).
3. **Approve/Cancel đúng trạng thái và đúng tác động tồn** (Pending → Completed/Cancelled, một chiều).
4. **Phạm vi dữ liệu và route guard** ở mức quan sát được với tài khoản hiện có (O-21).
5. Mỗi quan sát O-01..O-22 có kết luận: bug / không phải bug / chờ Q-xx.

## Phạm vi test (in/out)
| In scope (đợt này) | Out of scope |
|---|---|
| Functional manual trên web CMS: Stock In (US-02, 03, 05), Operator Return trên web (US-06), Stock Out (US-07, 08, 09), Warehouse Stock / Stock History (US-10, 11), Supplier & Type (US-01, 04), hồi quy Item (US-15) | App mobile Operator / Terminal / Van — US-17 (chờ Q-02) |
| Đối soát dữ liệu (reconciliation) trên item `QA-AUTO-` | Performance, Security testing, Pentest (chờ Q-03) |
| Quan sát API qua network của trình duyệt (chỉ đọc) để kiểm phân quyền/phạm vi dữ liệu | Automation (chờ Q-08) |
| US-14 với tài khoản group/merchant **hiện có** (O-21) | Thao tác cấu hình chưa được phép (Q-06): bật/tắt Inventory Support, sửa/tạo Access Level & User, Reset All Sold Count, sửa slot/Notification Setting |
| Đọc lại (read-only) đối soát coca 1 / merchant-demo-2 (O-03) | Tạo/sửa/Approve/Cancel dữ liệu không do QA tạo; mọi merchant ngoài merchant-demo-1/2 |

## Các loại test & người phụ trách
| Loại | Cần? | Lý do | Agent | Tiêu chí đạt |
|---|---|---|---|---|
| Functional (manual) trên UI | **Có — chính** | Hệ thống có sẵn, chỉ truy cập qua web | Thiết kế: `qa-test-designer`; thực thi: **Điều phối viên qua trình duyệt** (agent không có trình duyệt), `qa-manual-tester` ghi kết quả/bug từ bằng chứng | 100% TC P1 không Blocked đã chạy; mọi Fail có bug kèm bằng chứng |
| Đối soát dữ liệu (reconciliation) | **Có — trọng tâm** | O-03 lệch 31 đơn vị; rủi ro R-02 | như trên | Bảng đối soát từng bước có số liệu; sai lệch = 0 hoặc có bug High kèm phép tính |
| Quan sát API qua network (chỉ đọc) | **Có — giới hạn** | Kiểm route guard / phạm vi dữ liệu (O-21) mà UI che đi | như trên | Ghi URL, HTTP status, có/không có dữ liệu ngoài phạm vi. **Không phải security test chủ động** (xem quy tắc bên dưới) |
| Automation (UI/API) | Không | Đánh giá nhanh một lần; chờ Q-08 | qa-automation | — |
| Performance | Không | Chưa có ủy quyền, chờ Q-03 | qa-performance | — (chỉ ghi chú thời gian phản hồi bất thường nếu thấy rõ, không đo) |
| Security testing | Không | Chờ Q-03; chưa có `04-qa/security/scope.md` | qa-security | — |
| Pentest | Không | Chờ Q-03 | qa-pentest | — |

**Quy tắc quan sát API (bắt buộc)**:
- Chỉ đọc lưu lượng do thao tác UI bình thường sinh ra (DevTools → Network): URL, method, status, nội dung trả về.
- Được mở **route UI** bằng thanh địa chỉ (vd `/CMS/inventory`, `/CMS/inventory/add`, URL chi tiết phiếu) — chỉ dùng ID của bản ghi `QA-AUTO-` do QA tạo.
- **Không**: sửa/phát lại request, đổi tham số/ID trong API, gọi API bằng công cụ (curl/Postman/Burp), fuzz, dò ID, gửi bất kỳ request ghi (POST/PUT/DELETE) bằng tài khoản ngoài phạm vi.
- Nếu thấy dữ liệu của merchant ngoài phạm vi tài khoản → **dừng khai thác thêm**, chụp bằng chứng, ghi bug, báo chủ văn phòng ngay.

## Phân tích rủi ro → độ sâu test
| Rủi ro | Mức | Story | Độ sâu |
|---|---|---|---|
| R-02 Lệch đối soát (O-03) | Cao | US-10, US-11, US-06 | **Sâu**: chuỗi phiếu có kiểm số sau từng bước; tách bất biến độc lập Q-10 (pass/fail) và phần phụ thuộc Q-10 (ghi số, "Chờ Q-10") |
| R-03 Batch hết hạn / FEFO / vượt tồn (O-05, O-12, O-13, O-14) | Cao | US-08, US-03 | **Sâu**: biên avail. (=, +1), nhiều batch khác hạn, batch hết hạn, 2 phiếu Pending tranh cùng batch |
| Approve/Cancel & double-submit | Cao | US-09, US-06 | **Sâu**: tác động tồn khi Pending/Approve/Cancel; bấm Approve 2 lần; Approve khi tồn đã không đủ |
| Phân quyền / phạm vi dữ liệu (O-21) | Cao | US-14, US-13 | **Trung bình, quan sát**: chỉ với tài khoản hiện có; kỳ vọng chờ Q-21/Q-22 |
| Stock In tạo batch, số phiếu, validation | Cao | US-02, US-03 | **Vừa**: luồng chính + validation chính (Total, Expiry, trùng số phiếu giữa 2 merchant) |
| Supplier, Type, danh sách/lọc, hồi quy Item | TB | US-01, US-04, US-05, US-15 | **Nhẹ**: luồng chính + 1–2 âm tính |
| UI/nội dung (O-01, O-02, O-16..O-20) | Thấp | — | **Smoke**: ghi nhận khi đi qua |

## Môi trường & dữ liệu test
- **Môi trường**: UAT `https://pacific-fsp-uat.styl.solutions/`, CMS **v1.12.0.153** — ghi version ở đầu mỗi lần chạy; đổi version giữa chừng → dừng, báo PM.
- **Trình duyệt**: Chrome (Điều phối viên), DevTools Network bật khi chạy TC phân quyền.
- **Tài khoản**: admin, group, merchant hiện có (thông tin đăng nhập chỉ ở `.secrets/` của dự án, **không ghi vào tài liệu**). Hạn chế: tài khoản group/merchant hiện có **không gắn merchant bật Inventory Support** → không kiểm được luồng kho từ góc nhìn group/merchant có kho.
- **Merchant**:
  - **merchant-demo-2 — chính**: toàn bộ chuỗi đối soát, batch/FEFO, Approve/Cancel.
  - **merchant-demo-1 — phụ / đối chứng cô lập**: 1 item + 1 phiếu nhỏ để kiểm dữ liệu không lẫn giữa merchant, trùng số phiếu nhập tay giữa merchant (O-07).
- **Item sạch**: tạo item mới tiền tố `QA-AUTO-` (vd `QA-AUTO-RECON-A`, `QA-AUTO-FEFO-B`, `QA-AUTO-ISO-1` ở demo-1) → tồn ban đầu 0, ledger rỗng, không bị nhiễu bởi dữ liệu cũ. **Không** dựa vào coca 1 để kết luận pass/fail (chỉ đọc lại O-03).
- **Đánh dấu**: `QA-AUTO-` trong tên item/supplier/type và trong Description của mọi phiếu.
- **Nhật ký**: `04-qa/test-data/data-log.md` — mỗi bản ghi: thời điểm, tài khoản (vai trò), merchant, số phiếu, item, số lượng, trạng thái cuối.
- **Ảnh chụp số liệu trước/sau** mỗi bước đối soát (Warehouse Stock, batch Rem, Stock History).
- **Dọn dẹp cuối ngày (A-09)**: Cancel mọi phiếu Pending do QA tạo còn lại; giữ phiếu Completed có `QA-AUTO-`; không xóa item còn tồn.

### Bất biến đối soát (dùng cho TC-RECON)
| # | Bất biến | Phụ thuộc Q-10? | Cách tính |
|---|---|---|---|
| INV-1 | Warehouse Stock = Σ Rem các batch của item | Không | Đọc cột Warehouse Stock + danh sách batch |
| INV-2 | Sau SI Purchase In tổng N: tồn tăng đúng N, batch mới Rem = N | Không | Trước/sau |
| INV-3 | SO Pending: tồn **không giảm** (A-16); SO Approve: tồn giảm đúng Σ allocation, đúng batch đã chọn | Không (thời điểm trừ theo A-16 — nếu khác thì "Nghi vấn") | Trước/Pending/sau Approve |
| INV-4 | SO Cancel: tồn không đổi | Không | Trước/sau |
| INV-5 | Remaining không bao giờ âm; không Approve được phần vượt tồn | Không | Biên avail. |
| INV-6 | Δ ledger (Stock History) của bước SI/SO Approve = Δ tồn | Không | Dòng mới trong Stock History |
| INV-7 | Ledger có/không dòng cho SO Pending/Cancelled | **Có** → "Chờ Q-10" | Ghi nhận |
| INV-8 | Tác động tồn của RET (R, W) khi Approve | **Có** → "Chờ Q-10" | Ghi số thực tế, không tính pass/fail |

## Phân loại mức độ bug
Theo `office/workflow.md` mục 6, cụ thể hóa cho đợt này:

| Mức | Định nghĩa | Ví dụ áp dụng |
|---|---|---|
| **Critical** | Mất/hỏng dữ liệu tồn, Remaining âm, chặn luồng chính không đường vòng, lộ hoặc sửa được dữ liệu ngoài phạm vi | Approve làm Remaining âm; Approve 2 lần trừ 2 lần; tài khoản group thấy dữ liệu merchant ngoài group |
| **High** | Chức năng chính sai, đường vòng khó | Lệch đối soát trên item sạch (INV-1..6); cho Approve vượt avail.; route guard thiếu cho group (O-21) có kèm dữ liệu/hành động thực |
| **Medium** | Chức năng phụ sai hoặc đường vòng dễ | Validation Expiry ≤ Receipt Date (O-14); "undefined" lưu vào Description (O-11); bộ lọc sai |
| **Low** | Giao diện, nội dung, gợi ý | Thiếu `*` (O-02/O-17), thuật ngữ (O-16), phân trang (O-18) |

**Nhãn "Nghi vấn — chờ proposal"**: gắn thêm (không thay severity) cho bug mà kỳ vọng dựa trên **giả định A-xx** chứ không phải yêu cầu hiển nhiên — vd không theo FEFO (A-11), cho chọn batch hết hạn cho Withdraw (A-11), Operator "— None —" (A-14). Severity ghi là **severity tạm** và sẽ được chốt lại khi có Q-01/Q-xx. Bug dựa trên bất biến hiển nhiên (INV-1..6, vượt tồn, Remaining âm, double-approve) **không** gắn nhãn này. Trong báo cáo, bug "Nghi vấn" đếm riêng và không tự động là điều kiện No-Go.

## Xử lý TC phụ thuộc câu hỏi
| Tình huống | Cách ghi khi thực thi | Tính pass/fail? |
|---|---|---|
| Câu hỏi **không chặn** (A-xx đang dùng) | Chạy theo giả định; kết quả lệch → bug kèm nhãn "Nghi vấn — chờ proposal" | Có (kết quả tạm) |
| Giá trị mong đợi phụ thuộc câu hỏi **chặn** (Q-10, Q-21, Q-22, Q-23) nhưng thao tác **được phép** | Vẫn chạy, ghi giá trị quan sát; trạng thái bước `Chờ Q-xx` | Không |
| Thao tác **chưa được phép** (Q-06 phần chưa trả lời) hoặc ngoài phạm vi (Q-02) | Không chạy; trạng thái TC `Blocked (Q-xx)` | Không |
| Thiếu tài khoản phù hợp (group/merchant có kho) | `Blocked (Q-08)` | Không |

## Entry / Exit criteria
**Entry (trước khi thực thi)**
- [ ] Strategy + test plan `Approved` (hôm nay).
- [ ] TC P1 viết xong và `Approved` qua qa-lead → qa-manager (`04-qa/reviews/`).
- [ ] UAT truy cập được, version = v1.12.0.153; 3 tài khoản đăng nhập được.
- [ ] merchant-demo-1/2 đang bật Inventory Support (chỉ đọc kiểm tra).
- [ ] `04-qa/test-data/data-log.md` đã tạo.

**Exit (kết thúc đợt)**
- [ ] 100% TC P1 không Blocked đã chạy; ≥ 80% P2 đã chạy (đợt nhanh); P3 tùy thời gian.
- [ ] Bảng đối soát INV-1..INV-8 có số liệu cho mọi bước; mọi sai lệch có bug kèm phép tính và số phiếu.
- [ ] Mọi Fail có bug ở `04-qa/bugs/` trỏ TC; mọi bug Critical/High nêu đích danh trong báo cáo.
- [ ] O-01..O-22 mỗi mục có kết luận.
- [ ] Không còn phiếu Pending do QA tạo; data-log đầy đủ; không có thao tác ngoài merchant-demo-1/2.

**Khuyến nghị QA (giả định A-04, chờ Q-04)**: Đạt từ góc QA khi 0 Critical, 0 High mở (không tính "Nghi vấn"), INV-1..6 lệch = 0. Mọi kết luận ghi kèm "chờ Q-01".

## Chỉ số theo dõi
- Độ phủ AC: số AC có TC / 186 AC; tách AC Quan sát / Giả định / Chờ Q.
- Thực thi: Pass / Fail / Blocked (theo Q-xx) / Chờ Q-xx / Not run — theo P1/P2/P3.
- Bug theo mức (Critical/High/Medium/Low), tách "xác nhận" và "Nghi vấn — chờ proposal".
- Đối soát: số bước đối soát, số bước lệch, tổng sai lệch (đơn vị).
- O-xx: số đã kết luận / 22.
- Perf/sec/pentest: "Không thực hiện — chờ Q-03".

## Giả định (chờ xác nhận)
| Mã | Giá trị đang dùng | Chờ |
|---|---|---|
| A-01 | UI hiện tại là yêu cầu tạm; bug nghiệp vụ gắn "Nghi vấn — chờ proposal" | Q-01 |
| A-03 | Không perf/security/pentest | Q-03 |
| A-04 | Tiêu chí khuyến nghị như mục Exit | Q-04 |
| A-07 | Đánh giá nhanh, thực thi trong 2026-12-06 (theo chỉ đạo Điều phối viên; khác mốc trong `plan.md`) | Q-07 |
| A-08 | Chỉ 3 tài khoản hiện có; không automation | Q-08 |
| A-09 | Cancel Pending QA cuối ngày; giữ Completed `QA-AUTO-` | Q-09 |
| A-11, A-12, A-14, A-16, A-27 | Kỳ vọng FEFO/hết hạn, Expiry, Operator, thời điểm trừ tồn, số lượng — theo PRD | Q-11, Q-12, Q-14, Q-16, Q-27 |

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo strategy cho đợt đánh giá nhanh | qa-manager |
