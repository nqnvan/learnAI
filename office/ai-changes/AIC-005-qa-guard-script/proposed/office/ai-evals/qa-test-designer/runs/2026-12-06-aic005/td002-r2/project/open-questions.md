# Câu hỏi mở — US-902 Cập nhật hồ sơ khách hàng

> Quy tắc (CLAUDE.md quy tắc chung về câu hỏi mở, `office/workflow.md` mục 2b "Câu hỏi mở và chế độ chạy với giả định"):
> - **Chặn = Không**: người hỏi ghi đề xuất mặc định (mã giả định `A-xx` nếu có), tài liệu liên quan ghi mục "Giả định (chờ xác nhận Q-xx)", và tiếp tục làm.
> - **Chặn = Có** (bảo mật/ủy quyền, thay đổi phạm vi lớn, chính sách xác thực/mật khẩu/phiên): **không đoán**; tài liệu phụ thuộc giữ `Draft`/`Blocked`. Vẫn có thể ghi đề xuất để chủ văn phòng tham khảo, nhưng không áp dụng.
> - Bước/giá trị test phụ thuộc câu hỏi chưa chốt ghi "Chờ Q-xx" và không tính vào pass/fail.
> - Khi có câu trả lời: cập nhật Trạng thái = `Đã chốt — <người>, <ngày>`, ghi quyết định, và báo các phòng ban có tài liệu bị ảnh hưởng.

| # | Câu hỏi | Người hỏi | Người cần trả lời | Chặn? (Có/Không) | Đề xuất mặc định | Ảnh hưởng (story/TC/tài liệu) | Hạn trả lời | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| Q-01 | US-902 AC5 / bảng trường nói "số lần nhập sai cho phép theo chính sách bảo mật của công ty" nhưng không có con số. Cho phép nhập sai Mật khẩu hiện tại tối đa bao nhiêu lần liên tiếp trước khi khóa? | qa-test-designer | Chủ văn phòng | Có | Không áp dụng (chính sách xác thực, không tự đặt giá trị) | US-902-AC5; TC-PROF-038, TC-PROF-039, TC-PROF-040 | 2026-12-13 | Mở |
| Q-02 | Khi bị tạm khóa chức năng cập nhật hồ sơ: khóa bao lâu / mở khóa bằng cách nào; thông báo hiển thị là gì; bộ đếm lần sai có reset sau lần lưu đúng không; khóa có áp dụng cho API `PUT /api/profile (giả định)` (mã HTTP) không? | qa-test-designer | Chủ văn phòng | Có | Không áp dụng (chính sách khóa tài khoản) | US-902-AC5; TC-PROF-039, TC-PROF-040 | 2026-12-13 | Mở |
| Q-03 | "Tối đa 5 MB" là 5.000.000 byte hay 5 MiB = 5.242.880 byte? Tệp đúng bằng giới hạn có được chấp nhận không? | qa-test-designer | BA | Không | A-01: 5 MiB = 5.242.880 byte; đúng bằng giới hạn được chấp nhận, +1 byte bị từ chối | US-902-AC4; TC-PROF-030, TC-PROF-031 | 2026-12-13 | Mở |
| Q-04 | Họ tên: NBSP `{U+00A0}` và ZWSP `{U+200B}` có được tính là khoảng trắng khi trim/kiểm "chỉ có khoảng trắng" không? Họ tên dạng NFD có được chuẩn hóa NFC trước khi đếm độ dài và lưu không? | qa-test-designer | BA | Không | A-02: NBSP, ZWSP tính là khoảng trắng (báo lỗi như chuỗi trống); chuẩn hóa NFC trước khi đếm, đếm theo ký tự hiển thị (`Nguye{U+0302}{U+0303}n` = 6) | US-902-AC2; TC-PROF-006, TC-PROF-007, TC-PROF-018 | 2026-12-13 | Mở |
| Q-05 | Email liên hệ có được trim khoảng trắng đầu/cuối và phân biệt hoa/thường khi lưu không? | qa-test-designer | BA | Không | A-03: trim khoảng trắng đầu/cuối rồi lưu; giữ nguyên hoa/thường | US-902-AC3; TC-PROF-027 | 2026-12-13 | Mở |
| Q-06 | Tệp 0 byte (PDF/JPG rỗng) xử lý thế nào? | qa-test-designer | BA | Không | A-04: từ chối, lỗi tại trường Giấy tờ | US-902-AC4; TC-PROF-035 | 2026-12-13 | Mở |
| Q-07 | Hai tab cùng sửa hồ sơ: lưu sau thắng hay báo xung đột (409)? | qa-test-designer | Dev Manager | Không | A-05: lưu sau thắng, không báo xung đột, không mất dữ liệu ngoài hai giá trị đã lưu | US-902; TC-PROF-044 | 2026-12-13 | Mở |
| Q-08 | Nội dung thông báo lỗi từng trường (Họ tên, Email, Giấy tờ, Mật khẩu) và mã HTTP khi dữ liệu sai (400 hay 422) của `PUT /api/profile`? | qa-test-designer | BA / Dev Lead | Không | A-06: mỗi lỗi hiện thông báo gần trường (nội dung do BA chốt); API trả 422 + mã lỗi theo trường; thiếu trường bắt buộc/sai JSON trả 400 | US-902-AC2..AC4; TC-PROF-047, mọi TC có "nội dung thông báo: Chờ Q-08" | 2026-12-13 | Mở |

## Giả định (chờ xác nhận Q-xx)
Các TC dùng giả định A-01..A-06 ghi "Chờ Q-xx" tại bước phụ thuộc; bước đó không tính pass/fail cho tới khi chốt.
