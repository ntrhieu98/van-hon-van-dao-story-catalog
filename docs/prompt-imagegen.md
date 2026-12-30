# Prompt chuẩn ImageGen V4

Mỗi lượt vẽ = **khối chung** + **khối của mục** + dòng việc trong handoff + ảnh tham chiếu. Chọn ảnh tham chiếu ở [bảng ảnh mẫu](../assets/imagegen/mau/README.md). Thay phần trong `[ ]`. Prompt giảm lỗi chứ không loại được hết, nên bảng kiểm cuối trang là bắt buộc.

## Lỗi đã gặp và cách chặn

| Lỗi đã lặp lại | Cách chặn |
|---|---|
| Viền hồng, tím ở bờm kem, tóc, lòng vòng cuộn | Chọn màu nền không có trên vật (mục "Nền"), khử viền bằng script |
| Khung đi 4–7 lặp 0–3, không đổi chân; tay không vung | Lời nhắc chữ không đủ: **bắt buộc đính kèm ảnh hình que** dựng bằng script, chân gần và chân xa khác màu |
| Đầu giật ngang, người cao thấp khác nhau | Đặt khung theo đầu hoặc hông, không theo gót chân. Không dời cả người để bù trượt chân |
| Đầu to nhỏ giữa các tư thế | Khóa theo ô trên trái. Đo mắt → mũi, lệch ≤ 5% |
| Ô chân xa thành mảng xám phẳng, mép thẳng | Để ImageGen vẽ bóng tối, không tô màu bằng script |
| Mất càng, thừa hoặc thiếu chân, đốt đuôi đổi số | Viết số lượng và chuỗi bộ phận vào prompt, đếm từng ô |
| Tư thế đọc sai (trúng đòn giống đứng, gục giống ngủ, chích vào mình) | Tả bằng vị trí bộ phận, không tả bằng cảm xúc |
| Góc nhìn đổi từ 3/4 ngang sang nhìn từ trên | Ghi rõ góc, cấm top-down |
| Tự thêm sét, lửa, hạt, chữ | Liệt kê điều cấm |
| Đáy bị cắt phẳng, dính mảnh ô bên cạnh, chấm rời | Lề 12% mỗi ô, cắt theo đường viền, ngưỡng alpha |
| Sửa một ô thì các ô khác bị đổi | ImageGen không giữ nguyên điểm ảnh: chỉ lấy ô đã sửa, ghép vào sheet cũ bằng script |
| Quái viền đen dày, mảng cel cứng, lệch hẳn nhân vật | Image 2 là nam đã duyệt, không lấy quái khác làm mẫu nét. Đo bằng `do-net-mau.py` |
| Đứng yên như tượng vì chỉ vai nhấc 1–2 px | Đầu, vai, ngực cùng nhấc khoảng 4% chiều cao, tay và tóc trễ 1–2 khung. Xem thử ở cỡ 90 px |
| Đứng yên nhấp nháy, thi pháp chỉ đổi tay, áo tối đi khi đổi động tác | Mục "Chuyển động mềm", hình que từng khung, khung đứng số 0 ở hai đầu |
| Tóc, dải lưng, tua cùng đung đưa một nhịp, trông như một khối cứng | Cho lệch đỉnh: tóc trễ 1 khung sau thân, dải lưng và tua trễ 2 khung |
| Bộ phận vẽ rời rồi ghép vào bị nhạt nét, nhạt da, teo cỡ, lộ viền tròn ở khớp | Đưa đúng bộ phận đã duyệt, phóng lớn, làm mẫu nét. Bỏ câu "thin delicate outlines", không viền ở đầu khớp. Đo tay bằng `do-tay.py` |
| Hở nền giữa tóc và áo, tay và thân sau khi tách lớp | Vẽ đủ phần bị che, để lớp dưới nằm chồng vào trong. Không khoét lớp dưới theo lớp trên |
| Áo vải B6 bị nhạt cả bộ, quần lẫn vào áo | Khối chung làm nhạt nét và màu B6. Khi sửa hình B6 thì bỏ khối chung, ghi "same colors and dark outline as image 2". Đo bằng `handoff/2026-12-29/do-mau-di.py`, lệch thì chỉnh bằng đường cong màu, không vẽ lại |
| Lượt xóa tay vẽ lại luôn vạt áo, tóc | Chỉ lấy phần dưới cánh tay từ hình đã xóa, chỗ khác giữ hình gốc |
| Lớp bàn tay, cánh tay dính mảng áo quần phía sau | Cắt sát viền tay, không cắt bằng đa giác rộng. Mở riêng từng lớp để xem |
| Đai, tua, ngọc nhân đôi hoặc đổi bên | Ghi vị trí phụ kiện theo bên cơ thể, đếm từng khung |

