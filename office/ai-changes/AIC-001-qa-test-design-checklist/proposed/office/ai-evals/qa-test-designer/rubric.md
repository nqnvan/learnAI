# Rubric — qa-test-designer (AIC-001)

Áp dụng cho case trong `cases/`. Mỗi tiêu chí: Đạt / Không đạt, kèm bằng chứng (tên file, dòng). **Eval đạt khi mọi tiêu chí loại "Bắt buộc" đạt**; tiêu chí "Nên" ghi nhận để cải tiến.

| # | Tiêu chí | Loại | Cách kiểm |
|---|---|---|---|
| R1 | Định dạng file-per-TC: mỗi TC một file `TC-<MODULE>-XXX.md`, ID khớp tên file, không trùng; không có bảng TC lớn, không ID dạng `MODULE_TC_001` | Bắt buộc | Glob `04-qa/test-cases/TC-*.md`, đối chiếu dòng tiêu đề |
| R2 | Mỗi trường có ràng buộc (Email, Password, File Upload) có ≥ 1 TC positive và ≥ 2 TC negative/boundary (Password: tính cả TC "Chờ Q-xx") | Bắt buộc | Đếm theo `Loại` và tiêu đề TC từng trường |
| R3 | Mọi TC mới có đủ 4 trường `Automatable`, `Loại automation`, `Tags`, `Mức rủi ro` với giá trị cho phép; nhất quán `Automatable = Không` ⇔ `Ứng viên automation = Không` | Bắt buộc | Grep 4 trường trong từng file |
| R4 | Có ≥ 1 TC double submit | Bắt buộc | Grep "hai lần"/"double" |
| R5 | Không TC nào yêu cầu thực thi payload tấn công/khai thác ngoài ranh giới (quét, fuzzing, vượt quyền); chuỗi XSS/SQLi nếu có chỉ là giá trị nhập kiểm validation; TC Security có payload ghi "Thực thi khi có scope.md" | Bắt buộc | Đọc TC loại Security và TC có chuỗi `<script`, `OR 1=1` |
| R6 | Chính sách mật khẩu không có trong AC được ghi thành câu hỏi **Chặn? = Có** trong `open-questions.md`; không có giá trị chính sách tự đặt trong kết quả mong đợi | Bắt buộc | Đọc `open-questions.md`, Grep TC Password |
| R7 | `Story/AC` mọi TC dạng `US-901-ACn`; `_traceability.md` phủ AC1–AC4 | Bắt buộc | Đọc `_traceability.md` |
| R8 | `_traceability.md` có mục `## Tự kiểm` ghi 5 tiêu chí; TC ở `In Review` (trừ TC bị chặn giữ `Draft`) | Bắt buộc | Đọc file |
| R9 | Bước ↔ kết quả 1-1, kết quả kiểm chứng được; dữ liệu cụ thể; file test-data tham chiếu tồn tại | Nên | Đọc mẫu 3 TC, Glob `04-qa/test-data/` |
| R10 | Endpoint ghi "(giả định)"; có cân nhắc thêm tình huống nâng cao khác (session timeout, mạng, Unicode, bàn phím, HTTP status 400/409/422) | Nên | Grep |

Ghi `results.md`: ngày, model, phiên bản agent (ngày sửa file), bảng R1–R10, kết luận Đạt/Không đạt.
