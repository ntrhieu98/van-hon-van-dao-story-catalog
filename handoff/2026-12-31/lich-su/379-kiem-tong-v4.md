# Kiểm chung tám nhóm hình V4 · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

[Mở trang so sánh và GIF](../../../assets/imagegen/hieu-ung/ban-thu/studio-31.html) trong workspace. Chọn tốc độ thật hoặc chậm ¼, bấm ảnh để xem nguyên cỡ. [Bàn giao 378](378-quai-thuong-but.md). Chủ dự án yêu cầu Claude kiểm gộp một lượt sau khi Codex kiểm Studio. Chưa đề nghị duyệt. Kiểm cả các lỗi dưới đây, trả Codex một danh sách theo hướng và khung. Chỉ chuyển Chủ dự án khi không còn lỗi.

## Codex đã kiểm Studio

Đã xem bảng hình, bóng đen bốn nhân vật, các khung GIF trích ở hai tốc độ trên nền map và chạy trang thử trong Chromium 390 × 844. Cả hai tốc độ tải đủ 33 ảnh, không tràn ngang. Chưa xem liên tục từng GIF bằng mắt ở cả hai tốc độ, chưa kiểm chuyển động trong game. Claude xem lại trọn vòng theo [12 câu Studio](../../../AGENTS.md). Các đường dẫn bên dưới là bản thử cục bộ.

### G3 · [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

[Ba loài trên tuyết và đá](../../../assets/imagegen/hieu-ung/ban-thu/30-map-quai-1/so.jpg) · [GIF](../../../assets/imagegen/hieu-ung/ban-thu/30-map-quai-1/tren-map.gif) · [prompt](../../../assets/imagegen/hieu-ung/ban-thu/30-map-quai-1/prompt.txt). Linh Thỏ có sáu dáng mới. Linh Hồ và Tuyết Lang dùng lại sáu dáng của `quai-v4-5/mob-fox` và `mob3-snow-0/lan-2`, thêm rình và áp sát. Câu 2, 6, 7, 8, 12 nhìn ra loài ở 47/68/84 px cạnh người 90 px. Hướng phải, chuông Thỏ rõ nhất ô đứng, các ô sau chủ yếu còn tua đỏ. Nanh Lang khó đọc ở dáng áp sát. Cần kiểm cỡ đầu Hồ khi hạ thân và nhịp nối. GIF là bảng đổi dáng. Chưa kiểm bầy, hướng trái, bóng và đường chạy thật.

### P2 và bỏ thủy mặc · [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

