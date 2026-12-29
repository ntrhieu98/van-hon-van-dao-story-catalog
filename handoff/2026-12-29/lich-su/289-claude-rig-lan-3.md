# Rig lần 3: sửa chỗ nối mảnh · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 288](288-codex-kiem-rig-lan-2.md). Sáu điểm của lần 2 đều đạt: hết lỗ nách, đủ cổ áo, một giáp vai, tà không gãy, chân trụ đứng yên, hai tay ôm cùng cán. Còn năm lỗi nhỏ ở chỗ nối. Bốn lỗi sửa bằng script, một lỗi cần ba mảnh vẽ mới. Sửa xong là đủ để đưa chủ dự án quyết có dùng rig không.

[Tay lần 2](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/mau/tay-lan-2.png) · [Claude thử sửa](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/mau/thu-tay.png) · [đi Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/mau/thu-di-kiem.png) · [thế đứng](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/mau/thu-dung.png)

## Năm lỗi phải sửa

| # | Thấy gì, ở đâu | Sửa |
|---|---|---|
| 1 | **Khuỷu tay thừa góc.** Áo vải lòi mẩu viền xám sau khuỷu ở chém 0, 3 và Thương 0–5. Bạch Vân Bào khuỷu vuông như hộp ở chém 0, 3 và Thương 1–4 | Bắp tay mới, đầu dưới tròn, không viền. Prompt C, mảnh 1 và 2 |
| 2 | **Nắm tay phải dán đè lên cửa tay.** Mép cổ tay cụt, không viền đen, rõ nhất ở Thương 2. Da nhạt hơn mặt và tay kia: trung bình 232, 182, 149 so với 235, 173, 141 của bàn tay buông | Khi cầm vũ khí, vẽ nắm tay **trước** ống tay. Nắm tay mới có cổ tay dài và viền đen. Prompt C, mảnh 3 |
| 3 | **Vũ khí răng cưa** ở mọi khung, vì thu nhỏ 0,414 và xoay trong một bước | Thu nhỏ bằng LANCZOS trước, rồi mới xoay |
| 4 | **Gối Áo vải** chỉ lòi một mẩu viền xám phía trước ở mọi khung đi. Mẫu 29-4 có viền ngang đủ bề rộng dưới gấu quần | Trong `blue/shin.png`, dời dải viền xuống 8 px và lấp chỗ cũ bằng màu vải phía trên |
| 5 | **Thế đứng nối khuỵu gối**, trông như đang ngồi, giữ tới 320 ms | Nâng người 12 px, tính lại gối theo chiều dài đùi và cẳng chân |

Lỗi 2 (thứ tự lớp), 3 và 5 đã sửa sẵn trong [`mau/rig.py`](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/mau/rig.py), chạy được khi chép lên `b6-rig-3/`. Ảnh thử dùng bắp tay và nắm tay chữa tạm bằng script: hướng đúng, nhưng viền khuỷu của Bạch Vân Bào bị mất nên phải vẽ mảnh thật.

## Cách làm

1. Chép `blue`, `white`, `cut.py`, `verify.py`, `measure.py`, `grip.png` từ `b6-rig-2` sang `b6-rig-3`, lấy `mau/rig.py` làm `rig.py`. Hai bảng khớp trong `mau/` giữ nguyên.
2. Vẽ Prompt C, tối đa ba lượt ImageGen. Cắt, chỉnh cỡ, đặt neo: vai của bắp tay giữ chỗ cũ, tâm cung tròn đầu dưới trùng khuỷu, cách vai 54 px. Bán kính khoảng 14 px với Áo vải, 17 px với Bạch Vân Bào.
3. Nắm tay dùng chung hai áo. Ở Thương 2 của Bạch Vân Bào cẳng tay co ngắn nên cửa tay rộng còn che nửa nắm tay: rút cửa tay vừa đủ thấy bốn đốt ngón, bằng một luật chung theo độ co.
4. Mã không có nhánh theo tên áo hoặc số khung.

