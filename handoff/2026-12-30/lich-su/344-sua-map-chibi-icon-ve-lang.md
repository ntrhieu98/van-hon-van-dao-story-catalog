# Sửa map Cầu đá, chibi, icon, rồi vẽ làng Sương Khẩu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](343-kiem-cau-da-giay-chibi-icon.md).

| Phần | Kết quả |
|---|---|
| Nền map Cầu đá | **Hướng đúng.** Sông, đường, rừng đọc rõ ở 600 px, hợp nét với làng. Còn sáu chỗ phải sửa, xem [map](#map-cầu-đá-111) |
| Giày nữ | **Đạt.** Sáu khung cùng một đôi. Còn màu chân và viền tay áo, xem [nữ](#nữ-55) |
| 12 NPC | **Chín đạt.** Sửa nhỏ nông dân, ngư phủ, thương nhân. Thợ rèn đạt hình người, chỉ cái đe đang lơ lửng |
| Cốt Ma | **Đạt** |
| Mạnh Kình, Ách, Vệ Tuyết, Sa Hạt | **Chưa đạt**, xem [chibi](#chibi-106) |
| Icon | Thương, ba cánh mới **đạt**. Nền ô chưa đồng đều, một cặp cánh còn giống nhau, xem [icon](#icon-57) |

## Thứ tự

Làm **hết nhóm 1 và 2** trong lượt này rồi mới giao Claude. Phần sửa phần lớn là script; đừng để nó chặn làng thêm một lượt nữa.

| Nhóm | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | [Map Cầu đá](#map-cầu-đá-111) | Phiên chính | `assets/imagegen/hieu-ung/ban-thu/30-map-mau-3/` |
| 1 | [Nữ](#nữ-55): chỉ script | Phiên chính | `assets/imagegen/sheets/characters/ban-thu/b7-nu-5/` |
| 1 | [Chibi](#chibi-106) | Phiên chính, script trước | `assets/imagegen/sheets/characters/ban-thu/chibi-30-5/roi/` |
| 1 | [Icon](#icon-57) | Phiên chính | `assets/imagegen/hieu-ung/ban-thu/30-icon-3/` |
| 2 | [D: làng Sương Khẩu](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56) | Phiên chính | `assets/imagegen/hieu-ung/ban-thu/30-lang-net-1/suong-khau/` |
| 2 | Hình Trượng và Bút rời, phần đầu của [A2](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại) | Phiên chính | `assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-3/` |
| 3 | Thân sáu hệ của [A2](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), theo mẫu `b7-dao-2/` | `ve_hinh` | `b7-<hệ>-1/` |

Nhóm 3 còn sức thì làm, không thì giao Claude kiểm nhóm 1 và 2 trước.

## Map Cầu đá, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Giữ `tong.png`, chín ô `netN.png` và bố cục. **Không vẽ lại mặt đất.** Tọa độ dưới đây tính trên [`nen-trong.jpg`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/nen-trong.jpg) 3072 × 3072.

| Câu | Còn sai, ở đâu | Sửa |
|---|---|---|
| 7 | Chỗ nối giữa các ô có **đá bóng ma**: hai ô vẽ hai hòn đá khác nhau, trộn mờ thành đá trong suốt. Thấy rõ ở (150, 1170), (1120, 1120), (1490, 1170), (2000, 960), (2000, 1960), (2000, 2180) | `net.py` đang trộn mềm 144 px. Đổi sang đường cắt men theo chỗ hai ô giống nhau nhất (minimum error boundary cut), chỉ làm mềm 4–6 px quanh đường cắt. Còn hòn nào lưng chừng thì lấy trọn vùng đó từ một ô |
| 12 | Cầu nhòe hẳn so với mặt đất. `roi/moc0.png` chỉ 477 × 375, đang phóng lên hơn hai lần | Vẽ lại cầu ở cỡ lớn, prompt bên dưới |
| 7 | Hai vòng gần như cùng màu: tuyết bắc (202, 214, 240), tuyết nam (210, 218, 238). Nhìn một màn hình không biết đang ở vòng nào | Bắc sông (vòng 3): tuyết ngả lam lạnh, đất xám xanh, thêm tảng băng, ít bụi cỏ. Nam sông (vòng 2): tuyết trung tính, đất ngả xanh thông, thông dày hơn. Đổi màu bằng script, ranh giới nằm giữa sông. Tuyết hai bên lệch ít nhất 20 ở kênh đỏ |
| 8 | Quái đứng lồng vào tảng đá vẽ sẵn trên nền, rõ nhất ở (2745, 460) | Lập `da-nen.json` ghi tâm và bán kính mọi tảng đá trên nền rộng hơn 60 px, trừ hai bờ sông. Quái, cây, đồ rời và đường đi của nhân vật tránh các vùng này. Game cũng cần tệp này để chặn người đi xuyên đá |
| 6 | Gốc thông có đĩa tuyết màu kem, mép nhòe, nổi trên đất sẫm và lệch với tuyết lam của nền | Chỉnh đĩa tuyết theo màu tuyết nền. Cây đứng trên đất sẫm thì mờ dần đĩa, chỉ giữ tuyết sát gốc |
| 11 | GIF làm áo nhân vật ngả vàng, mất màu ngọc so với ảnh tĩnh | Xuất 640 × 360, bảng 256 màu riêng cho từng khung. Vẫn dưới 15 MB |

Prompt cầu, ảnh 1 là `30-map-mau-2/roi/moc0.png`, ảnh 2 là `30-map-mau-2/mau.png`:

```text
Image 1 = the exact bridge to keep: same shape, same viewing angle, same direction from lower left to upper right, same number of railing posts, carvings, arch and icicles. Image 2 = target sharpness, outline and brush detail.
Redraw this single stone bridge much larger and crisp: clean dark outlines, clear stone blocks, readable carvings, separate icicles, snow on the railing tops in cool blue-white matching image 2. Open walkway broad enough for six people side by side, no snow heap blocking either end.
Isolated game map prop, light from the upper left, fully transparent background, wide margin, nothing cropped. No river, ground plane, people or text.
```

- [ ] Cầu rộng ít nhất 1000 px thật, không phóng lên khi ghép. Cắt lại lan can gần thành `cau-truoc.png`.
- [ ] Không còn đá trong suốt trên `nen-trong.jpg`. Nộp sáu ô cắt 400 × 400 quanh sáu tọa độ trên.
- [ ] Cắt một màn hình bất kỳ ở mỗi bờ, che tên vẫn biết vòng nào.
- [ ] Xếp sáu người ngang mặt cầu, nộp một ảnh.
- [ ] Nộp lại toàn cảnh, 600 px, chín ảnh ba cỡ và GIF như lần trước.

## Nữ, [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Chỉ dùng script, lấy từ `b7-nu-4/`:

- Chân chớp màu mỗi nửa vòng chạy: khung 0–2 trắng (241, 216, 207), khung 3–5 hồng (239, 193, 186). Đưa khung 3–5 về màu **tất trắng** của khung 0–2, không đụng váy.
- Viền trên ống tay phải ở `chay-0` và `chay-2` không có nét viền, lộ răng cưa trắng trên nền tóc đen. Vẽ một nét `#292536` dày như `chay-1` theo mép đó. Lần trước chỉ làm mềm alpha nên không hết.
- [ ] Phóng 3 lần ống tay và chân của sáu khung. Kèm GIF hai hướng, tốc độ thật và ¼.

## Chibi, [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106)

Hình nào không có trong bảng thì chép nguyên từ `chibi-30-4/roi/`. Cả bộ: xóa điểm ảnh có alpha dưới 25, vì 3–8% diện tích đang có quầng rất mờ.

| Hình | Còn sai | Sửa |
|---|---|---|
| `suong-khau-107` Mạnh Kình | Cán thương dưới lệch khoảng 150 px so với đường kéo dài của đoạn trên, góc cũng khác. ImageGen sửa hai lần chưa được | **Đổi cách**, xem [thương](#thương-của-mạnh-kình) |
| `suong-khau-406` Ách | Hồ sơ ghi áo choàng đen, da xám như tro. Hình đang là áo nâu tím viền sáng vàng, da hồng. Trùng dưới da nhìn như mụn | Script: áo về than đen, giảm viền sáng vàng, da về xám tro. Vẽ các nốt ở cẳng tay thành ba đến bốn vệt dài sẫm chạy dọc tay |
| `suong-khau-503` Vệ Tuyết | Mặt quay trái. Hồ sơ ghi tóc đen, hình đang nâu | Script: lật gương cả hình, tóc và bím về đen |
| `quai-sa-hat` | Đủ chân và càng, nhưng nhìn chính diện và đối xứng, trong khi mọi hình khác quay chéo sang phải | Vẽ lại, prompt bên dưới |
| `npc-nong-dan` | Mặt quay trái | Script: lật gương |
| `npc-ngu-phu` | Con cá cầm tay có hai mắt nhìn thẳng, giống đầu lâu | Vẽ lại riêng con cá nhìn nghiêng, một mắt, một nắp mang, rồi ghép vào tay |
| `npc-thuong-nhan` | Tay giơ ngón cái thừa một đầu ngón ở mép phải nắm tay | Script: xóa đầu ngón thừa, nối lại nét viền |
| `npc-tho-ren` | Đe lơ lửng ngang ống chân | Đặt đe lên khúc gỗ thấp, đáy khúc gỗ ngang đế giày |

### Thương của Mạnh Kình

Tọa độ theo `suong-khau-107.png` 975 × 1300. Trục đoạn trên đi qua khoảng (935, 44) và (613, 347), kéo dài thì ra khỏi áo choàng ở khoảng (40, 890). Đoạn dưới đang nằm từ (234, 847) tới (73, 1075).

1. Xóa đoạn cán dưới, lấp bằng lông áo choàng. Chỗ này được dùng ImageGen một lần: `Remove the lower-left spear shaft and butt cap from this image and continue the fur cloak and trouser fabric behind it. Keep everything else pixel-identical.` Chỉ ghép lại đúng vùng cán cũ.
2. Vẽ cây thương thành **một lớp riêng, thẳng một đường**, đặt sau cả người. Mũi và dải vải giữ từ hình cũ, cán kéo bằng script. Nới khung hình sang trái để đuôi thương ló khỏi áo choàng 50–80 px.
3. Kẻ một đường thẳng từ mũi tới đuôi, nộp ảnh có đường kẻ đó. Lệch tối đa 4 px.

Đây là lần sửa thứ ba của lỗi này. Vẫn chưa đạt thì bỏ hẳn phần đuôi thương, để cây thương khuất sau áo choàng, rồi ghi rõ trong bản giao.

### Sa Hạt

Ảnh 1 là `chibi-30-1/roi/quai-sa-hat.png`, ảnh 2 là `chibi-30-4/roi/quai-sa-hat.png`:

```text
Image 1 = the pose and viewing angle to keep: giant sand scorpion in three-quarter view, body and head facing SCREEN RIGHT, tail curled over the back. Image 2 = colors, outline and finish reference only, do NOT copy its frontal symmetrical pose.
Draw one full-body scorpion monster for a 2D game with exactly two large pincers and exactly eight walking legs, four on the near side and four on the far side partly behind the body, every leg attached to the body and touching the ground. Glowing amber stinger.
Clean dark indigo outline #292536, clear vivid color shapes, two or three soft shading steps, warm light from upper left. Not pixel art, not a 3D render. Transparent background, wide margin. No ground, shadow, aura or text.
```

- [ ] Nộp `ca-nhom.png` 17 hình cạnh B7 ở 90 px, thêm một bản trên nền tối.
- [ ] Mỗi hình trong bảng có ảnh trước và sau cạnh nhau, phóng 2 lần.

## Icon, [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57)

- Lòng ô chia hai kiểu: 28 icon cũ có nền xanh chàm sáng ở giữa, 23 icon mới (09, 13, 17, 22 và mọi `them-*`) gần như đen `#04141a`. Đặt trong túi đồ trông như ô bị khóa. Dùng script đưa 23 icon đó về cùng kiểu nền chuyển sắc như 01 Kim quan. Nền cũ dính sẵn trong hình `them-*` là gần đen, nên hòa kiểu `lighten` là đủ.
- 19 Băng Liên và 20 Lôi Dực cùng là cánh lam xòe, ở 40 px khó phân biệt. Sửa Lôi Dực: gân cánh thành tia sét vàng trắng, lông xanh đậm hơn. Băng Liên giữ nguyên.
- [ ] Nộp `so-40.png` trên nền sáng và tối, thêm một hàng phủ hồi chiêu 60% cho sáu icon chiêu.

## Chủ dự án quyết

Hai câu này không chặn việc nào ở trên. Trả lời một câu là đủ, ví dụ: "Hướng này được, màn dọc làm theo A".

1. **Hướng của tám tuyệt kỹ:** [xem ảnh ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/tam-dinh.jpg) và [GIF Kiếm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/kiem-nhe.gif). Đồng ý thì Codex làm chuyển động cho bảy chiêu còn lại.
2. **Màn hình dọc của Kiếm, Quyền, Cung:** [so lần 4 và lần 5](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/so-doc-ba-chieu.jpg), [cả tám chiêu](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/tam-dinh-doc.jpg).
   - **A (đề xuất):** màn dọc chỉ giữ vật chính. Kiếm còn một kiếm lớn, Quyền còn cánh tay và nắm đấm, Cung quay về lần 4.
   - **B:** giữ nguyên lần 5.
   - **C:** bỏ bản dọc riêng của ba chiêu này, dùng ảnh ngang thu nhỏ.

Khi G1 được duyệt, Claude sẽ xin phép sửa hai tọa độ Giếng và Hang trong [issue game #388](https://github.com/giathanh/van-hon-van-dao/issues/388). Issue đó đang ghi vị trí cũ.

## Claude đã kiểm gì

- Map: toàn cảnh, 600 px, nền trống cạnh làng, chín ảnh ba cỡ, 12 khung qua cầu và 4 khung GIF. Sông, bờ đá, đường, lớp lan can gần đều đúng. Quái không còn đứng trên băng.
- Nữ: sáu khung phóng to, sáu khung GIF, hai hướng 90 px.
- Chibi: 17 hình phóng to cạnh hình cũ. Bốn nhóm NPC do subagent đo, phiên chính mở lại hết. Tỉ lệ 12 NPC đo được 3,04–3,46 đầu. **B7 đo cùng cách cũng chỉ khoảng 3,0** vì tóc phủ dày trên đỉnh sọ, nên nhóm này khớp mẫu đã duyệt, không phải vẽ lại vì tỉ lệ.
- Icon: 51 icon ở 40 px và 120 px.
- **Chưa kiểm:** GIF ở tốc độ thật vì chỉ xem từng khung, chạy trong game, câu 9 thay đồ, sáu người ngang cầu, icon phủ hồi chiêu.

## Không được ghi đè

`30-map-mau-1/`, `30-map-mau-2/`, `b7-nu-3/`, `b7-nu-4/`, `chibi-30-1/`, `chibi-30-4/`, `30-icon/`, `30-icon-2/`, `30-tuyet-ky-6/`, `30-map-rong/`, `30-bai-san-2/` và [danh sách bản 342](342-ve-nen-map-lan-2.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Việc nhớ khi làm chuyển động: mép chém Đao còn gợn, vệt mờ dưới chân boss; bóng Tuyết Lang cần xem lại trên map. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
