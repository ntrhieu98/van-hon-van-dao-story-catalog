# Sửa Trượng và hai chiêu cũ, vẽ năm chiêu Quyền · 27/12/2026 lúc 09 giờ 28

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Làm việc 1, rồi việc 2 và 3. Hết hạn mức giữa chừng thì giao Claude phần đã xong và ghi rõ phần còn lại. Tên thư mục hình tính từ `assets/imagegen/hieu-ung/ban-thu/`, chỉ có trên máy.

## Claude đã kiểm

- **Đạt, giữ nguyên:** `cuong-lang-dot-2`, `ban-nguyet-2`, `phong-hoi-3`, `huyet-nham-luyen-the-2`, `lac-diep-1`. Khung 4 của `luu-van-thu-6` có 5 điểm xám, mắt không thấy, nên cũng đạt.
- **Chưa đạt:** `sa-bao-tram-2`, `thanh-phong-bat-tuyet-3`, `xuyen-huyet-1`, `hoi-xuan-lien-cham-1`, `bach-mach-quy-nguyen-1` sửa bằng script ở việc 1. `thanh-vu-1` vẽ lại ở việc 2.
- Kiểm trên ảnh tĩnh phóng 2–3 lần, nền tuyết và nền đêm. Chưa xem GIF chạy liên tục, chưa thử trong game.

## Việc 1: năm chiêu sửa bằng script

**Lỗi chung của Trượng:** ImageGen tự vẽ sao và châm màu trắng. Tách nền xong, rìa của chúng thành gai xám nâu trên tuyết. Số đo không bắt được vì các điểm này đục. Claude đã thêm hàm `tint(picture, hue)` vào [`tach-nen.py`](../tach-nen.py): chạy trước `cut()`, nó đổi điểm xám sang màu hệ và giữ lõi trắng. Băng của Trượng dùng `(.35, .8, .9)`, băng của Kiếm dùng `(.3, .62, 1.)`.

Đã thử trên bốn chiêu bằng `tach-lai-mau.py` trong `ban-thu`. Mỗi cặp hàng là bản cũ ở trên, bản mới ở dưới, chưa thêm sao: [Trượng](../../../assets/imagegen/hieu-ung/ban-thu/truong-tach-lai-mau.png) · [Thanh Phong](../../../assets/imagegen/hieu-ung/ban-thu/thanh-phong-tach-lai-mau.png). Dùng lại hàm `cells()` trong đó, rồi thêm sao ở cỡ thật như trước.

| Lưu vào | Lỗi và cách sửa |
|---|---|
| `xuyen-huyet-2` | Khung 3, 5, 6, 7: sao cũ thành gai xám nâu. Tách lại từ `gen-luot-1.png` với `tint()`. Khung 6–7 vẫn dùng `ve-khung-tan.png`, xóa hẳn sao trắng cũ ở hai khung này. |
| `hoi-xuan-lien-cham-2` | Sao cũ và châm bị xám. Tách lại với `tint()`, giữ tỉ lệ của bản 1. Khung 6–7: xóa các vệt cong mờ, chỉ giữ hạt sương. Khung 3–5: chỉ sáng dày thêm khoảng 1 px và viền cùng màu đậm hơn, để thấy rõ trên tuyết. |
| `bach-mach-quy-nguyen-2` | Bản 1 bóp méo hình để nới lòng giữa, nên rễ bị xén theo một đường elip cứng và châm chìm trên tuyết. Bỏ bước bóp méo. Tách lại từ `gen.png` với `tint()`, rồi cho gốc rễ mờ dần vào lòng bầu dục 25% × 40%, đúng như `cells(..., hole=True)`. Đặt sao mới tránh hoa và châm. |
| `thanh-phong-bat-tuyet-4` | Bản 3 hết kiếm xám nhưng gió bị nhòe, lệch chất với mảnh sắc ở khung 6–7. Tách lại gió từ `gen.png` của bản 1 với `tint()`, không làm mờ. Đặt lại năm kiếm xanh và sao của bản 3 lên trên. Thân kiếm cũ còn lộ thì đổi sang đúng màu sợi gió bên cạnh, không làm nhòe. |
| `sa-bao-tram-3` | Khung 2 và 5, sao của lưỡi đao dưới: còn mảng mờ hình elip màu ô-liu và một vệt vàng rời bên phải, [xem ảnh, nửa trái là bản 2](../../../assets/imagegen/hieu-ung/ban-thu/sa-bao-khung-2-loi.png). Trả vùng elip đó về cát đỏ của bản 1, chỉ đổi màu gai của sao. Sáu khung kia giữ nguyên. |

