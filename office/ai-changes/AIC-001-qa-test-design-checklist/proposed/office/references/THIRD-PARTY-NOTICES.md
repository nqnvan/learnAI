# Thông báo phần mềm/tài liệu bên thứ ba

Tài liệu trong `office/references/` có chuyển thể nội dung từ dự án bên thứ ba dưới đây. Theo điều kiện giấy phép MIT, thông báo bản quyền và toàn văn giấy phép được giữ nguyên trong file này. Tài liệu agent đọc chỉ ghi nguồn ở dòng đầu và trỏ tới file này.

## antigravity-testing-kit

| Trường | Giá trị |
|---|---|
| Dự án | antigravity-testing-kit |
| Tác giả | Anh Tester |
| Kho mã | https://github.com/anhtester/antigravity-testing-kit |
| Phiên bản tham khảo | commit `8e33c0e` |
| Giấy phép | MIT (toàn văn bên dưới) |

### File của văn phòng có chuyển thể

| File văn phòng | AIC | Phần nguồn tham khảo |
|---|---|---|
| `office/references/qa-test-design-checklist.md` | AIC-001 | `.agent/skills/rbt_manual_testing/SKILL.md` (Field-Level Validation Checklist, Scenarios Chuyên Sâu, AI Self-Quality Gate) |
| `office/references/qa-automation-standards.md` | AIC-002 | `.agent/rules/automation_rules.md`, `locator_strategy.md`, `playwright_rules.md`, `api_rules.md`; `.agent/skills/flaky_test_analyzer/SKILL.md`, `.agent/skills/locator_healer_agent/SKILL.md`; `GEMINI.md` |

Ghi chú: dòng `qa-automation-standards.md` chỉ có hiệu lực khi AIC-002 được triển khai; nếu AIC-002 bị hoãn/hủy, người triển khai xóa dòng này.

Các file trên là bản viết lại theo quy trình My AI Office (không chép nguyên các khối dài); những phần không phù hợp (rule tự sửa gốc "sửa đến khi PASS", chỉ dẫn công cụ Antigravity, `.agent/`, `scripts/`) không được đưa vào.

### Toàn văn giấy phép

```text
MIT License

Copyright (c) 2026 Anh Tester

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
