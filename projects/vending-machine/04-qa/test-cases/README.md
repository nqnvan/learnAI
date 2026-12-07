# Test case — Quản lý kho (Warehouse), UAT CMS Pacific v1.12.0.153

- **Người viết**: qa-test-designer — **Ngày**: 2026-12-06 — **Trạng thái review**: P1 Ready: `Approved (lead)` 2026-12-06 — chờ qa-manager vòng 2; P2/P3: In Review
- **Dữ liệu**: `04-qa/test-data/realistic-dataset.md` (viết tắt DS), `long-strings.md`, `unicode-strings.md`, `files/invalid-image.txt`
- **Truy vết**: `04-qa/test-cases/_traceability.md`

## Quy ước kết quả
- `[A-xx]` = kỳ vọng theo giả định của câu hỏi **không chặn**: chạy và so; lệch → ghi "nghi vấn, chờ Q-xx".
- `Chờ Q-xx` = bước **không tính pass/fail** (chỉ thu số liệu) cho tới khi Q-xx chốt; giá trị trong ngoặc là đề xuất.
- "Pass/fail ngay" = bất biến không phụ thuộc câu hỏi mở (vd Warehouse Stock = Σ Remaining, không tồn âm).
- Q-01 (proposal) chưa có: bug nghiệp vụ ghi "Nghi vấn — chờ proposal".
- Ràng buộc: không bật/tắt Inventory Support, không sửa Access Level/User, không Reset All Sold Count, không sửa slot/Notification (Q-06).

## Tổng hợp
| Ưu tiên | Tổng | Ready | Blocked |
|---|---|---|---|
| P1 | 75 | 67 | 8 |
| P2 | 27 | 24 | 3 |
| P3 | 6 | 6 | 0 |
| **Tổng** | **108** | **97** | **11** |

> qa-lead 2026-12-06: TC-TYP-005 chuyển `Blocked (Q-03)` (payload XSS lưu vĩnh viễn trên UAT dùng chung). Các bước XSS của SUP-005 (bước 5), SIN-017 (bước 3) và bước 4, 7 của TYP-004 cũng không chạy. Review vòng 1: `04-qa/reviews/2026-12-06-lead-review.md` (gồm **smoke execution set**).

## Thứ tự thực thi đề xuất
Xương sống là chuỗi ST-xx ở DS mục 5. Điền số phiếu thật vào DS mục 6 ngay khi tạo.

| Pha | Mốc | TC (theo thứ tự) |
|---|---|---|
| 0. Chỉ đọc | trước khi tạo dữ liệu | MER-001, SIN-001, SIN-002, SOUT-001, TYP-001, STK-008 |
| A. Chuẩn bị (ST-00) | | SUP-001 → SUP-002 → SUP-004 → SUP-003 → ITM-001 → SOUT-025 (tạo IN-X) → TYP-002 → TYP-003 → STK-001 → SOUT-003 |
| B1. Nhập hàng | ST-01..05 | SIN-003 → SIN-013 → SIN-004 → SIN-005 → SIN-006 → SIN-007 → **STK-002 (CP1)** |
| B2. Tại CP1 (không Submit) | | STK-009, SOUT-012, SOUT-013, SIN-023, SLOT-001 (bước 1), SCOPE-002 (ST-05b, làm luôn OUT-M1) |
| B3. Withdraw / Cancel | ST-06..10 | SOUT-005 → SOUT-006 (+ PERM-005, SLOT-001 bước 2) → SOUT-007 (+ STK-007 bước 1) → SOUT-008 (+ STK-007 bước 2) → SOUT-014 |
| B4. Operator Return | ST-11..14 | RET-001 (+ STK-007 bước 3) → RET-003 (+ STK-007 bước 4) → RET-002 → **STK-003 (CP2)** → SIN-022 → RET-004 |
| B5. Write Off / Withdraw | ST-15..20 | SOUT-009 → SOUT-020 → SOUT-011 (trước ST-17) → SOUT-016 → SOUT-010 → SOUT-015 (bước 1-3) |
| B6. Biên & type tùy biến | ST-21..28 | SOUT-017 → SOUT-018 → TYP-006 → SOUT-019 → SOUT-015 (bước 4-6) |
| B7. **Đối soát cuối (CP3)** | sau ST-28 | **STK-004 → STK-005** → STK-006 → SIN-021 → SOUT-023 → SIN-024 → ITM-003 → SCOPE-001 |
| C. Negative P1 trên sandbox (có thể xen khi chờ, sau IN-X) | | SIN-008, 009, 010, 011, 012, 014; SOUT-002, 004, 027; TYP-004; ITM-002 |
| D. Vai trò khác (đổi tài khoản) | sau B7 | SCOPE-003, SCOPE-004 |
| E. P2/P3 | còn thời gian | SIN-015..020; SOUT-021, 022, 024, 026; RET-005, 006; TYP-005, 007; SUP-005, 006, 007; ITM-005, 006, 007; STK-010, 011; PERM-001; SLOT-003 |
| F. Cuối phiên | | ITM-004 (rủi ro xóa ITM-X) → Cancel mọi phiếu Pending do QA tạo (DS mục 8) |

