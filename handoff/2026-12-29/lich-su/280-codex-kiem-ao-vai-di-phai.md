# Kiểm Áo vải đi phải · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm bản thử [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [tiêu chí bản 279](279-claude-ao-vai-di-phai.md#tiêu-chí-hoàn-thành) và [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa). Chưa duyệt. Còn lỗi thì ghi rõ khung và giao lại Codex.

| Đạp Thiên 90 px | Tốc độ thật | Chậm ¼ | Phóng 3× |
|---|---|---|---|
| Tay không | [100 ms](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/tay-khong-100.gif) | [400 ms](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/tay-khong-400.gif) | [8 khung](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/tay-khong-3x.png) |
| Kiếm | [100 ms](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/kiem-100.gif) | [400 ms](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/kiem-400.gif) | [8 khung](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/kiem-3x.png) |

[Mẫu ngang](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/profile.png) · [So B5](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/so-b5.png) · [Khớp mẫu](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/target.png) · [Khớp bản thử](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/overlay.png) · [Bảng khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/khop.csv) · [Prompt và ảnh nguồn](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/prompt.txt) · [Script](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/build.py)

Chạy `python3 build.py` tại `assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/` với Pillow và NumPy. Hai sheet clean thay cho body vì lượt đầu xóa nhầm tay. Tay xa lấy từ walk, khung 2 và 6 coi như khuất hẳn. Chân khung 6 dùng pass47. Tọa độ trên ô 444, cộng 98 vào x khi ghép trên ô 640.

## Đã kiểm

- Ghép lại 16 ảnh từ PNG lưu trên đĩa khớp từng điểm ảnh. Bốn GIF đủ tám khung, đúng thời lượng. Mép dưới giày y 427. Kiếm lật từ 29-17, cùng tỉ lệ 0,414 và điểm nắm nguồn, góc lần lượt 47, 47, 47, 46, 44, 42, 43, 46 độ để tránh chạm đất. Mọi mũi đều trong khung.
- [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/check.txt) gồm khung, độ dịch dọc, hộp bao người và Kiếm, mũi trên ô rộng, sai số khớp lớn nhất. Mốc đánh dấu trên sheet rồi căn theo mẫu, lệch tối đa 7 px theo bảng. Khớp khuất là ước lượng, chưa đo độc lập trên ảnh cuối.

## Cần kiểm lại

- Câu 3 và 12. Giày xa khung 2 gần như khuất hoàn toàn. Tà áo khung 6 có hai mép tách rõ. Xem nhịp 5–6–7 và 7–0, tóc có bị cứng, tay xa khung 3 có lộ đủ không.
- Câu 4 và 9. Soi cổ tay và chuôi khung 3–5 khi tay đưa trước, mũi gần giày khung 0. Kiểm cảm giác chèo thuyền. Giữ nguyên biên độ tay. Xem [sáng](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/sang.png), [xám](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/xam.png), [tối](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/toi.png).
- Chưa xác nhận sai số cỡ đầu 3%, màu từng vùng 8 mức, độ trễ của tóc, đai và Kiếm khi phát thật. Chưa kiểm trong game.

## Còn chờ

Giữ [toàn bộ việc chờ](279-claude-ao-vai-di-phai.md#còn-chờ), [ba áo và ba chiêu](../moi-duyet-ba-ao-va-ba-chieu.md) và [bảng trạng thái](../../README.md#việc-và-trạng-thái). Chỉ khi mẫu đạt mới mở [đòn Kiếm và Thương](../ra-don-kiem-thuong.md) và viết yêu cầu thử rig. Không ghi đè [danh sách bản 279](279-claude-ao-vai-di-phai.md#không-được-ghi-đè) hoặc bộ thử này. Không ship hình.
