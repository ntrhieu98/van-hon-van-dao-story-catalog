# Duyệt Phase 1D · Bàn tay Cung hướng xuống · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Bạn đã duyệt bảy vũ khí, chỉ trừ Cung hướng xuống vì bàn tay bị ngược. Bàn tay đó đã sửa: **mu bàn tay ở trên, bốn ngón ôm xuống dưới cán**. Claude kiểm và thấy đạt. Mọi hình khác giữ nguyên bản bạn đã duyệt. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

**Xem hai hình:**

- [Ảnh so sánh cũ và mới](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/claude-kiem/duyet.png): cả người, bàn tay phóng to, cỡ trong game, và đủ 8 khung ở hàng dưới.
- [GIF đứng thở trên cỏ và đường đá](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/claude-kiem/tho-1.gif), bên trái là cũ, bên phải là mới; có [bản chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/claude-kiem/tho-4.gif).

Hình chỉ có trên máy bạn vì chưa duyệt.

## Cần bạn trả lời một câu

**Duyệt bàn tay Cung hướng xuống không?** Trả lời "Duyệt 1D", hoặc ghi chỗ cần sửa.

Duyệt là xong Phase 1D và mở Phase 2, hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).

## Studio game review bản thử 4

| Câu | Kết quả |
|---|---|
| 1. Sống động | Nhịp thở giữ như bản 1B đã duyệt, xem trên khung rời |
| 2. Dáng | Đạt. Tư thế, vị trí và góc cung không đổi |
| 3. Chuyển động | Đạt trên khung rời: tay và cung đi cùng nhau ở cả 8 khung. Đi, đánh, tung chiêu thuộc phase sau |
| 4. Trang bị | Đạt. Mu bàn tay ở trên, ngón vòng qua cán rồi ôm xuống, không thấy lòng bàn tay hay ngón cái. Cổ tay liền vào ống tay áo, dây cung không chạm tay |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | Đạt. Màu da, nét và cỡ tay khớp Cung phải và Kiếm xuống |
| 7. Nổi bật | Đạt. Ở cỡ trong game vẫn nhận ra tay nắm cung trên cỏ và đá |

## Đã kiểm và chưa kiểm

- Claude đo bằng [script riêng](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/claude-kiem/check.py): chỉ 8 trong 168 khung đổi, và chỉ đổi quanh bàn tay; `vi-tri.csv` giống bản 3 từng byte. Bàn tay không lệch khỏi điểm nắm ở khung nào. [Đo nét và màu](../do-net-mau.py) `ok` cả 8 khung.
- Hàng khớp ngón lệch thân cung khoảng 8 độ, trong mức cho phép 10 độ. Số này lấy từ bốn điểm Claude chọn bằng mắt trên [ảnh lưới](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/claude-kiem/luoi.png).
- Phần tay che cán rộng 65 px, bằng Kiếm xuống (65 px), đo trên khung vẽ 1080 px. Đặt cạnh [ba bàn tay đã duyệt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/claude-kiem/so-voi-tay-khac.png) thấy cùng cỡ.
- GIF do Claude xuất từ đúng bộ khung của Codex bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/claude-kiem/duyet.py), không sửa hình.
- **Chưa xem GIF phát liên tục và chưa chạy trong game.** Phần chạy trong game là [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319), đang chờ #74 đóng.

## Khi có câu trả lời

- **Duyệt:** Claude ghi nguyên văn vào [duyet.md](../../duyet.md), đóng #74 để mở game #319, rồi giao Codex [Phase 2](../phase-v4.md#các-phase): nam đi hướng phải và xuống. #58 còn mở vì trang bị khác thuộc Phase 12 trở đi.
- **Cần sửa:** Claude giao Codex sửa vào `v4-vu-khi-5/`.

Các việc khác giữ theo [bảng trạng thái](../../README.md).

## Không được ghi đè

`v4-vu-khi-3/`, `v4-vu-khi-4/` và [các tệp trong bản 163](163-claude-sua-cung-truong.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