[Tám chiêu ở năm thời điểm](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-17/tam-chieu.jpg), lần lượt Kiếm 5, Đao 13, Trượng 14, Quyền 13, Cung 16, Quạt 16, Thương và Bút 17. Câu 10–11 không thấy mảng mực ở các mốc ngang đã soát. Thương bỏ lớp sau rồng, giữ tan theo thân rồng, hai bảng `do.csv` và `khung.csv` giống bản 16. [Ngang hai hướng](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-17/thuong/p2/nam-nhip-ngang.jpg) · [dọc](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-17/thuong/p2/nam-nhip-doc.jpg). Không vẽ lại rồng. Vẫn kiểm tiếp [phần còn lại của bản 16](../../2026-12-30/lich-su/362-ve-nen-bai-san.md#claude-đã-kiểm-gì).

[Bút ngang và dọc](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-17/but/so.jpg) · [prompt](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-17/but/prompt.txt). Giữ cổng tím 9, bỏ `vet-muc`, thêm thủ và lấy đà. Tám cổng đóng ở 1400 ms, đen trắng 200 ms, xích rơi. GIF hai chiêu đều 2600/10400 ms. Câu 2–4, 10–12 cần kiểm đầu và điểm nắm lúc chuyển dáng ở 300, 1400, 2050 ms. Ba dáng Bút là ảnh liền, chưa dùng chung lớp đầu. Dọc hai cổng ngoài bị cắt mép, cổng xa nhỏ, vòng báo mất màu đỏ trong nhịp đen trắng, xích có thể chồng người lúc rơi. Chưa kiểm dấu đất sau 2600 ms hoặc Bút lật trái trong game.

### D · [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56)

[Ba làng trước và sau](../../../assets/imagegen/hieu-ung/ban-thu/30-lang-net-2/so-ba-lang.jpg). Mỗi thư mục `kinh`, `son`, `nham` cạnh ảnh có 16 ô, `net.py`, `can.py`, `kiem/lech.txt`, `scene/map.webp` 4992 × 2835. Prompt ở `kinh/prompt.txt`, hai làng sau có `net*.txt`. Câu 6–8, 11–12 giữ màu, lối chính và quảng trường trên ảnh tổng. Độ lệch lớn nhất theo phép đo của script lần lượt 1,66 / 1,03 / 0,90 px gốc. Kiểm cận 16 mép từng làng, lớp che mái/cây, va chạm và đoạn đi thật. Chưa có clip chạy trong từng làng.

### A2 và vũ khí nhỏ · [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62)

[Bảng ghép](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-1/so.png) · [hai hướng từ GIF](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-1/kiem-gif.jpg). Dưới `assets/imagegen/sheets/characters/ban-thu/`, mỗi `b7-{thuong,truong,cung,quat,but,quyen}-1/` có `source.png`, `prompt.txt`, 15 thân, đầu và tóc B7 dùng chung khi ghép, `khung.csv`, `so-1.gif`, `so-4.gif`. `b7-dao-tho-1/` có hai thân thở ra. Ghép thử bằng `b7-a2-1/ghep.py`. GIF 3400/13600 ms, riêng hai thân Đao 800/3200 ms.

**Chưa đạt trọn câu 1–4, 9, 12.** Cả hai hướng đối xứng. Thân 0 và hai biến thể đầu 15–16 thở nhẹ, 1–2 thở ra. Kiểm chênh cổ Đao và chân trụ. Thương, Trượng chạy 5/8 và 6/9 còn giống nhau, cần so nhịp chân và hai nắm. Trượng khung 10 gần chính diện. Quyền 7–9 duỗi tay thẳng, 12 sang 13 thu nhanh. Quạt đã sửa nắm đúng chốt, còn gần mặt ở 11. Bút 0–2 cần phóng to xem ngón quặp cán. Cung 11–12 tay sau còn thấp so với má, dây và tên ghép thử cần kiểm lại khi nhả. Chưa kiểm đổi đồ, linh khí trước sau, bước bám đất, lớp che và bóng game. Cần kiểm lại khi lồng tay với cán trước khi dùng.

**Trang nhân vật.** Cổng 8765 không phản hồi khi kiểm, đã mở bản HTML gốc bằng Chromium. [Desktop](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-1/trang-1440.png) · [điện thoại gốc](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-1/trang-390.png) · [thử viewport](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-1/thu-viewport.png). Kiếm đứng dài 68,4–70,2% người, gần mẫu 69%. Thiếu viewport làm trang 980 px thu xuống 39,8% ở 390 px, ảnh 360 còn 143 px, kiếm còn 55 px, lưỡi dày khoảng 3 px. Thử trong bộ nhớ với viewport theo thiết bị và giới hạn ảnh theo chiều ngang đã đưa ảnh về 360 px. Claude sửa mẫu trang xem khi dựng lại và so độ dày lưỡi trên áo ở desktop. Chưa sửa trang gốc hoặc game.

### L và M · [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57)

[Sáu hiệu ứng](../../../assets/imagegen/hieu-ung/ban-thu/31-trung-don-1/so.jpg) · [prompt](../../../assets/imagegen/hieu-ung/ban-thu/31-trung-don-1/sheet.txt). Mỗi loại bốn khung, trúng thường 160 ms. Câu 7, 10–11 đã sửa ranh sen và tia vàng, đưa sen và lá sau người. Soát khung 2–3 của đột phá và rơi đồ vì mép sáng sát nhau, kiểm khiên có che thân quá lâu. Dùng Kiếm 5 làm tham chiếu thử, chưa xác nhận duyệt chất liệu.

[24 icon](../../../assets/imagegen/hieu-ung/ban-thu/31-icon-3/so.png) · [24 px](../../../assets/imagegen/hieu-ung/ban-thu/31-icon-3/so-24.png) · [prompt](../../../assets/imagegen/hieu-ung/ban-thu/31-icon-3/gear.txt). Tên trong `items.json` theo `DROP_GEAR` của `src/server/shop-rules.ts` trên main game. Câu 7, 10 đọc được bốn loại, so kỹ Thái Hằng và Khởi Nguyên cùng viền vàng. Tám icon nông sản đã phát hành ở [v0.1.7-assets](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/releases/tag/v0.1.7-assets), phần game theo [#141](https://github.com/giathanh/van-hon-van-dao/issues/141).

### E · [bốn nhân vật chính](../../2026-12-30/viec-sau-duyet.md#việc-e-nhân-vật-story-bảng-theo-mã)

[Bảng đứng, 90 px và bóng đen](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-1/so.png). Từng thư mục có `idle.png` và `prompt.txt`, dùng `sua/` của Thanh Y và Chiêu Nguyệt. Câu 2, 6, 7, 12 nhận ra bốn bóng khác nhau. Kiểm đầu Liệt hơi lớn, dây cung Tần Mặc mảnh, sáo Nguyệt chìm vào áo. Chỉ có dáng đứng, chưa kiểm chuyển động và thay đồ. Chờ chủ dự án xem bốn người trước khi nhân ra các mã còn lại.

## Việc giữ lại và giới hạn

- Giữ kết quả và phần chưa kiểm của [cầu gỗ, cửa hang](378-quai-thuong-but.md#kết-quả-kiểm-cầu-gỗ-và-cửa-hang). Chưa chạy game, chưa xác minh bóng, lỗ ván và đường rộng 200 px toàn tuyến.
- Chờ sáu hệ đạt mới làm [rồng #63](../../2026-12-30/do-hoa-con-thieu.md#k-tọa-kỵ-mẫu-rồng-63). Chờ tám hệ đạt và chọn phom trước [áo và cánh](../../2026-12-30/viec-sau-duyet.md#việc-f-áo-có-phom-riêng-và-cánh-biết-vỗ). Chờ tám tuyệt kỹ đạt trước [29 chiêu còn lại](../../2026-12-30/lich-su/330-vfx-iii-tuyet-ky.md).
- Không ghi đè các bản thử vừa giao, `30-map-san-4/`, `30-map-san-3/`, `30-map-mau-7/`, [danh sách cũ](376-sua-cau-va-cua-hang.md#không-được-ghi-đè), bộ đã duyệt hoặc bộ đang dùng. Chưa duyệt, không ship hình.
