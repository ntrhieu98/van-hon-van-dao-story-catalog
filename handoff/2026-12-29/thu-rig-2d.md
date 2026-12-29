# Thử rig 2D: Áo vải, Bạch Vân Bào, một Kiếm · 29/12/2026

> Đã có kết quả lần 1. Phần sửa, ô 960 × 560 và bảng khớp mới ở [Rig lần 2](rig-lan-2.md), nay là [lần 3](rig-lan-3.md).

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Việc 3 của [bản giao này](lich-su/285-claude-don-kiem-thuong-va-rig.md), cho [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), theo [cách vẽ nhân vật và trang bị](../../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị). Lưu vào `assets/imagegen/sheets/characters/ban-thu/b6-rig-1/`.

**Cần trả lời một câu:** cắt người thành các mảnh, gắn vào khung xương rồi cho máy chuyển động, thì áo thứ hai có dùng lại nguyên chuyển động mà vải không cứng hơn B5 đi phải không? Trả lời "không" kèm hình cũng là xong việc. Có thì sáu vũ khí và các áo sau không phải vẽ từng khung.

**Rủi ro lớn nhất là vải.** Lần thử [vẽ theo khung xương](../2026-12-28/nam-di-khung-xuong.md) có bước chân đều nhưng áo rủ cứng. Vì vậy tà áo, tóc, đai và ống tay rộng phải có xương phụ, và xem chúng trước tiên.

## Công cụ

Python, Pillow và numpy như bộ đi, không cài thêm phần mềm rig. Dùng lại `tps`, `limb`, `mount`, `save` trong [build.py của bộ đi](../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/build.py). Spine và Godot chỉ xét khi cách này cho thấy rig đáng làm.

## Bước 1 · Các mảnh rời

Mỗi áo một sheet mảnh rời nhìn ngang phải, ImageGen tối đa ba lượt. Bạch Vân Bào chưa có hình nhìn ngang nên vẽ một hình trước, dùng nó làm ảnh 1 của sheet mảnh.

| Mảnh, từ sau ra trước | Ghi chú |
|---|---|
| Tay xa: ống tay trên, cẳng tay, bàn tay | Lấy lại mảnh tay gần, tối hơn một bậc. Bàn tay xa thấy lòng tay, cắt từ khung 4 của bộ đi |
| Tóc xõa | Ba đốt xương |
| Chân xa: đùi, cẳng chân, giày | Lấy lại mảnh chân gần, tối hơn một bậc |
| Tà áo sau | Hai chuỗi xương, mỗi chuỗi ba đốt, gốc ở đai |
| Chân gần: đùi, cẳng chân, giày | |
| Tà áo trước | Hai chuỗi xương, mỗi chuỗi ba đốt |
| Thân trên và đai, không tay | |
| Đầu dây đai, ngọc bội nếu có | Một chuỗi ba đốt |
| Đầu, cổ, búi tóc | |
| Kiếm, bàn tay nắm, rồi tay gần | Kiếm tỉ lệ 0,414, bàn tay nắm lấy từ bộ đi 29-4. Bản tay không thay bằng bàn tay buông |
| Giáp vai, cửa tay rộng | Chỉ Bạch Vân Bào. Cửa tay có xương phụ hai đốt |

Mảnh nào cũng vẽ dư 12 px trở lên ở chỗ khớp và vẽ kín phần bị mảnh trên che.

Hình nhìn ngang của Bạch Vân Bào. Ảnh 1 [bach-van-bao.png](../../assets/imagegen/mau/nhan-vat/bach-van-bao.png), ảnh 2 [boot.png](../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/boot.png):

```text
Image 1 = the outfit to copy exactly. Image 2 = the same man in true profile: copy his camera, face, hair, height, body proportions and pose.
One full-body figure in TRUE PROFILE facing SCREEN RIGHT wearing the outfit of image 1: white robe with gold embroidery and green cloud trim, silver pauldron on the near shoulder, wide sleeves, green and gold belt with the jade pendant and gold tassel, white trousers, dark laced boots.
The robe is long, below the knee, and falls in soft separate panels, not a stiff bell. Same line weight and shading as image 2. Five correct fingers on each visible hand. No weapon.
Transparent background. No shadow, no text.
```

Sheet mảnh rời. Ảnh 1 là hình nhìn ngang của áo đó:

```text
Image 1 = the finished character. Take him apart into cut-out puppet pieces for 2D animation, all seen from the same true profile facing SCREEN RIGHT, all at exactly the same scale as image 1.
Lay the pieces out in a 4 x 3 grid, one piece per cell, wide empty gaps, nothing touching:
row 1: head with neck and topknot but no loose hair; the loose long hair alone; upper torso with belt, no arms; near upper arm with its sleeve.
row 2: near forearm; relaxed open near hand; near thigh in its trouser leg, straight; near shin with boot shaft, straight.
row 3: near boot foot, flat; front skirt panel of the tunic; back skirt panel of the tunic; the hanging belt ends.
Every piece is COMPLETE: paint the parts that were hidden behind other pieces, and extend each limb piece past its joint with a rounded overlap end. Same colors, line and light as image 1. One clean dark outline.
Transparent background. No shadow, no text, no numbers, no extra pieces.
```