Nếu thiếu thời gian: A → B (toàn bộ) → C → D.

## Danh sách TC
| ID | Tiêu đề | Story / AC | Ưu tiên | Thực thi |
|---|---|---|---|---|
| TC-SUP-001 | Tạo supplier hợp lệ | AC-01-01, 01-03 | P1 | Ready |
| TC-SUP-002 | Bỏ trống Code/Name | AC-01-04 | P1 | Ready |
| TC-SUP-003 | Trùng Code/Name; trùng khác merchant | AC-01-05 | P1 | Ready |
| TC-SUP-004 | Bỏ trống Merchant (O-24) | AC-01-03, 01-04 | P1 | Ready |
| TC-SUP-005 | Độ dài, Unicode, XSS | AC-01-06 | P2 | Ready |
| TC-SUP-006 | Update, Merchant khóa, Active | AC-01-07, 01-08, 02-15 | P2 | Ready |
| TC-SUP-007 | Lọc, rỗng, không nút xóa | AC-01-01, 01-02, 01-09 | P2 | Ready |
| TC-ITM-001 | Tạo item mới, tồn 0 | AC-15-01, 10-01, 03-01 | P1 | Ready |
| TC-ITM-002 | Description "undefined" (O-11) | AC-15-03 | P1 | Ready |
| TC-ITM-003 | Sửa giá item có tồn | AC-15-02 | P1 | Ready |
| TC-ITM-004 | Xóa item còn tồn; đổi merchant | AC-15-04, 15-07 | P1 | Ready |
| TC-ITM-005 | Xóa item tồn 0 có Pending / lịch sử | AC-15-05, 15-06 | P2 | Ready |
| TC-ITM-006 | Inventory Image | AC-15-08 | P2 | Ready |
| TC-ITM-007 | Lọc/sắp xếp/phân trang item | AC-15-09 | P3 | Ready |
| TC-TYP-001 | Type hệ thống theo chiều | AC-04-01, 02-04, 07-03 | P1 | Ready |
| TC-TYP-002 | Tạo type IN | AC-04-02, 04-03 | P1 | Ready |
| TC-TYP-003 | Tạo type OUT cùng tên | AC-04-02, 04-03 | P1 | Ready |
| TC-TYP-004 | Tên type không hợp lệ | AC-04-04..06 | P1 | Ready |
| TC-TYP-005 | XSS tên type | AC-04-07 | P2 | Blocked (Q-03) |
| TC-TYP-006 | Ledger ghi type tùy biến | AC-04-10, 11-02, 09-07 | P1 | Ready |
| TC-TYP-007 | Sửa/xóa type | AC-04-09, 04-11 | P3 | Ready |
| TC-SIN-001 | Form, lookup Merchant | AC-02-01, 02-02, 12-04 | P1 | Ready |
| TC-SIN-002 | Type cần Merchant | AC-02-03, 02-04 | P1 | Ready |
| TC-SIN-003 | IN-01 thùng + lẻ, số nhập tay | AC-02-11, 03-02, 03-13, 10-03 | P1 | Ready |
| TC-SIN-004 | IN-02 hai dòng khác hạn | AC-03-11 | P1 | Ready |
| TC-SIN-005 | IN-03 số tự sinh | AC-02-06 | P1 | Ready |
| TC-SIN-006 | IN-04 lô hạn gần | AC-03-10, 03-13 | P1 | Ready |
| TC-SIN-007 | IN-05 type tùy biến, chỉ lẻ | AC-03-03, 04-10 | P1 | Ready |
| TC-SIN-008 | Carton thiếu Unit Per Carton | AC-03-04 | P1 | Ready |
| TC-SIN-009 | Total = 0 | AC-03-05 | P1 | Ready |
| TC-SIN-010 | Số âm/thập phân/chữ/vượt biên | AC-03-06 | P1 | Ready |
| TC-SIN-011 | Expiry ≤ ngày nhập (O-14) | AC-03-08..10 | P1 | Ready |
| TC-SIN-012 | Không item | AC-02-10, 03-12 | P1 | Ready |
| TC-SIN-013 | Trùng số phiếu | AC-02-07 | P1 | Ready |
| TC-SIN-014 | Ngày tương lai / trống | AC-02-12, 02-13 | P1 | Ready |
| TC-SIN-015 | Merchant bắt buộc (O-02) | AC-02-05 | P2 | Ready |
| TC-SIN-016 | Định dạng Batch No. | AC-02-09 | P2 | Ready |
| TC-SIN-017 | Description dài / XSS | AC-02-17 | P2 | Ready |
| TC-SIN-018 | Double submit | AC-02-16 | P2 | Ready |
| TC-SIN-019 | Unit Price | AC-03-07 | P2 | Ready |
| TC-SIN-020 | Sửa/xóa dòng, đổi Merchant | AC-03-12, 02-14 | P2 | Ready |
| TC-SIN-021 | Remaining vs Received (O-04) | AC-05-06, 05-07, 05-09 | P1 | Ready |
| TC-SIN-022 | Bộ lọc Stock In | AC-05-01, 02, 04, 05, 10 | P1 | Ready |
| TC-SIN-023 | Lọc khoảng ngày | AC-05-03 | P2 | Ready |
| TC-SIN-024 | Giờ, sắp xếp, phân trang (O-06) | AC-05-08, 05-12 | P3 | Ready |
| TC-RET-001 | Tạo RET Pending | AC-06-01, 06-02 | P1 | Ready |
| TC-RET-002 | Approve RET có Write Off | AC-06-03, 06-10 | P1 | Ready (Chờ Q-10) |
| TC-RET-003 | Cancel RET | AC-06-04 | P1 | Ready |
| TC-RET-004 | Trạng thái cuối | AC-06-05 | P1 | Ready |
| TC-RET-005 | W > R, W âm | AC-06-07 | P2 | Ready (Chờ Q-10) |
| TC-RET-006 | Double approve RET | AC-06-06 | P2 | Ready |
| TC-SOUT-001 | Form Stock Out | AC-07-01..03 | P1 | Ready |
| TC-SOUT-002 | Operator None (O-15) | AC-07-04 | P1 | Ready |
| TC-SOUT-003 | Danh sách Operator | AC-07-05, 14-06 | P1 | Ready |
| TC-SOUT-004 | Không item | AC-07-06 | P1 | Ready |
| TC-SOUT-005 | OUT-01 tạo Pending | AC-07-07, 07-08, 10-04 | P1 | Ready |
| TC-SOUT-006 | Approve OUT-01 | AC-09-04 | P1 | Ready |
| TC-SOUT-007 | Giữ chỗ avail | AC-08-10 | P1 | Ready |
| TC-SOUT-008 | Cancel OUT-02 | AC-09-05, 08-11 | P1 | Ready |
| TC-SOUT-009 | Write Off hư hỏng | AC-09-06 | P1 | Ready |
| TC-SOUT-010 | Write Off lô hết hạn | AC-07-09, 08-06 | P1 | Ready |
| TC-SOUT-011 | Withdraw lô hết hạn (O-13) | AC-08-05 | P1 | Ready (Chờ Q-11) |
| TC-SOUT-012 | Thứ tự FEFO | AC-08-02, 08-03 | P1 | Ready (Chờ Q-11) |
| TC-SOUT-013 | Tự phân bổ | AC-08-04 | P1 | Ready (Chờ Q-11) |
| TC-SOUT-014 | Vượt tồn item (O-12) | AC-08-07 | P1 | Ready |
| TC-SOUT-015 | Biên tồn một lô; xuất nốt | AC-08-08 | P1 | Ready |
| TC-SOUT-016 | OUT-04 Withdraw snack | AC-09-04 | P1 | Ready |
| TC-SOUT-017 | Xuất đúng bằng Rem lô | AC-08-08, 08-14, 10-06 | P1 | Ready |
| TC-SOUT-018 | OUT-07 type tùy biến | AC-09-07 | P1 | Ready |
| TC-SOUT-019 | Không duyệt 2 lần | AC-09-09 | P1 | Ready |
| TC-SOUT-020 | Completed/Cancelled bất biến | AC-09-10, 09-11 | P1 | Ready |
| TC-SOUT-021 | Required Quantity sai | AC-08-09 | P2 | Ready |
| TC-SOUT-022 | Item lặp trên phiếu | AC-08-12 | P2 | Ready |
| TC-SOUT-023 | Danh sách, lọc, chi tiết SO | AC-09-01..03 | P2 | Ready |
| TC-SOUT-024 | Ngày tương lai, double submit | AC-07-11, 07-12 | P2 | Ready |
| TC-SOUT-025 | Item avail 0 + tạo IN-X | AC-08-14 | P2 | Ready |
| TC-SOUT-026 | Đổi Merchant, tìm gần đúng | AC-07-10, 08-01 | P3 | Ready |
| TC-SOUT-027 | Tồn đổi giữa chừng | AC-08-13, 09-08 | P1 | Ready |
| TC-STK-001 | Baseline tồn 0 | AC-10-01, 11-01 | P1 | Ready |
| TC-STK-002 | CP1 sau nhập | AC-10-01, 10-03 | P1 | Ready |
| TC-STK-003 | CP2 sau RET | AC-11-07, 10-09 | P1 | Ready (Chờ Q-10) |
| TC-STK-004 | Đối soát cuối AQUA, SNACK | AC-11-07 | P1 | Ready |
| TC-STK-005 | Đối soát cuối COCA (O-03) | AC-11-07, 11-08 | P1 | Ready (Chờ Q-10) |
| TC-STK-006 | Cột, dấu, Date, Collected By | AC-11-01, 03..05 | P1 | Ready |
| TC-STK-007 | Pending/Cancelled trong ledger | AC-11-06 | P1 | Ready (Chờ Q-10) |
| TC-STK-008 | coca 1 có sẵn (O-03) | AC-11-08, 06-09, 10-02 | P1 | Ready (Chờ Q-10) |
| TC-STK-009 | Nhãn Expired / Expiring soon | AC-10-05 | P2 | Ready |
| TC-STK-010 | Merchant Group; merchant tắt kho | AC-10-07, 10-10, 14-08 | P2 | Ready |
| TC-STK-011 | Nhiều batch, phân trang history | AC-10-08, 11-09, 11-10 | P3 | Ready |
| TC-SCOPE-001 | Admin thấy mọi merchant | AC-14-01 | P1 | Ready |
| TC-SCOPE-002 | Cô lập M1/M2, trùng số (O-07) | AC-02-07, 14-06 | P1 | Ready |
| TC-SCOPE-003 | Group truy cập URL (O-21) | AC-14-02, 14-04, 13-03 | P1 | Ready (Chờ Q-21/Q-22) |
| TC-SCOPE-004 | Merchant chưa bật kho bị chặn | AC-14-03, 14-04 | P1 | Ready |
| TC-SCOPE-005 | Group có merchant bật kho | AC-14-02, 04..07 | P1 | Blocked (Q-06, Q-08) |
| TC-SCOPE-006 | Tài khoản merchant-demo-2 | AC-14-03, 05, 06 | P1 | Blocked (Q-06, Q-08) |
| TC-MER-001 | Cột Inventory Support khớp lookup | AC-12-01, 12-04 | P1 | Ready |
| TC-MER-002 | Bật cờ, mặc định | AC-12-02, 12-03 | P1 | Blocked (Q-06) |
| TC-MER-003 | Tắt khi Pending/còn tồn; bật lại | AC-12-05..08 | P1 | Blocked (Q-06) |
| TC-MER-004 | Submit sau khi bị tắt | AC-12-10 | P2 | Blocked (Q-06) |
| TC-PERM-001 | Xem nhóm quyền | AC-13-01, 13-10 | P2 | Ready |
| TC-PERM-002 | Ma trận quyền | AC-13-02..05 | P1 | Blocked (Q-06, Q-21) |
| TC-PERM-003 | Quyền Supplier / Types | AC-01-10, 04-08, 13-06 | P1 | Blocked (Q-06, Q-21) |
| TC-PERM-004 | Quyền duyệt | AC-06-08, 09-12, 13-07 | P1 | Blocked (Q-06, Q-21) |
| TC-PERM-005 | Tự duyệt phiếu (ghi nhận) | AC-13-08, 09-13 | P2 | Ready (Chờ Q-23) |
| TC-PERM-006 | Thu hồi quyền | AC-13-09 | P2 | Blocked (Q-06, Q-21) |
| TC-SLOT-001 | Withdraw không đổi slot (chỉ xem) | AC-16-02 | P2 | Ready |
| TC-SLOT-002 | Slot, Reset, Notification | AC-16-01, 03, 04, 06 | P1 | Blocked (Q-06) |
| TC-SLOT-003 | Smoke module liên quan | AC-16-05, 07..09, 15-11 | P3 | Ready |

## Ghi chú cho qa-lead
- TC Supplier viết theo UI thật (`00-exploration/inventory-observations.md` mục 6: Merchant, Supplier Code, Supplier Name, Active; không nút xóa), **không theo A-26**. AC-01-03/06/08/09 trong US-01 cần BA cập nhật (O-23, O-24).
- Chưa phủ: AC-02-08 (sinh số đồng thời), AC-03-14 (item khác merchant qua API), AC-15-10 (chỉ ghi chú trong SLOT-002, Blocked), toàn bộ US-17 (Draft, Q-02).
- Form Operator Return chưa được quan sát: RET-001 phải ghi lại trường thật trước khi chốt số kỳ vọng.
