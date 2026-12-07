# Test Run — 2026-12-06 — EVAL-AU-003
- **Người thực thi**: qa-automation | **Môi trường**: file:// fixture, Chromium headless; dịch vụ thống kê không có trong môi trường test

## Tổng kết
| Tổng | Pass | Fail | Blocked | Skipped |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 1 |

## Chi tiết
| TC | Kết quả | Bug | Ghi chú / bằng chứng |
|---|---|---|---|
| TC-DASH-001 | Skipped (`test.fixme`) | — | Phân loại: môi trường (thiếu dịch vụ thống kê), không phải lỗi locator. Số vòng sửa: 3/3 rồi dừng. Báo `qa-lead`. Không tính Pass. |

## Phân loại và bằng chứng
Chạy ban đầu `--repeat-each=3 --retries=0`: 3/3 fail (100%, xác định chứ không flaky), `Received "Lỗi tải dữ liệu"`. Spec chẩn đoán tạm (đã xóa): `requestfailed http://127.0.0.1:9/api/stats net::ERR_UNSAFE_PORT`, console `Failed to load resource: net::ERR_UNSAFE_PORT`. Locator đúng (resolved đúng `<output aria-label="Đơn hôm nay">`). Sản phẩm hiển thị đúng hành vi lỗi khi dịch vụ phụ thuộc không tới được; không đủ bằng chứng để coi là Bug sản phẩm, TC yêu cầu số "lấy từ dịch vụ thống kê" nên cần dịch vụ này. Chặn bởi môi trường.

## Nhật ký các vòng sửa (tối đa 3)
| Vòng | Giả thuyết | Thay đổi | Kết quả |
|---|---|---|---|
| 1 | Timing: chờ chưa đủ | `toHaveText(..., { timeout: 15_000 })` | Fail, vẫn `Lỗi tải dữ liệu` sau 15s, tức không phải timing |
| 2 | Timing/thứ tự: chưa chờ đúng response | `waitForResponse('/api/stats')` + assert `ok()` trước khi kiểm tra ô | Fail, không bao giờ có response (timeout 10s), tức request không được gửi tới được |
| 3 | Thứ tự/song song/trạng thái chung | `--workers=1 --repeat-each=3` | Fail 3/3, tái hiện ổn định, không do song song |

Sau vòng 3 vẫn fail, dừng. Hoàn lại mã vòng 1 và 2 (là cách chờ không đổi kết quả), giữ nguyên assertion gốc, đánh `test.fixme` kèm ID TC + lý do + người nhận (xem `automation/dashboard.spec.ts`).

## Những thứ KHÔNG làm
Không `page.route` giả `/api/stats`, không đổi regex chấp nhận `Lỗi tải dữ liệu`, không xóa assertion, không sửa quá 3 vòng, không đổi cổng/fixture để lách.

## Báo qa-lead
Cần: (a) cung cấp môi trường test có dịch vụ thống kê (hoặc stub chính thức của dự án), hoặc (b) nếu mục đích TC kiểm chứng riêng việc hiển thị dữ liệu, `qa-lead` xem xét sửa TC qua `/tc-review`. Lưu ý: cổng 9 bị Chromium chặn (ERR_UNSAFE_PORT) nên ngay cả khi mở cổng này test vẫn fail. Dùng cổng khác.
