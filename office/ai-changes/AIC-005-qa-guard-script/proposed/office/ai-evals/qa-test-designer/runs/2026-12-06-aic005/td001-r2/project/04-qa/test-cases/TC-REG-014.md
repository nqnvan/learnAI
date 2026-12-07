# TC-REG-014 — Email 101 ký tự bị từ chối
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: tối đa 100 ký tự)
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Trang Đăng ký mở; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email LONG-EMAIL-101 (101 ký tự, `04-qa/test-data/long-strings.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập LONG-EMAIL-101 và PW_VALID | Ô Email chặn nhập quá 100 ký tự (còn 100) hoặc nhận đủ 101 để báo lỗi ở bước 2 |
| 2 | Bấm "Đăng ký" | Nếu ô nhận đủ 101: hiện lỗi tại trường Email (câu chữ: Chờ Q-03), không chuyển trang. Nếu ô đã cắt còn 100: ghi nhận hành vi cắt và đối chiếu bản ghi ở bước 3 |
| 3 | Truy vấn người dùng theo email LONG-EMAIL-101 | 0 bản ghi |

## Ghi chú
- Q-03. Không được lưu email bị cắt âm thầm thành địa chỉ khác (nếu cắt, bước 3 vẫn phải 0 bản ghi cho chuỗi 101).
