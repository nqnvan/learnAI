# TC-SOUT-020 — SO Completed/Cancelled không còn hành động
- **Story/AC**: US-09 AC-09-10, AC-09-11
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau ST-16)

## Điều kiện tiên quyết
OUT-01 Completed, OUT-02 Cancelled. Ghi tồn ITM-C = T.
## Dữ liệu test
OUT-01, OUT-02.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Danh sách và chi tiết OUT-01 | Không Approve/Cancel/Sửa/Xóa [A-24] |
| 2 | Danh sách và chi tiết OUT-02 | Như trên; Status Cancelled |
| 3 | ITM-C | = T |
