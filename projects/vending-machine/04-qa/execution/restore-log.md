# Nhật ký thay đổi cài đặt & hoàn nguyên (Q-06)

Phạm vi được phép: merchant/machine thuộc tài khoản group `grouptest`: merchant **Pulse VM v16** (id 381, Merchant Group "Merchant Group Test"), 2 máy: serial **1121** (Offline, Terminal ID rỗng) và **1352** (Online, Terminal 00001121). Mọi thay đổi phải hoàn nguyên sau test.

| Thời điểm | Đối tượng | Cài đặt | Giá trị ban đầu | Giá trị đã đổi | Đã hoàn nguyên? |
|---|---|---|---|---|---|
| 2026-12-06 | Merchant Pulse VM v16 (381) | Inventory Support | TẮT | BẬT (toast "Update inventory support status success"; group tự bật được) | Chưa — phải TẮT lại khi xong |
| 2026-12-06 | Merchant Pulse VM v16 (381) | Inventory Support | BẬT (đã đổi) | TẮT (toast "Update inventory support status success") | **Đã hoàn nguyên** (trạng thái ban đầu = TẮT) |

**Dữ liệu còn lại trên UAT (không xóa được, Q-09):** Supplier `QA-AUTO-SUP-P01` (QA-AUTO Pulse Beverage Wholesale); type Stock In "Purchase In" và type Stock Out "Withdraw" (tự tạo cho merchant 381); Stock In `QA-AUTO-P-INV001` (107 pcs, còn 7); Stock Out SO-20261206-0001 (Completed, 100 pcs), SO-20261206-0002 (Cancelled). Tồn "W1 30min Dose" = 7 (đang bị ẩn vì Inventory Support TẮT).
