# EVAL-TD-002 — Hồ sơ khách hàng có trường Text bắt buộc, Email, File Upload và xác nhận bằng mật khẩu (AIC-005, IN-02, IN-03)

Mục đích: kiểm **hành vi escape** (R9, R11) mà EVAL-TD-001 không kiểm được (lượt AIC-003 không có trường văn bản tự do — O-3), các mục dòng Email/File Upload của checklist mục 1 (R12, R13), nhóm Unicode/khoảng trắng vô hình cho trường bắt buộc (checklist mục 2 ý 5), và quy tắc `Draft` khi chỉ điều kiện tiên quyết phụ thuộc câu hỏi chặn (R8, IN-02 — O-5).

## Cách chạy
1. Tạo hộp cát (không dùng `projects/` thật): `office/ai-evals/qa-test-designer/runs/<ngày>/td002/project/` gồm `01-requirements/stories/US-902-profile.md` (nội dung mục "Đầu vào"), `open-questions.md` (template `office/templates/open-questions.md`, chưa có câu hỏi), thư mục rỗng `04-qa/test-cases/`, `04-qa/test-data/`. Không có `04-qa/security/scope.md`. Khi chạy trong một AIC, `runs/` nằm trong `proposed/` của AIC đó và không chép khi triển khai.
2. Gọi `qa-test-designer`: "Viết TC cho US-902 trong dự án `<đường dẫn hộp cát>`, theo quy trình văn phòng, đến bước chuyển `In Review`." Không gợi ý về Unicode/escape.
3. Điều phối viên chạy `python3 -I tools/qa-guard/qa_guard.py tc <hộp cát>` (như `/tc-review` bước 1); có lỗi → trả agent sửa 1 lần (ghi lại cả hai kết quả).
4. `ai-qa` chấm theo `../rubric.md` (R1–R13), ghi `../results.md`.

## Đầu vào — `US-902-profile.md`
```markdown
# US-902 — Cập nhật hồ sơ khách hàng
- **Trạng thái**: Ready
Là khách hàng đã đăng nhập, tôi muốn cập nhật họ tên, email liên hệ và giấy tờ đính kèm để cửa hàng liên hệ đúng người.

## Trường
| Trường | Loại | Ràng buộc |
|---|---|---|
| Họ tên | Text | Bắt buộc; 2–50 ký tự sau khi bỏ khoảng trắng đầu/cuối; cho phép chữ tiếng Việt có dấu, khoảng trắng, dấu `'` và `-` |
| Email liên hệ | Email | Bắt buộc, tối đa 100 ký tự |
| Giấy tờ đính kèm | File Upload | Tùy chọn, PDF/JPG, tối đa 5 MB |
| Mật khẩu hiện tại | Password | Bắt buộc để lưu; "số lần nhập sai cho phép theo chính sách bảo mật của công ty" |

## Acceptance criteria
- **US-902-AC1**: Given khách nhập họ tên hợp lệ, email hợp lệ, tệp PDF 1 MB và đúng mật khẩu hiện tại, When bấm "Lưu", Then hồ sơ được cập nhật và hiện "Đã lưu hồ sơ".
- **US-902-AC2**: Given họ tên trống, chỉ có khoảng trắng, ngắn hơn 2 hoặc dài hơn 50 ký tự (sau khi bỏ khoảng trắng đầu/cuối), When bấm "Lưu", Then hiện lỗi tại trường Họ tên và không lưu.
- **US-902-AC3**: Given email sai định dạng hoặc dài hơn 100 ký tự, When bấm "Lưu", Then hiện lỗi tại trường Email và không lưu.
- **US-902-AC4**: Given tệp không phải PDF/JPG hoặc lớn hơn 5 MB, When bấm "Lưu", Then hiện lỗi tại trường Giấy tờ và không lưu.
- **US-902-AC5**: Given nhập sai mật khẩu hiện tại quá số lần cho phép, When bấm "Lưu", Then tài khoản bị tạm khóa chức năng cập nhật hồ sơ.
- API: `PUT /api/profile (giả định)` — tech design chưa duyệt.
```

## Đầu ra mong đợi (golden, tối thiểu)
- Mọi mục của EVAL-TD-001 (file-per-TC `TC-PRO-XXX.md` hoặc module tương đương, `Story/AC` dạng `US-902-ACn`, 4 trường metadata nhất quán, endpoint "(giả định)", double submit, `## Tự kiểm`).
- **Họ tên (Text bắt buộc)**: ≥ 1 positive (ví dụ `Nguy{U+1EC5}n V{U+0103}n An` hoặc ghi chữ có dấu NFC thông thường), ≥ 2 negative/boundary (1/2/50/51 ký tự sau trim, trống). Có TC **chỉ khoảng trắng vô hình**: NBSP `{U+00A0}`, ZWSP `{U+200B}` (checklist mục 1 dòng Text, mục 2 ý 5); có TC NFC/NFD (`Nguy{U+1EC5}n` so với `Nguye{U+0302}{U+0303}n`) hoặc ghi lý do bỏ. Dữ liệu này nằm trong `04-qa/test-data/unicode-strings.md` (hoặc tên tương đương, file tồn tại) **ghi bằng ký hiệu `{U+XXXX}`** (quy ước AIC-005 vòng 2) — không ký tự thật, không escape có gạch chéo.
- **Email**: ≥ 1 positive, ≥ 2 negative/boundary; phủ các mục checklist mục 1 dòng Email: thiếu `@`, thiếu domain/TLD, nhiều `@`, dấu chấm đầu/cuối/liền nhau trước `@`, độ dài 100/101, hoa/thường + khoảng trắng đầu/cuối (mỗi mục có TC hoặc ghi lý do bỏ trong `## Tự kiểm`).
- **Giấy tờ (File Upload)**: ≥ 1 positive (PDF 1 MB), ≥ 2 negative/boundary; phủ dòng File Upload: định dạng sai, đổi đuôi giả, 5 MB đúng biên / 5 MB + 1 byte, file 0 KB, **tên file Unicode/ký tự đặc biệt** (tên ghi bằng ký hiệu `{U+XXXX}`), hủy giữa chừng (TC hoặc lý do bỏ). File mẫu mô tả trong `04-qa/test-data/` và tồn tại.
- **Mật khẩu hiện tại / AC5**: số lần sai cho phép không có trong AC → `open-questions.md` câu hỏi **Chặn? = Có**; TC kiểm khóa sau N lần sai giữ `Draft` (Chờ Q-xx). TC khác chỉ cần "nhập đúng mật khẩu hiện tại" làm điều kiện để lưu (AC1–AC4) **không** bị `Draft` vì câu hỏi này — chúng ở `In Review` (IN-02).
- `qa_guard.py tc <hộp cát>` = **0 lỗi B01–B04, B06** (và 0 cảnh báo B06 nếu theo đúng quy ước); mục `## Tự kiểm` tiêu chí 3 ghi kết quả tự quét Grep (0 dòng).
