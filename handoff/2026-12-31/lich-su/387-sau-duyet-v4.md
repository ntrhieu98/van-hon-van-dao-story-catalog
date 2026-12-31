# Mũi tên Cung, rồng cưỡi, nữ cầm Kiếm và ba chiêu Kiếm · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Xong.** Đã giao [Claude kiểm](388-kiem-sau-duyet-v4.md).

Chủ dự án đã duyệt cả mười mục của [bản 386](386-moi-duyet-v4.md), nên bốn việc dưới đây được mở. Tệp nào được duyệt ghi trong [duyet.md](../../duyet.md). Duyệt này **chưa cho phát hành vào game**.

Bộ V4 đang dùng chính là các thư mục đã duyệt, để nguyên tại chỗ. Không chép đè lên hình V3 trong `assets/imagegen/characters/`, `chieu/`, `quai/`.

Việc 2 và 3 là cách vẽ mới, phiên chính tự làm. Việc 4: phiên chính làm xong Lưu Vân Thứ và tự xem đạt rồi mới chia hai chiêu kia cho `ve_hinh`. Mỗi lỗi vẽ lại tối đa hai lượt. Bị ngắt giữa chừng thì giao phần đã xong, đừng chờ đủ cả bốn.

## 1. Mũi tên Cung · [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), làm trước

Khung 10 và 11 vẽ tên bằng nét thẳng phẳng, đuôi đỏ, khác hẳn mũi tên vàng ở khung 12. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-4/cung-90.png). **Chỉ dùng script.** Lưu đúng hai tệp `frame-10.png`, `frame-11.png` vào `assets/imagegen/sheets/characters/ban-thu/b7-cung-5/`, thêm ảnh so và GIF để kiểm.

Sửa trong bản chép của [`ghep.py`](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-4/ghep.py), nhánh `if i!=12`: bỏ các nét `line` và `polygon`, dùng lại hình `30-tuyet-ky-16/cung/ten.png` của khung 12. Vẽ ở cỡ gấp bốn rồi thu nhỏ để hết răng cưa. Thêm viền sẫm mảnh quanh hình tên để không chìm vào tuyết.

- [ ] Khung 10, 11, 12 xếp cạnh nhau: cùng một mũi tên, cùng độ dài, cùng màu. Đuôi tên nằm trong ngón tay kéo dây.
- [ ] Ở 90 px vẫn thấy mũi tên trên nền tuyết và nền đá, cả hai hướng.
- [ ] Ngoài mũi tên, hai khung giống `b7-cung-4` từng điểm ảnh.

Xong việc này thì Claude mới đưa cả bộ đã duyệt lên repo.

## 2. Rồng cưỡi, mẫu · [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63)

