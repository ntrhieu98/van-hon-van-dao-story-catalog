# Phase 5 · Cuồng Lang: đổi nét và màu, sáu tư thế · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đồng ý ngày 28/12/2026 cho phase này chạy **song song với [Phase 3](nam-di-ban-15.md)**. Giao trong lượt Codex kế tiếp, không chen vào lượt đang chạy. Issue: [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36).

Lưu vào `assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/`. Khi lượt giao có cả hai phase, một agent `ve_hinh` làm phase này, phiên chính làm Phase 3.

## Sai ở đâu

| Lỗi | Số đo hiện tại | Muốn |
|---|---|---|
| Viền đen nâu dày quanh thân, bờm, chân | Viền `#1e0a04`, mảng gần đen 16–17% (gục 8,7%) | Viền chàm khói gần `#292536`, mảng gần đen dưới 3%. Nam: 1,0% |
| Bóng là mảng nâu cứng, cắt gọn | Nhìn như tranh cel | Chuyển mềm, ngả chàm, thấy sợi lông như Linh Hồ |
| Trúng đòn giống đang tru | Mõm ngửa thẳng lên trời, thân trước vươn cao | Bị đánh bật lùi, đầu quặt về sau |

Năm tư thế còn lại đã đạt về dáng: **giữ nguyên**, chỉ đổi cách vẽ.

## Ảnh đính kèm

| Ảnh | Tệp |
|---|---|
| 1 | [sheet.png](../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/sheet.png): sáu tư thế hiện có, đặt trên nền `#00FF00` trước khi gửi |
| 2 | [Nam đã duyệt](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/right.png): độ dày nét, cách đổ bóng, ánh sáng |
| 3 | [Linh Hồ](../../assets/imagegen/hieu-ung/quai-v4-5/mob-fox/idle.png): cách vẽ lông mềm. Bản thử chưa duyệt, không lấy màu |

Nền `#00FF00` vì lông màu kem dễ dính viền hồng.

## Prompt 1 · Đổi nét cả sheet

```text
Image 1 = the current sprite sheet of a sand-colored desert wolf: keep every pose, position, size, anatomy and count exactly, in the same 3x2 grid. Image 2 = approved V4 male: line weight, shading and light only. Image 3 = soft fur sample: brushwork only, not its colors, not its tails, not its crown.
Repaint ONLY the rendering of image 1 so that the wolf and the man of image 2 look painted by the same hand.
Replace the thick black and brown outlines with thin smoky indigo #292536 lines that lighten on the lit side. Replace the hard-edged brown cel shadows with soft painted transitions, the sandy color shifted cool toward indigo, never solid black or dark brown. Warm ivory light #FFF3D6 from upper left.
Keep the big swept-back spiked mane as large clear clumps with soft fur strands inside each clump; do not turn it into fluff. Keep the sandy tawny body, pale cream mane and tail, amber eyes: slightly muted, still warm sand, never grey, white or blue. Strong color only on the eyes.
Every wolf has exactly 4 legs, 1 tail, 2 ears. All face SCREEN RIGHT, side view.
Not pixel art, not 3D, not cartoon, not chibi. Uniform solid #00FF00 background, at least 12% empty margin around each figure. No green on the wolf. No ground, shadow, dust, particles, text or grid lines.
```

## Prompt 2 · Vẽ lại riêng trúng đòn

Ảnh 1 là ô đứng yên đã đổi nét ở prompt 1, ảnh 2 là ô trúng đòn đã đổi nét, ảnh 3 là nam.

```text
One wolf only, the same wolf as image 1: same colors, mane, line weight and head size. Image 2 shows the current pose, which wrongly looks like howling.
New pose, hit by a blow from SCREEN RIGHT: the whole body is knocked back toward screen left. Hind legs bent and braced, hips low, chest pushed back over the hind legs. Both front paws off balance: the near one lifted and curled, the far one barely touching the ground.
The head is snapped sideways and down toward the shoulder, chin tucked, muzzle pointing to the lower right, NEVER up at the sky. Ears flat back, eyes squeezed shut, teeth clenched in pain, mouth almost closed. The mane and tail whip toward screen right, lagging behind the body.
Side view facing SCREEN RIGHT. Exactly 4 legs, 1 tail. No blood, no effects. Uniform solid #00FF00 background, no ground, shadow or text.
```

