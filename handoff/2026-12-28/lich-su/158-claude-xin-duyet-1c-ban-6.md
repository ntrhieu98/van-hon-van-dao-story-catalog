# Duyệt Phase 1C · Nam cầm bảy vũ khí · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Bàn tay nam V4 đã được vẽ lại để nắm đúng từng loại cán, như bạn dặn: cán đi xuyên qua lòng tay, các ngón ôm vòng. Claude kiểm [bản thử 6](157-codex-kiem-cung-but-quat.md) và thấy đạt. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

**Xem hai hình:**

- [Ảnh trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/claude-kiem-6/moi-duyet.png): bảy món, "trước" là bản bạn đã chê.
- [GIF quay người ở cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/cam/turn-1.gif), có [bản chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/cam/turn-4.gif).

Muốn soi bàn tay thì mở [ảnh phóng to cạnh tay Đạo Ảnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/claude-kiem-6/tay-canh-dao-anh.png). Hình chỉ có trên máy chủ dự án vì chưa duyệt.

## Cần bạn chốt ba điều

1. **Duyệt thế cầm và bàn tay của Phase 1C?** Chưa đúng thì ghi món và hướng cần sửa.
2. **Vẽ lại bảy vũ khí ngay bây giờ, hay để Phase 10?** Claude đề xuất vẽ ngay: người và tay đã ổn, chỗ còn lệch rõ nhất là vũ khí vẫn dùng hình pixel cũ, viền đen dày. Vẽ ngay thì Phase 2 lùi lại một phase.
3. **Cho Claude sửa nội dung [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319)?** Issue đó còn ghi thế cầm và thứ tự lớp cũ, làm theo sẽ ra sai. Nội dung sửa ở [mục dưới](#sẽ-sửa-gì-ở-game-319).

**Trả lời một câu, ví dụ: "Duyệt 1C, vẽ vũ khí luôn, cho sửa #319".**

Duyệt chỉ mở phase sau, hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).

## Studio game review bản thử 6

| Câu | Kết quả |
|---|---|
| 1. Sống động | Đạt trên 32 khung rời: đầu, vai nhấc lên hạ xuống như bản 1B đã duyệt |
| 2. Dáng | Đạt. Kiếm, Đao hạ mũi; Thương, Trượng, Cung dựng bên người; Bút, Quạt trước ngực |
| 3. Chuyển động | Đạt trên khung rời: tay và vũ khí đi cùng nhau, quay người không đổi cỡ. Đi, đánh, tung chiêu thuộc phase sau |
| 4. Trang bị | Đạt. Tay cầm Cung nay cùng cỡ tay cầm Thương, đủ bốn ngón, tên nằm trên ngón cái. Kiểu nắm Kiếm, Đao, Thương giống Đạo Ảnh |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | Người, tay, tay áo đạt, ngực áo hết thủng. **Vũ khí còn lệch nét với người**, là câu hỏi 2 |
| 7. Nổi bật | Đạt. Nhận ra cả bảy món trên cỏ và đường đá |

## Đã kiểm và chưa kiểm

- Claude tự chạy lại: [nét và màu](../do-net-mau.py) 168/168 `ok`; 56 khung trái là ảnh lật của phải; đáy thấp nhất y 318; 128 khung không thuộc phần sửa giống bản 5 từng điểm ảnh.
- Đã nhìn: đủ 8 khung của Cung hai hướng, Bút và Quạt hướng xuống; cả người bảy món ở khung 0; 32 khung quay người trên nền map.
- Độ trôi của vũ khí so với tay, tối đa 0,386 px, lấy theo log của Codex.
- Miếng vải vá sau Quạt hướng xuống bị kéo sọc nếu bỏ quạt ra. Quạt che kín ở cả 8 khung nên không thấy trong game. Vẽ Quạt mới nhỏ hơn thì phải vá lại chỗ này.
- **Chưa xem GIF phát liên tục và chưa chạy trong game.** Phần chạy trong game chờ #319.

## Sẽ sửa gì ở game #319

- Bảng thế cầm: Kiếm, Đao buông tay, mũi hạ dốc. Thương, Trượng dựng bên người, chuôi chạm đất. Cung dựng đứng bên người, dây quay vào thân. Bút trước ngực, ngòi hướng lên. Quạt xòe trước ngực, dưới cằm.
- Thứ tự lớp: thân, tay áo, phần tay sau, vũ khí, các ngón. Issue đang ghi thân, vũ khí, cánh tay.
- Số đặt vũ khí từng khung lấy từ `vi-tri.csv` của bản thử 6. Phần còn lại của issue giữ nguyên.

## Khi có câu trả lời

- **Duyệt 1C:** Claude ghi nguyên văn vào [duyet.md](../../duyet.md), rồi giao Codex phase tiếp theo.
- **Vẽ vũ khí ngay:** phase tiếp theo là bảy vũ khí theo nét V4, làm Kiếm trước làm mẫu. Cán giữ độ dày, độ dài và điểm nắm của bản 6 để bàn tay vẫn khớp. Cung lúc đứng yên bỏ mũi tên. Phase 10 chỉ còn nam đánh kiếm. Để sau thì Codex làm [Phase 2](../phase-v4.md#các-phase).
- **Cần sửa:** Claude giao Codex sửa đúng món và hướng đó vào `v4-nam-cam-7/`.

Các việc khác giữ theo [bảng trạng thái](../../README.md).

## Không được ghi đè

`v4-nam-cam-6/` và [các tệp trong bản 156](156-claude-sua-cung-but.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
