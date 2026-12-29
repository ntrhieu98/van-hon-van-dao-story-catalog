# Ghép ba món cho hai áo B6 và vẽ nam B5 đi trái, xuống · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đã trả lời [bản mời duyệt](256-claude-duyet-ba-mon-b6.md): "Cung lấy trên, Bút lấy dưới, Quạt lấy dưới, Còn lại ok". Nguyên văn và đường dẫn từng phần ở [duyet.md](../../duyet.md).

| Phần | Bản được duyệt |
|---|---|
| Cung | `b6-ao-vai-29-6`: hạ thấp, gần ngang trước đùi. **Bỏ thế cung dựng đứng của 29-7 tới 29-9** |
| Bút, Quạt, Đao | `b6-ao-vai-29-9` |
| Đao trên Bạch Vân Bào, Tử Vân Bào | `b6-bay-mon-29-6`, `b6-tu-van-bao-29-4` |
| Nam B5 đi phải | `b5-nam-di-29-5` |

Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) cho Việc 1 và 2, [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) cho Việc 3 và 4. Làm đúng thứ tự. Không kịp hết thì giao phần đã xong và ghi phần còn dở.

## Việc 1 · Gom bộ Áo vải đã duyệt

Chép 29-9 sang `ban-thu/b6-ao-vai-29-10/`, rồi thay mọi tệp `cung-*.png` bằng tệp cùng tên của 29-6. Bỏ `cung-fore.png` và `cung-shoulder-5x.png`, vì chúng thuộc thế cung cũ. Không vẽ gì. Thân nền hai bản đã trùng từng byte.

## Việc 2 · Bút, Cung, Quạt cho Bạch Vân Bào và Tử Vân Bào

[Bản phác: hàng trên Bạch Vân Bào, hàng dưới Tử Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-hai-ao-29-phac/phac.png), số ghép ở [phac.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-hai-ao-29-phac/phac.py). Bản phác **chỉ để căn vị trí**, còn đường cắt ở cổ tay và thiếu tay sau Quạt. Tọa độ trên ảnh 900 × 1120.

| Món | Vũ khí và bàn tay | Cánh tay | Cần vẽ |
|---|---|---|---|
| Bút | `but-weapon`, `but-front` của 29-9, giữ nguyên chỗ | `dao-arm` của từng áo, bỏ bàn tay cũ | Không. Bạch Vân Bào: lấy lớp lót xanh liền từ [cuff-gen.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-4/cuff-gen.png) để hết lỗ hở cạnh ngón tay |
| Cung | `cung-weapon` và bàn tay trong `cung-front` của 29-6, bỏ vòng bạc. Dời (44, −13) cho Bạch Vân Bào, (40, −10) cho Tử Vân Bào, vì tay hai áo này nằm lệch phải so với Áo vải | `cung-arm` của từng áo, bỏ bàn tay cũ | Không. Cổ tay phải liền vào ống tay hoặc hộ uyển, xoay nhẹ bàn tay nếu cần |
| Quạt | `quat-weapon`, `quat-front` của 29-9, giữ nguyên chỗ, bỏ vòng bạc của Áo vải | Tay gập ngang bụng, nằm **sau** quạt | **Có**, mỗi áo một cánh tay |

Thứ tự lớp như từng món của Áo vải. Chỉ dời, phóng đều và xoay, không kéo xiên.

Prompt vẽ tay cho Quạt, gọi riêng từng áo. Ảnh 1 là [Bạch Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-6/dao-b6.png) hoặc [Tử Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-4/dao-b6.png), ảnh 2 là [lớp tay Quạt của Áo vải](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-9/quat-arm.png).

```text
Transparent PNG sprite part. Draw ONE isolated RIGHT arm of the man in reference one, from the shoulder to the wrist,
in the exact pose of reference two: the upper arm hangs down from the shoulder and slightly outward, the elbow is bent
sharply beside the waist, the forearm comes back across the belly toward the viewer's RIGHT, almost level. The arm ends
at the wrist: a short stub of bare wrist, no hand.
The sleeve is the one the man in reference one wears on that arm. [BACH VAN BAO: wide white sleeve with gold vine
embroidery, green cloud pattern, white and green hem bands and dark green lining; the wide cuff opens at the wrist and
hangs softly straight down below the forearm.] [TU VAN BAO: dark purple cloth sleeve gathered above the elbow, then a
dark leather bracer with gold rims and gold filigree.]
Match reference one exactly: line width, dark outline, colors, fabric texture, painted shading, light direction.
Clean smooth antialiased silhouette. No hand, no body, no shoulder armor, no weapon, no fan, no glow, no shadow, no text.
```

