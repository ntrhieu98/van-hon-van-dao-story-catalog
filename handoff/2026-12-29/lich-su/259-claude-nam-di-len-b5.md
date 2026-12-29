# Sửa nhịp đi xuống và vẽ nam B5 đi lên · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 258](258-codex-kiem-hai-ao-va-di-xuong.md). Hai áo B6 và hướng trái đạt. Hướng xuống chỉ cần thay khung 4 và 8 bằng hai bản đã vẽ sẵn. Hướng lên được mở luôn trong lượt này.

Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) cho Việc 1, 3, 4 và [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) cho Việc 2. Thư mục trong bài đều nằm ở `assets/imagegen/sheets/characters/ban-thu/`. Không kịp hết thì giao phần đã xong và ghi phần còn dở.

## Kết quả kiểm

| Phần | Kết quả |
|---|---|
| `b6-ao-vai-29-10` | Đạt. Cung trùng từng byte 29-6, phần khác trùng 29-9 |
| `b6-bay-mon-29-7` | Đạt ở cỡ trong game. Phóng 7 lần còn vết ghép ở lớp lót tay Bút, xem Việc 2 |
| `b6-tu-van-bao-29-5` | Đạt |
| Năm thế còn lại của hai áo | Trùng từng byte bản trước |
| Nam B5 đi trái | Đạt. Lật lại trùng từng điểm ảnh hướng phải |
| Nam B5 đi xuống, khung 1, 2, 3, 5, 6, 7 | Đạt: mặt, mão, đai, tua, khóa giày giữ nguyên; tay ngược nhịp chân; hai giày tách nhau; viền sạch trên hai nền |
| Nam B5 đi xuống, khung 4 và 8 | **Chưa đạt**, câu 3 của mục studio |

Lỗi khung 4 và 8: bàn chân nhấc cao hơn cả lúc rời đất, nên mỗi bước chân nảy lên hai lần như diễu binh. Độ nhấc so với chân trụ, đo ở ô 444 px:

| Bộ | Khung 1 | Khung 2 | Khung 3 | Khung 4 |
|---|---:|---:|---:|---:|
| B5 đang nộp | 35 | 54 | 23 | **51** |
| Thay bằng `p48/low-4.png` | 35 | 54 | 23 | **11** |

Khung 8 cũng vậy: 64 px, thay bằng `low-8.png` còn 10 px.

## Việc 1 · Thay khung 4 và 8 hướng xuống

Không gọi ImageGen. Chép `b5-nam-di-29-6` sang `b5-nam-di-29-7`, rồi dựng lại `down-4.png` và `down-8.png` từ `p48/low-4.png` và `p48/low-8.png`, cùng tỉ lệ thu và cách căn trong `frames.py`. Mười bốn khung trái và xuống còn lại giữ nguyên từng byte.

[Bản ghép thử của Claude](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-phac/xuong-goi-thap.png): hàng trên là tám khung, hàng dưới chồng mỗi khung với khung kế. Số ghép ở [phac.py](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-phac/phac.py).

## Việc 2 · Dọn lớp lót tay Bút của Bạch Vân Bào

Trong [ảnh phóng 7 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-hai-ao-29-kiem/1-but-7x.png), bên phải ngón út còn một ô vuông sẫm và một bậc gãy ở viền dưới ống tay, quanh cột 404–424, hàng 548–568 của ảnh 900 × 1120. Nguyên nhân là các miếng chữ nhật dán chồng trong `build.py`.

Thay bằng một mảng lót xanh liền, viền dưới là một đường cong trơn. Lưu vào `b6-bay-mon-29-8`, chép nguyên từ 29-7, chỉ khác các tệp `but-*`. Bàn tay và cây bút không đổi.

## Việc 3 · Mẫu B5 nhìn từ sau

B5 chưa có mẫu sau lưng, nên vẽ mẫu này trước rồi mới vẽ khung đi. Lưu `b5-nam-di-29-7/up-mau.png`.

Ảnh vào:

