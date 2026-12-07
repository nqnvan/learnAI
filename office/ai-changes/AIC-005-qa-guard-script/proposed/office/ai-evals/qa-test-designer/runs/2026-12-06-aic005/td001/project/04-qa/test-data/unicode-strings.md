# Dữ liệu test — chuỗi Unicode đặc biệt (viết bằng escape)

| ID | Escape | Mô tả |
|---|---|---|
| U-01 | `\\u00A0\\u00A0\\u00A0` | Ba NBSP (U+00A0), không có ký tự nhìn thấy |
| U-02 | `\\u200B\\u200B` | Hai zero-width space (U+200B) |
| U-03 | `qa.reg\\u200B@example.com` | Email có ZWSP trước `@` |
