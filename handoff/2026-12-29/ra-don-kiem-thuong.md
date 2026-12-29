# Vẽ thử đòn thường của Kiếm và Thương, hướng phải · 29/12/2026

> Đã thay bằng [Rig lần 2](rig-lan-2.md): bỏ ghép tay, ô 960 × 560 và bảng khớp mới.

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Việc 2 của [bản giao này](lich-su/285-claude-don-kiem-thuong-va-rig.md). Làm sau việc 1, vì cần bàn tay nắm đã chỉnh màu.

Hai món này khác nhau nhất: Kiếm một tay và chém vòng, Thương hai tay và đâm thẳng. Cả hai đạt thì mới vẽ sáu món còn lại. Đây là cách vẽ mới nên phiên chính tự làm, không chia subagent. Lưu vào `assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-don-1/`.

## Ảnh đính kèm

| Ảnh | Lấy gì |
|---|---|
| 1. [boot.png](../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/boot.png) | Người, áo, nét, màu, nhìn ngang phải |
| 2. Trong [b6-ao-vai-don-1/mau](../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-don-1/mau/): `kiem-0-2.png`, `kiem-3-5.png`, `thuong-0-2.png`, `thuong-3-5.png` | Vị trí từng khớp và vũ khí, ba khung mỗi lượt |
| 3. [grip.png](../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/grip.png) | Ngón ôm cán |

**Ô khung là 880 × 560, giày trụ chạm y 534** (bộ đi là 427), để mũi vũ khí không bị cắt. `kiem-phai.csv` và `thuong-phai.csv` trong `mau/` đã ghi sẵn theo ô này và theo cỡ vũ khí thật; dùng hai bảng này, không lấy số ở `don-*.csv` gốc.

| Vũ khí | Hình | Tỉ lệ | Điểm nắm trong hình 900 × 1240 | Dài khi ghép |
|---|---|---:|---|---:|
| Kiếm | `../b6-ao-vai-29-17/kiem-weapon.png`, lật gương | 0,414 | (528, 698) sau khi lật, như bộ đi | 291 px |
| Thương | `../b6-ao-vai-29-17/thuong-weapon.png`, mũi ở trên | 0,414 | Tay phải, x 273: y 777 ở khung 0, 942 ở khung 1–4, 723 ở khung 5 | 461 px |

Xem [luật từng khung](../../assets/imagegen/mau/README.md#ra-đòn-và-vận-công) và `don-kiem.gif`, `don-thuong.gif` để thấy nhịp. Không lấy dáng từ sheet đánh trong gói tham khảo, các sheet đó còn [lỗi](review-goi-tu-the-animation.md#phải-sửa-trước-khi-vẽ-theo).

## Cách làm

1. **Vẽ khung 2 trước**, tay không nhưng bàn tay đã khép quanh cán. Đạt dáng và lực rồi mới vẽ khung 0, 1, rồi 3, 4, 5.
2. **Tách lớp** theo [thứ tự lớp nhìn ngang](../../assets/imagegen/mau/README.md#thế-cầm-vũ-khí): thân, vũ khí, bàn tay nắm, cánh tay. Thương thêm bàn tay trái, nằm sau cán, và lớp ngón trái ôm ra trước cán.
3. **Vũ khí ghép bằng script** từ một hình, chỉ xoay và đặt theo `nam`, `dau-vk` trong `don-*.csv`. ImageGen không vẽ vũ khí. Hướng phải, vũ khí gần như song song mặt ảnh nên không co dài ngắn, chỉ xoay.
4. **Vệt chiêu để riêng**, chưa vẽ trong lượt này.

Prompt: [khối chung](../../docs/prompt-imagegen.md#khối-chung), khối [Người](../../docs/prompt-imagegen.md#người-người-chơi-đạo-ảnh-npc-dân-làng), khối [Chuyển động mềm](../../docs/prompt-imagegen.md#chuyển-động-mềm), rồi thêm đoạn dưới. `[BACKGROUND]` là `Transparent background`.

Kiếm:

```text
Image 2 = three numbered skeletons: orange = his own right arm and leg, nearest to the viewer; blue = his own left side; green = where the weapon will be added later.
True profile facing SCREEN RIGHT. Do NOT draw the green weapon: the right hand is closed around an empty straight channel along the green line.
Cell 2 is the hit: long lunge on the right leg, hips driven forward over the planted left foot, right arm fully reaching, chest turned into the blow, left arm thrown back for balance. Cells 0-1 load the weight on the back leg with the torso twisted away. Cells 3-5 pull back without moving the planted left foot.
Tunic hem, belt ends and hair lag one cell behind the hips and whip past them in cell 3.
```

Thương: thay hai câu cuối của đoạn trên bằng:

```text
Both hands are closed around the SAME straight green line in cells 1-4: the right hand near the butt pushes, the left hand at mid-shaft guides. Cell 2 is the hit: long lunge on the LEFT leg, the planted right leg pushes from behind, both arms drive the shaft level. Cells 3-5 pull back without moving the planted right foot.
Tunic hem, belt ends and hair lag one cell behind the hips and whip past them in cell 3.
```

## Tiêu chí hoàn thành

- [ ] Mỗi món đủ sáu khung, từng khớp lệch bảng trong `mau/` tối đa 8 px, cổ tay tối đa 10 px. Kiểm bằng `python3 tools/build-mau.py overlay khop.csv overlay.png KHUNG...`, lệnh này đã nhận ô 880 × 560.
- [ ] Giày trụ ở y 534 và lệch tối đa 2 px từ khung 1 đến 4: chân trái với Kiếm, chân phải với Thương.
- [ ] Kiếm và Thương giữ đúng tỉ lệ 0,414 ở cả sáu khung, mũi lệch `dau-vk` trong `mau/*-phai.csv` tối đa 8 px. Cán xuyên lòng tay, ngón ôm vòng. Thương có hai tay trên cùng một cán ở khung 1 đến 4.
- [ ] Tắt lớp vũ khí vẫn đọc ra lấy đà, dồn lực, thu về ở cỡ 90 px.
- [ ] Khung 5 nối vào hình đứng cầm vũ khí, khung đứng nối vào khung 0 không giật.
- [ ] Đầu cùng cỡ, lệch tối đa 3%. Màu áo, da, giày lệch hình mẫu tối đa 8 mức mỗi kênh.
- [ ] Ghép lại từ các lớp bằng một lệnh, ra đúng từng điểm ảnh.

**Nộp:** khung có và không có vũ khí, các lớp, `khop.csv`, script ghép, `prompt.txt`, ảnh chồng khung xương, GIF 90 px trên nền map theo thời lượng ở cột `ms` và bản chậm ¼. Mỗi sheet thử tối đa ba lượt, hỏng thì giữ bản tốt nhất và ghi khung lỗi.

Không ghi đè [danh sách mới nhất](lich-su/285-claude-don-kiem-thuong-va-rig.md#không-được-ghi-đè).

## Claude đã kiểm và chưa kiểm

- **Đã kiểm khung xương:** chân trụ trượt 0 px từ khung 1 đến 4, tay chân trong tầm với, tổng thời lượng 420 ms. Vũ khí thật dài hơn khung xương cũ 8% với Kiếm và 3% với Thương, đã tính lại trong `mau/`, không mũi nào ra ngoài ô.
- **Chưa kiểm:** prompt chưa chạy thử, chưa có hình vẽ thật theo khung này, nhịp chưa chạy trong game.
