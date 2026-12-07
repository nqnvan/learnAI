# Chuỗi dài / giá trị biên — dùng chung

Sinh chuỗi bằng DevTools Console của trình duyệt (mỗi lệnh `copy(...)` đặt chuỗi vào clipboard; dán vào ô cần nhập). Luôn kiểm tra độ dài bằng `.length` trước khi dán.

| ID | Mục đích | Lệnh sinh | Độ dài |
|---|---|---|---|
| LS-01 | Tên type biên hợp lệ (A-20: ≤ 50) | `copy('QA-AUTO-'+'0123456789'.repeat(4)+'01')` | 50 |
| LS-02 | Tên type vượt biên | `copy('QA-AUTO-'+'0123456789'.repeat(4)+'012')` | 51 |
| LS-03 | Supplier Name 100 ký tự (UI chưa rõ giới hạn — chờ Q-26) | `copy('QA-AUTO-'+'0123456789'.repeat(9)+'01')` | 100 |
| LS-04 | Supplier Name 101 ký tự | `copy('QA-AUTO-'+'0123456789'.repeat(9)+'012')` | 101 |
| LS-05 | Batch/Invoice No. biên hợp lệ (A-27: ≤ 50) | `copy('QA-AUTO-INV-'+'0'.repeat(38))` | 50 |
| LS-06 | Batch/Invoice No. vượt biên | `copy('QA-AUTO-INV-'+'0'.repeat(39))` | 51 |
| LS-07 | Description biên hợp lệ (≤ 500) | `copy('QA-AUTO-'+'x'.repeat(492))` | 500 |
| LS-08 | Description vượt biên | `copy('QA-AUTO-'+'x'.repeat(493))` | 501 |
| LS-09 | Supplier Code dài (UI chưa rõ giới hạn — chờ Q-26) | `copy('QA-AUTO-'+'C'.repeat(93))` | 101 |
| LS-10 | Type tên vô nghĩa 51 ký tự giống O-08 — **không dùng trên UAT** (không có tiền tố `QA-AUTO`, type không xóa được; qa-lead 2026-12-06) | `copy('m'.repeat(51))` | 51 |

Số biên cho trường số lượng (A-27: 0–999999): hợp lệ `999999`; vượt biên `1000000`; không hợp lệ `-1`, `1.5`, `abc`, `1e3`, ` ` (khoảng trắng).
