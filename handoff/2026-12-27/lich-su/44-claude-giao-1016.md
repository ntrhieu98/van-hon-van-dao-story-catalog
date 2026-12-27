# Sửa sáu chiêu bằng script và vẽ năm chiêu Thương · 27/12/2026 lúc 10 giờ 16

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Làm việc 1 rồi việc 2. Hết hạn mức giữa chừng thì giao Claude phần đã xong và ghi rõ phần còn lại. Tên thư mục hình tính từ `assets/imagegen/hieu-ung/ban-thu/`, chỉ có trên máy. Đếm khung từ 0.

## Claude đã kiểm 10 bản thử

- **Đạt, giữ nguyên:** `that-thu-quy-nhat-3`, `xuyen-van-than-tien-2`, `phong-hanh-thuat-2`, `loan-huyen-1`. Tổng cộng 24 trên 40 chiêu.
- **Chưa đạt:** `van-tien-te-phat-2`, `dinh-can-3`, `doan-huyen-1`, `khap-huyet-dieu-1`, `luu-thuy-1`, `vong-nguyet-1`. Hình gốc của cả sáu đều dùng được, lỗi nằm ở bước xử lý. Không vẽ lại.
- **Định Căn:** nhìn ra rễ, không còn giống nhện. Con số sáu rễ là yêu cầu của Claude, không phải của chủ dự án, nên Claude bỏ yêu cầu này: bốn rễ lớn là đủ. Không cần hỏi chủ dự án riêng, họ sẽ xem khi duyệt chung.
- Kiểm trên ảnh tĩnh, nền tuyết và nền đêm. Chưa xem GIF chạy liên tục, chưa thử trong game.
- Chấp nhận các vết nhỏ: Xuyên Vân khung 0 có vài cụm mây nhạt, mặt trong tối của thuẫn Thất Thủ khung 3 giống hình gốc.

## Việc 1: sáu chiêu sửa bằng script

Bốn chiêu đầu Claude đã thử xong cách sửa: [ảnh kết quả](../../../assets/imagegen/hieu-ung/ban-thu/thu-sua-43.png), script `thu-sua-43.py`, chạy từ gốc repo bằng `uv run`. Mỗi hàng một chiêu: Khấp Huyết, Lưu Thủy, Vọng Nguyệt, Định Căn. Ảnh thử chưa có sao. Lấy các hàm này xuất tám khung, thêm sao sau cùng.

| Lưu vào | Lỗi của bản cũ | Cách sửa |
|---|---|---|
| `khap-huyet-dieu-2` | Giọt lệ và tia nước đỏ bị viền xanh, sợi đỏ mờ gần mất, khung 7 gần hết đỏ. | `khap()`: nâng sáng phần đỏ trước khi tách, viền đỏ sẫm quanh phần đỏ. Dời cả hình xuống 8 px để vòng nằm ngang ngực thay vì ngang mặt. |
| `luu-thuy-2` | Co kéo theo hàng làm dải nước bị cắt đứng ở giữa và hạt châu bẹp thành nửa bầu dục. | `luu()`: bỏ phần co kéo, chỉ xóa nét bầu dục. Dải nước vốn đi ngang đầu gối, không che mặt. Khung 4 có đủ tám hạt. Khung 5 giữ năm hạt của hình gốc, không chép thêm hạt. |
| `vong-nguyet-2` | Co kéo làm vệt hai bên gãy góc như khung cửa. Mặt nước thủng, khung 6–7 mất hẳn nước. | `vong()`: thu nhỏ đều cả vầng trăng rồi nâng lên, dời mặt nước xuống dưới chân, tô đặc mặt nước. Khung 6–7 giữ các cung nước vỡ. Còn phải làm: năm cung nước ở khung 6 còn giống tấm ván, cho hai đầu nhọn và dài ngắn khác nhau. |
| `dinh-can-4` | Vòng đá nằm ngang đùi nhân vật nên rễ giống chân bàn. | `can()`: hạ riêng phần rễ 18 px, vòng đá ôm bàn chân, núi giữ nguyên. Còn phải làm: bỏ quầng nâu mờ quanh rễ ở khung 2–6, và sao nằm ngoài rễ ở khung 4 phải nằm trên rễ. |
| `doan-huyen-2` | Khung 0: nửa phải của dây nhạt gần mất trên tuyết, hai bên lệch 1 px. Khung 1: khói quanh dây thành cục xanh đặc. | Khung 0–1: vẽ lại lõi dây sáng dày 2 px trên cùng một hàng từ chốt trái tới chốt phải, viền xanh đậm 1 px hai bên. Khung 1: không viền phần khói, chỉ giữ vài nét mảnh như `gen.png`. Sáu khung kia giữ nguyên. |
| `van-tien-te-phat-3` | Khung 1: đuôi tên giữa vỡ vụn. Khung 2: tên đang cắm không có đuôi. Khung 5: đuôi hai tên ngoài cùng bên phải dính nhau. Đuôi xù như cây cọ vì khe giữa các sợi lông cũng bị viền tối. | Khung 1: thay tên giữa bằng bản chép tên bên trái. Khung 2: chép đuôi của tên cắm ở khung 3, xoay theo thân. Khung 5: không xoay hai tên ngoài cùng bên phải. Lấp khe hẹp trong đuôi bằng xanh vừa, chỉ viền tối ở mép ngoài. |

