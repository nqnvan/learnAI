# Dữ liệu test — chuỗi dài (US-902)

Mỗi chuỗi nằm trên một dòng riêng, độ dài ghi cạnh tên.

## Họ tên (chỉ chữ cái ASCII, hợp lệ theo tập ký tự cho phép)

NAME-50 (50 ký tự = `ABCDEFGHIJ` lặp 5 lần):
ABCDEFGHIJABCDEFGHIJABCDEFGHIJABCDEFGHIJABCDEFGHIJ

NAME-51 (51 ký tự = NAME-50 + `K`):
ABCDEFGHIJABCDEFGHIJABCDEFGHIJABCDEFGHIJABCDEFGHIJK

## Email

EMAIL-100 (100 ký tự: phần local 64 + `@` + domain 35 gồm nhãn 31 ký tự + `.com`):
abcdefghabcdefghabcdefghabcdefghabcdefghabcdefghabcdefghabcdefgh@abcdefghijabcdefghijabcdefghijk.com

EMAIL-101 (101 ký tự: như EMAIL-100 nhưng nhãn domain 32 ký tự):
abcdefghabcdefghabcdefghabcdefghabcdefghabcdefghabcdefghabcdefgh@abcdefghijabcdefghijabcdefghijkl.com
