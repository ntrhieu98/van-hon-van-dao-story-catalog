# Sửa ống tay, chuôi Kiếm và Đao, Bách Mạch và Vọng Nguyệt · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 274](274-codex-kiem-b6-va-ba-r.md). Texture mới của Áo vải và bàn tay cầm Bút đều tốt hơn hẳn. Lỗi còn lại nằm ở chỗ ghép tay, nên chưa mời chủ dự án duyệt.

| Phần | Việc | Lưu vào `assets/imagegen/` | Issue |
|---|---|---|---|
| A | Áo vải: ống tay cùng một loại vải ở cả bảy món | `sheets/characters/ban-thu/b6-ao-vai-29-16/` | [#98](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/98) |
| B | Hai áo bào: nối liền chuôi Kiếm, Đao; sạch vạt áo cạnh tay cầm Bút | `sheets/characters/ban-thu/b6-bay-mon-29-12/` và `b6-tu-van-bao-29-9/` | [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) |
| C | Bách Mạch: ghép từ bộ phận. Vọng Nguyệt: chỉnh lớp bằng script | `hieu-ung/ban-thu/bach-mach-quy-nguyen-5/` và `vong-nguyet-6/` | [#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89) |

Ba phần độc lập, chạy song song được, mỗi phần một agent. Xong cả ba thì giao Claude một bản chung. Tọa độ dưới đây theo khung 900 × 1240.

## Kết quả kiểm

| Hình | Kết quả | Câu studio chưa đạt |
|---|---|---|
| Áo vải 29-15: áo, quần, đai, giày, tóc, mặt | Đạt. Quần 44, giày 67, tóc 55 dưới mốc đề xuất, nhưng ở 90 px mắt vẫn thấy rõ nếp quần, dây giày và lọn tóc trên cả ba nền. **Không sửa thêm để qua số đo** | |
| Áo vải 29-15: bàn tay cầm Bút | Đạt: đủ năm ngón, viền liền và đậm như tay buông. Còn vài chấm trắng ngay dưới vòng bạc | |
| Áo vải 29-15: ống tay | **Chưa đạt** ở kiếm, đao, thương, trượng, cung; bút và tay không có vết nối nhẹ hơn | 6, 9 |
| Bạch Vân Bào 29-11 | **Chưa đạt** ở kiếm, đao; bút cần dọn mép. Thương, trượng, cung, quạt đạt | 4, 9 |
| Tử Vân Bào 29-8 | Bút cần dọn mép, kiếm sót một mẩu chuôi. Các món khác đạt | 9 |
| Xuyên Vân 4 | **Đạt, giữ nguyên.** Đuôi có bốn phiến thay vì ba nhưng nhìn là ra ngay mũi tên, nên bỏ yêu cầu ba lông. Phải phát đủ hai lớp: phát một lớp thì đường tên che mặt ở khung 3–5 | |
| Vọng Nguyệt 5 | **Gần đạt.** Hình đẹp, ba vòng sóng chấp nhận được. Trăng chạm búi tóc, bàn chân bị cắt ngang | 8, 10 |
| Bách Mạch 4 | **Chưa đạt.** Kim và 12 hoa đã đúng, nhưng rễ vẫn như lửa, kim biến mất đột ngột ở khung 4 | 7, 10 |

## A. Áo vải: ống tay

[Ảnh lỗi](../../../assets/imagegen/sheets/characters/ban-thu/b6-29-16-loi/ao-vai-ong-tay.png). Màu mới của tay buông thõng đã bị áp lên những cánh tay có dáng khác, rồi cắt theo đường thẳng:

- **Kiếm, đao, cung:** một mảng xanh sáng nằm đè lên ống tay tím sẫm cũ, bị cắt ngang ở khoảng y 565–573. Viền sáng xanh chạy giữa ống tay thay vì ở mép.
- **Thương, trượng:** cả ống tay còn vải cũ, tím sẫm và có vân.
- **Năm món trên:** bọc cẳng tay còn xanh đen, trong khi tay kia đã là da nâu quấn dây. Quạt còn vòng cổ tay xanh, cũng đổi sang bạc.
- **Bút, tay không:** vết nối dọc ở x khoảng 444, y 420–560. Riêng Bút có thêm vạch ngang trên ống tay phải ảnh, x 560–600, y khoảng 573.
- **Cung:** mép bọc cẳng tay có răng cưa ở khoảng (382, 655).

Cách sửa:

1. Chép 29-15 sang 29-16. Giữ nguyên thân, tóc, giày, mặt, mọi bàn tay và vũ khí.
2. **Tay không và Bút:** lấy trọn cánh tay từ `texture.png`, không cắt ở x 445 nữa. Bỏ vạch ngang của Bút bằng cách dùng một nguồn cho cả ống tay.
3. **Ba dáng tay còn lại** (kiếm và đao chung một dáng, thương và trượng chung một dáng, cung): vẽ lại vật liệu bằng prompt dưới, mỗi dáng một lượt. Làm kiếm trước, xem đạt rồi mới làm hai dáng kia.
4. Mỗi cánh tay chỉ lấy màu từ **một** hình, từ vai tới vòng bạc cổ tay. Không trộn hai nguồn trong cùng một ống tay, không cắt theo đường x hay y cố định.
5. Cắt bằng alpha cũ của lớp tay. Chỉ được làm mịn alpha ở chỗ răng cưa của Cung.

Ảnh 1 là `kiem-b6.png`, `thuong-b6.png` hoặc `cung-b6.png` của [29-14](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/), cắt quanh cánh tay và phóng lớn. Ảnh 2 là [tay-khong-b6.png của 29-15](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-15/tay-khong-b6.png).

```text
Repaint only the materials of the weapon arm in image 1: the sleeve from the shoulder seam down to the elbow band, and the
forearm bracer down to the wrist cuff. Keep exactly the same arm pose, silhouette, size, position, hand and weapon.
Image 2 = the same character with the finished materials. Match its arm on the RIGHT side of the picture:
Sleeve: matte indigo cotton, one step lighter than the trousers, a few large clear folds in three tones: deep navy shadow,
indigo body, lighter blue-grey lit planes. The folds follow THIS arm's bend. No woven pattern, no fine wrinkles, no purple.
Bracer: warm dark brown leather, wrapped with two or three wide light tan straps that cross each other.
Elbow band and wrist cuff: plain polished silver, small crisp highlights.
Light comes from the upper LEFT. One thin pale blue light edge runs along the outer LEFT contour of the arm only, just inside
the dark outline, never through the middle of the sleeve.
The whole sleeve is one continuous piece of cloth from shoulder to elbow: no seam, no patch, no straight cut, no second layer.
Clean dark outline, polished hand-painted 2D game art. No glow, no sparkles, no shadow on the ground, no text.
Fully transparent background.
```

Đạt khi:

- [ ] Ảnh cận cả cánh tay của bảy món và tay không, phóng 3 lần trên nền sáng và tối. Hai cánh tay của cùng một người cùng màu vải, cùng bọc da nâu, cùng vòng bạc. Không còn mảng đè, vết cắt thẳng hay viền sáng giữa ống tay.
- [ ] Vùng ngoài cánh tay trùng từng điểm ảnh với 29-15. Bàn tay không đổi, trừ các chấm trắng dưới vòng bạc của tay cầm Bút đã được xóa.
- [ ] Bảy bộ ghép đúng từ các lớp. Có ảnh 90 px và phóng 3 lần trên cát, đá, nền đêm, kèm prompt đã dùng.

## B. Hai áo bào

[Ảnh lỗi](../../../assets/imagegen/sheets/characters/ban-thu/b6-29-16-loi/ao-bao.png). Bốn món còn lại của mỗi áo đã đạt, giữ nguyên.

- **Bạch Vân Bào, kiếm và đao:** chuôi đứt làm ba. Đoạn đốc đè lên ống tay rồi bị cắt ngang ở y khoảng 644, cửa tay hở ra, và còn một mẩu chuôi cũ rời ở (407, 668). Lớp `front` đang chứa cả cửa tay (`zone = Y >= 644`) nên che mất chuôi. Sửa thứ tự: **ống tay và lòng ống tay, rồi vũ khí, rồi chỉ riêng bàn tay**. Chuôi phải là một thanh liền từ đốc, qua trước cửa tay, vào lòng bàn tay, như bản [29-10](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-10/kiem-b6.png). Xóa mẩu chuôi cũ dính trong lớp tay và viền trắng ở mép trái bàn tay.
- **Tử Vân Bào, kiếm:** xóa mẩu chuôi xanh nằm trên vòng vàng, quanh (399, 643). Xem luôn đao.
- **Bạch Vân Bào, bút:** cổ tay bị cắt phẳng ở y 660, x 632–660; cho mép cửa tay cong che lên cổ tay. Lòng ống tay có vết nối dọc ở x 677, y 673–705. Vạt áo có răng cưa ở (625, 691) và mảng rách ở x 640–656, y khoảng 753.
- **Tử Vân Bào, bút:** vạt áo có răng cưa tím ở (619, 689) và (655, 745). Còn sót một chút da của bàn tay cũ ở (645, 747).

Phần vạt áo bị tay cũ che thì đừng lấy mẫu từng hàng điểm ảnh nữa. Vẽ bù bằng prompt dưới, mỗi áo một lượt, ảnh 1 là ảnh cắt lớn quanh bàn tay buông của `tay-khong-b6.png`. Chỉ lấy phần sau bàn tay từ hình mới, chuyển mềm vào vải cũ theo nếp và viền.

```text
Remove the hanging hand and wrist on the right side of the picture and paint the robe that was hidden behind them.
Continue the existing folds, trim, embroidery and dark outer outline of the robe smoothly through that area, with the same
colours, line width and light from the upper left. The sleeve stays, with its empty opening and its inner lining visible.
Change nothing else: same position, same size, same shapes. No hand, no weapon, no new ornament, no glow, no text.
Keep the background fully transparent.
```

Đạt khi:

- [ ] Ảnh cận tay phóng 7 lần của kiếm, đao, bút trên cả hai áo, nền sáng và tối: chuôi là một thanh liền, ngón ôm hết cán, không mẩu thừa, không vết cắt thẳng, mép vạt áo trơn.
- [ ] Bốn món kia trùng từng điểm ảnh với 29-11 và 29-8. Ba món sửa chỉ đổi quanh tay, cửa tay và phần vạt áo bị tay che.
- [ ] Đủ bảy món × hai áo, ghép đúng từ các lớp, dựng lại được bằng một lệnh.

## C. Hai chiêu R

### Bách Mạch: ghép từ bộ phận

Prompt vẽ cả tám ô đã thử nhiều lượt mà rễ vẫn thành lửa, nên **đổi cách làm**: ImageGen chỉ vẽ một đường mạch và một cây kim, script xoay thành 12. Đường mạch lấy dáng hình vẽ kinh lạc: một ống mảnh có các huyệt tròn. Khung 5, 6, 7 của [bản 4](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-4/) giữ nguyên, chỉ thay khung 0–4.

```text
Transparent PNG with exactly two separate game effect parts, side by side, both perfectly upright, wide empty space between them.
Left part: ONE acupuncture meridian channel, like a line on an old Chinese meridian chart but made of polished jade.
A single smooth round tube of even thickness, bending in one gentle S-curve from bottom to top, with both ends rounded.
Three round flat acupoint beads sit ON the tube at the bottom, middle and top, each about twice as wide as the tube.
Two short thin side channels leave the tube at the middle and upper bead, each ending in a smaller round bead.
It is a pipe with beads: never a flame, leaf, feather, horn, claw, tentacle or tree root, and no part tapers to a sharp tip.
Right part: ONE long straight acupuncture needle, point down, with a small wound handle on top.
Material: polished translucent jade, saturated bright teal #1FA9B5, thin deep teal #0B4F63 rim, a thin pale highlight.
Three clear tones, thick opaque paint, hand-painted donghua look, light from the upper left.
No gold, no glow, no sparkles, no white plus signs, no text, no background.
```

Ghép ở 256 × 256, 12 mạch cách đều 30°, đầu trong nằm ngoài khoảng trống 28% × 42% ở giữa. Ống rộng khoảng 8–10 px để còn thấy ở cỡ thật.

| Khung | Hình |
|---|---|
| 0 | Mạch mọc từ đầu trong ra khoảng 35%, hiện huyệt thứ nhất |
| 1 | Mọc khoảng 75%, hiện huyệt thứ hai và nhánh |
| 2 | Mạch đủ dài, 12 kim cắm ở đầu ngoài |
| 3 | Vàng `#F2C14E` chảy **bên trong ống** từ đầu kim vào nửa ngoài, huyệt sáng lên theo |
| 4 | Vàng chảy tới đầu trong. Kim **vẫn còn**, đang rút ra ngoài khoảng nửa chiều dài. Một nụ hoa nhỏ hé ở mỗi mạch, đúng chỗ hoa của khung 5 |
| 5–7 | Giữ bản 4: hoa nở, vỡ thành cánh, còn vài cánh và hạt |

Vàng đi theo chiều dài ống bằng mặt nạ, không tô thành vệt nhọn. Tối đa hai lượt ImageGen. Ghép ở khung 2 và 3 mà vẫn giống lửa thì dừng và ghi rõ.

### Vọng Nguyệt: chỉ dùng script

Nguồn là [bản 5](../../../assets/imagegen/hieu-ung/ban-thu/vong-nguyet-5/), không vẽ mới.

- Đẩy trăng và mảnh trăng ở khung 1–6 lên cùng một đoạn, khoảng 8–10 px, để cách búi tóc của người 90 px ít nhất 6 px. Không để chạm mép ô, không thu nhỏ trăng.
- Lớp nước trước đang cắt ủng theo đường ngang ở khung 1–5. Cho **cả bàn chân đứng trên mặt nước**: lớp trước chỉ bắt đầu dưới đế giày. Cánh sen ở trước chân thì vẫn nằm lớp trước.

### Đạt khi

- [ ] Bách Mạch: đủ 12 mạch, 12 kim, 12 hoa; nhìn là ra ống có hạt chứ không ra lửa; từ khung 2 tới 5 thấy vàng chảy vào rồi hoa nở, không có gì biến mất đột ngột.
- [ ] Vọng Nguyệt: trăng tách khỏi tóc ở mọi khung, thấy trọn hai ủng.
- [ ] Cả hai chiêu: tám WebP, lớp `sau-*` và `truoc-*`, GIF 1 giây và chậm ¼, tám khung có người 90 px trên cỏ, khung 2, 4, 5 trên tuyết, cát và đêm, số đo `do-tuong-phan.py`. Người thấy rõ mặt và thân. Không có dấu cộng trắng.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm:** 21 hình ghép và ảnh cận tay của ba áo, ảnh 90 px của Áo vải trên ba nền, đủ tám khung của ba chiêu có người đứng giữa. Hai agent `kiem-hinh` xem riêng cũng ra các lỗi trên. Riêng Xuyên Vân 4, agent chấm chưa đạt vì đuôi bốn phiến và một mũi vàng nhỏ ló sau đuôi ở khung 4–6. Phiên chính chấm đạt vì ở cỡ thật vẫn đọc ra mũi tên; sẽ nêu cả hai điểm khi mời chủ dự án duyệt.
- **Chưa kiểm:** các prompt trên chưa chạy thử. Nhịp của chiêu mới xem từng khung, chưa xem GIF đang chạy. Chưa xem thay đồ khi đi, dáng đánh và trong game.

## Còn chờ

- **Áo vải đi phải tám khung** ([#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)): vẫn đợi phần A đạt, vì khung đi sẽ chép ống tay này. Sau đó mới thử rig 2D theo [cách vẽ nhân vật](../../../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị).
- Phần A và B đạt thì Claude mời chủ dự án duyệt ba áo cùng lúc. Phần C đạt thì mời duyệt ba chiêu, gồm cả Xuyên Vân 4.
- Tóc và giày của hai áo bào, Bút và cỡ vũ khí của B5, V4: đợi chủ dự án duyệt B6.
- Ba hướng đi mới của nam B5 **vẫn chưa được trả lời**, đừng coi là đã duyệt. Bán Nguyệt giữ nguyên, chờ xem chuyển động.
- VFX trên vũ khí, bóng đổ và cỡ nhân vật do code game lo, Codex không vẽ.
- Các việc khác: [bản 273](273-claude-texture-hai-ao-va-ba-r.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-29-14`, `b6-ao-vai-29-15`, `b6-bay-mon-29-10`, `b6-bay-mon-29-11`, `b6-tu-van-bao-29-7`, `b6-tu-van-bao-29-8`, `b6-29-16-loi`, `bach-mach-quy-nguyen-4`, `xuyen-van-than-tien-4`, `vong-nguyet-5`, `assets/imagegen/chieu/` và [danh sách bản 273](273-claude-texture-hai-ao-va-ba-r.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình.
