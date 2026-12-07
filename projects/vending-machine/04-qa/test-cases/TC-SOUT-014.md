# TC-SOUT-014 — Xuất vượt tồn của item bị chặn (O-12)
- **Story/AC**: US-08 AC-08-07
- **Loại**: Boundary / Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-10b (ITM-C = 282, không phiếu Pending)

## Điều kiện tiên quyết
ITM-C avail 282 (C1 246, C2 36). Ghi số phiếu SO M2 = N. Phần Submit chạy trên ITM-X (tồn T, avail T).
## Dữ liệu test
ITM-C: 282, 283, 1000. ITM-X: T + 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Withdraw ITM-C, Required 282 (C1 246 + C2 36) | Hợp lệ, nút Add bật (không Submit) |
| 2 | Required 283 | Báo lỗi vượt tồn ngay; nút Add disabled |
| 3 | Required 1000; sau đó xóa dòng và **rời form ITM-C, không Submit** (dù Add được — O-12) | Như bước 2 |
| 4 | Phiếu mới: Withdraw, demo01, Desc `QA-AUTO-vượt tồn`, **ITM-X** Required T+1; bấm Add | Bị chặn. O-12: nếu Add được → làm bước 5 |
| 5 | Submit | Bắt buộc bị chặn với thông báo rõ; không tạo phiếu |
| 6 | Nếu phiếu được tạo: ghi số, phân bổ batch; **không Approve** trước khi ghi lại; thử Approve | Approve phải thất bại, phiếu giữ Pending [A-16]; sau đó Cancel. Nếu Approve thành công/tồn âm → bug Critical |
| 7 | Tồn ITM-C, ITM-X | 282 và T; số phiếu SO = N |