## Việc 2: năm chiêu Thương

Theo [quy cách và prompt mẫu](../hieu-ung-chieu.md). Hệ lôi: tím và trắng tím. Phá Quân Thương Tông đánh xông thẳng, nên hình chính là **mũi thương và sét**, luôn có hướng rõ ràng.

- Bốn chiêu nền đen: `tint()` với `(.68, .5, 1)`, rồi `cut()`. Viền tím than `(58, 22, 112)`. Thiết Bích Trận là vật đặc: xin **nền trong suốt**, không dùng `cut()`.
- `Sparkle`: `violet crystal glass with thin branching sparks of electricity running inside it, pale lilac highlights on the facets`. Khi tan: `sharp splinters of violet glass drift apart, neighbouring splinters still joined by short thin sparks, then the sparks go out one by one`.
- Màu thân: `mid to bright violet body, pale lilac core`.
- Thêm vào cuối mỗi prompt nền đen: `Every solid part is painted in mid to bright violet; only its thin outline is dark. No dim purple areas inside the shapes, because dark areas will be removed together with the black background. No pink, no blue.`
- Thêm vào cuối mỗi prompt: `Do not draw guide lines, ovals or frames for the empty area.` Lý do: Lưu Thủy bị vẽ luôn nét bầu dục.
- Nét sét dày ít nhất 2 px ở cỡ thật. Nền đêm của game cũng màu tím, nên lõi trắng tím phải liền mạch thì mới thấy hình.