**Prompt C.** Ảnh 1 `b6-rig-3/tay-ref.png`, ảnh 2 `b6-rig-2/white/slash-2.png`. Ảnh 1 chưa có, dựng trước: ghép `blue/arm.png`, `white/arm.png`, `grip.png`, `blue/palm.png` phóng 6 lần thành một hàng.

```text
Image 1 = existing cut-out puppet pieces, left to right: blue upper arm, white upper arm, closed right hand, open right hand. Image 2 = the finished character. Match their scale relationship, line weight, colors and light exactly.
Draw THREE new puppet pieces in a 3 x 1 row, wide empty gaps, nothing touching:
1. Blue upper arm sleeve, straight and vertical, soft folds. BOTH ends are full smooth half circles of the same cloth, like a capsule. The lower end is the elbow: no cuff, no grey band, no opening, no flat cut.
2. White upper arm sleeve with the gold embroidery, straight and vertical, the same capsule shape. The elbow end is a full smooth half circle of white cloth: no flat cut, no corner, no opening, no pauldron.
3. RIGHT hand closed around an invisible shaft, seen from the BACK of the hand, four knuckles and curled fingers clearly separated, with a long bare wrist that continues well behind the hand. Same warm skin color as the open hand in image 1. Continuous dark outline.
Every piece has a complete dark outline. Transparent background. No weapon, no shadow, no text, no extra pieces.
```

## Tiêu chí hoàn thành

- [ ] Hai áo, bốn động tác, một lệnh dựng hết, hai lần chạy ra cùng điểm ảnh. `verify.py` vẫn đạt.
- [ ] Phóng 7 lần, mọi khung: khuỷu tròn, viền đen liền, không còn mẩu xám. Áo vải có viền xám ngang dưới gấu quần như 29-4.
- [ ] Nắm tay chui ra từ cửa tay, thấy đủ bốn đốt ngón, màu da lệch bàn tay buông tối đa 5 mỗi kênh.
- [ ] Cán và lưỡi vũ khí mịn khi phóng 3 lần.
- [ ] Thế đứng nối thẳng người. Tà, chân trụ, cỡ đầu không đổi so với lần 2.

**Nộp:** như lần 2, thêm ảnh so tay lần 2 và lần 3 cùng khung với `tay-lan-2.png`. Phiên chính tự làm, không chia subagent.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm:** từng khung của bốn động tác hai áo, phóng gần tay, khuỷu, gối; khung GIF đi, đi Kiếm và chém ở 90 px; thời lượng của bốn GIF tốc độ thật; góc tà từng khung.
- **Cho qua:** quần lộ giữa hai tà của Bạch Vân Bào ở đi 3, 4 và Thương 2–4, vì áo xẻ hông và đùi dẫn trước vẫn được che. Vai xa nhô trước cổ ở khung lấy đà, vì thân đang xoay. Cẳng chân 5, cẳng tay 7 còn 63%, đã cho qua từ lần 2.
- **Studio game:** câu 5, 10, 11 không áp dụng. Câu 6, 7, 8 đạt. Câu 3 chưa đạt vì lỗi 5, câu 4 vì lỗi 2 và 3, câu 9 và 12 vì lỗi 1, 3 và 4. Câu 1, 2 chỉ xem được ở thế đứng nối, chờ lỗi 5.
- **Chưa kiểm:** GIF phát liên tục, chạy trong game, nối với sprite đứng thật, Prompt C.

## Còn chờ

- **Chủ dự án:** [ba áo và ba chiêu](../moi-duyet-ba-ao-va-ba-chieu.md), ba hướng đi mới của nam B5, Đao vác vai hay hạ thấp. Chưa có câu trả lời, đừng coi là đã duyệt.
- **Sau rig lần 3:** đạt thì Claude đưa chủ dự án quyết rig có thành cách làm chính không. Sáu vũ khí còn lại và các hướng khác chờ quyết định đó.
- Các việc khác: [bản 279](279-claude-ao-vai-di-phai.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-rig-2`, `b6-rig-3/mau` và [danh sách bản 287](287-claude-rig-lan-2.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình. Chỉ sửa `handoff/README.md` khi mọi tệp khác đã xong.