Mảnh ra khác tỉ lệ với hình mẫu thì chỉnh cỡ bằng script theo khoảng cách khớp, không gọi lại ImageGen chỉ vì cỡ.

## Bước 2 · Chuyển động dùng chung

- **Đi phải, tám khung, 100 ms:** khớp theo [di-phai.csv](../../assets/imagegen/mau/khung-xuong/di-phai.csv), góc Kiếm theo [goc-kiem.csv](../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/goc-kiem.csv). Ô 444 × 444, giày trụ ở y 427. Bản có Kiếm dùng ô 640 × 444.
- **Chém Kiếm, sáu khung, thời lượng ở cột `ms`:** khớp và Kiếm theo [kiem-phai.csv](../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-don-1/mau/kiem-phai.csv). Ô 880 × 560, giày trụ ở y 534.
- **Tay chân:** xoay và co dọc theo xương để khớp đúng bảng, giữ nguyên bề ngang. Tay chĩa về phía mắt nhìn thì ngắn lại là đúng. Khung nào ngắn dưới 70% thì ghi lại, vì mảnh vẽ thẳng sẽ trông bẹp và cần mảnh vẽ riêng.
- **Xương phụ:** mỗi đốt đuổi theo đốt trước nó, có lực kéo về thẳng xuống và giảm chấn, trễ thêm khoảng nửa khung mỗi đốt. Tính ở bước thời gian nhỏ hơn khung. Với bước đi, chạy ba vòng rồi lấy vòng cuối để khung 7 nối vào khung 0.
- **Không chỉnh tay từng khung.** Hai áo dùng cùng tệp chuyển động và cùng `rig.py`. Mỗi áo chỉ có thư mục mảnh và một `neo.csv` ghi điểm khớp trên mảnh, thứ tự lớp, độ mềm của vải.

Tinh chỉnh độ mềm tối đa ba vòng. Vải vẫn cứng thì dừng, giữ bản tốt nhất và ghi rõ cứng ở đâu.

## Tiêu chí hoàn thành

- [ ] Hai áo, mỗi áo tám khung đi tay không, tám khung đi cầm Kiếm và sáu khung chém. Dựng lại bằng một lệnh, hai lần chạy ra cùng điểm ảnh.
- [ ] Đổi áo mà không sửa tệp chuyển động hay `rig.py`. Trong mã không có nhánh riêng theo tên áo hoặc số khung.
- [ ] Khớp lệch bảng tối đa 8 px, cổ tay tối đa 10 px. Giày trụ khi chém lệch tối đa 2 px từ khung 1 đến 4.
- [ ] Không hở nền ở vai, khuỷu, hông, gối, cổ chân. Không mảnh nào xuyên qua mảnh khác, nhất là đùi qua tà áo ở khung 0 và 4 khi đi, khung 2 khi chém.
- [ ] Tà áo, tóc và đai trễ sau hông, khung chém 3 văng qua khỏi thân rồi mới về. Ghi biên độ ngang của góc tà sau so với hông: B5 đi phải, bộ vẽ tay 29-3 và hai bản rig.
- [ ] Độ dày viền và cỡ đầu lệch bộ vẽ tay tối đa 3%.

**Nộp:** khung, mảnh, `neo.csv`, `rig.py`, `prompt.txt`, sprite sheet của từng động tác. Hai GIF so sánh ở cỡ 90 px trên nền `map-29/dapthien.webp`, tốc độ thật và chậm ¼:

1. Đi: B5, Áo vải vẽ tay 29-4, Áo vải rig, Bạch Vân Bào rig, đứng thành một hàng.
2. Chém: Áo vải vẽ tay của [việc 2](ra-don-kiem-thuong.md), Áo vải rig, Bạch Vân Bào rig.

Thêm ảnh từng khung phóng 3 lần, trên nền sáng và tối.

Claude kiểm theo [Studio game](../../AGENTS.md#studio-game-review-đồ-họa), nhất là câu 3, 4, 9 và 12. Rig chỉ thành cách làm chính khi **chủ dự án** thấy vải không cứng hơn B5.

## Chưa kiểm

Cả hai prompt chưa chạy. Chưa dựng thử bản rig nào, kể cả cách tính xương phụ. Bạch Vân Bào chưa được duyệt, nên mảnh vẽ ở đây chỉ để thử; chủ dự án sửa áo thì phải cắt lại mảnh.

Không ghi đè [danh sách mới nhất](lich-su/285-claude-don-kiem-thuong-va-rig.md#không-được-ghi-đè).
