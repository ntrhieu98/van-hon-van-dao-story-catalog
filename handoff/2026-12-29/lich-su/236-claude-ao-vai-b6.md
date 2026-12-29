# Ghép tám thế cho Áo vải B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 235](235-codex-kiem-tam-the-tu-van.md). **Tám thế Tử Vân Bào đạt**, không cần sửa gì thêm. Còn lại Áo vải, chiếc áo cuối của [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Áo vải đạt thì Claude gom ba áo đưa chủ dự án duyệt một lần. Chủ dự án chưa duyệt hình nào ở đây.

## Kết quả kiểm Tử Vân Bào

| Câu studio | Kết quả, góc ¾, ảnh tĩnh |
|---|---|
| 2. Dáng | Đạt, cùng thế với Bạch Vân Bào ở cả tám cột |
| 4. Trang bị | Đạt. Cán qua lòng tay, ngón ôm vòng, mu tay cầm Cung quay lên. Bút hết mẩu nâu và khe sáng, ngón út tròn. Quạt: ngón út kín, sát cán. Lớp vũ khí ngoài vùng tay trùng từng pixel bản Bạch Vân Bào |
| 6. Đồng bộ | Đạt. Nét tay đã mềm ngang thân áo |
| 7. Nổi bật | Đạt ở 90 px trên cát và đá, nhận ra cả bảy món |
| 8. Tiếp đất | Chưa có bóng |
| 9. Thay đồ | Đạt khi đứng yên: một thân cho cả tám thế, giáp vai phủ đúng lên tay áo. Chưa kiểm khi đi và đánh |
| 12. Sắc nét | Đạt. Hết răng cưa, mép đai trái liền một nét. Sát cán Kiếm và Đao còn một, hai pixel sẫm, ngang bản Bạch Vân Bào đã đạt |
| 1, 3, 5, 10, 11 | Chưa kiểm hoặc không áp dụng |

Ảnh Claude soi: [Kiếm, Đao, Bút, Thương 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/claude-kiem/tay-7x-a.png) · [Trượng, Cung, Quạt, tay không 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/claude-kiem/tay-7x-b.png) · [mép da sát cán, hàng cuối là Bạch Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/claude-kiem/mep-10x.png) · [chỗ nối vai 4×](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/claude-kiem/vai-4x.png).

## Việc cần làm

Dựng Áo vải (người bên trái trong [robes.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/robes.png)) với bảy món và tay không, góc ¾. Chép [build.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/build.py) và [check.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/check.py) sang thư mục mới rồi sửa. Khác hai áo trước ở một điểm: **Áo vải không có giáp vai che mối nối**, nên tay phải vẽ cả vòm vai. Phiên chính tự làm, không chia subagent. Làm Kiếm và Bút trước, xem mối vai đạt rồi mới làm sáu thế còn lại.

### 1. Thân chung, chỉ cắt bằng script

- Cắt cột x 0–495 của `robes.png`, dán vào khung 900 × 1120 ở **(285, 76)**. Mốc này làm giày trùng hai áo kia, [xem ba áo cạnh nhau](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/claude-kiem/ao-vai-can.png). Đầu lệch sang trái 8 px so với Tử Vân Bào và 15 px so với Bạch Vân Bào, tức khoảng 0,7 và 1,4 px ở cỡ 90 px. Giữ nguyên, Claude sẽ xem lại khi kiểm đổi áo trong game.
- Bỏ tay phải theo nét ráp vai có sẵn, [đường đỏ](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/claude-kiem/ao-vai-duong-cat-8x.png): (438,303) (439,316) (443,330) (446,345) (447,362) (449,380) (451,398) (454,416) (457,430) (460,434). Bỏ mọi thứ bên trái đường này, và phần tay bên trái đai, vạt áo. Không phạm vào đai hay vạt áo.
- Vẽ một nét tối liền dọc đường cắt, dày ngang nét ráp cũ. Khi tay nâng lên, nét này là mép sườn áo.
- Thứ tự lớp như Tử Vân Bào: tay dưới, thân trên, rồi tới vũ khí. Phần vai thừa giấu sau thân.

### 2. Sáu tay mới, vẽ bằng ImageGen

