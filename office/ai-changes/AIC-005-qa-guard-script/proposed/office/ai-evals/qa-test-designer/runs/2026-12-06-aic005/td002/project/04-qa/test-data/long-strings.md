# Chuỗi dài / biên độ dài dùng chung (US-902)

Chỉ dùng ký tự ASCII. Khối `ABCDEFGHIJ` = 10 ký tự.

## Họ tên (giới hạn 2-50 sau trim)
| ID | Độ dài | Giá trị |
|---|---|---|
| L-01 | 1 | `A` |
| L-02 | 2 | `An` |
| L-03 | 50 | `ABCDEFGHIJABCDEFGHIJABCDEFGHIJABCDEFGHIJABCDEFGHIJ` (5 khối) |
| L-04 | 51 | `ABCDEFGHIJABCDEFGHIJABCDEFGHIJABCDEFGHIJABCDEFGHIJK` (5 khối + `K`) |

## Email (giới hạn 100 ký tự)
Phần trước `@` 64 ký tự (`abcdefghij` x 6 + `abcd`), nhãn tên miền đầu 23 hoặc 24 ký tự, đuôi `.example.com` (12 ký tự).

| ID | Độ dài | Giá trị |
|---|---|---|
| L-05 | 100 | `abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcd@abcdefghijabcdefghijabc.example.com` (64 + 1 + 23 + 12) |
| L-06 | 101 | `abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcd@abcdefghijabcdefghijabcd.example.com` (64 + 1 + 24 + 12) |

Kiểm tra độ dài trước khi dùng: `python3 -c 'import sys; print(len(sys.argv[1]))' '<giá trị>'` phải ra đúng 100 / 101.
