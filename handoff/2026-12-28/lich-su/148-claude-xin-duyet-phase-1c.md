# Duyệt Phase 1C · Nam cầm vũ khí · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Nam V4 giờ nắm vũ khí thật: tay khép quanh cán, bảy món chia ba thế cầm, quay phải, xuống, trái vẫn giữ một kiểu. Tóc hướng xuống xòe ít hơn như bạn dặn. Claude kiểm [bản thứ hai](147-codex-kiem-phase-1c-ban-2.md) và thấy đạt.

**Trả lời một câu:** "Duyệt Phase 1C", hoặc ghi món vũ khí và hướng cần sửa.

Duyệt chỉ mở [Phase 2: nam đi hướng phải và xuống](../phase-v4.md#các-phase), hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn). Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

## Xem gì

- [Ảnh trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/truoc-sau.png): bảy vũ khí, hàng trên cùng là cách cầm cũ.
- [GIF quay người ở cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/turn-1.gif) và [bản chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/turn-4.gif).
- [GIF đứng thở trên nền map](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/map-1.gif) và [bản chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/map-4.gif).

Ảnh chỉ có trên máy chủ dự án vì chưa duyệt.

## Cần biết khi duyệt

- **Kiếm, Đao, Bút chúc mũi xuống**, không dựng lên như trước.
- **Quạt hướng xuống bị tay áo che một phần.** Vẫn nhận ra là quạt ở cỡ trong game.
- **Cung hướng xuống đè lên mép nơ đai**, vì cung nằm ngang trước người.
- **Vũ khí còn là hình pixel cũ của game**, nét chưa hợp với người. Vẽ lại ở Phase 10.

## Studio game review bản thứ hai

Theo bảy câu trong [AGENTS.md](../../../AGENTS.md#studio-game-review-đồ-họa).

| Câu | Kết quả |
|---|---|
| 1. Sống động | Đạt. Đầu nhấc 11–12 px trên khung 360, như bản 1B đã duyệt |
| 2. Dáng | Đạt. Ba thế khác nhau rõ, ung dung |
| 3. Chuyển động | Đạt trên từng khung. Đi, đánh và tung chiêu thuộc phase sau |
| 4. Trang bị | Đạt. Vũ khí nằm trong nắm tay ở ba hướng, dây cung luôn ở trên, quay người không lật |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | Người đạt. Vũ khí còn nét cũ, để Phase 10 |
| 7. Nổi bật | Đạt. Nhận ra bảy món, tách khỏi cỏ và đường đá |

Năm chỗ giao sửa ở [bản 146](146-claude-sua-phase-1c.md) đều đã hết: dải lưng đủ màu và liền đai, không còn nét thừa cạnh hông, vải sau tua liền, cung không lật, góc Kiếm, Đao, Bút đúng.

## Đã kiểm và chưa kiểm

- Đã xem: đai, dải lưng, tua ở cả 8 khung hai hướng; gấu áo hướng phải và tóc hướng xuống cạnh bản 1B; nắm tay của bảy món × ba hướng ở khung 0 và 4; ảnh trên nền map và quay người.
- Đã chạy lại: [nét và màu](../do-net-mau.py) 184/184 `ok` (168 khung ghép, 16 khung đứng); script của Codex xác nhận tay và tóc trùng bản thứ nhất, chuôi Thương và Trượng đứng yên.
- Chưa xem GIF lúc chạy liên tục, chỉ xem từng khung và đọc thời gian mỗi khung. Chưa chạy trong game: [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ phase này.

## Khi có câu trả lời

- **Duyệt:** Claude ghi câu duyệt vào [duyet.md](../../duyet.md), viết bản giao Phase 2 cho Codex, dùng khung đứng và tay cầm của `v4-nam-cam-2/` làm mẫu. Số đặt vũ khí cho game #319 lấy từ `v4-nam-cam-2/cam/vi-tri.csv`. Không thay bộ đang dùng.
- **Cần sửa:** Claude giao Codex sửa đúng món và hướng đó vào `v4-nam-cam-3/`, giữ nguyên phần còn lại.

Việc khác giữ theo [bảng trạng thái](../../README.md). Không ghi đè `v4-nam-cam-1/`, `v4-nam-cam-2/`, `v4-nam-the-dung-5/`, `v4-nam-the-dung-5-trang-bi/`, `v4-nam-mem-3/`, `v4-nam-mem-4/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game.