Mỗi lần gọi chỉ giữ một đoạn trong ngoặc vuông. Cổ tay đặt quanh (460, 455), khuỷu quanh (385, 470), đỉnh vai chui dưới giáp vai như `dao-arm`.

Lưu vào `ban-thu/b6-bay-mon-29-7/` và `ban-thu/b6-tu-van-bao-29-5/`, đủ tám thế. Năm thế còn lại chép nguyên từ `b6-bay-mon-29-6` và `b6-tu-van-bao-29-4`.

### Tiêu chí Việc 1 và 2

- [ ] `b6-ao-vai-29-10`: Cung trùng từng byte 29-6, mọi thế khác và thân nền trùng 29-9.
- [ ] Hai áo: đặt cạnh Áo vải, ba thế cầm nhìn như một. Vũ khí cùng hình, cỡ, góc và điểm nắm.
- [ ] Bút: ngòi không chạm vạt áo và giày. Lớp lót tay áo Bạch Vân Bào liền, không lỗ hở.
- [ ] Cung: hai đầu cách tâm tay chênh tối đa 3%. Cổ tay liền, không đường cắt ngang, không sót vòng bạc.
- [ ] Quạt: ống tay rộng Bạch Vân Bào rủ tự nhiên dưới cổ tay, hộ uyển Tử Vân Bào thấy được sau quạt. Mặt và cổ áo thấy rõ. Không hở vai, khuỷu.
- [ ] Đủ năm ngón, không mẩu rời, không vệt hồng, viền liền trên nền sáng và tối.
- [ ] Năm thế còn lại và thân nền của mỗi áo trùng từng byte bản trước.
- [ ] Có ảnh ba áo × ba món cạnh nhau, lớp tay riêng, cận tay 7 lần trên hai nền, 90 px trên cát và đá, prompt đã dùng.

## Việc 3 · Nam B5 đi trái

