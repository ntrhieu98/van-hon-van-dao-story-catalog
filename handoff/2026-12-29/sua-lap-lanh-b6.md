# Sửa tay Bút, ánh Quạt và GIF của Áo vải B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 270](lich-su/270-codex-kiem-lap-lanh-b6.md). Hướng, cỡ và thế cầm của bảy món đạt. Còn sáu điểm dưới đây, sửa xong Claude kiểm lại rồi mới làm Bạch Vân Bào và Tử Vân Bào. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Yêu cầu gốc: [bản 269](lich-su/269-claude-but-dung-huong-va-lap-lanh.md).

Lưu vào `assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/`, chép đủ bộ từ [29-13](../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/) rồi sửa. Tọa độ theo khung 900 × 1240.

## Cần sửa

| # | Chỗ | Lỗi | Sửa thành |
|---|---|---|---|
| 1 | Tay cầm Bút, `but-front` | Gần như mất viền đậm: độ sáng viền 128, tay buông của cùng người 57, tay cầm Kiếm 106. Đứng cạnh tay kia trông nhạt và mềm | Viền nâu đen liền một nét, dày như tay buông, độ sáng viền tối đa 106. Không tô đậm nếp trong lòng tay |
| 2 | Cổ tay Bút | Mép dưới vòng bạc răng cưa; góc phải (656, 672) thò xuống như mảnh rời; vài chấm đen rơi ngoài tay quanh (622, 674) | Vòng bạc cong trơn và khép hai đầu như `tay-khong-b6`, cổ tay chui vào trong vòng, không còn chấm rời |
| 3 | Ngón út cầm Bút | Đầu ngón nhọn như móng vuốt, ló ra tại (628, 757) | Đầu ngón tròn, hoặc khuất hẳn sau cán |
| 4 | `but-base` và `but-loose` | Mảnh viền áo quần bị cắt nhầm sang `but-loose`, làm viền ống quần trong `but-base` khuyết quanh (604, 709) và (609, 757). Bây giờ bút đang che, nhưng khi đi sẽ lộ | Trả các mảnh viền về `but-base`. `but-loose` chỉ còn bàn tay |
| 5 | Lấp lánh Quạt | Ở 90 px không thấy đốm sao: sao trắng nằm trên giấy trắng. Vệt sáng còn quét cả tua và hạt ngọc dưới tay (khung 4 đến 6), và làm trắng vành quạt sát cằm ở khung 9 | Dời phần lớn sao sang nan đen và góc vàng, ví dụ quanh (450, 530), (560, 435), (400, 600). Sao nào còn trên giấy thì có viền mảnh hồng tím hoặc xanh ngọc đậm. Bỏ vệt sáng dưới chốt quạt, giảm sáng ở vành gần cằm |
| 6 | Vệt sáng của bảy món | Phủ gần đặc (độ đục 0,88) nên chuôi Kiếm, đầu rồng của Đao ở khung 4 và trăng của Trượng ở khung 9 thành mảng nhạt, mất hết nét chạm | Cộng sáng theo độ sáng của chính vũ khí, hoặc hạ độ đục còn khoảng 0,5 và thu hẹp vệt. Vẫn thấy nét chạm khi vệt chạy qua |

**GIF sai màu:** bảng 256 màu chung cho mọi khung làm sao của cả bảy món ngả về một màu vàng xám. Lớp PNG của Trượng là (207, 255, 233), trong GIF thành (215, 197, 170). Đây là lỗi ảnh mời duyệt, không phải lỗi lớp hiệu ứng, nhưng chủ dự án sẽ xem GIF. Xuất lại với bảng màu riêng từng khung và chừa màu cho vũ khí cùng hiệu ứng.

**Dọn kèm:** xóa điểm rời một pixel ở `cung-front` (367, 714) và lớp mờ quanh `kiem-weapon`, `dao-weapon`, `cung-weapon` (độ đục 12 trở xuống, mỗi món hơn 14.000 pixel, cách vũ khí trên 5 pixel). Script ghi ảnh tạm vào thư mục của bộ, không ghi `/tmp`: `check.py` hiện dừng ở dòng cuối vì chỗ này.

## Cách làm

