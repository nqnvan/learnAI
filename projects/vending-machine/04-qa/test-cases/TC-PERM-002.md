# TC-PERM-002 — Ma trận từng quyền kho: menu, nút, URL, API
- **Story/AC**: US-13 AC-13-02, AC-13-03, AC-13-04, AC-13-05
- **Loại**: Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06, Q-21)**

## Điều kiện tiên quyết
Được tạo Access Level/User `QA-AUTO-` trên M2.
## Dữ liệu test
Ma trận P-01..P-11 (PRD mục 7).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bật/tắt từng quyền, lưu, tải lại | Trạng thái giữ đúng |
| 2 | User thiếu P-xx: menu, nút, URL, API | Ẩn; URL chặn; API 401/403 |
| 3 | User chỉ có P-xx | Chỉ chức năng của P-xx |
| 4 | Giá trị mặc định theo vai trò | Chờ Q-21 |
