# TC-TYP-004 — Tên type không hợp lệ: rỗng, 50/51 ký tự, trùng tên
- **Story/AC**: US-04 AC-04-04, AC-04-05, AC-04-06
- **Loại**: Negative / Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06 (đã loại bước 4, 7)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
TC-TYP-002 đạt. Stock In Add, M2.
## Dữ liệu test
`04-qa/test-data/long-strings.md`: LS-01 (50), LS-02 (51). (LS-10 không dùng trên UAT — xem bước 7.)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Create type tên rỗng | Không lưu (nút disabled hoặc lỗi bắt buộc) |
| 2 | Tên = 3 khoảng trắng | Không lưu |
| 3 | Tên ` qa-auto điều chuyển nội bộ ` | Chờ Q-20 (đề xuất: báo trùng) |
| 4 | ~~Tên `purchase in`~~ — **Không chạy** (qa-lead 2026-12-06): nếu hệ thống không chặn sẽ để lại vĩnh viễn trên M2 một type **không có tiền tố `QA-AUTO`** trùng tên type hệ thống (type không xóa được) → vượt điều kiện Q-06 (dữ liệu test phải đánh dấu `QA-AUTO-`) và gây nhầm cho người dùng khác. Chỉ chạy khi chủ văn phòng đồng ý bằng văn bản | `Blocked (Q-06)` |
| 5 | Tên LS-01 (50) | Chờ Q-20 (đề xuất: lưu được) |
| 6 | Tên LS-02 (51) | Chờ Q-20 (đề xuất: lỗi độ dài) |
| 7 | ~~Tên LS-10~~ — **Không chạy** (qa-lead 2026-12-06): LS-10 (`m` × 51) không có tiền tố `QA-AUTO`, không xóa được; mục đích độ dài đã phủ ở bước 6 (LS-02), O-08 đã có bằng chứng từ khám phá | — |
| 8 | Mở Type, đếm type mới sinh ra từ TC này | Không có type tên rỗng/khoảng trắng; ghi danh sách type lỡ tạo (không xóa được → ghi vào DS mục 6) |

## Ghi chú
Bước 1, 2, 8 tính pass/fail ngay. Bước 3-7 thu hành vi thực tế.
