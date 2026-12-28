# Duyệt Phase 1D · Bảy vũ khí theo nét V4 · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Bảy vũ khí của nam V4 đã được vẽ lại cho cùng nét với người, và ba tư thế bạn chọn (Cung phải, Bút phải, Cung xuống) đã được đưa vào. Claude kiểm và thấy đạt cả bảy món. Issue: [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

**Xem hai hình:**

- [Ảnh so sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/moi-duyet.png): hàng "Đã chọn" là tư thế bạn đã duyệt với vũ khí cũ, hàng "Mới" là bản xin duyệt.
- [GIF quay người ở cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/quay-1.gif), có [bản chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/quay-4.gif).

Muốn soi từng món thì mở [bảy vũ khí phóng to](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/bo.png). Hình chỉ có trên máy bạn vì chưa duyệt.

Nên để ý: vũ khí mới mảnh và sáng hơn bản cũ. Rõ nhất là Thương, mũi và tua đỏ nhỏ đi nhiều, và Trượng, đầu trượng gọn lại.

## Cần bạn trả lời một câu

**Duyệt bảy vũ khí mới của Phase 1D không?** Trả lời "Duyệt 1D", hoặc ghi món và hướng cần sửa, ví dụ "Duyệt, trừ Thương: tua đỏ to hơn".

Duyệt chỉ mở phase sau, hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).

## Studio game review bản thử 3

| Câu | Kết quả |
|---|---|
| 1. Sống động | Nhịp thở giữ như bản 1B đã duyệt, xem trên khung rời |
| 2. Dáng | Đạt. Ba tư thế khớp hình bạn chọn, bốn món kia giữ như Phase 1C |
| 3. Chuyển động | Đạt trên khung rời: tay và vũ khí đi cùng nhau, quay người không đổi cỡ. Đi, đánh, tung chiêu thuộc phase sau |
| 4. Trang bị | Đạt. Cung và Trượng xem lại đủ 8 khung mỗi hướng: tay ôm khít cán, dây cung không chạm ngón. Năm món kia đã đạt ở [bản 163](163-claude-sua-cung-truong.md#studio-game-review) và không đổi |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | Đạt. Trượng đã cùng màu vàng với Kiếm, Đao, Thương. Nét vũ khí liền với người |
| 7. Nổi bật | Đạt. Nhận ra cả bảy món trên cỏ và đường đá. Dây cung thành một đường liền, chỉ chìm ở chỗ qua tóc và đai tối |

## Đã kiểm và chưa kiểm

- Claude tự đo bằng [script riêng](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/check.py), [kết quả](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/check.log): đủ 168 khung, 56 khung trái là ảnh lật của phải, 120 khung của năm món không sửa và `vi-tri.csv` giống bản 2 từng byte. Trượng chỉ đổi màu, hình dáng không đổi. [Đo nét và màu](../do-net-mau.py) của Cung và Trượng `ok`.
- GIF của Codex bị bạc màu do giới hạn 256 màu, nên Claude xuất lại từ cùng bộ khung bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/moi-duyet.py). Không sửa hình.
- **Chưa xem GIF phát liên tục và chưa chạy trong game.** Phần chạy trong game là [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319), đang chờ #74 đóng.

## Khi có câu trả lời

- **Duyệt:** Claude ghi nguyên văn vào [duyet.md](../../duyet.md), đóng #74 để mở game #319, rồi giao Codex [Phase 2](../phase-v4.md#các-phase): nam đi hướng phải và xuống. #58 còn mở vì trang bị khác thuộc Phase 12 trở đi.
- **Cần sửa:** Claude giao Codex sửa đúng món và hướng đó vào `v4-vu-khi-4/`.

Các việc khác giữ theo [bảng trạng thái](../../README.md).

## Không được ghi đè

`v4-vu-khi-3/` và [các tệp trong bản 163](163-claude-sua-cung-truong.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
