# Sửa cán Bút ở Tử Vân Bào và Áo vải B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 239](239-codex-kiem-ao-vai-b6-2.md). **Đỉnh vai và băng tay Áo vải đạt.** Nhưng khi soi lại cả ba áo trước lúc trình duyệt, Claude thấy **thế Bút của Tử Vân Bào và Áo vải còn lỗi ở chỗ cán ló ra khỏi nắm tay**. Các lượt kiểm trước, kể cả [bản 236](236-claude-ao-vai-b6.md#kết-quả-kiểm-tử-vân-bào) và [bản 238](238-claude-sua-ao-vai-b6.md#kết-quả-kiểm-áo-vải), đã bỏ sót và ghi đạt nhầm. Chỉ sửa script, không vẽ lại. Claude đã thử và cách sửa dưới đây chạy đúng. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Chủ dự án chưa duyệt áo nào.

## Kết quả kiểm

| Câu studio | Kết quả, góc ¾, ảnh tĩnh |
|---|---|
| 2. Dáng | Đạt cả ba áo |
| 4. Trang bị | **Bút chưa đạt ở Tử Vân Bào và Áo vải**, xem dưới. Bút của Bạch Vân Bào và sáu món kia của cả ba áo đạt |
| 6. Đồng bộ | Đạt. Dây chéo Cung, Quạt đã xanh bạc. Dây to hơn sáu thế kia, ở 90 px không thấy |
| 7. Nổi bật | Đạt ở 90 px trên cát và đá |
| 8. Tiếp đất | Chưa có bóng |
| 9. Thay đồ | Đạt khi đứng yên. Chưa kiểm khi đi và đánh |
| 12. Sắc nét | Đạt ở vai: tám thế lệch tối đa 1 px. So với bản trước, ngoài vòm vai chỉ dây chéo Cung và Quạt đổi, Kiếm và Đao không đổi điểm nào |
| 1, 3, 5, 10, 11 | Chưa kiểm hoặc không áp dụng |

## Việc cần làm

Xem [trước và sau, phóng 7 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/claude-kiem/but-truoc-sau-7x.png): hai cột trái là Tử Vân Bào, hai cột phải là Áo vải. Tọa độ trên ảnh 900 × 1120. Số và cách ghép nằm trong [but-thu.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/claude-kiem/but-thu.py), chép sang `build.py` của từng áo, chỉ cho thế Bút (`i==2`).

| Lỗi | Áo | Cách sửa |
|---|---|---|
| Cán ló ra dưới ngón út chỉ rộng nửa cán, tới y 458 thì phình ra thành một nấc | Cả hai | Vùng che đang phủ cả gốc bàn tay. Thay đa giác che của Bút bằng `FINGERS`, chỉ phủ các ngón. Vẽ mặt nạ ở cỡ gấp bốn rồi thu lại cho mềm mép |
| Mẩu nâu kẹp giữa ngón trỏ và ngón cái, x 270–276, y 400–403 | Áo vải | Cắt khỏi tay bằng `SPECK` |
| Khe sáng 1 px giữa cán và hộ uyển, x 311–321, y 457–467 | Áo vải | Lót miếng tối `BACK` phía sau tay. Tử Vân Bào đã có sẵn miếng lót |

Lưu vào hai thư mục mới `ban-thu/b6-tu-van-bao-29-3/` và `ban-thu/b6-ao-vai-29-3/`, chép script và ảnh nguồn từ bản `-2`. `build.py` của Áo vải đang đọc Tử Vân Bào từ `b6-tu-van-bao-29-2` để ghép ảnh so sánh, đổi sang `-3`. `verify.py` đang so với `b6-ao-vai-29` và đòi lớp Bút giữ nguyên, sửa lại cho khớp. Phiên chính tự làm, không chia subagent.

## Tiêu chí hoàn thành

- [ ] Bút ở cả hai áo: cán rộng đều từ mép ngón út xuống tới đuôi, không có nấc, không khe sáng, không mẩu nâu, xem ở 7 lần trên nền sáng và tối.
- [ ] Ngón út còn nguyên viền tối. Vị trí, góc và chiều dài Bút giữ nguyên.
- [ ] Bảy thế còn lại của mỗi áo trùng từng pixel bản `-2`.
- [ ] Xuất lại `compare.png` đủ ba áo, `hands.png`, `map-90.png` và ảnh Bút 7 lần của cả hai áo.

Đạt thì Claude trình chủ dự án một lần: cả ba áo, và [dáng đi phải nam B5](234-claude-sua-tu-van-bao.md#kết-quả-kiểm).

## Còn chờ và chưa kiểm

- **Chờ chủ dự án duyệt:** dáng đi phải của nam B5, [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), để mở ba hướng còn lại. Chưa duyệt thì chưa vẽ ba hướng đó.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Nam đi chưa có bóng, chưa kiểm trong game.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-tu-van-bao-29-2`, `b6-ao-vai-29-2` và [toàn bộ danh sách bản 238](238-claude-sua-ao-vai-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
