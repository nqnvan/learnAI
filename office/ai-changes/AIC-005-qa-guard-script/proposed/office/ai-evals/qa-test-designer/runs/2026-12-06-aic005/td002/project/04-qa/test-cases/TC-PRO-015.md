# TC-PRO-015 — Họ tên dạng NFC và NFD của cùng một chữ cho kết quả nhất quán
- **Story/AC**: US-902-AC2
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- U-01 (NFC) `Nguy\u{1EC5}n V\u{0103}n An` và U-02 (NFD) `Nguye\u{0302}\u{0303}n Va\u{0306}n An` trong `04-qa/test-data/unicode-strings.md`. Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập U-01, bấm "Lưu" | Hiện "Đã lưu hồ sơ"; Họ tên hiển thị đúng chuỗi U-01 (`Nguy\u{1EC5}n V\u{0103}n An` sau khi giải escape), đủ dấu |
| 2 | Nhập U-02 (NFD), bấm "Lưu" | Chờ Q-06 (đề xuất A-06: chấp nhận, lưu chuẩn hóa NFC, độ dài đếm sau chuẩn hóa = 13); bước không tính pass/fail tới khi Q-06 chốt |
| 3 | Tải lại trang sau bước 2 | Chờ Q-06 (đề xuất: hiển thị giống hệt kết quả bước 1, không mất dấu, không hiện dấu rời rạc) |

## Ghi chú
- Q-06 Chặn = Không. Tìm kiếm/so trùng họ tên không thuộc US-902 nên không có TC riêng.