## Mẫu nét và màu

Image 2 luôn là nam đã duyệt trong `assets/imagegen/sheets/characters/ban-thu/v4-nam-4/`, theo [luật đồng bộ nét và màu](nhan-vat-v4.md#đồng-bộ-nét-và-màu-toàn-bộ-v4). Quái đính thêm Linh Hồ `hieu-ung/quai-v4-5/mob-fox/idle.png` để xem cách vẽ lông mềm (bản thử, chưa duyệt). Bỏ các câu cũ "bold", "hard cel", "heavy outline", "ink line thickness of the scorpion".

## Nền

Ưu tiên nền trong suốt thật, kiểm lại kênh alpha. Không được thì nền phẳng `#FF00FF`. Vật có tím, hồng, đỏ tươi hoặc viền kem sáng thì dùng `#00FF00`; vật xanh lá hoặc ngọc dùng `#FF00FF`. Ghi màu đã chọn cạnh prompt.

## Khối chung

Người chơi vẽ từ 29/12/2026 **không dùng khối này** vì có "not chibi" và "muted". Dùng prompt trong [bản vẽ mới](../handoff/2026-12-29/ve-lai-nhan-vat.md#prompt).

```text
Image 1 = identity reference (copy the subject exactly). Image 2 = approved V4 style reference (line weight, shading, light only). Image 3 = pose or layout guide if given.
Hand-painted 2D xianxia game art, thin delicate outlines in smoky indigo #292536 that lighten on the lit side, soft painted transitions, warm ivory light #FFF3D6 from upper left. Not pixel art, not 3D, not chibi.
One shared palette treatment with image 2: shadows are the local color shifted cool toward indigo, never solid black or dark brown. Muted body colors; strong saturation only on small accents. No thick outlines, no hard-edged cel shadows.
Keep identical: face, hair, colors, costume, accessories, weapon, proportions, size, camera.
Every figure fully inside its own cell with at least 12% empty margin, nothing cropped.
[BACKGROUND]. No text, letters, watermark, grid lines, ground, drop shadow, smoke, glow, particles or loose fragments. No background color on the subject.
```

## Người (người chơi, Đạo Ảnh, NPC, dân làng)

```text
[WHO], full body, 5.5 to 6 heads tall. [N] figures in a [C]x[R] grid, all facing [DIRECTION], same head size, same height, same hip position and foot baseline.
A hair-thin cold rim light #9AD8E8 only on the upper-left edge of hair and shoulders, never a full outline; skin stays warm.
Accessories by the character's own left/right: [LIST]. Exactly one of each in every frame. Empty relaxed hands, fingers visible.
Poses, one per cell, in order: [describe each cell by hip, legs, arms, head].
```

Dáng đứng của người trẻ, chiến đấu: đơn giản, đúng chất tiên hiệp, dùng chung cho afk và khớp với dáng ngồi thiền. Thêm `Simple, serene xianxia bearing: upright back, open chest, relaxed shoulders, one hand behind the lower back, the other hanging naturally, feet slightly apart with flat soles, weight gently on one leg. Not timid, not at attention, no fighting stance, no hand on hip.` Đứng và ngồi thiền của một người thì vẽ chung một sheet. NPC hiền hoặc già thì theo tính cách, vẫn không đối xứng như ảnh thẻ.

Đi: thêm `Follow the stick figure in image 3 exactly, frame by frame: orange limbs are the near side, blue limbs the far side. Paint the far leg and shoe one tone darker with folds. Frames 5-8 are the opposite step of frames 1-4.` Đi bộ, gối không nhấc như chạy; chân trụ lùi đều.

### Chuyển động mềm

Dùng cho đứng yên, thi pháp, đánh, cử chỉ. Thêm sau khối người:

```text
Image 3 = numbered stick figures, one per cell: follow hip, shoulder, hand and foot positions exactly.
One continuous motion, each cell a small step from the previous one: anticipation, build-up, release, follow-through, settle. The hip starts every action, then chest, shoulder, elbow, hand. Hair, sleeves, sash and tassel trail one to two cells behind the body and settle last.
Same robe color, same shoe color, same light as image 1 in every cell; never darker or greyer. No two neighboring cells with identical legs in an action.
```

Đứng yên thì thay hai câu giữa bằng: `Clearly visible breathing, never a statue: on the inhale the chest swells, shoulders and head rise together about 4 percent of the body height, arms drift slightly outward, knees straighten a little; on the exhale everything sinks and relaxes. Hair tips, sleeves, sash and tassel sway later than the chest, each at its own moment. Feet stay planted.`

Khung đứng số 0 chép bằng script vào đầu và cuối động tác, không nhờ ImageGen vẽ lại. Màu áo, giày lệch thì chỉnh bằng script theo khung đứng.

## Tọa kỵ

```text
[MOUNT], side view facing SCREEN RIGHT, in flight or running, [N] cells, same size and same baseline. Image 1 = species and colors only, NOT the pose. Image 3 = numbered spine curve per cell: follow it exactly.
Body stretched out horizontally, back clear for a rider at the marked saddle point. No rider, no clouds, no loose lightning, no icon pose, not facing the camera, not coiled.
```

Rồng thêm: `Long serpentine body, at least 3 times the rider's height from snout to tail tip, tapering to the tail, one full S-wave always visible. The wave travels from neck to tail, one twelfth of a wavelength per cell; small at the neck and saddle, widest near the tail. Head steady; mane, whiskers and tail tuft trail behind. Exactly 4 legs folded back.` Đường sống lưng dựng bằng script, đánh số 1–12.

Thân dài không vừa ô vuông thì mỗi lượt vẽ hai đến bốn khung trên ô ngang, luôn đính kèm khung đã đạt. Tách lớp trước, sau bằng script theo mặt nạ.

## Thú, quái, boss

```text
[NAME] as in image 1. Six full sprites, 3x2 square cells: idle | move | windup / attack | hurt | down. All face SCREEN RIGHT, three-quarter SIDE view at body height, never top-down.
Anatomy in EVERY cell: [counts, e.g. 4 legs, 1 tail]. [Chain: abdomen-1-2-3-4-stinger].
Head size locked to the top-left sprite; head may rotate, never scale.
idle: [..]. move: [widest stride]. windup: [weight back, head low, weapon drawn back]. attack: [limb reaches full length forward, away from own body]. hurt: [head thrown back, eyes shut, one front limb lifted]. down: [body on its side on the baseline, limbs loose, eyes closed].
No lightning, fire or sparks unless part of the body and drawn solid.
```

Đổi nét cho con đã có dáng đạt, khỏi vẽ lại dáng:

```text
Image 1 = the current sprite sheet: keep every pose, position, size, anatomy and count exactly. Image 2 = approved V4 male. Image 3 = soft fur and volume sample.
Repaint ONLY the rendering of image 1 to match image 2: replace thick black or brown outlines with thin smoky indigo #292536 lines, replace hard-edged cel shadows with soft painted transitions cooled toward indigo. Keep the species' own hues, slightly muted; strong color only on eyes, gems, fire or cracks.
[BACKGROUND]. No new effects, particles, shadows, text or loose fragments.
```

## Bản đồ, lớp cảnh, đạo cụ

```text
Image 1 = the current map: keep every path, water edge, gate and obstacle at the same position and size. Top-down three-quarter game ground, one continuous painting, [REGION materials and landmarks].
Break up repetition: no tiled stamps, no parallel diagonal stripes, no ruler-straight walls or road edges; grass and dirt blend irregularly into stone.
Cold, lonely, desaturated palette: cold grey stone #3A434A, dark indigo #25272E, silver mist #A7B6BD; only lanterns and lava keep a saturated warm color. Softer than the characters, no outlines around ground areas.
Calm, lower contrast around paths and fighting areas. No characters, no UI, no text, no baked character shadows.
```

Lớp xa: chỉ trời, mây, đảo, dịu màu, mép trái phải nối được. Tiền cảnh và đạo cụ: nền trong suốt, mỗi món một ảnh hoặc một ô rời.

## Trang bị, vũ khí, trang sức

```text
[ITEM] as a single object, three-quarter view, same angle and light for the whole set. Grade shown by material and one trim color: [GRADE]. Upgrade levels of the same item share one silhouette and get richer in detail.
Fills 70% of the cell, thin smoky indigo outline, clear silhouette, recognisable at 24 px. No hands, no wearer, no pedestal.
```

Vũ khí cầm tay: đính kèm ảnh tay nam V4, giữ cùng chiều, chỗ nắm nằm ở cùng một điểm, không vẽ bàn tay.

## Vật phẩm (đan dược, nguyên liệu, pháp bảo, tiền)

```text
Grid [C]x[R] of inventory icons in the style of image 2, one object per cell: [LIST with a DIFFERENT silhouette and main color for each].
Fills 70% of the cell, thin smoky indigo outline, clear silhouette, readable at 24 px with a number badge over the lower right corner.
```

## Giao diện

```text
[PIECE] for a dark wood and jade xianxia HUD with thin gold rim. Front view, perfectly straight edges between corners so it can be nine-sliced, empty hollow center, no icon, no text, no glass panel.
States of one button share the exact same outline; only light and color change.
```

Icon chiêu: thêm ảnh hiệu ứng đã duyệt của chiêu đó, lấy đúng hình chủ đạo và màu hệ. Logo: một biểu tượng, không chữ.

## Hiệu ứng

```text
[EFFECT], [N] sequential frames in one row or grid, same center and scale in every cell: gather, burst, peak, break apart, fade. Solid bright shapes with crisp edges on a flat BLACK background (screen blend). Keep the middle clear enough to see a character behind. No smoke, no text, no ground.
```

Khói tối `#16161C` và mức cộng sáng do script thêm sau, theo [bảng màu](../assets/imagegen/mau/bang-mau.md#đã-chốt). Vẽ khói trên nền đen thì khi ghép sẽ biến mất.

## Chân dung và tranh

```text
[WHO], guofeng painted illustration matching the V4 design of image 1 (face, hair, collar, hairpin, colors). [bust portrait, expression: X, plain soft background | full body 2:3, 7.5-8 heads, scene]. Keep eyes, hands and weapon inside the safe center area. No text.
```

Sáu biểu cảm của một người: vẽ một gương mặt trước, sáu ảnh chỉ đổi mắt, mày, miệng.

## Vẽ lại hoặc vẽ thêm nhanh

Dùng cho mọi yêu cầu lẻ sau này. Điền phiếu, chọn prompt **Sửa** hoặc **Thêm**, rồi chạy bảng kiểm cuối trang.

### Phiếu yêu cầu

```text
Việc: sửa / thêm
Đối tượng: [mã, tên] · Mục: [người / quái / bản đồ / trang bị / vật phẩm / giao diện / hiệu ứng / tranh]
Tệp gốc: [đường dẫn ảnh đang có]  Mẫu phong cách: [đường dẫn mẫu đã duyệt]
Sai ở đâu: [ô hoặc khung nào] · [bộ phận nào] · [đang thế nào]
Muốn thế nào: [vị trí bộ phận, số lượng, hướng, số đo]
Lưu vào: [thư mục bản thử mới]
```

Ví dụ một dòng là đủ: `sửa · mob4-desert-0 · ô hurt · càng duỗi thẳng ra trước · muốn hai càng co sát thân`.

### Sửa: chỉ vẽ lại chỗ lỗi

Cắt riêng ô hoặc khung lỗi để sửa. Không đưa cả sheet cho ImageGen vẽ lại.

```text
Image 1 = the single frame to fix. Image 2 = an approved frame of the same subject (locked model for head size, line weight, colors). Image 3 = style or pose guide if given.
Edit image 1. Change ONLY this: [PART] is currently [WRONG]; make it [RIGHT, as positions, counts, directions].
Keep everything else identical: pose, silhouette, head size, proportions, colors, line weight, canvas size, position of the feet baseline.
[BACKGROUND]. No new effects, particles, shadows, text or loose fragments.
```

Sửa xong dùng script đặt đúng chỗ cũ, ghép lại vào bộ. Chỉ một lỗi mỗi lượt: gộp nhiều lỗi thì chỗ đã đạt dễ bị đổi theo.

| Loại lỗi | Sửa bằng |
|---|---|
| Viền màu, chấm rời, nền sót, lệch vị trí, cỡ khung | Script, không gọi ImageGen |
| Một bộ phận, một tư thế | Prompt **Sửa** |
| Sai nhân vật, sai phong cách, sai góc nhìn, cả bộ không đều | Vẽ lại cả bộ bằng khối chung + khối của mục |

### Thêm: khung hoặc món mới cho bộ đã có

```text
Image 1 = approved sheet or icons of the existing set (match them exactly). Image 2 = identity reference. Image 3 = pose or layout guide if given.
Add [N] new [frames / objects] that belong to this set: [one line each, by positions, counts and main color].
Same camera, scale, light, line weight and shading as image 1; a viewer must not be able to tell they were drawn later. Do not redraw the existing ones.
[BACKGROUND]. Each inside its own cell with 12% margin. No text, shadows, effects or loose fragments.
```

### Để đúng ngay lượt đầu

- Luôn đính kèm ảnh: mẫu đã duyệt trước, ảnh lỗi sau. Đừng chỉ tả bằng chữ.
- Tả điều muốn thấy bằng vị trí và số đếm. "Sinh động hơn" không kiểm được.
- Tư thế khó thì dựng hình que bằng script rồi đính kèm.
- Lượt đầu chưa đạt thì đổi ảnh tham chiếu hoặc chia nhỏ việc, đừng gửi lại prompt cũ. Tối đa hai lượt, sau đó ghi lại lỗi.

## Bảng kiểm trước khi báo đạt

- [ ] Đo bằng script: số khung, cỡ đầu (≤ 3% người, ≤ 5% quái), chiều cao đứng (≤ 2%), đầu lệch ngang và chân trụ trượt (≤ 2 px).
- [ ] Cắt ngưỡng alpha, bỏ cụm rời. Phóng 3× trên `#152434` và `#fff0da`: không viền màu, không cụt.
- [ ] Người, quái: chạy `python3 handoff/2026-12-28/do-net-mau.py KHUNG.png...`, mọi khung `ok`. Màu viền và độ rực giữa các khung cùng bộ không nhảy.
- [ ] Đặt cạnh nam đã duyệt trên cùng nền, cỡ game: nhìn như một người vẽ.
- [ ] Đếm bộ phận và phụ kiện từng khung.
- [ ] Xem GIF đúng nhịp ở cỡ game, cả chỗ nối vòng.
- [ ] Hiệu ứng ghép lên cỏ và đá của bản đồ thật, cỡ trong game: thấy rõ hình và hệ, không lẫn với vùng cảnh báo đỏ của boss.
- [ ] Icon xem ở 24 px. Bản đồ chồng lên bản cũ để soát đường và vật cản.
- [ ] Vẽ lại tối đa hai lượt trong một lần giao; còn lỗi thì ghi vị trí lỗi.
- [ ] Lưu prompt thực tế, ảnh tham chiếu, màu nền cạnh bản thử.