Mục 1 đến 3: thử sửa bằng script từ nguồn đang có trước. Vẫn nhạt hoặc nhọn thì vẽ lại bàn tay bằng prompt ở [mục Bút bản 269](lich-su/269-claude-but-dung-huong-va-lap-lanh.md#1-bút), thêm hai câu này vào trước `No sleeve`:

```text
Bold continuous near-black outline around the whole hand, the same thickness as the outline of the bare hand in
reference two. Rounded fingertips; the little finger ends in a soft rounded tip hidden behind the shaft, never a point.
```

Mục 4 đến 6, GIF và dọn kèm: chỉ dùng script. Ít việc và phụ thuộc nhau, không cần chia subagent.

## Tiêu chí hoàn thành

- [ ] Bàn tay Bút đặt cạnh tay buông ở 7 lần, trên nền sáng, tối và hồng: viền đậm ngang nhau, cổ tay liền, không chấm rời, không ngón nhọn.
- [ ] Tắt lớp Bút và tay: viền áo, viền quần của `but-base` liền nét.
- [ ] Quạt ở 90 px trên cát và đá: khung nào cũng nhận ra ít nhất một đốm sao, không đốm nào trên mặt, tua không sáng theo vệt.
- [ ] Khung 4 và 9 của cả bảy món phóng lớn: còn thấy nét chạm dưới vệt sáng.
- [ ] Màu trung bình của sao trong GIF lệch lớp PNG tối đa 20 mỗi kênh. Bốn GIF đúng 16 khung, 80 và 320 ms.
- [ ] Thế cầm, cỡ và góc bảy món giữ như 29-13. Phần người ngoài tay và vũ khí trùng từng pixel. Ghép các lớp ra đúng `-b6`.
- [ ] Có lại bốn loại ảnh của 29-13: cạnh mẫu, bảy món, tay 7 lần, GIF. Kèm prompt nếu đã vẽ lại.

Xong thì giao Claude kiểm.

## Kết quả kiểm của Claude

| Câu studio | Bảy món trên Áo vải |
|---|---|
| 2. Dáng | Đạt |
| 4. Trang bị | Đạt về hướng, điểm nắm, chiều dài và độ sắc. Bút cùng tay, cùng hướng mẫu lật gương. **Tay Bút chưa đạt**, mục 1 đến 3 |
| 6. Đồng bộ | **Chưa đạt** ở viền tay Bút |
| 7. Nổi bật, 90 px | Sáu món đạt khi ghép thẳng từ PNG. **Quạt chưa đạt** |
| 9. Thay đồ | **Chưa đạt** ở `but-base`, mục 4 |
| 11. Màu và ánh sáng | **Chưa đạt**, mục 5 và 6 |
| 12. Sắc nét | Đạt, trừ tay Bút |
| 1, 3, 5, 8, 10 | Chưa kiểm hoặc không áp dụng: người đứng yên một khung, chưa có bóng |

- **Đã đo:** Bút, Đao, Cung, Quạt dài gấp 1,148 đến 1,152 lần bản cũ. Kiếm, Thương, Trượng không có lớp vũ khí cũ nên chỉ so bằng mắt. Phần người của sáu món không lệch pixel nào ngoài vùng tay và vũ khí. Bút chỉ khác ở vùng hai tay.
- **Đã xem:** lấp lánh theo từng khung nối tiếp ở 90 px, trên cát và mép đá. Sao đổi chỗ đều, khung 16 nối khung 1 không nhảy.
- **Để chủ dự án quyết khi mời duyệt:** Quạt to hơn nên che cổ, vành cách cằm khoảng 10 pixel, tức 1 pixel ở cỡ trong game. Mặt không bị che nên giữ nguyên.
- **Chưa kiểm:** GIF phát liên tục, vì Claude chỉ xem được từng khung; thở, đi, đánh khi cầm vũ khí; góc khác; bóng; thú cưỡi; trong game. Khi đi, Bút chéo trước hai chân nên phải xem lại chỗ che gối.

## Còn chờ

- Bạch Vân Bào, Tử Vân Bào cỡ mới và lấp lánh: đợi bản này đạt.
- Đổi Bút, cỡ và lấp lánh của B5, V4: đợi chủ dự án duyệt B6.
- Ba hướng đi mới của nam B5 **vẫn chưa được trả lời**, đừng coi là đã duyệt.
- [Các việc dang dở khác của bản 269](lich-su/269-claude-but-dung-huong-va-lap-lanh.md#còn-chờ) và [bảng trạng thái](../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-29-13` và [toàn bộ danh sách bản 269](lich-su/269-claude-but-dung-huong-va-lap-lanh.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
