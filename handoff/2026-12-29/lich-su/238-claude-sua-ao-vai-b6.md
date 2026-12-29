# Sửa đỉnh vai và màu băng quấn tay Áo vải B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 237](237-codex-kiem-ao-vai-b6.md). Tám thế Áo vải đúng dáng, đúng cách cầm, **còn hai lỗi nhỏ chỉ thấy khi phóng to**. Cả hai sửa bằng script, không vẽ lại. Sửa xong thì Claude trình chủ dự án cả ba áo một lần. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Chủ dự án chưa duyệt áo nào.

## Kết quả kiểm Áo vải

| Câu studio | Kết quả, góc ¾, ảnh tĩnh |
|---|---|
| 2. Dáng | Đạt, cùng thế với hai áo kia ở cả tám cột |
| 4. Trang bị | Đạt. Cán qua lòng tay, ngón ôm vòng, mu tay cầm Cung quay lên, dây Cung sau tay áo. Lớp vũ khí ngoài vùng tay trùng từng pixel bản Bạch Vân Bào |
| 6. Đồng bộ | Màu vải tay khớp thân. **Chưa đạt ở Cung và Quạt:** băng quấn tay khác màu sáu thế kia, xem Việc 2 |
| 7. Nổi bật | Đạt ở 90 px trên cát và đá, nhận ra cả bảy món |
| 8. Tiếp đất | Chưa có bóng |
| 9. Thay đồ | Đạt khi đứng yên: tám thế chung một thân, sườn áo có viền liền, không sót tay cũ. Chưa kiểm khi đi và đánh |
| 12. Sắc nét | Hai vai cân, viền mềm. **Chưa đạt ở đỉnh vai Tay không, Cung, Quạt**, xem Việc 1 |
| 1, 3, 5, 10, 11 | Chưa kiểm hoặc không áp dụng |

Ảnh Claude soi, ô đầu là người gốc: [đỉnh vai 12×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/claude-kiem/dinh-vai-12x.png) · [vai 4×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/claude-kiem/vai-4x.png) · [sườn 5×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/claude-kiem/suon-5x.png) · [tay 4×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/claude-kiem/tay-4x.png) · [90 px phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/claude-kiem/map-90-3x.png).

## Việc cần làm

Chép `build.py`, `check.py`, `prep.py`, `genA.png`, `genB.png`, `robe.png` và `prompt.txt` từ [b6-ao-vai-29](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/) sang thư mục mới `ban-thu/b6-ao-vai-29-2/` rồi sửa. Phiên chính tự làm, không chia subagent.

**1. Đỉnh đường ráp vai nhú lên.** Ở (438, 303), nét ráp cao hơn mép tay áo 3 px ở Tay không và Quạt, 2 px ở Cung, nên đường vai gãy một nấc. Vòm vai của tay đang hơi thấp. Trong `build.py`, dòng `V=np.interp(...)`, đổi `[128,128,130,128,79,112]` thành `[128,130,132,133,83,117]`. Claude đã chạy thử số này: đường vai liền ở cả tám thế, [hàng trên là bản đang có, hàng giữa là sau khi đổi](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/claude-kiem/thu-sua.png), các cột là Thương, Tay không, Cung, Quạt.

**2. Băng quấn tay của Cung và Quạt ngả xám.** Sáu thế kia có dây chéo xanh bạc. Chỉ nhuộm lại **dây chéo** của Cung và Quạt.

| Trung vị RGB | Cung, Quạt đang có | Cần tới, theo Thương, Bút, Tay không |
|---|---|---|
| Dây chéo | (132, 126, 146) | khoảng (115, 118, 150) |
| Nền da | (54, 48, 58) | Giữ nguyên, đã sát sáu thế kia |

Dùng mặt nạ mềm theo độ sáng. Claude thử nhân màu với ngưỡng cứng thì nền da loang mảng xanh, [hàng dưới của ảnh thử, hai cột phải](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/claude-kiem/thu-sua.png), nên không dùng cách đó. Hai vòng bạc ở cổ tay và khuỷu giữ nguyên. Dây của Cung, Quạt to hơn một chút, giữ nguyên, vì ở 90 px không thấy.

## Tiêu chí hoàn thành

- [ ] Đường vai ở cả tám thế: từ x 436 tới 449, điểm cao nhất của hai cột cạnh nhau không lệch quá 1 px. Script [kiem-2.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/claude-kiem/kiem-2.py) in sẵn dãy số này; nó đọc `kiem.py`, chép cả hai vào `claude-kiem/` của thư mục mới rồi chạy từ thư mục mới.
- [ ] Dây chéo Cung và Quạt lệch không quá 8 mỗi kênh so với số cần tới, nền da không loang.
- [ ] Bàn tay, vòng bạc, thân và vũ khí giữ nguyên. Kiếm, Đao, Thương, Trượng, Bút và Tay không không đổi gì ngoài vòm vai.
- [ ] Xuất lại đủ `compare.png`, `hands.png`, `map-90.png`, ảnh vai 7× trên hai nền.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án duyệt:** [dáng đi phải của nam B5](234-claude-sua-tu-van-bao.md#kết-quả-kiểm), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), để mở ba hướng còn lại. Chưa duyệt thì chưa vẽ ba hướng đó. Claude sẽ hỏi cùng lúc với ba áo.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Nam đi chưa có bóng, chưa kiểm trong game.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-ao-vai-29` và [toàn bộ danh sách bản 236](236-claude-ao-vai-b6.md#không-được-ghi-đè). Không commit hay `ship` hình.
