# Báo cáo đánh giá & kiểm thử — Quản lý kho (Warehouse), vending-machine
UAT `https://pacific-fsp-uat.styl.solutions/` — CMS v1.12.0.153 — 2026-12-06 — Người chạy: Điều phối viên (trình duyệt, admin/group/merchant)
**Chưa có proposal (Q-01)** → đây là đánh giá *độ đúng và ổn định của hệ thống theo hành vi quan sát được*, **chưa phải kết luận "đạt/không đạt proposal"**.

## 1. Kết luận
**Lõi nghiệp vụ kho hoạt động đúng và nhất quán trên dữ liệu sạch.** Qua 3 checkpoint đối soát, với 4 item và 3 loại phiếu (nhập, xuất, trả), **Warehouse Stock = Σ Remaining các batch = Σ sổ Stock History** ở mọi điểm. Hệ thống không cho xuất vượt tồn, không trừ kho hai lần khi bấm Approve nhiều lần, từ chối duyệt khi hai phiếu tranh một lô, Cancel không đổi tồn. **Nghi vấn lệch tồn O-03 không tái hiện** trên dữ liệu mới.

Điểm cần xử lý trước khi coi là hoàn chỉnh: (1) **lô hết hạn vẫn được xuất mặc định**, (2) **Stock History khó đối soát bằng mắt** (không có chiều ±, hai nghĩa "Write Off"), (3) vài lỗi dữ liệu/hiển thị. Chưa có lỗi Critical. Khuyến nghị: **chưa chốt Go/No-Go** cho đến khi có proposal (Q-01) và trả lời Q-10/Q-11; về kỹ thuật không có blocker.

## 2. Số liệu thực thi
- Đã chạy: chuỗi nhập (6 phiếu) → xuất (11 phiếu, 2 Cancelled/1 bị từ chối duyệt) → trả (3 phiếu, 1 Cancelled) + 4 item, 1 supplier, 2 type tùy biến, kiểm vai trò group/merchant. Chi tiết `execution/results.md`, dữ liệu tạo `test-data/data-log.md`.
- Chưa chạy: ~80/108 TC (P2/P3, supplier sửa/Active, type/validate biên, lọc/phân trang, US-12/13 và phần sửa của US-16 do Q-06, US-17 do Q-02, phân quyền chi tiết do thiếu tài khoản).

| Checkpoint | Kỳ vọng | Thực tế |
|---|---|---|
| CP1 sau nhập | Coca 342 / Aqua 84 / Snack 162 | **Đúng** |
| CP2 sau trả hàng | Coca 302 (W=0) | **Đúng** |
| CP3 cuối | Coca 296 / Aqua 18 / Snack 25 | **Đúng** |
| Sandbox | 10 → 16 (trả 6 + WO 4) → 6 | **Đúng** |

## 3. Phát hiện (xếp theo mức)
| # | Mức | Phát hiện | Trạng thái |
|---|---|---|---|
| B-01 | **High (nếu proposal chặn hàng hết hạn)** | **Withdraw tự gán lô đã hết hạn** (Exp 2026-12-04, hôm nay 12-06), xếp đầu danh sách, không có nhãn "Expired"; hàng hết hạn tính trong số "avail." → có thể xuất đi châm máy | Nghi vấn — chờ Q-11 |
| B-02 | **Medium** | **Stock History không có chiều ±**, và **"Write Off" mang hai nghĩa**: Write Off của phiếu trả (4 lon chưa từng vào kho, không đổi tồn) và Write Off của phiếu xuất (trừ tồn). Cộng trừ sổ theo tên loại ra 12 ≠ tồn 16 → người dùng không đối soát được; có thể là một phần nguyên nhân "lệch" ở `coca 1` | Bug thiết kế/hiển thị — chờ Q-10 |
| B-03 | Medium | **Collected By** trong Stock History hiện người tạo phiếu, khác danh sách Stock Out (`demo01`); dữ liệu cũ cũng vậy | Bug dữ liệu |
| B-04 | Medium | **Phiếu Pending không giữ chỗ**: hai phiếu cùng lấy một lô đều tạo được; lỗi chỉ lộ khi duyệt ("possible concurrent depletion") | Chờ Q-16 (A-16 giả định giữ chỗ) |
| B-05 | Medium | **Tài khoản group** không bị chặn bằng route guard ở màn kho/chi tiết phiếu (ẩn menu nhưng mở được URL); API trả **HTTP 200 kèm lỗi** `FSP-ErrorCode 2002`. **Không lộ dữ liệu** | Hạ từ High (O-21) |
| B-06 | Medium | **Một item không thêm được hai lần vào một phiếu nhập** → muốn nhập 2 lô khác hạn của cùng item phải tạo 2 phiếu | Chờ BA xác nhận |
| B-07 | Medium | Edit Item hiện Description là chữ **"undefined"** khi item chưa có mô tả (có thể lưu chữ này nếu bấm Save) | Đã thấy ở item cũ; chưa thử Save |
| B-08 | Low–Medium | Hộp thoại **Change Password** hiện lại mỗi lần tải trang sau khi đã Skip | |
| B-09 | Low | Hàng trả về **mất hạn dùng** (batch RET "Exp: —"); form trả hàng nhận hạn dùng nhưng không lưu | Chờ Q-10 |
| B-10 | Low | Form Stock Out luôn mở với **2 dòng nháp lạ** (`coca 1`, `coca 2`) làm Submit âm thầm thất bại | |
| B-11 | Low | Số lượng yêu cầu vượt tồn/âm/0/số lẻ **không báo lỗi tại ô**; chỉ chặn khi bấm Add (đúng chức năng) | Hạ từ O-12 |
| B-12 | Low | Số phiếu tự sinh theo ngày tạo, không theo Receipt Date; Stock History hiện giờ tạo thật, danh sách hiện Receipt Date | O-06 |
| B-13 | Low | Merchant ở Stock In/Supplier không có dấu `*` nhưng bắt buộc; thuật ngữ không thống nhất (Sell-In/Stock In; Van Return/Operator Return) | |
| B-14 | Low | "Xem" phiếu xuất dùng route `/sellout/edit/{id}`; số phiếu **trùng** được chấp nhận giữa 2 merchant (O-07, có thể theo thiết kế) | Chờ Q-13 |