| Chiêu | Lưu vào | Cỡ, thời lượng | Điền vào `Effect` | `Direction` |
|---|---|---|---|---|
| Thường · Phá Giáp Thứ | `pha-giap-thu-1` | 128 px, 400 ms | `exactly one straight spear thrust made of lightning glass, which punches through a plate of armour. The spear has a long narrow leaf-shaped head with a clear middle ridge and a short tassel of sparks behind it; the shaft is a thin straight bolt. Cell 1: sparks gather at the left; cell 2: the spear head at 35% of the cell width; cell 3: at 60%, the shaft behind it; cell 4: at 80%, a small curved violet armour plate appears in front of the tip; cell 5: the tip at 88% has pierced the plate, which breaks into five large pieces flying up and down; cell 6: the shaft splits into a zigzag, the pieces fly farther. The spear stays horizontal at mid height. One spear only. No hand, no star` | `left to right` |
| Q · Hồi Mã Thương | `hoi-ma-thuong-1` | 192 px, 600 ms | `one spear trail in the shape of a fish hook: it runs away to the right along the bottom, turns sharply upward and stabs back to the left at mid height. A flowing horse mane of lightning streams along the outside of the turn. Cell 1: a short streak at the lower left; cell 2: the streak runs right along the bottom to 80% of the cell width; cell 3: it bends upward at the right side, the first locks of the mane appear; cell 4: the hook is closed, the spear head points left at 65% of the width; cell 5: the spear head stabs left to 20% of the width, the mane is at its largest, seven long locks blown to the right; cell 6: the hook cracks from its lower end, the locks come loose. The spear head is the brightest thing. Only the mane is shown: no horse head, no eyes, no legs` | `to the right, around the turn, then back to the left` |
| W · Tuyết Lạc Liên Thứ | `tuyet-lac-lien-thu-1` | 192 px, 600 ms | `exactly five straight spear thrusts, one after another, among falling snowflakes. The five thrust marks are long thin tapering needles of violet lightning, all starting near the left and fanning slightly out to the right, at five different heights, with clear gaps between them. Cell 1: a few snowflakes, one spark at the left; cell 2: one thrust; cell 3: two thrusts, the first is already thinner; cell 4: four thrusts; cell 5: all five thrusts, the middle one longest and reaching 88% of the width, each tip bursts a snowflake; cell 6: the five needles break into sections that keep their direction. Six to eight large six-pointed snowflakes of pale lilac glass fall slowly from cell to cell. No thunder column, no magic circle, no star shower` | `left to right, the snow falls down` |
| E · Thiết Bích Trận | `thiet-bich-tran-1` | 192 px, 600 ms | `exactly three heavy shields of violet crystal and dark steel that slide together around an unseen standing person and lock. Two tall narrow shields stand at the far left and far right, turned three-quarters toward the viewer, 60% of the cell high. The third is low and wide and lies in front at ground level, 20% of the cell high. Each shield has a raised steel rim, one large rivet and a branching vein of lightning. Cell 1: three short sparks on the ground; cell 2: the three shields rise, half height, still apart; cell 3: full height, moving toward each other; cell 4: their edges meet at the lower left and lower right corners; cell 5: two thick clasps of lightning snap shut at these corners and light runs through all three shields; cell 6: the shields press closer by a few pixels, the clasps glow, the rims are bright; cell 7: the shields crack into large angular plates that stay near their places; cell 8: six small plates. The centre and the whole space above stay empty, so the head and body of the person are visible. Three shields only, not a ring of many plates. No emblem, no lion face, no text` | `inward, closing around the person` |
| R · Phá Quân Nhất Kích | `pha-quan-nhat-kich-1` | 256 px, 1000 ms | `one great spear that charges horizontally from left to right with a lightning dragon wound around its shaft. The spear is 60% of the cell long and flies in the upper third of the cell. The dragon has a long scaled body of violet glass, a flowing mane, two horns and an open mouth just behind the spear head; its body winds around the shaft exactly twice and its tail trails behind. Cell 1: a thin line of sparks at the left; cell 2: the spear head at 30% of the width, the dragon only an outline of lightning; cell 3: at 50%, the first coil of the body is solid; cell 4: at 70%, both coils solid, the mane streams back; cell 5: the spear head at 90%, the dragon opens its mouth around it, a wedge of torn air opens in front; cell 6: the dragon stretches out straight along the spear, scales fly off; cell 7: the body breaks into curved scale plates in a long row; cell 8: a few plates and short sparks. The lower half of the cell holds only thin sparks, so a person standing there stays visible. One dragon, one spear. No legs of the dragon in front of the shaft, no clouds, no fire, no human` | `left to right` |

Vẽ Phá Giáp Thứ trước, tự xem trên tuyết và nền đêm. Thấy rõ mũi thương và mảnh giáp ở cỡ thật rồi mới chia bốn chiêu còn lại, mỗi chiêu một `ve_hinh`, tối đa ba agent cùng lúc.