Dùng hai ảnh tay Tử Vân Bào làm ảnh thế, để giữ được số căn trong `build.py`. Thêm 140 px trống ở phía trên mỗi ảnh trước khi gửi, lấy chỗ vẽ vòm vai, rồi trừ lại 140 px khi cắt.

- Lượt A, bốn tay Kiếm, Thương, Bút, tay không: ảnh thế là [arms-gen.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29/arms-gen.png).
- Lượt B, hai tay Cung, Quạt: ảnh thế là [arms-gen.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/arms-gen.png).
- Ảnh áo cho cả hai lượt: người bên trái của `robes.png`, cắt riêng ra.
- Đao dùng lại tay Kiếm, Trượng dùng lại tay Thương.

```text
Transparent PNG sprite parts sheet. Reference one is the pose sheet: isolated RIGHT arms holding plain magenta rods.
Keep every arm in the same place, at the same size, with the same bend, the same hand, the same grip and the same rod.
Change ONLY the clothing, to match the man in reference two: plain dark indigo cloth sleeve, fitted, with soft folds
gathered above the elbow, then a dark cloth forearm wrap with thin crossing bands and one pale silver-blue band at each
end. No gold, no engraving, no purple.
Extend each arm UPWARD into the empty space with a complete rounded natural shoulder cap in the same indigo cloth, as
seen on the man in reference two: the outer shoulder line curves smoothly into the sleeve. The shoulder cap is wide on
the RIGHT side, so it can be tucked behind the torso. No shoulder armor, no cut line, no hole.
Same peach skin, same dark contour width, same painted shading as the references.
Every rod stays plain, straight, round, flat solid magenta #FF00FF, passing THROUGH the closed palm. Nothing else shows
between the thumb and the index finger. The little finger has a complete dark outline. The forearm wrap ends cleanly at
the wrist, with no gap.
Five anatomically correct fingers. No weapon, no body, no glow, no shadow, no text.
```

Mép ngoài vai và bắp tay sau khi ghép phải đi sát các điểm của người gốc: (438,303) (431,308) (425,317) (421,330) (420,345). Từ y 345 trở xuống theo thế tay. ImageGen làm lệch thế thì đo lại góc cán theo lớp vũ khí rồi căn, không xoay vũ khí theo tay.

### 3. Vũ khí

Lấy nguyên lớp `*-weapon.png` trong [b6-bay-mon-29-4](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-4/), giữ vị trí, góc và chiều dài. Kiếm 31,9°, Đao 30,8°. Dây cung sau tay áo như Tử Vân Bào.

## Tiêu chí hoàn thành

- [ ] Mối vai ở cả tám thế: đường vai liền từ cổ áo xuống tay áo, không gãy, không hở, không có hai nét chồng nhau, xem ở 7 lần trên nền sáng và tối. Màu vải tay và thân không lệch.
- [ ] Hai vai cân nhau: vai phải không phồng hay tụt so với người gốc.
- [ ] Tay nâng (Thương, Trượng, Bút, Quạt): sườn áo từ nách tới đai có viền liền, không còn sót mảnh tay cũ.
- [ ] Cán qua lòng tay, ngón ôm vòng, ngón út đủ viền, cổ tay liền băng quấn. Không sót hồng tím.
- [ ] Tám thế chung một thân. Vũ khí ngoài vùng tay trùng từng pixel bản Bạch Vân Bào.
- [ ] Viền tay mềm như thân, biến đổi ở cỡ 3× rồi thu Lanczos.
- [ ] Có ảnh ba áo cạnh nhau cho cả tám thế, cận tay và cận vai trên hai nền, ảnh 90 px trên cát và đá, kèm prompt và script.

Lưu vào thư mục mới `ban-thu/b6-ao-vai-29/`. Không kịp hết thì giao Kiếm và Bút trước, ghi rõ phần còn dở.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án duyệt:** [dáng đi phải của nam B5](234-claude-sua-tu-van-bao.md#kết-quả-kiểm), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), để mở ba hướng còn lại. Chưa duyệt thì chưa vẽ ba hướng đó.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Nam đi chưa có bóng, chưa kiểm trong game.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-tu-van-bao-29-2`, các thư mục trong [bản 234](234-claude-sua-tu-van-bao.md#không-được-ghi-đè), các bộ V4, catalog và bộ đang dùng. Không commit hay `ship` hình.