## Cách làm

1. Chép `export.py` cũ vào `net-mem/` rồi sửa đường dẫn trong bản chép: thư mục sâu hơn một cấp nên `parents[4]` thành `parents[5]`. **Không chạy script cũ tại chỗ**, nó ghi đè bản cũ.
2. Tách nền, khử xanh ở viền bằng script. Cùng một tỉ lệ cho cả sáu hình, không co giãn riêng từng tư thế.
3. Khung nào ImageGen làm đổi dáng thì chỉ vẽ lại khung đó, đính kèm khung đứng yên đã đạt.
4. Mỗi prompt vẽ lại tối đa hai lần. Vẫn lỗi thì dừng và ghi rõ.

## Tiêu chí hoàn thành

- [ ] Sáu PNG RGBA. Đứng yên cao 294 px như cũ. Năm tư thế giữ dáng: rộng và cao lệch bản cũ tối đa 3%. Riêng trúng đòn: đầu cùng cỡ với đứng yên, lệch tối đa 5%.
- [ ] [Đo nét màu](do-net-mau.py) `ok` 6/6. Bão hòa trung vị 0,25–0,40; bản cũ 0,38–0,46.
- [ ] Sáu tư thế cùng một màu lông: trung vị màu thân và bờm lệch đứng yên tối đa 6 mức mỗi kênh.
- [ ] Mỗi hình đủ bốn chân, một đuôi, không mảnh rời, không viền xanh trên nền kem và nền chàm.
- [ ] `so-sanh.png`: hàng trên bản cũ, hàng dưới bản mới, đủ sáu tư thế, có nam `v4-nam-di-13/right/360/walk-2.png` đứng cạnh ở **đúng tỉ lệ trong game**.
- [ ] GIF chạy, đánh và trúng đòn rồi gục, tốc độ thật và chậm ¼, trên nền cát và cỏ, nam cao 90 px đứng cạnh. Ba GIF dùng một bảng màu chung, không dither.
- [ ] Ở cỡ trong game: phân biệt được sáu tư thế, sói tách khỏi nền cát, trúng đòn không còn giống tru.

Kèm prompt đã dùng và ảnh gốc ImageGen.

## Tiếp theo

- Codex giao Claude kiểm theo [bảy câu studio](../../AGENTS.md#studio-game-review-đồ-họa). Claude ghi kết quả Phase 5 tách khỏi Phase 3.
- **Hai phase không chờ nhau.** Phase 3 đạt trước thì để `Chờ duyệt` trong [bảng việc](../README.md#việc-và-trạng-thái) kèm link xem hình, còn bản mới nhất vẫn giao Codex phần Phase 5 đang dở. Ngược lại cũng vậy. Chỉ giao cả bản cho chủ dự án khi không còn việc nào Codex làm được.
- Được duyệt thì mới mở Phase 6. Chưa đo và chưa sửa quái khác trong phase này.

## Đã kiểm và chưa kiểm

- Claude đã đo sáu hình cũ và đặt đứng yên, trúng đòn cạnh nam và Linh Hồ.
- Chưa thử hai prompt. Chưa xem GIF cũ phát liên tục.
- Lỗi sói gục lơ lửng trong game là lỗi code, đã ghi ở [bảng kiểm trong game](phase-v4.md#kiểm-trong-game-28122026), không sửa bằng hình.

## Không được ghi đè

Mọi tệp hiện có trong `quai-v4-5/`, và các bộ nam trong [bàn giao Phase 3](nam-di-ban-15.md#không-được-ghi-đè). Không commit hình, không thay bộ đang dùng khi chưa có lệnh "merge V4".