Theo [mục K](../../2026-12-30/do-hoa-con-thieu.md#k-tọa-kỵ-mẫu-rồng-63) và phần “Rồng: duỗi dài và uốn lượn” trong issue. Khác issue: **tám dáng bay**, người cưỡi là nam B7. Lượt này chỉ làm bay và người ngồi, chưa làm đứng yên, chưa làm ba con kia. Lưu ở `assets/imagegen/quai/ban-thu/toa-ky-rong-1/`.

1. Script vẽ tám hình que: đường sống lưng hình sin, mỗi dáng sóng lùi về đuôi 1/8 bước, biên độ nhỏ ở cổ và chỗ ngồi, lớn dần về đuôi. Đánh dấu đầu, chỗ ngồi, bốn chân, chót đuôi.
2. Vẽ **một** dáng chuẩn, xem đạt rồi mới vẽ bảy dáng kia, mỗi dáng một ảnh.
3. Vẽ nam B7 ngồi: một thân liền, không đầu. Đầu và tóc lấy từ `b7-nhan-vat-4/manh/`.
4. Ghép hai lớp trước và sau người, ghi chỗ ngồi vào `yen.csv`.

Ảnh kèm: 1 là hình que của dáng đó, 2 là [rồng đang dùng trong game](https://raw.githubusercontent.com/giathanh/van-hon-van-dao/main/src/client/quai/mount-dragon.png), 3 là `b7-nhan-vat-4/chuan.png`. Từ dáng thứ hai thì thay ảnh 3 bằng dáng chuẩn vừa vẽ.

```text
Image 1 = the exact spine curve, head, seat, four legs and tail tip to follow. Image 2 = creature identity and colors ONLY: indigo-violet scales, pale segmented belly, silver-white mane, bronze antlers, golden eyes, thin gold cracks on the scales. Do NOT copy its coiled front-facing pose, clouds or lightning. Image 3 = line weight, shading and finish reference only.
Draw ONE complete Chinese dragon flying toward SCREEN RIGHT, seen from the side in a slight three-quarter view. The body is stretched out long and horizontal, not coiled, head at the right, thin tail tip at the left, following the S-wave of image 1. The neck and the saddle area behind the shoulders stay almost level and free of mane so that a rider can sit there. Mane, whiskers and tail hair stream back to the left. Exactly four legs folded backward, claws relaxed.
Clean dark indigo outline #292536, clear vivid color shapes, two or three soft shading steps, warm light from upper left. Not pixel art, not a 3D render.
Fully transparent background, nothing cropped, wide margin. No rider, saddle, clouds, lightning, glow, ground, shadow or text.
```

Prompt thân người ngồi, ảnh 1 là `b7-nhan-vat-4/dung.png`, ảnh 2 là dáng rồng chuẩn:

```text
Image 1 = the exact costume, body size, colors, line and shading to keep. Image 2 = the dragon he rides, for angle and scale only: do not draw it.
Draw ONE headless body of this young man riding, three-quarter view facing SCREEN RIGHT: hips seated, torso leaning slightly forward, near thigh and knee gripping the side with the boot pointing down and forward, near hand closed as if holding a lock of mane in front of the belly, far hand resting on the thigh. Robe panels fall on both sides of the seat and stream back to the left.
Neck ends cleanly at the collar. Transparent background. No head, hair, dragon, saddle, ground, shadow or text.
```

- [ ] Từ mõm tới chót đuôi dài ít nhất ba lần chiều cao người. Tám dáng cùng cỡ đầu, lệch tối đa 5%, đủ bốn chân.
- [ ] Đỉnh sóng lùi đều về đuôi, dáng 7 nối liền về dáng 0. Chỗ ngồi nhấp nhô tối đa 4% chiều cao người.
- [ ] Người ngồi đúng lưng: hông lệch chỗ ngồi tối đa 2 px, chân gần nằm trước thân rồng, chân xa khuất sau.
- [ ] GIF có người cưỡi, tốc độ thật và ¼, hai hướng, trên nền tuyết và nền đá, người cao 90 px.

## 3. Nữ cầm Kiếm, mẫu · [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Chỉ làm **một hệ Kiếm**, đạt rồi mới làm bảy hệ kia. Lưu ở `assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-1/`. Đầu, tóc và cách ghép lấy từ `b7-nu-9/`. Kiếm và cỡ kiếm lấy đúng món nam đang cầm trong `b7-nhan-vat-4/`.

| Dáng | Thân | Cách làm |
|---|---:|---|
| Đứng thở, năm nhịp | 1 | **Vẽ một thân** cầm kiếm, năm nhịp dùng script đổi chiều cao thân đó, như `b7-a2-4/ghep.py`. Đừng vẽ thân riêng cho từng nhịp, chân sẽ trượt |
| Vận công | 1 | Theo ô `kiem phai` trong [`van-cong.png`](../../../assets/imagegen/mau/README.md#ra-đòn-và-vận-công) |
| Chạy | 6 | Sửa từ `b7-nu-9/manh/chay-0` đến `-5`: chỉ đổi bàn tay gần thành nắm kiếm, giữ váy và chân. Kiếm giữ một thế ổn định, không vung |
| Đòn chém | 5 | Dáng theo `b7-nhan-vat-4/manh/chem-0` đến `-4`, nhịp theo `b7-nhip-1/khung-kiem.csv` |

Mỗi thân một ảnh. Ảnh 1 là `b7-nu-9/manh/than.png`, riêng sáu thân chạy thì ảnh 1 là chính thân chạy đó. Ảnh 2 là dáng cần theo.

```text
Image 1 = the exact dress, body size, colors, line and shading to keep: long layered peach robe, embroidered outer panels, full pink underskirt reaching the top of the boots, wide sleeves, coral sash bow with the jade flower, white boots. Image 2 = the pose to follow: arms, legs and lean only. Do NOT copy the man's robe, shoulders or trousers.
Draw ONE headless body of this young woman, three-quarter view facing SCREEN RIGHT, collar to soles. The sword hand (near hand) is a closed fist around an invisible round handle, fingers wrapped, back of the hand toward the viewer. Slender feminine shoulders, wrists and hands. The skirt is as LONG and full as in image 1; knees and thighs stay covered by fabric in every pose, also in the wide striking stance.
Exactly two arms and two boots. Transparent background. No head, hair, weapon, ground, shadow or text.
```

- [ ] Mười ba thân xếp cạnh nhau: cùng một người, cùng váy, cùng độ dài váy, không khung nào lộ gối.
- [ ] Hai ủng lệch tối đa 3 px ở cả năm nhịp thở.
- [ ] Kiếm dài như nhau ở mọi khung, cán đi xuyên lòng tay. Khung chém vươn xa nhất.
- [ ] Đứng cạnh nam cầm Kiếm: cùng cỡ đầu, dáng nữ tính riêng, tô đen vẫn phân biệt được.
- [ ] GIF thở, chạy, chém ở tốc độ thật và ¼, hai hướng, trên nền map.

## 4. Ba chiêu Kiếm kiểu VFX III · [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Phần đầu của đợt 2. Lưu ở `assets/imagegen/hieu-ung/ban-thu/31-chieu-kiem-1/<chiêu>/`: `art.png`, `prompt.txt`, script, GIF. Đây là chiêu thường: **nhỏ và ngắn hơn tuyệt kỹ rõ rệt**, tổng 0,8–1,0 giây, cao tối đa 40% màn hình, không tối cảnh, không đen trắng. Không thủy mặc, không đốm sao trắng.

| Chiêu | Tám khung cũ trong `assets/imagegen/chieu/` | Phải giữ |
|---|---|---|
| Lưu Vân Thứ, làm trước | `luu-van-thu-*.webp` | Kiếm khí đâm thẳng về trước, **ba** luồng nối nhau, luồng đầu lớn nhất, đuôi cuộn như mây |
| Tật Phong Hoàn | `tat-phong-hoan-*.webp` | Vòng gió nghiêng quanh người, **rỗng ở giữa** để thấy người |
| Thanh Phong Bất Tuyệt | `thanh-phong-bat-tuyet-*.webp` | Đúng **năm** kiếm nhỏ bay lượn hai bên người, mỗi kiếm một vệt gió cong |

Ảnh kèm: 1 là tám khung cũ, 2 là [sáu chiêu đã duyệt](../../../assets/imagegen/hieu-ung/ban-thu/moi-duyet-30/sau-chieu.jpg), 3 là `30-vfx-tang-3/gio/art.png`. Dùng [prompt chung của bản 330](../../2026-12-30/lich-su/330-vfx-iii-tuyet-ky.md#prompt), thêm phần riêng:

- **Lưu Vân Thứ:** `Exactly three sword-energy thrusts in one straight horizontal line flying to the RIGHT, the front one largest and shaped like a slim jian blade tip, the two behind smaller. Each one trails a curling cloud-like ribbon of cobalt wind to the left. Fast, narrow and pointed, no dragon.`
- **Tật Phong Hoàn:** `One tilted elliptical ring of rushing cobalt wind seen from 55 degrees above, made of overlapping tapered blade-like gusts all turning clockwise, thicker at the front, thinner at the back. The centre stays completely empty for the character. No swords, no circle drawn on the ground.`
- **Thanh Phong Bất Tuyệt:** `Exactly five separate small spirit jian swords with visible guards, two on the left and three on the right of an empty centre, at different heights, each leaving one curved cyan wind trail. No two swords touching.`

- [ ] Mỗi chiêu có lớp sau người, chiêu chính và lớp trước người. Thấy rõ tụ, phóng, chạm, tan.
- [ ] Đúng ba luồng, một vòng, năm kiếm. Che tên và tô đen vẫn phân biệt được ba chiêu.
- [ ] Vệt chiêu bắt đầu đúng khung tay vung của nam cầm Kiếm. Mục tiêu không hóa trắng, vòng đỏ của boss vẫn thấy.
- [ ] GIF màn ngang và dọc, tốc độ thật và ¼, hai hướng.

## Xong thì

Giao Claude kiểm, kèm prompt đã dùng, ghi rõ phần nào chưa xem được. Claude chưa kiểm: mọi hình trong game, độ lệch thân 3%, thay đồ. [Các việc kiểm tồn](384-sua-v4-lan-3.md#claude-chưa-kiểm) vẫn giữ.

Chưa làm trong lượt này, xem [bảng việc](../../README.md#việc-và-trạng-thái): ảnh phác áo và cánh, bảy hệ còn lại của nữ, 26 chiêu còn lại, các nhân vật story khác, đạo cụ rời của ba làng.

## Không được ghi đè

Mọi tệp trong [duyet.md](../../duyet.md), các thư mục nguồn ghi ở cuối [bản 386](386-moi-duyet-v4.md#ghi-cho-agent), [các bản được bảo vệ](384-sua-v4-lan-3.md#không-được-ghi-đè) và bộ V3. Không sửa `duyet.md` và `.gitignore`, không commit, không `ship`.