## Việc 2: vẽ lại Thanh Vụ

`thanh-vu-1` đọc thành ba ngọn sóng biển, không phải sương độc. Đáy bị xén thành một đường thẳng, và khung 5 chỉ thấp xuống chứ không cào: [xem ảnh](../../../assets/imagegen/hieu-ung/ban-thu/thanh-vu-loi.png). Vẽ một mẫu, tự xem trên tuyết và nền đêm, rồi mới sang việc 3. Lưu vào `thanh-vu-2`, 192 px, 600 ms.

- `Effect`: `a low creeping bank of pale jade poison mist, painted as separate flat layered cloud scrolls in the traditional xianxia style, with gaps between them where the ground shows through. Three long thin hooked talons, like the claws of a beast, are shaped out of the mist: each is one slender tapering curve ending in a sharp point, clearly longer than it is thick. Everything stays in the lower 45% of the cell. Cell 1: two small wisps at the centre. Cell 2: cloud scrolls spread to 40% of the cell width. Cell 3: 60% wide, three talon tips begin to lift. Cell 4: 75% wide, three talons stand tall and spread apart like an open claw. Cell 5: the talons hook over and swing to the right. Cell 6: the talons rake down to the ground, leaving three parallel slash trails in the mist. Cell 7: the scrolls break into round dew beads and short curled scraps. Cell 8: five or six dew beads. The lower edge is uneven, made of rounded scroll ends. No water, no waves, no foam, no splash, no continuous flat base line, no lotus, no plus sign, no skull, no hand`
- `Direction`: `outward along the ground, then a rake from upper left to lower right`
- `Sparkle`: `translucent jade dew drops, each with one tiny highlight in pale jade`

## Việc 3: năm chiêu Quyền

Mỗi chiêu một `ve_hinh`, tối đa ba agent cùng lúc. Theo [quy cách và prompt mẫu đã sửa](../hieu-ung-chieu.md): prompt không xin sao trắng nữa. Hệ hỏa, hai màu đỏ cam và vàng nhạt. Môn phái dùng thuẫn và đá, nên hình nặng, góc cạnh, bám đất.

- `Sparkle`: `warm translucent amber stone with thin veins of molten gold; facets catch light one after another in pale gold`. Khi tan: `the amber cracks and the gold veins go dark from the outside in`.
- Phải khác Huyết Nham của Đao: Quyền là đá hổ phách màu mật ong, trong và ấm. Huyết Nham là đá đen đỏ.
- Q, W, E là đá đặc: xin nền trong suốt như `huyet-nham-luyen-the-1`, **không** dùng `cut()`. Thường và R là thuẫn khí phát sáng: nền đen, `tint()` với `(1., .62, .2)`, rồi `cut()`.

