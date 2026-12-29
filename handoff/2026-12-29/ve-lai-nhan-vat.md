# Vẽ mới nhân vật, dáng và animation · 29/12/2026

[Bản giao gốc](lich-su/294-claude-ve-lai-nhan-vat.md) · [Kết quả B7 lần 1 và việc sửa](sua-b7.md)
Codex phụ trách trọn phần này: tạo hình, dáng và animation. Claude chỉ kiểm và đưa vào bản game tạm. Issue [#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101).

## Chủ dự án nói gì

> nên vẽ lại nhân vật to lên và nhất quán phần pose như con game quy-lo-tien là hình tôi vừa gửi, tôi nghĩ nên theo hướng con game mapplestory cũng ổn một nét chibi đủ để không làm game bị nhạt, bạn cho codex phụ trách nhân vật, pose dáng, animation lại nhé

Những điều đã nói trước đó và vẫn giữ: không 3D, không pixel; animation quá chi tiết như 3D thì không tự nhiên; cầm vũ khí chạy không được kì; áo phải ra chất tu tiên, không phải cổ trang; mảnh ghép không được rời khớp; trong game phải giống hình vẽ.

**Bản này thắng khi luật cũ nói khác** về tỉ lệ 5,5–6 đầu, "not chibi", màu thân dịu và cách ghép từng tay chân.

## Làm một bộ thôi

Một nhân vật nam, một áo, một thanh Kiếm, 16 dáng. Lưu ở `assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/`. Chưa làm áo khác, vũ khí khác hay nhân vật nữ.

## Tạo hình

| Điểm | Yêu cầu |
|---|---|
| Tỉ lệ | **3,5 đầu**, cho phép 3,3–3,7. Đo từ đỉnh sọ, không tính búi tóc, tới cằm. Ảnh mẫu khoảng 2,7 đầu, đậm hơn mức cần |
| Cỡ vẽ | Đứng cao **520 px** từ đỉnh sọ tới đế giày. Trong game sẽ hiện khoảng 24% chiều cao màn hình |
| Góc nhìn | **Một góc duy nhất:** chéo ba phần tư, quay sang phải, thấy hai mắt. Hướng trái lật gương; đi lên, đi xuống dùng lại hình này |
| Nét | Viền ngoài chàm đậm `#292536`, rõ và liền, dày 3–4 px ở cỡ 520; nét trong mảnh hơn. Mảng màu sạch, bóng hai đến ba bậc, mép mềm. Không răng cưa |
| Mặt | Mắt to vừa, lông mày thanh, thần thái lạnh và tự tin. Không phải mặt trẻ con |
| Tóc | Đen ánh lam, sợi mảnh, buộc cao, quan cài bạc nhỏ có ngọc. Không từng búi nâu dày |
| Áo | Trắng ngà, lam ngọc rực, viền vàng. Vạt nhiều lớp dài tới cổ chân, xẻ trước để thấy hai chân; tay áo rộng vừa, dải lụa sau lưng, một ngọc bội phát sáng |
| Bàn tay | Hơi to hơn tỉ lệ thật để nhìn rõ lúc nắm cán |

Giữ nhận diện của [nam mặc định](../../docs/nhan-vat-v4.md#mẫu-nam-mặc-định): áo trắng thêu mây lam ngọc, đai xanh đậm, ngọc lục bảo, tua vàng. Chỉ học tỉ lệ, độ sạch và độ rực của ảnh tham khảo, **không chép** nhân vật, quan cài hay áo trong đó.

## Cách giữ nhất quán

Các lần trước hỏng vì hai lý do ngược nhau: vẽ lại cả người thì mỗi khung một mặt, cắt rời tay chân thì hở khớp. Lần này:

1. **Đầu vẽ một lần.** Một hình đầu dùng cho mọi dáng, script chỉ đặt và xoay tối đa 12°. Thay riêng mắt, miệng cho ba nét mặt: thường, nhắm mắt, ra đòn. Riêng dáng ngồi thiền dùng nét nhắm mắt.
2. **Đuôi tóc là lớp riêng sau đầu,** ba hình: rủ, bay nhẹ, bay mạnh.
3. **Thân vẽ liền cả dáng:** cổ, thân, hai tay, hai chân và áo nằm chung một hình cho mỗi dáng. Không cắt khớp, không uốn bằng script. Các dáng của một động tác vẽ chung một sheet.
4. **Kiếm vẽ một lần,** đặt vào điểm nắm. Ngón tay ôm cán là lớp trên cùng.

Thứ tự lớp từ dưới lên: đuôi tóc, thân, đầu, Kiếm, ngón tay. Tay che mặt thì tách tay đó thành lớp trên đầu.

## 16 dáng

Ít dáng, dáng nào cũng rõ khi tô đen. Vải và tóc chỉ trễ theo thân một chút, không uốn sóng liên tục.

| Động tác | Dáng | Nhịp | Cần thấy |
|---|---:|---|---|
| Đứng | 3 | 400 ms, chạy 0-1-2-1 | Đầu, vai và ngực nhấc 14–16 px, chân và gấu áo đứng yên. Mức 3–5 px trước đây chỉ còn 1,7 px trong game, nhìn như tượng. Kiếm hạ thấp bên hông, mũi chếch xuống phía trước |
| Chạy | 6 | 80 ms | 0 chạm đất, 1 nhún, 2 bay người, rồi 3–5 đổi chân. Thân nghiêng trước khoảng 12°. Tay không cầm Kiếm vung ngược nhịp chân; tay cầm Kiếm giữ thế, góc Kiếm đổi tối đa 5° |
| Chém | 5 | 90, 60, 50, 110, 110 ms | Lấy đà ra sau, dồn lực, chém qua, giữ dáng chạm, thu về. Dáng 3 mạnh nhất: bước dài, hông thấp |
| Trúng đòn | 1 | 160 ms | Ngả sau, vẫn cầm Kiếm |
| Ngồi thiền | 1 | giữ | Khoanh chân, hai tay trên gối, Kiếm không hiện |

Khi chạy, chân đang chạm đất lùi khoảng **76 px mỗi dáng** ở cỡ 520; con số này khớp tốc độ 240 px/giây của game. Bộ [khung xương cũ](../../assets/imagegen/mau/README.md#khung-xương) chỉ để xem nhịp tay chân, không theo tỉ lệ của nó.

## Thứ tự làm

1. Vẽ **hình chuẩn** đứng cầm Kiếm. Tự kiểm tỉ lệ, mặt, áo ở cỡ 180 px trên nền sáng và tối. Đạt mới đi tiếp.
2. Tách đầu, đuôi tóc, Kiếm, ngón tay từ chính hình chuẩn; vẽ thêm phần bị che.
3. Vẽ thân từng động tác: chạy trước vì khó nhất, rồi chém, đứng, trúng đòn, ngồi.
4. Ghép bằng script, xem GIF, chỉ vẽ lại dáng lỗi.

Mỗi sheet tối đa hai lượt cho cùng một lỗi, sau đó đổi ảnh đính kèm hoặc chia nhỏ. Nếu chưa đạt thì vẫn giao lại kèm lỗi.

## Prompt

**A · Hình chuẩn.** Ảnh 1: `mau/nhan-vat/nam-dung-phai.png`, chỉ để giữ nhận diện. Ảnh 2: `b7-nhan-vat-1/tham-khao/nguoi-trong-anh.png`, chỉ để xem tỉ lệ và độ sạch.

```text
Image 1 = identity source: same young man, black hair, ivory robe with jade-blue cloud embroidery, dark blue belt, emerald bead, gold tassel. Do NOT copy its realistic proportions or muted color.
Image 2 = proportion and finish reference only. Do NOT copy its character, crown or costume.
One full-body 2D game character for a xianxia RPG, three-quarter front view facing SCREEN RIGHT, both eyes visible. Mild chibi: exactly 3.5 heads tall, large readable head, short sturdy legs, slightly large hands. Calm, confident young adult face, not a child.
Fine glossy blue-black hair in a high ponytail with a small silver hairpiece holding one jade stone. Immortal cultivator robe: layered ivory and vivid jade-blue panels reaching the ankles, open at the front so both legs and dark boots read clearly, medium-wide sleeves, gold trim, one ribbon behind the back, one glowing jade pendant.
Standing relaxed, weight on the back leg, chest open. Right hand grips a slim straight jian held low beside the hip, tip pointing forward and down. Left arm hangs free.
Clean confident dark indigo outer line #292536, thinner inner lines, clear vivid color shapes, two or three soft shading steps, warm light from upper left. High-resolution hand-painted 2D. Not pixel art, not a 3D render, not realistic proportions.
Whole figure inside the canvas with wide margin. Transparent background. No ground, shadow, aura, particles or text.
```

**B · Thân của từng động tác.** Ảnh 1: hình chuẩn đã đạt. Ảnh 2: sheet động tác vẽ ngay trước đó, nếu có. Thay `[N]` và `[POSES]` theo bảng trên.

```text
Image 1 = the finished character: copy body size, costume, colors, line weight and light exactly.
Draw [N] bodies of this same character in one row, equal scale, wide empty gaps, one common ground line, three-quarter view facing SCREEN RIGHT.
Each body is ONE continuous drawing: neck, torso, both arms, both legs, boots and robe. NO head, NO hair, NO weapon. The right fist is closed as if gripping a sword handle.
Bold, simple, clearly different key poses like a classic 2D side-scrolling RPG. Every pose must read as a black silhouette. Cloth follows the body with one simple trailing shape, no wavy ripples.
Poses from left to right: [POSES]
Same leg length, arm length, shoulder width, belt height on the torso and robe length in every pose. Transparent background. No ground, shadow, motion lines or text.
```

`[POSES]` cho chạy:

```text
1 front foot lands ahead, body leaning forward, free arm swung forward. 2 weight sinks on that leg, knee bent, body lowest. 3 pushed off, both feet in the air, body highest. 4, 5, 6 the same three moments with the opposite leg leading and the free arm swung back. The sword arm stays bent and steady beside the hip in all six.
```

`[POSES]` cho chém:

```text
1 wind-up: weight on the back leg, torso turned away, sword fist pulled up behind the shoulder. 2 driving forward: front foot stepping, hips leading, fist still behind. 3 slash passing across the front, arm extending. 4 impact held: long deep lunge, hips low, arm fully extended forward and down. 5 recovering: front knee straightening, fist returning toward the hip.
```

## Nộp gì

- `khung/`: PNG trong suốt từng dáng, ô **1120 × 720**, vạch đất y = 660, tâm hông x = 560, đủ chỗ cho Kiếm. Mỗi dáng hai lớp: `*-body.png` gồm mọi thứ dưới ngón tay, `*-hand.png` là ngón tay.
- `manh/`: đầu, nét mặt, đuôi tóc, Kiếm, thân từng dáng khi chưa ghép.
- `khung.csv`: động tác, số dáng, thời gian, vị trí và góc đầu, điểm nắm, góc Kiếm, chân nào chạm đất và tọa độ mũi chân.
- `bang.png` xếp cả 16 dáng cùng cỡ, `den.png` là bảng đó tô đen, GIF đứng, chạy, chém ở tốc độ thật và ¼.
- `ti-le.png`: hình chuẩn 3,5 đầu cạnh bản phóng đầu còn khoảng 3 đầu, làm bằng script, để chủ dự án so.
- Prompt đã dùng, script ghép và lệnh chạy.

## Đạt khi

- [ ] Xếp 16 dáng cạnh nhau, nhận ra ngay cùng một người: đầu cùng cỡ trừ sai số làm tròn; tay, chân, thân lệch không quá 3% khi duỗi thẳng.
- [ ] Không hở cổ, không lệch đầu với thân, không mất ngón tay, Kiếm dài như nhau ở mọi dáng.
- [ ] Tô đen vẫn đọc được đang đứng, chạy hay chém.
- [ ] Chân chạm đất trượt không quá 4 px so với mức 76 px mỗi dáng.
- [ ] Chạy vòng lặp không giật đầu; thu đòn về dáng đứng liền mạch.
- [ ] Đặt lên `tham-khao/game-tam-hien-tai.png` ở cỡ 180 px: mặt, tóc, áo vẫn rõ và người nổi hơn cảnh.
- [ ] Đủ [Studio review](../../AGENTS.md#studio-game-review-đồ-họa).

## Đã kiểm và chưa kiểm

- **Đã đo:** tỉ lệ người trong ảnh mẫu, cao 89 px, đầu 33 px. Ảnh nhỏ nên sai số khoảng 0,2 đầu.
- **Chưa kiểm:** cách "đầu dùng chung, thân vẽ liền" chưa thử ở dự án này. MapleStory có thật đúng số dáng này không thì chưa tìm được nguồn; con số 16 là đề xuất của Claude.
- **Rủi ro cần nhìn sớm:** chỗ nối cổ với thân ở dáng chém 1 và 4, vì thân xoay nhiều nhất.

## Không được ghi đè

`b6-rig-mem-1` và [danh sách bản 291](lich-su/291-claude-duyet-rig.md#không-được-ghi-đè). Không commit hay `ship` hình, không tự duyệt.

## Xong thì

Giao lại Claude. Claude lắp vào bản game tạm và mời chủ dự án xem khi đang chạy. Chỉ sau khi được duyệt mới làm bảy vũ khí còn lại, áo khác, nhân vật nữ và NPC.
