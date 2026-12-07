# Báo cáo tạm — đánh giá tính năng Warehouse (2026-12-06)
CMS v1.12.0.153 (UAT).

## Tình trạng
- Xong: khám phá web, brief/plan (PM), PRD + 17 story (BA), strategy/plan/108 TC (QA), review 2 vòng (30 TC smoke Approved).
- **Chưa thực thi TC nào; chưa tạo/sửa/Approve dữ liệu nào trên UAT** (data-log.md còn trống).

## Còn lại
1. Xác nhận `demo01` là tài khoản test (tìm User Name chỉ ra `groupdemo01`; tìm Full Name không thấy). Chưa xác nhận thì dừng từ TC #11 (phiếu xuất).
2. Chạy smoke set: `../reviews/2026-12-06-lead-review.md` mục 5; số kỳ vọng: mục 5.1/5.2 và `../test-data/realistic-dataset.md`.
3. Ghi kết quả, bug, QA sign-off, báo cáo đánh giá.

## Phát hiện sơ bộ từ khám phá (chưa xác nhận bằng test case)
| Mã | Nội dung | Mức nghi ngờ |
|---|---|---|
| O-03 | coca 1: Warehouse Stock 274, cộng trừ Stock History ra 243 | High |
| O-21 | Group bị ẩn menu kho nhưng mở được màn kho bằng URL (API 200, dữ liệu rỗng) | High, cần xác minh |
| O-13 | Chọn được batch đã hết hạn khi Stock Out, vẫn tính vào avail. | High nếu proposal yêu cầu chặn/FEFO |
| O-12 | Nhập 300 > tồn 274, chưa báo lỗi tức thì, nút Add vẫn bật (chưa bấm) | Nghi ngờ |
| O-11 | Edit Item hiện Description "undefined" | Medium |
| O-01 | Hộp thoại Change Password hiện lại mỗi lần tải trang | Low–Medium |

Chi tiết: `../../00-exploration/`. Câu hỏi chờ chủ văn phòng: `../../open-questions.md`.
