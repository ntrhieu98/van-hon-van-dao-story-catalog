# Rig lần 2: sửa mảnh, thêm đòn Thương · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 286](286-codex-kiem-don-va-rig.md). Hướng rig đáng làm tiếp, còn chủ dự án chưa quyết.

| Phần | Kết quả | Bước sau |
|---|---|---|
| [Áo vải đi phải 29-4](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-4/), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) | **Đạt.** Vệt mờ và hàng chấm đã hết, tay nắm khớp màu da. Mép phải dải đai khung 2 mất viền đen 1 px, ở 90 px không thấy, cho qua | Giữ làm mẫu so sánh |
| [Hai đòn ghép tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-don-1/), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) | **Chưa đạt, bỏ cách này.** Lỗi ở dưới | Không sửa. Làm đòn bằng rig |
| [Rig lần 1](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-1/), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) | **Chưa đạt, gần tới.** Áo thứ hai dùng lại nguyên chuyển động, tà Bạch Vân Bào mềm | Sửa sáu điểm, lưu vào `b6-rig-2/` |

Đòn ghép tay hỏng ở chỗ ghép, không phải ở vài điểm ảnh. Kiếm 2, 3 còn mảnh ngón tay rời cạnh nắm đấm; Kiếm 4, 5 áo bị khoét ở lưng và hông; Thương 0, 4, 5 có mảnh tay, tóc rời; Thương 5 áo đứt ngang hông.

## Bảng khớp mới

Hai lỗi nằm ở bảng của Claude, đã sửa: Kiếm bước quá hẹp (86 px giữa hai cổ chân, nay 146 px, người cúi và hông thấp hơn), Thương khung 5 nhấc cả hai chân nên lơ lửng 14 px.

- Dùng `kiem-phai.csv` và `thuong-phai.csv` trong [b6-rig-2/mau](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/mau/). **Ô nay là 960 × 560**, tâm người ở x 480, giày trụ vẫn ở y 534. Vũ khí vẫn tỉ lệ 0,414.
- Claude đã chạy thử hai bảng này trên bản sao rig lần 1: [Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/mau/thu-kiem.png), [Thương](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/mau/thu-thuong.png). Đây là ảnh xem dáng, còn đủ sáu lỗi dưới. Mũi Kiếm khung 1, 2 bị cắt là do ảnh xem, không phải do ô.

## Sáu điểm phải sửa

Chép `rig.py`, `cut.py`, `verify.py`, `neo.csv` và các mảnh từ `b6-rig-1` sang `b6-rig-2`, rồi sửa ở đó.

| # | Thấy gì, ở đâu | Sửa |
|---|---|---|
| 1 | Áo vải lộ **lỗ nách đen** ở đi 3–5, chém 1–5: mảnh thân vẽ như áo ba lỗ | Mảnh thân mới, sườn kín vải. Prompt A |
| 2 | Áo vải **hở cổ tròn**, mất cổ áo chéo ở đi 0, 1 và Thương 1, vì đầu và cổ nằm trên thân | Mảnh thân mới có cổ áo. Đặt lớp đầu và cổ **sau** thân, tóc xõa vẫn sau cùng |
| 3 | Bạch Vân Bào **hai lớp giáp vai** ở đi 3–5, chém 1–4 và Thương 1–4 | Thân và ống tay trên không giáp; giáp là mảnh riêng gắn ở vai gần, xoay theo nửa góc cánh tay. Tay xa không có giáp. Prompt B |
| 4 | **Bàn tay:** đi 4 cẳng tay nằm ngang mà bàn tay buông thẳng xuống, cổ tay gãy. Tay xa nâu xám, lại thấy mu tay. Cửa tay trắng che gần hết nắm đấm ở Kiếm 1 và Thương 1–4 | Bàn tay xoay theo nửa góc cẳng tay. Da tay xa nhân 0,92 thay cho 0,81, dùng mảnh lòng tay. Cửa tay dừng ở cổ tay để thấy đủ các đốt ngón |
| 5 | **Tà áo:** chém 2 và Thương 2 tà sau phồng như túi và gãy góc ở đốt xương; Áo vải chém 4, 5 tà co hẹp. Đi 3, 4 và chém 2–4 đùi trước thò hẳn ra ngoài tà trước của Bạch Vân Bào | Xem mục Tà áo |
| 6 | Mép trái `ban-tay-nam` có 5–6 điểm vàng chói sau khi nhân màu; quần trắng ngả xám ở chân xa | Kéo điểm vàng về màu da cạnh nó. Chân xa của vải trắng nhân 0,9 |

**Tà áo.** `panel` hiện trượt ngang từng dải theo đường gấp khúc ba điểm, nên tà vừa gãy vừa dài ra. Đổi thành:

- Mỗi đốt là một góc xoay, chiều dài đốt không đổi. Tà văng ra thì gấu phải nhấc lên.
- Nối các đốt bằng đường cong trơn, không `np.interp` thẳng.
- Tà trước không bao giờ ở sau đùi dẫn trước: góc đốt đầu tối thiểu bằng góc đùi nào vươn ra trước hơn, giới hạn 40°; đốt sau rủ xuống từ gối. Luật chung cho mọi áo và khung, độ dài và độ mềm vẫn lấy ở `neo.csv`.

Cẳng chân 5 và cẳng tay 7 khi đi ngắn còn 63%: đã xem, không thấy bẹp, cho qua.

## Mảnh cần vẽ

Mỗi sheet tối đa ba lượt ImageGen. Mảnh khác giữ nguyên, chỉnh cỡ bằng script.

**Prompt A · Áo vải.** Ảnh 1 `b6-ao-vai-di-29-3/boot.png`, ảnh 2 `b6-rig-1/blue-parts.png`:

