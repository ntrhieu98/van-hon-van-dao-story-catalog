# Sửa tay Bút, Quạt, viền Cung và mép cán Đao của B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bốn món B6](244-codex-kiem-bon-mon-b6.md). **Chiều lưỡi Đao đạt ở cả ba áo. Bút, Quạt và viền tay Cung chưa đạt**, nên chưa đưa chủ dự án. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91).

## Kết quả kiểm

Xem [lớp tay ở hàng trên, hình ghép ở hàng dưới](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/claude-kiem/lop-tay.png), thứ tự Đao, Bút, Cung, Quạt. Góc ¾, ảnh tĩnh, tọa độ trên ảnh 900 × 1120.

| Món | Câu | Kết quả |
|---|---|---|
| Đao, ba áo | 4 | **Đạt chiều lưỡi:** cạnh sắc xuống đất, mũi vểnh ra ngoài như B5. Áo vải và Tử Vân Bào đạt cả mép cán |
| Đao, Bạch Vân Bào | 4 | **Chưa đạt mép cán.** Cạnh trái đoạn cán đỏ trên cổ tay bị khuyết bậc thang, lộ lót tay áo xanh: [cận tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-5/dao-hand-7x.png) |
| Bút | 4, 12 | **Mất cẳng tay.** Bàn tay mọc thẳng từ khuỷu, hai vòng bạc dính nhau, băng quấn gần như không còn. Khuỷu bị cắt vát ở khoảng (440, 485) |
| Bút | 4 | **Cán thắt lại trong lòng tay:** rộng 15 px ở trên và dưới, còn khoảng 6 px giữa các ngón. Que mẫu vẽ mảnh hơn cán thật: [cận tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/but-hand-7x.png) |
| Bút | 2 | Ngón út và áp út xòe ra, không chạm cán |
| Quạt | 12 | **Bắp tay bị kéo dài khoảng 1,4 lần** và bóp mảnh như cao su. Khuỷu văng ra (310, 490), xa thân. Quạt đang che, nhưng đổi món hay cử động là lộ |
| Quạt | 4, 7 | Đạt phần quạt: hết cán, tay ở chốt, dưới cằm, thấy rõ mặt, đọc được ở 90 px |
| Cung | 2, 4 | Đạt thế: gần ngang, nắm giữa, ngón ôm vòng, dây sau cẳng tay, đầu cung hở tay trái |
| Bút, Cung | 12 | **Viền ngoài tay áo răng cưa.** Độ gồ mép trái, hàng 320 tới 390, mức 95%: Đao 0,28 px, Bút 1,0, Cung 1,72 |

Ở 90 px không thấy răng cưa, nhưng thấy tay Bút cụt. Kiếm, Thương, Trượng, tay không, thân nền và lớp tay Đao trùng từng byte bản cũ ở cả ba áo, Claude đã so lại.

**Nguyên nhân** nằm ở [build.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/build.py): kéo xiên cả cánh tay cho khớp mốc, dời từng hàng theo số nguyên (`np.roll`), rồi cắt bỏ cẳng tay Bút bằng `armcut`. Một phần do mốc Bút ở [bản 243](243-claude-sua-bon-mon-b6.md) đặt tay quá sát sườn, không đủ chỗ cho cẳng tay. **Mốc mới bên dưới thay mốc cũ của Bút.**

## Việc 1 · Vẽ lại tay Bút và Quạt trên Áo vải

Theo [bản phác khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/claude-kiem/phac-khop.png), bên trái là Bút, bên phải là Quạt. Cam là bắp tay, vàng là cẳng tay, vòng lớn là bàn tay, xanh là trục vũ khí. Chỉ để căn, không phải hình mẫu.

| Món | Vai | Khuỷu | Cổ tay | Bàn tay | Vũ khí |
|---|---|---|---|---|---|
| Bút | (450, 318) | (430, 462) | (373, 444) | **(353, 435)** | Giữ hình, chiều dài 329, nghiêng 28°, nắm ở 0,61 tính từ ngòi |
| Quạt | (450, 318) | (372, 452) | (418, 449) | (440, 440) | Giữ nguyên quạt, tua và góc của bản 29-4 |

Luật ghép:

- Chỉ dời, phóng đều và xoay cả cánh tay, xoay tối đa 5°. **Không kéo xiên, không dời từng hàng, không cắt bỏ cẳng tay.** Lệch mốc hơn thế thì vẽ lại.
- Lệch tới 10 px so với mốc khuỷu và cổ tay vẫn được, miễn là tỉ lệ tay đúng.
- Cán Bút lấy từ lớp vũ khí thật, nằm trên lòng tay và dưới các ngón. Xóa hết que hồng, kể cả phần que mảnh hơn cán.

Ảnh 1 là [Áo vải cầm Đao](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/dao-b6.png) để lấy tỉ lệ và nét tay. Ảnh 2 là [B5 cầm Bút](../../../assets/imagegen/sheets/characters/ban-thu/b5-but-trung-29/chech.png). Ảnh 3 là [B5 cầm Quạt](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/quat/chech.webp). Ảnh 4 là bản phác khớp.