## Quy tắc chung

- **Không co kéo theo hàng hay cột.** Cần chừa chỗ cho nhân vật thì tách lớp, rồi thu nhỏ đều hoặc dời cả lớp. Lỗi này đã làm hỏng Lưu Thủy và Vọng Nguyệt.
- Viền tối cùng tông với phần nó bao quanh. Không viền các đốm nhỏ hơn 4 điểm ảnh, vì chúng thành dấu cộng xám trên tuyết.
- Ghép thử với nhân vật cao 80 px, bàn chân ở dưới tâm khung 40 px. Mọi ảnh ghép dùng chung mốc này.
- Hình chính cách mép ô ít nhất 8%. Mặt đất cùng một hàng trong cả tám khung. Cả tám khung từ một lượt vẽ.
- Khung 6–7 là mảnh rời sắc nét, không phải hình cũ mờ đi. Dọn mảnh thừa thì xóa trọn mảnh.
- Sao nằm trên thân hình chính, không lơ lửng, không che điểm va chạm, và cộng vào sau cùng.

## Đạt khi

- [ ] Phóng 3 lần trên tuyết: không mảnh rỗng ruột, vết cắt thẳng, viền lệch màu, sao xám hay phần bị xóa mờ.
- [ ] Khấp Huyết: bảy giọt đỏ nối liền vòng ở khung 3, khung 7 còn thấy đỏ.
- [ ] Vọng Nguyệt, Lưu Thủy, Định Căn, Thiết Bích Trận và Phá Quân phủ lên nhân vật vẫn rõ mặt và thân.
- [ ] Vạn Tiễn: mọi mũi tên đều có đuôi lông gọn, đếm được từng tên ở khung 4–5.
- [ ] Đúng số lượng: một thương, năm vệt đâm, ba khiên, một rồng quấn hai vòng.
- [ ] Đặt cạnh nhau, Thiết Bích Trận không giống Thất Thủ Quy Nhất, Phá Quân không giống Xuyên Vân Thần Tiễn, Phá Giáp Thứ không giống Linh Tiễn và Lưu Vân Thứ.
- [ ] Năm chiêu Thương thấy rõ trên nền đêm màu tím.
- [ ] Khung 1–5 khác nhau rõ, vùng trắng dưới 15%, không cắt mép.
- [ ] Mỗi thư mục có tám WebP, `gen.png` hoặc ghi rõ nguồn, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png`, `tuyet-dem-3x.png` và `kiem-tra.txt`.
- [ ] Dựng lại bảng năm chiêu, atlas 2048×1024 và ảnh W, E, R cho Quyền, Cung và Quạt. Thêm cho Thương.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit.

## Giữ nguyên

- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- Các chiêu đạt từ trước: `luu-van-thu-6`, `phong-hoi-3`, `tat-phong-hoan-2`, `thanh-phong-bat-tuyet-4`, `ban-nguyet-2`, `cuong-lang-dot-2`, `sa-bao-tram-4`, `huyet-nham-luyen-the-2`, `lac-diep-1`, `xuyen-huyet-3`, `thanh-vu-3`, `hoi-xuan-lien-cham-2`, `bach-mach-quy-nguyen-2`, `son-hoanh-2`, `nham-tiet-1`, `son-bang-2`, `linh-tien-1`, `truy-hon-tien-1`.
- Thương đạt thì tới Bút, bộ cuối. Chủ dự án duyệt chung khi vẽ xong.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ánh hồng tím mảnh ở bốn nhân vật.
- Claude giữ hai đề xuất issue game, chờ lệnh đăng: [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), và đặt Sơn Băng ở phía trước người đánh vì vách đá che người nếu đặt đúng tâm.
- Bản thử tới 10 giờ 10 đã sao lưu ở repo riêng tư, bản `drafts-2026-12-27-dot-3-chieu` và `drafts-2026-12-27-chieu-2`. Bản vẽ sau đó chưa sao lưu.