## 4. Chưa xác minh được
- **Lệch 18 đơn vị còn lại ở `coca 1`** (274 so với 256 sau khi loại Write Off của phiếu trả) là dữ liệu lịch sử, không tái hiện trên dữ liệu sạch → cần STYL/BA giải thích hoặc dữ liệu cũ do thao tác ngoài hệ thống.
- App mobile/terminal (Operator/Van) và ảnh hưởng tới slot máy, cảnh báo tồn thấp, Reset Sold Count (Q-02/Q-06).
- Ma trận 10 quyền WAREHOUSE × vai trò; luồng kho của group/merchant có merchant bật kho (cần thêm tài khoản — Q-08).
- `demo01`: dùng làm Operator như dữ liệu sẵn có; chưa xác nhận là tài khoản test.

## 5. Đề xuất
1. Chủ văn phòng gửi **proposal** (Q-01) và trả lời **Q-10, Q-11, Q-16** để chốt B-01/B-02/B-04.
2. Báo STYL: B-01 (chặn hoặc cảnh báo lô hết hạn, ưu tiên FEFO), B-02 (thêm cột chiều/ghi chú), B-03, B-07.
3. Cấp thêm tài khoản (Q-08) và mở Q-06 để test tiếp phân quyền, bật/tắt Inventory Support, slot/cảnh báo.
4. Đổi mật khẩu 3 tài khoản UAT sau đợt test.

---

## Cập nhật 2026-12-06 — sau khi chủ văn phòng trả lời nhóm A (Q-10, Q-11, Q-16, Q-21/22, Q-23)

| Mục | Kết luận mới | Căn cứ |
|---|---|---|
| B-01 (xuất lô hết hạn) | **Đóng — đúng thiết kế (Q-11)**. Đề nghị (Low): thêm nhãn "Expired" cho lô quá hạn | Chủ văn phòng: cho phép |
| Thứ tự phân lô (FIFO/FEFO) | **FEFO** cho cả Withdraw và Write Off: lô không có hạn lên đầu, sau đó hạn gần → hạn xa. Kiểm lại ngày 2026-12-06 trên Coca (RET-20261206-0001 không hạn → C002 hạn 2026-12-13 → C001 hạn 2027-06-30) và Snack (lô hết hạn lên đầu) | Quan sát form Stock Out Add |
| Lưu ý FEFO | Lô hàng trả (RET) không có hạn dùng nên **luôn lên đầu danh sách** dù có thể là hàng gần hết hạn (liên quan B-09) | Quan sát |
| B-02 (Write Off hai nghĩa) | **Hạ xuống Low (UX)**: Write Off trong phiếu RET là hàng hủy không vào kho (đúng Q-10), Write Off ở Stock Out là trừ tồn. Số liệu nhất quán; vấn đề còn lại là Stock History không có dấu ± / chú thích | Q-10 + RET-20261206-0003 |
| B-04 (Pending không giữ chỗ) | **Xác nhận là lỗi, mức Medium–High (Q-16)**: hai phiếu Pending cùng lấy một lô (ví dụ TC-SOUT-027, SO-0001/0002 trên lô còn đúng 10) đều tạo được; số "avail." trên form không trừ phần Pending; phiếu duyệt sau mới bị từ chối ở bước Approve. Hệ thống không âm tồn nhưng không đúng yêu cầu giữ chỗ | Q-16 + kết quả TC-SOUT-027, ST-08 |
| Tự duyệt phiếu (Q-23) | Được nếu có quyền — đúng với quan sát (admin tạo và duyệt cùng phiếu). **Chưa kiểm được phía "không có quyền"** (cần tài khoản riêng, Q-08) | |
| Inventory Support là điều kiện (Q-21) | **PASS**: dropdown Merchant ở Stock In/Out chỉ liệt kê 3/382 merchant (merchant-demo-1, merchant-demo-2, VendingNormal_V11_3) | Quan sát |
| Phạm vi dữ liệu theo vai trò (Q-22) | **Chưa kiểm được** cho group và merchant: tài khoản `grouptest`/`pulsemode01` không gắn merchant bật Inventory Support. Cần tài khoản thuộc merchant-demo-2 (Q-08) | |

Ghi chú: từ nay mọi dữ liệu nhập lên UAT viết bằng tiếng Anh (yêu cầu của chủ văn phòng); dữ liệu `QA-AUTO` đã tạo trước đó giữ nguyên.
