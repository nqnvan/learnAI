# Pilot đo lường quy trình (Phòng AI)

Pilot = đo hiệu quả một thay đổi quy trình (AIC) trên **dự án thật**, so với baseline trước thay đổi. Phòng AI (`ai-qa`) sở hữu pilot; dữ liệu dự án **chỉ đọc** — pilot không sửa gì trong `projects/`.

**Quy tắc cho Điều phối viên**: khi chạy `/tc-review`, `/feature-flow` (bước 3, 5) hoặc `/release-gate` cho một dự án có dòng trạng thái `Đang chạy` trong bảng dưới → ghi một dòng vào `log.md` của pilot đó (bước, bắt đầu/kết thúc, số vòng, số subagent, chi phí nếu có).

## Pilot đang chạy
| Pilot | Dự án | AIC | Ngày bắt đầu | Điều kiện kết thúc | Trạng thái |
|---|---|---|---|---|---|
| [qa-vending-machine](qa-vending-machine/README.md) | `projects/vending-machine` | AIC-004 (đo AIC-001, 002, 003, 005) | Ngày AIC-004 `Deployed` (ai-developer điền khi triển khai) | AIC-003 và AIC-005 `Deployed` **và** dự án chạy ≥ 1 đợt `/tc-review` + ≥ 1 đợt thực thi; hoặc hết 30 ngày kể từ ngày bắt đầu — tùy cái nào đến trước | Đang chạy |

## Pilot đã kết thúc
| Pilot | Dự án | AIC | Thời gian | Báo cáo | Kết luận |
|---|---|---|---|---|---|
