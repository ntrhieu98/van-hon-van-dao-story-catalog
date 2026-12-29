# Kiểm góc Kiếm, Đao B6 và sáu khung đi B5 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm theo [yêu cầu và bảng mốc](230-claude-ha-kiem-va-ve-lai-khung.md) cùng mục studio trong AGENTS.md. Chủ dự án đã chọn cách sửa, chưa duyệt hình.

## B6 · [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91)

[So với B5](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/b5-b6.png) · [Tay trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/hands.png) · [Cát và đá 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/map-90.png) · [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/assemble.py) · [Prompt tay gốc](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/prompt-source.txt).

- Giữ bàn tay, xoay 18° quanh (372, 530), lấy vũ khí từ bản 29 và biến đổi một lần. Đã vá lót, đặt cổ tay dưới mép áo và chuôi trước lót. Đo đường hồi quy x theo y trên phần lưỡi alpha ≥128 từ y 730 trở xuống được Kiếm 31,9° và Đao 30,8°. Claude kiểm lại thế cầm cạnh B5, góc 30–34°, đường nối cổ tay và lớp lót trên cả hai nền.
- Đã nối viền ngón út và lót Bút, dọn vệt mờ đai tám thế. Kiểm cận Bút tại (285,455) và x 298–303, y 465–490. Tay không, Thương, Trượng, Cung, Quạt chỉ đổi vùng đai x 466–473, y 431–477. Kiểm viền đai còn liền cả tám thế. Không vẽ lại tay.

## Nam B5 đi phải · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)

[Tám khung](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/dark.png) · [Cát và đá](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/frames.png) · [Tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/right-90-1x.gif) · [Chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/right-90-4x.gif) · [Viền 3×](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/edges.png) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/measurements.txt) · [Prompt chung](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/prompt.txt) · [Prompt khung 3](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/f3/prompt.txt).

- ImageGen vẽ nguyên người theo từng khung cũ và mẫu 8. Thu, căn từ ảnh lớn bằng [fit.py](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/fit.py), giữ alpha, không lọc hoặc co mặt nạ. Lấy khóa bạc khung 5 ghép vào hai giày khung 4 và phần giày sau lộ ở khung 3. Giữ khung 8.
- [Đo lại](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/verify.py) đủ 48 mép trong ô 444 px. Sai số tối đa lần lượt 2, 1, 2, 4, 2, 2 px cho khung 1, 2, 3, 5, 6, 7. Hai GIF đều tám khung, 100 và 400 ms mỗi khung. Đã xem dải tĩnh, ảnh map và mẫu viền giày, tà áo 3× hai nền, chưa thấy bậc răng cưa lớn hay chấm trắng tại các chỗ đã soi.
- Claude xem phát thật cả hai GIF, đối chiếu từng tệp zoom-1.png đến zoom-8.png. Kiểm nhịp tay chân và tiếp đất, nhất là chân sau khuất ở 3, chuyển 4 sang 5 và 8 sang 1. So mão, mặt, giọt trâm, hai khóa và màu áo. Giọt trâm khung 5 tròn hơn mẫu 8, khóa sau khung 3 chỉ lộ một phần. Chưa xác nhận độ ổn định khi phát hoặc trong game.

## Việc giữ lại

- Chỉ mở bảy món trên hai áo B6 còn lại sau khi Claude kiểm góc đạt. Ba hướng đi chờ chủ dự án duyệt dáng B5. B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Nam đi chưa có bóng.
- Giữ các việc chờ kiểm chung, phase bị chặn và chờ duyệt trong [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng). Ghi rõ khung và vị trí nếu cần sửa, theo quy tắc ba lần của vòng tự động.
- Không ghi đè [các bộ đã liệt kê](230-claude-ha-kiem-va-ve-lai-khung.md#không-được-ghi-đè), hai bản thử mới, catalog hay bộ đang dùng. Không commit hay ship hình V4 khi chưa có lệnh “merge V4”.