```text
Image 1 = the finished character. Image 2 = his existing cut-out puppet pieces: match their scale, line weight, colors and light exactly.
Draw FOUR new puppet pieces, true profile facing SCREEN RIGHT, in a 4 x 1 row, wide empty gaps, nothing touching:
1. Upper torso with belt, no arms, no neck, no head. The side of the body is ONE CLOSED surface of blue cloth with soft folds from shoulder to belt. No armhole, no opening, no dark oval, no vest edge. The crossed grey-white collar is complete and stands up around the empty neck, high at the back, crossing at the throat.
2. Open relaxed LEFT hand with the grey cuff, seen from the PALM side, fingers hanging down, thumb toward screen right.
3. LEFT hand closed around an invisible horizontal shaft, palm up under the shaft, seen from the palm side: only the palm, wrist and cuff, the part BEHIND the shaft.
4. The four curled fingers and thumb of that same hand alone, the part IN FRONT of the shaft, same scale and angle as piece 3.
Same colors and dark outline as image 2. Transparent background. No weapon, no shadow, no text, no extra pieces.
```

**Prompt B · Bạch Vân Bào.** Ảnh 1 `b6-rig-1/white.png`, ảnh 2 `b6-rig-1/white-parts.png`:

```text
Image 1 = the finished character. Image 2 = his existing cut-out puppet pieces: match their scale, line weight, colors and light exactly.
Draw FOUR new puppet pieces, true profile facing SCREEN RIGHT, in a 4 x 1 row, wide empty gaps, nothing touching:
1. Upper torso with the green and gold belt, no arms, no neck, no head and NO shoulder armor. The side of the body is ONE CLOSED surface of white embroidered cloth from shoulder to belt. No armhole. The green and white collar is complete and stands up around the empty neck.
2. The silver pauldron alone, complete, with its gold edge.
3. Upper arm in its white sleeve, straight, rounded at the shoulder end, NO pauldron, no wide cuff.
4. Forearm in its wide sleeve with the green cloud trim, straight. The cuff opening ends exactly at the wrist; no hand.
Same colors and dark outline as image 2. Transparent background. No weapon, no shadow, no text, no extra pieces.
```

Mảnh 3, 4 của Prompt A dùng cho cả hai áo. Thứ tự lớp tay trái cầm Thương: lòng tay, cán, ngón. Bàn tay đặt ở `T-co-tay`, xoay theo góc cán.

## Tiêu chí hoàn thành

- [ ] Hai áo, mỗi áo bốn động tác: đi tay không, đi cầm Kiếm, chém Kiếm, đâm Thương. Một lệnh dựng hết, hai lần chạy ra cùng điểm ảnh. Mã không có nhánh theo tên áo hoặc số khung.
- [ ] Không lỗ nách, không hở cổ, một giáp vai, đùi không thò ngoài tà trước của Bạch Vân Bào.
- [ ] Thương khung 1–4 hai tay ôm cùng một cán, thấy ngón ở trước cán. Mọi khung có vũ khí thấy đủ đốt ngón tay phải.
- [ ] Tà không gãy góc, độ dài tà lệch tối đa 5% giữa các khung. Khung 3 của hai đòn, tà văng qua hông rồi mới về.
- [ ] Giày trụ ở y 534 và lệch tối đa 2 px từ khung 1 đến 4: chân trái với Kiếm, chân phải với Thương. Khi đi ở y 427.
- [ ] Cỡ đầu và độ dày viền lệch 29-4 tối đa 3%.
- [ ] Khung đứng cầm vũ khí nối vào khung 0, khung 5 nối về khung đứng, không giật.

**Nộp:** mảnh, `neo.csv`, `rig.py`, `prompt.txt`, sheet, ảnh phóng 3 lần trên nền sáng và tối. GIF 90 px trên `map-29/dapthien.webp`, tốc độ thật và chậm ¼: đi gồm B5, 29-4, rig xanh, rig trắng; hai đòn gồm rig xanh, rig trắng. Không ghép cột đòn vẽ tay nữa.

Đây vẫn là cách vẽ mới nên phiên chính tự làm, không chia subagent. Vẫn còn gãy tà hoặc đùi thò sau ba vòng chỉnh thì dừng, giữ bản tốt nhất và ghi rõ chỗ.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm:** từng khung của 29-4 (ba vùng sửa), hai đòn có và không có vũ khí, rig đi và chém của hai áo; khung GIF đi và chém của rig ở 90 px. Hai bảng khớp mới: chân trụ trượt 0 px, mọi khung có một giày chạm đất, mũi vũ khí nằm trong ô.
- **Studio game, rig lần 1:** câu 6, 7 đạt. Câu 3, 4, 8, 9, 12 chưa đạt vì sáu điểm trên. Câu 10, 11 không áp dụng, chưa có vệt chiêu.
- **Chưa kiểm:** GIF phát liên tục, chạy trong game, đi cầm Kiếm của rig, hai prompt trên. Luật tà áo mới chưa dựng thử.

## Còn chờ

- **Chủ dự án:** [ba áo và ba chiêu](../moi-duyet-ba-ao-va-ba-chieu.md), ba hướng đi mới của nam B5, Đao vác vai hay hạ thấp. Chưa có câu trả lời, đừng coi là đã duyệt.
- **Sau rig lần 2:** đạt thì Claude đưa chủ dự án quyết rig có thành cách làm chính không. Sáu vũ khí còn lại và các hướng khác chờ quyết định đó.
- Các việc khác: [bản 279](279-claude-ao-vai-di-phai.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-di-29-4`, `b6-ao-vai-don-1`, `b6-rig-1`, `b6-rig-2/mau` và [danh sách bản 285](285-claude-don-kiem-thuong-va-rig.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình. Chỉ sửa `handoff/README.md` khi mọi tệp khác đã xong.
