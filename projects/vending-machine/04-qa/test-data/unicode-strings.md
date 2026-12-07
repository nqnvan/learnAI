# Chuỗi Unicode đặc biệt & payload XSS — dùng chung

Ký tự đặc biệt ghi bằng ký hiệu `{U+XXXX}` (một ký hiệu = đúng một ký tự, không dùng gạch chéo ngược). Không dán ký tự thật vào tài liệu. Khi test tay, sinh chuỗi thật trong DevTools Console bằng `String.fromCodePoint(...)`, ví dụ `copy('QA-AUTO-U1' + String.fromCodePoint(0x00A0))` rồi dán vào ô nhập.

| ID | Mục đích | Giá trị (ký hiệu `{U+XXXX}`) | Kỳ vọng chung (đề xuất, chờ Q-26/Q-20) |
|---|---|---|---|
| UC-01 | Tên có NBSP ở cuối (trim?) | `QA-AUTO-U1{U+00A0}` (11 ký tự, NBSP ở cuối, không phải dấu cách U+0020) | Bị trim hoặc coi như trùng `QA-AUTO-U1`; ghi nhận hành vi thật |
| UC-02 | Zero-width space giữa tên (tên trùng "nhìn giống") | `QA-AUTO-U{U+200B}2` | Ghi nhận: có coi trùng `QA-AUTO-U2` không |
| UC-03 | NFD (a/o + dấu tổ hợp) so với NFC | NFC: `QA-AUTO-Phân phối` (chữ dựng sẵn). NFD: `QA-AUTO-Pha{U+0302}n pho{U+0302}{U+0301}i` (dấu tổ hợp tách rời, nhìn giống bản NFC) | Hai tên được coi là trùng hoặc ghi nhận khác nhau |
| UC-04 | Emoji ghép (ZWJ) | `QA-AUTO-{U+1F468}{U+200D}{U+1F469}{U+200D}{U+1F467}` | Lưu/hiển thị nguyên vẹn, không vỡ layout hoặc lỗi 500 |
| UC-05 | RTL (tiếng Do Thái) | `QA-AUTO-{U+05E9}{U+05DC}{U+05D5}{U+05DD}` | Lưu/hiển thị đúng, không lỗi |
| XS-01 | XSS script trong tên type/supplier/Description | `QA-AUTO-<script>alert(1)</script>` | Hiển thị nguyên dạng văn bản, không bật alert, không thực thi |
| XS-02 | XSS thuộc tính | `QA-AUTO-"><img src=x onerror=alert(1)>` | Như trên |

## Ký hiệu → nghĩa

| Ký hiệu | Nghĩa |
|---|---|
| `{U+00A0}` | NBSP (no-break space) |
| `{U+200B}` | ZWSP (zero-width space) |
| `{U+200D}` | ZWJ (zero-width joiner) |
| `{U+0302}` | Dấu mũ tổ hợp (combining circumflex) |
| `{U+0301}` | Dấu sắc tổ hợp (combining acute) |
| `{U+1F468}` | Emoji man |
| `{U+1F469}` | Emoji woman |
| `{U+1F467}` | Emoji girl |
| `{U+05E9}{U+05DC}{U+05D5}{U+05DD}` | Chữ Hebrew "shalom" (4 ký tự RTL, đúng thứ tự logic) |

## Lịch sử sửa

- 2026-12-07 qa-test-designer — chuyển ký tự thật/escape sang ký hiệu {U+XXXX} (AIC-005), sửa mô tả UC-03; giá trị dữ liệu không đổi