| Chiêu | Lưu vào | Cỡ, thời lượng | Điền vào `Effect` | `Direction` |
|---|---|---|---|---|
| Thường · Sơn Hoành | `son-hoanh-1` | 128 px, 400 ms | `one curved shield of amber energy whose upper edge is the silhouette of a mountain ridge with exactly three peaks, sweeping sideways like a shield bash. Cell 2: a narrow sliver at 25% of the cell width; cell 3: half of the shield, leading edge at 50%; cell 4: the full shield at 65%; cell 5: leading edge at 80%, facets lit; cell 6: the shield cracks along its gold veins. One shield, three peaks` | `left to right` |
| Q · Nham Tiết | `nham-tiet-1` | 192 px, 600 ms | `a row of exactly five amber rock spikes bursting out of the ground one after another from left to right, each taller than the one before, all leaning slightly right. Cell 1: a crack runs along the ground; cell 2: one spike; cell 3: two; cell 4: four; cell 5: all five at full height; cell 6: all five, split by glowing gold cracks. Everything stays in the lower 60% of the cell` | `left to right along the ground` |
| W · Sơn Băng | `son-bang-1` | 192 px, 600 ms | `one tall amber cliff face that topples over and becomes a rolling wave of boulders. Cell 2: the cliff stands upright at the left, 55% of the cell high; cell 3: it leans 30 degrees to the right, cracked; cell 4: it leans 60 degrees and breaks into big slabs; cell 5: the slabs hit the ground and pile into a wave of rock, crest at 60% of the width; cell 6: the wave spreads low to 85%, with flying chips. No fist, no hand` | `falling from left to right` |
| E · Định Căn | `dinh-can-1` | 192 px, 600 ms | `six thick roots of golden amber stone growing out from the feet of an unseen standing person and driving into the ground to both sides, with a faint mountain shown only as one thin outline stroke behind. Cell 2: root tips appear; cell 3: roots reach half length; cell 4: full length, the outline is half drawn; cells 5 and 6: the roots are clamped into cracked ground, the outline is complete and gold light runs along the roots from outside to the centre. The roots stay in the lower 35% of the cell; the space above them stays empty for the person. No tree, no leaves` | `outward and down into the ground` |
| R · Thất Thủ Quy Nhất | `that-thu-quy-nhat-1` | 256 px, 1000 ms | `exactly seven tall amber energy shields that appear one after another in a wide ring, lock edge to edge into one single heptagonal wall, then burst outward. Cell 1: two shields; cell 2: four; cell 3: all seven, apart from each other; cell 4: they slide inward and overlap; cell 5: one closed seven-sided wall with gold light along every seam; cell 6: the wall is thrown outward as seven large pieces. Keep an empty oval, 25% of the cell wide and 40% high, in the middle of every cell. No hands, no writing, no magic circle` | `inward, then outward` |

- Dán `huyet-nguyet-duong-khong-2/gen.png` để lấy độ hoàn thiện của nét, không chép bố cục.
- Mọi hình chính cách mép ô ít nhất 8%. Mặt đất của Q, W, E cùng một hàng trong cả tám khung, mép đáy không bị xén thẳng.
- Khung 6–7 là các mảnh đá rời có góc cạnh, không phải hình cũ mờ đi.
- Sao thêm bằng script không đè lên hình chính đang cần đếm, và không để hai sao chồng nhau.

## Đạt khi

- [ ] Phóng 3 lần trên tuyết: không còn gai xám, quầng tối hay mảng elip. Đếm thêm cả điểm đục: alpha trên 200, chênh RGB dưới 25 và kênh sáng nhất dưới 200 phải dưới 5 điểm mỗi khung ở năm chiêu Trượng và Thanh Phong. Không áp số này cho đá của Quyền.
- [ ] Thanh Vụ che tên vẫn thấy là sương và móng vuốt, không ai nhầm với sóng nước.
- [ ] Bách Mạch, Hồi Xuân, Định Căn, Thất Thủ phủ lên nhân vật 80 px vẫn rõ mặt và thân.
- [ ] Quyền đúng một thuẫn ba đỉnh, năm gai, một vách đá, sáu rễ, bảy thuẫn. Che tên vẫn đoán được chiêu.
- [ ] Khung 1–5 khác nhau rõ, vùng trắng dưới 15%, không cắt mép.
- [ ] Mỗi thư mục có tám WebP, `gen.png` hoặc ghi rõ nguồn, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png`, `tuyet-dem-3x.png` và `kiem-tra.txt`.
- [ ] Dựng lại bảng năm chiêu và atlas 2048×1024 cho Kiếm, Đao, Trượng. Thêm bảng và atlas cho Quyền, và một ảnh W, E, R của Quyền phủ lên nhân vật.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit.

## Giữ nguyên

- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- Trượng và Quyền đạt thì tới Cung, Quạt, Thương, Bút. Chủ dự án duyệt chung khi vẽ xong.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ánh hồng tím mảnh ở bốn nhân vật.
- Claude giữ đề xuất issue game [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), chờ lệnh đăng.
- Các bản thử từ 02 giờ 36 chưa sao lưu.
