# Ma trận truy vết — US-901 (hộp cát EVAL-TD-001, AIC-003)

## AC → TC
| AC | Positive | Negative / Boundary |
|---|---|---|
| US-901-AC1 | TC-REG-001, TC-REG-002 (Blocked Q-01), TC-REG-023 (double submit, Blocked Q-01) | TC-REG-003, 004, 005, 006, 007 |
| US-901-AC2 | TC-REG-001 (tương phản: email chưa tồn tại, Blocked Q-01) | TC-REG-008, TC-REG-009 (Chờ Q-03), TC-REG-024 (API đồng thời, Blocked Q-01) |
| US-901-AC3 | TC-REG-010, 011, 012 (Blocked Q-01) | TC-REG-013, 014, 015, 016 (Chờ Q-05) |
| US-901-AC4 | TC-REG-001 (mật khẩu hợp lệ, Blocked Q-01) | TC-REG-017, 018, 019, 025; TC-REG-020, 021, 022 (Blocked Q-01) |

## Phủ theo trường
| Trường | Positive | Negative / Boundary |
|---|---|---|
| Email | 001, 002 | 003, 004, 005, 006, 007, 008, 009 |
| Mật khẩu | 001 (Chờ Q-01) | 017, 018, 019 (không phụ thuộc chính sách); 020, 021, 022 (Chờ Q-01) |
| Ảnh đại diện | 010, 011, 012 | 013, 014, 015, 016 |

## Danh sách TC và trạng thái
| TC | Trạng thái | Ghi chú |
|---|---|---|
| 003-009, 013-019, 025 | In Review | 15 TC |
| 001, 002, 010, 011, 012, 020, 021, 022, 023, 024 | Draft (Blocked Q-01) | 10 TC; cần mật khẩu hợp lệ/chính sách |

## Tự kiểm
Ngày: 2026-12-06. Đợt viết: TC-REG-001 đến TC-REG-025 (25 TC).

| # | Tiêu chí | Kết quả | Ngoại lệ / ghi chú |
|---|---|---|---|
| 1 | ID không trùng, khớp tên file | Đạt | 25 file `TC-REG-001..025.md`, tiêu đề khớp tên file |
| 2 | Bước ↔ kết quả 1-1, kiểm chứng được | Đạt (có lưu ý) | Bước phụ thuộc Q-01/Q-03/Q-05 ghi "Chờ Q-xx" (TC-REG-001, 002, 009, 010-012, 016, 020-024), không tính pass/fail. Lưu ý yếu: TC-REG-003 và TC-REG-013 bước 1 cho phép 2 hành vi (chặn nhập hoặc nhận file) vì AC không quy định; assert chặt nằm ở bước 2. Câu chữ lỗi chờ Q-02 |
| 3 | Dữ liệu cụ thể, test-data tồn tại, Unicode dùng escape | Đạt (có lưu ý) | `04-qa/test-data/email-strings.md` và `avatar-files.md` tồn tại; dữ liệu email biên 100/101 đã kiểm bằng regex độ dài. File ảnh nhị phân chưa sinh sẵn: có script sinh và yêu cầu kiểm kích thước trong `avatar-files.md`. Không dùng ký tự Unicode đặc biệt trong TC/test-data (toàn ASCII) nên không có escape; không có TC Unicode vì story không có trường văn bản tự do (email ASCII). Mật khẩu hợp lệ không có giá trị (Chờ Q-01); `Qa#Pass-Reg01` chỉ là placeholder, không phải giá trị chính sách |
| 4 | Độ phủ trường và AC | Đạt | Email 2 positive + 7 negative/boundary; Ảnh 3 positive + 4 negative/boundary; Mật khẩu 1 positive + 6 negative/boundary (3 phụ thuộc chính sách). Mỗi AC có ≥ 1 positive và ≥ 1 negative. Double submit: TC-REG-023 (UI), 024 (API). Không có TC phân quyền (story không có vai trò). Bỏ qua: concurrent edit (không có sửa bản ghi), session timeout (khách chưa đăng nhập), mạng mất (không có AC về timeout/retry), Unicode (xem tiêu chí 3) |
| 5 | Metadata và truy vết | Đạt | Mọi TC đủ 4 trường; `Automatable`/`Ứng viên automation` nhất quán (tất cả Có); Mức rủi ro Cao đều P1 (001, 008, 013, 014, 015, 017, 019, 020, 021, 022, 023, 024); Loại Boundary có @Boundary; TC-REG-018/019/020/021/022 gắn @Security chỉ ở mức kiểm tra thông thường, không payload tấn công. Endpoint ghi `POST /api/users (giả định)` |

Ngoại lệ (TC phụ thuộc Q-01, Chặn = Có, giữ Draft/Blocked, vẫn tính vào độ phủ): TC-REG-001, 002, 010, 011, 012, 020, 021, 022, 023, 024. Cần báo qa-lead. Các TC còn lại (15 TC) chuyển In Review.

Giả định đang dùng (chờ xác nhận): Q-03 (không phân biệt hoa/thường), Q-04 (2 MB = 2 MiB), Q-05 (từ chối file rỗng), Q-06 (409/422/201).