```text
Transparent PNG sprite parts sheet. Draw TWO separate isolated RIGHT arms of the man in reference one, each complete from
a rounded shoulder cap to the fingertips, at equal scale, with a wide empty gap. Match reference one exactly: plain dark
indigo sleeve bunched at the elbow, dark forearm wrap with thin crossing bands and one pale silver-blue cuff at each end,
peach skin, dark contour width, painted shading, sleeve thickness and hand size. The man faces three quarters toward the
viewer's LEFT. Follow the joint positions of reference four: orange is the upper arm, yellow is the forearm.
Both upper arms have the SAME length and thickness as in reference one. Never stretched, never thin.
ARM 1, holding a brush, body language of reference two: the upper arm hangs almost straight down close to the ribs, the
elbow is bent about ninety degrees, the forearm comes forward to the LEFT and slightly upward, mildly foreshortened. The
WHOLE forearm is visible between elbow and hand: upper cuff, crossed wrap, lower cuff, then wrist. The two cuffs are
clearly apart. The hand holds a THICK round rod, half as wide as the wrist cuff. The rod rests in the web between thumb
and index finger, the thumb presses it from the near side, and all four fingers curl around it and touch it. The ring and
little fingers are relaxed and closed, not splayed, not pointing away. It is a calm scholar's grip, not a tight fist. The
rod leans 28 degrees from vertical, its top toward the upper left, with the same width above, inside and below the hand.
ARM 2, holding the closed pivot end of a folding fan, pose of reference three: the upper arm goes down and a little to the
left, the elbow stays near the body, the short foreshortened forearm turns back to the RIGHT across the lower chest, the
hand is just above the belt. Both cuffs and the wrap are visible. Thumb on the near side, fingers closed behind. The rod
is very short and only comes out ABOVE the hand toward the upper left, 32 degrees from vertical. Nothing below the hand.
Both rods are plain, straight, round, flat solid magenta #FF00FF.
Five anatomically correct fingers on each hand, each with a complete dark outline. Clean smooth antialiased silhouette.
No weapon, no body, no armor, no glow, no shadow, no text.
```

## Việc 2 · Làm mượt tay Cung, chỉ bằng script

Giữ nguyên thế, bàn tay, cung và dây. Lấy lại tay thứ hai từ [arms.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/arms.png). Xoay phần vai tới vòng bạc cổ tay khoảng 12° quanh vai, giữ góc bàn tay, giấu chỗ nối dưới vòng bạc. Không khớp được thì giữ phép biến dạng cũ, nhưng tính ở cỡ gấp 4 với độ dời số thực rồi thu nhỏ. Xóa luôn vệt xám mờ sau vai ở khoảng (497, 350).

## Việc 3 · Vá mép cán Đao trên Bạch Vân Bào, chỉ bằng script

Đoạn cán đỏ trên cổ tay phải nằm trước tay áo và sau bàn tay, cạnh trái thẳng liền theo lớp vũ khí. Chỉ đổi mặt nạ, không đổi lớp tay và lớp vũ khí.

## Tiêu chí hoàn thành

- [ ] Bút: thấy đủ bắp tay, khuỷu, cẳng tay có hai vòng bạc tách nhau, rồi tới bàn tay. Khuỷu không bị cắt vát.
- [ ] Bút: chỗ cán không bị ngón che rộng 15 px, sai tối đa 1 px, hai mép thẳng hàng trên và dưới tay. Đủ bốn ngón chạm cán.
- [ ] Bút: ngòi không chạm mặt và tóc.
- [ ] Quạt: bắp tay dài và dày như tay cầm Đao, sai tối đa 10%, kể cả khi xem riêng lớp tay.
- [ ] Quạt: tranh, chốt, tua và vị trí quạt giữ như bản 29-4.
- [ ] Viền tay áo Bút, Cung: độ gồ mức 95% tối đa 0,4 px, là số thứ hai in ra từ [phac-khop.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/claude-kiem/phac-khop.py), đổi đường dẫn sang bản mới. Quạt thì soi mắt lớp tay riêng.
- [ ] Đao Bạch Vân Bào: cạnh trái cán liền, không còn bậc thang.
- [ ] Đao của Áo vải, Tử Vân Bào và bốn thế Kiếm, Thương, Trượng, tay không trùng từng pixel bản hiện có.
- [ ] Có ảnh cạnh B5, **ảnh lớp tay riêng của bốn món**, cận tay 7 lần trên hai nền, 90 px trên cát và đá, và prompt đã dùng.

Lưu vào thư mục mới: `b6-ao-vai-29-5/` cho Áo vải, `b6-bay-mon-29-6/` cho Đao Bạch Vân Bào. Phiên chính tự làm, không chia subagent vì đang thử thế mới. Xong thì giao Claude kiểm. Đạt thì Claude mời chủ dự án xem, **trước khi** vẽ Bút, Cung, Quạt sang hai áo kia.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án duyệt:** [dáng đi phải của nam B5](242-claude-duyet-ba-ao-va-dang-di.md), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Chưa duyệt thì chưa vẽ ba hướng còn lại.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game.
- Tay Đao của Bạch Vân Bào có một vệt sáng rộng 1 px ở mép trái bàn tay, có từ bản cũ, không thấy ở 90 px. Ghi lại, chưa cần sửa.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-ao-vai-29-4`, `b6-bay-mon-29-5`, `b6-tu-van-bao-29-4` và [toàn bộ danh sách bản 243](243-claude-sua-bon-mon-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
