# TC-RET-004 — Phiếu nhập Completed/Cancelled không thể Approve/Cancel lại
- **Story/AC**: US-06 AC-06-05; US-05 AC-05-04
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau ST-14)

## Điều kiện tiên quyết
RT-01 Completed, RT-02 Cancelled, IN-01 Completed. Ghi ITM-C tồn hiện tại = T.
## Dữ liệu test
RT-01, RT-02, IN-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem 3 phiếu ở danh sách và chi tiết | Không nút Approve/Cancel/Sửa/Xóa [A-24] |
| 2 | Mở 2 tab, cả hai đang hiện một phiếu RET Pending (dùng phiếu phụ ở mục Ghi chú): Cancel ở tab 1, rồi Approve ở tab 2 (không tải lại) | Tab 2 báo lỗi trạng thái; phiếu giữ Cancelled; tồn item của phiếu không đổi |
| 3 | ITM-C | = T |

## Ghi chú
Bước 2 dùng phiếu phụ: RET M2, ITM-X Loose 2, Desc `QA-AUTO-stale tab`.