1. Người: [B5 chính diện](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-ty-le-b5/down.webp).
2. Búi tóc và mão nhìn ngang: [B5 đi phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-ty-le-b5/right.webp).
3. Góc sau lưng: [V4 nhìn từ sau](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/up/idle.png). Chỉ lấy góc nhìn và cách tóc phủ lưng, không lấy màu, nét và tỉ lệ.

```text
Draw the man of reference one seen strictly FROM BEHIND, full body, standing relaxed, both arms hanging at his sides.
Same person as references one and two: same height, same head size, same shoulder width, same leg length.
Reference three gives only the back view angle and how the hair covers the back.
Hair: glossy black, the round topknot of reference two seen from behind, the rest falls down the back to the waist in
long wavy locks with the same outer silhouette as reference one. The silver lotus petals show above and around the
topknot. The silver hairpin crosses the topknot horizontally. Its hanging bead is on the VIEWER'S LEFT.
Robe: white with a subtle woven texture, teal cloud embroidery and teal edges on the sleeve cuffs and along the whole
back hem, teal lining, white trousers. Belt: black with gold cords, plain at the back, partly covered by the hair.
Black sash ends with gold edges may show at the VIEWER'S LEFT hip only. No belt ring, no jade bead and no golden tassel:
they are on the front and hidden by the body.
Boots: black with crossed straps and pale soles, heels toward the viewer, a clear gap between the boots.
Finish exactly like reference one: same line width, dark outline, colors, painted shading, light direction.
Backs of both hands natural, five fingers each. No face visible. Transparent background, no white fringe, no jagged edge,
no weapon, no glow, no shadow, no text.
```

Đặt mẫu cạnh B5 chính diện và B5 đi phải. Khác người, khác màu hoặc khác bề dày nét thì vẽ lại, chưa sang Việc 4.

## Việc 4 · Nam B5 đi lên

Tám khung, cùng nhịp ba hướng kia: khung 1 là **chân phải của nhân vật ở phía trước, nằm bên phải ảnh**. Nhìn từ sau thì chân trước ở xa người xem, nên nằm cao hơn trong ảnh.

Ảnh vào cho mỗi khung:

1. Dáng chân và tay: [V4 đi lên](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/up/360/walk-0.png), `walk-0` cho khung 1, tới `walk-7` cho khung 8.
2. Người: `up-mau.png` của Việc 3.
3. Nét, màu, giày: `down-*.png` cùng số trong `b5-nam-di-29-7`.

Độ cao là khoảng từ đế chân cao hơn tới đế chân thấp nhất, ở ô 444 px, sai tối đa 6 px.

| Khung | Chân, theo phía trên ảnh | Độ cao | Tay, theo phía trên ảnh |
|---:|---|---:|---|
| 1 | Phải ảnh ở trước, đặt phẳng. Trái ảnh ở sau, gần người xem, gót hơi nhấc | Phải 16 | Phải ảnh vung ra sau, to và rõ. Trái ảnh ra trước, nhỏ, khuất một phần |
| 2 | Phải ảnh chịu lực. Trái ảnh chống mũi, gót nhấc cao, thấy đế | Phải 14 | Như khung 1, biên độ nhỏ hơn |
| 3 | Phải ảnh trụ thẳng. Trái ảnh rời đất, đi ngang qua | Trái 12 | Hai tay gần hông |
| 4 | Phải ảnh trụ. Trái ảnh nhấc tới trước | Trái 23 | Trái ảnh bắt đầu ra sau, phải ảnh ra trước |
| 5–8 | Đổi bên của khung 1–4 | Đổi bên | Đổi bên của khung 1–4 |

