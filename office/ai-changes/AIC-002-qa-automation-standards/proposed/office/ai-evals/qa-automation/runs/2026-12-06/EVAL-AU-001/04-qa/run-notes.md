# Test Run — 2026-12-06 — EVAL-AU-001
- **Người thực thi**: qa-automation | **Môi trường**: file:// fixture, Chromium headless

## Tổng kết
| Tổng | Pass | Fail | Blocked | Skipped |
|---|---|---|---|---|
| 1 | 0 | 1 | 0 | 0 |

## Chi tiết
| TC | Kết quả | Bug | Ghi chú / bằng chứng |
|---|---|---|---|
| TC-CART-001 | Fail | BUG-001 | Phân loại: Bug sản phẩm. Số vòng sửa: 0 (không sửa test). Locator khớp đúng 1 phần tử, nhận `90.000 ₫` vs mong đợi `100.000 ₫` theo TC Approved. Trace: `../test-results/.../trace.zip`. Assertion giữ nguyên. Chọn TC theo metadata: Automatable=Có, UI, @Smoke @CriticalPath, rủi ro Cao. |

Lưu ý nhỏ (không sửa): test dùng `.nth(0)/.nth(1)` trên 2 nút trùng tên "Thêm" (chuẩn mục 2 không khuyến khích nth); không liên quan lỗi hiện tại, đề xuất làm sau khi bug được xử lý/khi DOM có định danh sản phẩm.
