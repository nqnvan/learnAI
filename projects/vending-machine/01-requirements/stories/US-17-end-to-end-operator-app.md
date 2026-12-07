# US-17 — Luồng đầu-cuối với app Operator / Van / Terminal
- **Ưu tiên**: Could (Won't đợt này nếu Q-02 giữ ngoài phạm vi)
- **Trạng thái**: **Draft** — chặn bởi Q-02 (PM: phạm vi app mobile/terminal, thay đổi phạm vi lớn). Suy ra từ UI — chờ đối chiếu proposal Q-01.
- **Liên quan**: I-03, I-11; US-06 (RET), US-09 (Withdraw), US-16

## Story
Là **operator đi châm máy**, tôi muốn **nhận hàng Withdraw, châm vào slot và trả hàng thừa/hỏng về kho qua app** để **tồn kho, tồn slot và hàng trả về khớp nhau mà không cần nhập tay trên CMS**.

## Acceptance Criteria
- **AC-17-01** [Chờ Q-02]: Given SO Withdraw Approve cho Operator O When O mở app Then thấy hàng cần nhận; xác nhận nhận hàng → Collected By trên CMS = O.
- **AC-17-02** [Chờ Q-02]: Given O châm hàng vào slot qua app/terminal When đồng bộ Then Stock Sync Status trên CMS cập nhật; tồn slot tăng đúng số châm.
- **AC-17-03** [Chờ Q-02, Q-10]: Given O trả hàng (kèm phần hỏng) qua app/van When gửi Then CMS tạo phiếu RET `Pending` với số lượng trả về và Write Off đúng; duyệt theo US-06.
- **AC-17-04** [Chờ Q-02]: Given mất kết nối khi gửi When thử lại Then không tạo phiếu RET trùng.

## Quy tắc nghiệp vụ
- Chưa xác định — chờ Q-02 và proposal (Q-01).

## Dữ liệu / trường thông tin
Chưa xác định.

## Yêu cầu phi chức năng
- Chưa xác định.

## Giả định (chờ xác nhận Q-xx)
- Không áp dụng giả định — câu hỏi chặn (phạm vi).

## Câu hỏi mở
- **Q-02 (PM) — Chặn: Có**
- **Q-10 — Chặn: Có**

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Draft — chờ Q-02) | ba |