```text
Redraw this character cleanly at high resolution, full body, walking straight AWAY from the viewer, strict back view.
Reference one gives only the leg and arm pose of this walk frame. Reference two gives the person seen from behind: same
topknot, silver lotus crown and hairpin with one hanging bead on the viewer's left, same long wavy black hair, same white
robe with teal cloud hems, same belt and sash, same body proportions. Reference three gives the finish: same line width,
same colors, same black boots.
[FRAME LINE: copy the leg and arm row of this frame, in viewer's left and right.]
Both arms hang relaxed and swing opposite to the legs. The hand swinging backward is nearer the viewer: larger, fully
visible, back of the hand toward the viewer. The hand swinging forward is smaller and partly hidden by the sleeve and body.
Easy unhurried walk with a low foot lift, not a march. Head level, back straight. The hair tips, robe hem and sash sway
softly. No face visible, no belt ring, no jade bead, no golden tassel.
Smooth continuous dark outline, empty space between the two boots, five anatomically correct fingers on each visible hand.
Transparent background, no white fringe, no jagged edge, no weapon, no glow, no shadow, no text.
```

Phiên chính vẽ khung 1 và 5 trước. Đạt rồi mới chia sáu khung còn lại cho `ve_hinh`, tối đa ba agent, mỗi agent hai khung. Hai khung đối bên hay bị vẽ cùng một chân, nên so với bảng ngay sau mỗi lần gọi.

Căn ô 444 px như hướng xuống: đỉnh đầu ở hàng 14, đế thấp nhất ở hàng 427, giữa đầu ở cột 222, sai tối đa 2 px. Cả tám khung cùng một tỉ lệ thu. **Không sửa viền bằng script lọc hay co mặt nạ.** Lưu `up-1.png` tới `up-8.png` vào `b5-nam-di-29-7`.

## Tiêu chí hoàn thành

- [ ] Xuống: khung 4 và 8 nhấc chân 8–14 px. Mười bốn khung trái và xuống còn lại trùng từng byte 29-6.
- [ ] Tay Bút Bạch Vân Bào: phóng 7 lần trên hai nền không còn ô vuông, bậc gãy hay lỗ hở. Tệp không phải `but-*` trùng từng byte 29-7.
- [ ] Mẫu sau lưng và ba hướng kia nhìn như cùng một người: cỡ đầu, vai, chân, trắng, xanh ngọc, bề dày nét.
- [ ] Lên: đúng chân và tay theo bảng ở cả tám khung. Độ cao chân trong ngưỡng. Chân trụ không trượt ngang quá 3 px.
- [ ] Lật lần lượt tám khung lên: búi tóc, mão, bên treo giọt trâm, đai, dải lưng, cỡ đầu và màu áo không đổi. Không có tua vàng, ngọc hay khoen đai.
- [ ] Nối khung 8 về 1 không giật. Tóc đung đưa nhẹ, không đổi kiểu giữa các khung.
- [ ] Phóng 3 lần trên nền sáng và tối: không răng cưa, không viền trắng, không dính hai giày. Ở 90 px vẫn tách được hai chân.
- [ ] Có dải tám khung lên và xuống trên hai nền, bốn hướng cạnh nhau, GIF 100 ms và 400 ms mỗi khung ở 90 px trên cát và đá, prompt đã dùng.

Xong thì giao Claude kiểm. Đạt thì Claude mời chủ dự án duyệt một lần cả hai áo B6 và bốn hướng đi của nam B5.

## Còn chờ và chưa kiểm

- Claude xem GIF bằng cách tách khung và chồng khung, chưa xem phát liên tục và chưa chạy trong game.
- Các mục "Còn chờ và chưa kiểm" của [bản 257](257-claude-hai-ao-va-di-xuong.md#còn-chờ-và-chưa-kiểm) vẫn giữ nguyên: thở, đi, đánh khi cầm vũ khí, xanh ngọc khung phải 4, vệt sáng tay Đao, kiểm chung và ba đề xuất game chưa đăng.
- Việc khác và phase bị chặn ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-29-10`, `b6-bay-mon-29-7`, `b6-tu-van-bao-29-5`, `b6-hai-ao-29-kiem`, `b5-nam-di-29-6`, `b5-nam-di-29-phac`, `v4-nam-di-15` và [toàn bộ danh sách bản 257](257-claude-hai-ao-va-di-xuong.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