Lật gương tám khung `right-1.png` tới `right-8.png` bằng script, không gọi ImageGen. Ô 444 px, giữ thứ tự khung. Đây là luật đã dùng cho [Phase 3](../../2026-12-28/phase-v4.md#các-phase).

## Việc 4 · Nam B5 đi xuống

Tám khung, cùng nhịp với hướng phải: khung 1 là **chân phải của nhân vật ở phía trước, nằm bên trái ảnh**. Làm như hai khung 4 và 8 hướng phải: ImageGen vẽ nguyên người ở cỡ lớn từng khung, rồi thu về ô 444 px. **Không sửa viền bằng script lọc hay co mặt nạ**, cách đó đã hỏng ba lần.

Ảnh vào cho mỗi khung:

1. Dáng chân: [V4 đi xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/down/360/walk-0.png), `walk-0` cho khung 1, tới `walk-7` cho khung 8. Chỉ lấy dáng, không lấy màu và tỉ lệ người.
2. Người: [B5 chính diện](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-ty-le-b5/down.webp). Tay trái trong ảnh này chắp sau lưng, khi đi thì thả ra.
3. Nét, màu, giày: [khung đi phải cùng số](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-5/right-1.png).

| Khung | Chân, theo phía trên ảnh | Tay, theo phía trên ảnh |
|---:|---|---|
| 1 | Trái ảnh bước tới, gót chạm đất. Phải ảnh ở sau, nhón mũi | Phải ảnh vung ra trước, trái ảnh ra sau |
| 2 | Trái ảnh chịu lực. Phải ảnh nhấc gót ở sau | Như khung 1, biên độ nhỏ hơn |
| 3 | Trái ảnh trụ thẳng. Phải ảnh đi ngang qua | Hai tay gần hông |
| 4 | Trái ảnh trụ. Gối phải ảnh nhấc ra trước, bàn chân rời đất | Trái ảnh bắt đầu ra trước, phải ảnh ra sau |
| 5–8 | Đổi bên của khung 1–4 | Đổi bên của khung 1–4 |

```text
Redraw this character cleanly at high resolution, full body, walking straight TOWARD the viewer, strict front view.
Reference one gives only the leg pose of this walk frame. Reference two gives the person: same face, same body
proportions, same long black hair, same silver lotus crown and hairpin with one hanging bead on the viewer's right,
same white robe with teal cloud hems, same black and gold belt with ring, jade bead and golden tassel on the viewer's
right. Reference three gives the finish: same line width, same colors, same black boots with one silver buckle on each foot.
[FRAME LINE: copy the leg and arm row of this frame, in viewer's left and right.]
Both arms hang relaxed and swing opposite to the legs. The forward hand is slightly lower and larger, in front of the
hip, the elbow softly bent. The backward hand is smaller and partly hidden behind its sleeve. Neither arm is held behind
the back. Head level, back straight, calm confident walk. The robe hem and sash follow the front leg.
Smooth continuous dark outline, empty space between the two boots, five anatomically correct fingers on each visible hand.
Transparent background, no white fringe, no jagged edge, no weapon, no glow, no shadow, no text.
```

Phiên chính vẽ khung 1 và 5 trước. Hai khung đạt rồi mới chia sáu khung còn lại cho `ve_hinh`, tối đa ba agent cùng lúc, mỗi agent hai khung.

Căn ô 444 px: đỉnh đầu ở hàng 14, đế giày thấp nhất ở hàng 427, giữa mặt ở cột 222, sai tối đa 2 px. Cả tám khung cùng một tỉ lệ thu.

Lưu Việc 3 và 4 vào `ban-thu/b5-nam-di-29-6/`, tên `left-1.png` tới `left-8.png`, `down-1.png` tới `down-8.png`. **Chưa vẽ hướng lên**: B5 chưa có mẫu nhìn từ sau, Claude giao sau khi hướng xuống đạt.

### Tiêu chí Việc 3 và 4

- [ ] Trái: lật lại thì trùng từng điểm ảnh hướng phải.
- [ ] Xuống: tay ngược nhịp chân, thấy đủ hai tay ở cả tám khung, không tay nào chắp sau lưng. Có khác nhau rõ giữa tay trước và tay sau ở khung 1 và 5.
- [ ] Lật lần lượt tám khung: mặt, mão, giọt trâm, đai, ngọc, tua, khóa giày, cỡ đầu và màu áo không đổi. Tua vàng luôn ở bên phải ảnh.
- [ ] Đặt cạnh hướng phải: cùng cao, cùng màu trắng và xanh ngọc, cùng bề dày nét.
- [ ] Nối khung 8 về 1 không giật. Chân trụ không trượt lên xuống.
- [ ] Phóng 3 lần trên nền sáng và tối: không răng cưa, không viền trắng, không dính hai giày.
- [ ] Có dải tám khung trên hai nền, ba hướng cạnh nhau, GIF 100 ms và 400 ms mỗi khung ở 90 px trên cát và đá, prompt đã dùng.

Xong thì giao Claude kiểm.

## Còn chờ và chưa kiểm

- Chưa kiểm thở, đi, đánh khi cầm vũ khí; góc khác; bóng, thú cưỡi, giao diện; chạy trong game. Khi có động tác, xem lại khoảng hở giữa ngòi Bút với chân và tay áo sau Quạt.
- Dáng đi phải còn xanh ngọc khung 4 đậm hơn chút. Vệt sáng 1 px ở tay Đao của Bạch Vân Bào giữ như [bản 247](247-claude-ghep-ba-mon-b6.md#còn-chờ-và-chưa-kiểm). Dọn cả hai trước khi "merge V4".
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt cũ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

Mọi bản ở bảng đầu trang, `b6-ao-vai-29-9-kiem`, `b6-hai-ao-29-phac`, `v4-nam-di-13`, `v4-nam-ty-le-b5` và [toàn bộ danh sách bản 254](254-claude-sua-vong-but-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
