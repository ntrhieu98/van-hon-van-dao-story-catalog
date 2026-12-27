# Xuất chín chiêu đã sửa và vẽ năm chiêu Bút · 27/12/2026 lúc 10 giờ 31

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Làm việc 1 rồi việc 2. Hết hạn mức giữa chừng thì giao Claude phần đã xong và ghi rõ phần còn lại. Tên thư mục hình tính từ `assets/imagegen/hieu-ung/ban-thu/`, chỉ có trên máy. Đếm khung từ 0.

## Claude đã kiểm 11 bản thử

- **Đạt, giữ nguyên:** `luu-thuy-2`, `hoi-ma-thuong-1`. Tổng cộng 26 trên 40 chiêu.
- **Hình gốc đạt, cần sửa bước xử lý:** chín chiêu ở việc 1. Không vẽ lại chiêu nào.
- **Phá Giáp Thứ:** hình gốc có ba mảnh giáp lớn và hai mảnh nhỏ, đọc ra giáp vỡ. Yêu cầu "năm mảnh lớn" là của Claude, nên Claude bỏ yêu cầu này. Tương tự với Tuyết Lạc khung 2 có thêm một tia ngắn.
- Kiểm trên ảnh tĩnh. Chưa xem GIF chạy liên tục, chưa thử trong game.
- Chấp nhận các vết nhỏ: hạt châu cuối của Lưu Thủy khung 4 mờ như hình gốc, tia nối mảnh vỡ của Hồi Mã khung 6 chỉ dày 1–2 px.

## Việc 1: xuất chín chiêu bằng script

Claude đã viết và xem thử cách sửa: [ảnh kết quả](../../../assets/imagegen/hieu-ung/ban-thu/thu-sua-45.png), script `thu-sua-45.py`, chạy từ gốc repo bằng `uv run`. Mỗi hàng một chiêu, đúng thứ tự bảng dưới. `FIXES[tên](i)` trả về khung thứ `i`. Xuất tám khung bằng `export()` như lần trước. Khung nào ghi "thêm sao" thì chạy `stars()` cho khung đó, các khung khác đã có sao sẵn, không thêm lần nữa.

| Lưu vào | Lỗi của bản cũ | Script đã sửa | Còn phải làm |
|---|---|---|---|
| `khap-huyet-dieu-3` | Cạnh sau của vòng cắt ngang mặt ở khung 4–5. | Dời cả hình xuống 10 px. | |
| `vong-nguyet-3` | Khung 6–7: mảnh nước là tấm ván đầu cụt. | Vẽ lại thành cung hai đầu nhọn, dài ngắn khác nhau. | Thêm sao cho cung nước lớn nhất khung 6. |
| `dinh-can-5` | Khung 3: đỉnh núi bị cắt phẳng, mất đỉnh giữa. | Dùng núi của khung 4 thu còn 82%. | |
| `doan-huyen-3` | Khung 1: các nét quanh dây thành hình thoi như khung dây thép. Khung 5–7: dải khói trái trên đứt vụn, nhạt như bị xóa. | Khung 1: dây rung cong lên và xuống. Khung 5 dùng dải khói của khung 4, khung 6–7 bỏ vệt mờ. | Thêm sao cho khung 1. |
| `van-tien-te-phat-4` | Đuôi tên xù như bông cải, vòng đất khung 5 có vết cắt chéo. | Tách nền lại từ `gen.png`: lấp khe lông ở cỡ gốc rồi mới thu nhỏ, viền chỉ ở mép ngoài. Khung 1 chép tên trái, khung 2 ghép đuôi. | Thêm sao cho cả tám khung. |
| `pha-giap-thu-2` | Khung 3–5: tấm giáp trơn, nhìn như lưỡi liềm. | Lấy lại hoa văn dập nổi từ `gen.png`, mép giáp sáng. | |
| `tuyet-lac-lien-thu-2` | Chỉ ba bông tuyết, bông trên bay ngược lên rồi nhảy chỗ. | Bảy bông rơi đều xuống, nằm sau các vệt đâm. | Khung nào mất sao thì thêm lại. |
| `pha-quan-nhat-kich-2` | Thân rồng luôn nằm trước cán, không thấy quấn. | Khung 3–4: cán thương đè lên đoạn thân đi xuống. | |
| `thiet-bich-tran-2` | Khung 7 còn sáu mảnh gần nguyên cỡ rồi biến mất đột ngột. | Thu mỗi mảnh còn 60% quanh tâm của nó. | |

Chép `gen.png`, `prompt.txt`, `nui.png` và `nui.txt` nếu có từ bản trước sang bản mới.

## Việc 2: năm chiêu Bút, bộ cuối

Theo [quy cách và prompt mẫu](../hieu-ung-chieu.md) và truyện [Thiên Cơ Lâu](../../../docs/story/factions/SEC-08-thien-co-lau.md). Hệ lôi. Khác Thương ở **chất liệu**: Thương là thủy tinh tím trong suốt, Bút là **nét mực lông đen tím rắc vàng lá**, đầu đậm đuôi khô.

- Mực là phần tối nên **cả năm chiêu xin nền trong suốt**, lấy câu cuối của `thiet-bich-tran-1/prompt.txt`. Không dùng `tint()` hay `cut()`: hai hàm này xóa phần tối.
- Mực đen chìm trên nền đêm, nên mọi nét mực phải có mép sáng tím nhạt dày 1–2 px ở cỡ thật, nằm **trong** hình. Không thêm viền tối bên ngoài.
- `Sparkle`: `glossy black-violet ink dusted with tiny grains of star dust and flakes of real gold leaf, the wet ink shows small lilac highlights`. Khi tan: `the gold leaf peels off the ink and drifts away flake by flake, the ink breaks into short dry brush strokes, then the star dust goes out grain by grain`.
- Màu thân: `deep violet-black ink body with a bright lilac inner edge and gold flecks`.
- Thêm vào cuối mỗi prompt: `Every ink stroke has a clear bright lilac edge, so it stays readable on a dark violet night background and on white snow. No soft glow, haze or smoke around the shapes: every edge is crisp. No pink, no blue. Do not draw guide lines, ovals or frames for the empty area. Wide 2:1 sheet with square cells.`

| Chiêu | Lưu vào | Cỡ, thời lượng | Điền vào `Effect` | `Direction` |
|---|---|---|---|---|
| Thường · Tinh La | `tinh-la-1` | 128 px, 400 ms | `a small star constellation written with a brush: exactly seven round gold beads joined by one bent ink stroke in the shape of a ladle, four beads form the bowl at the right and three beads form the handle at the left. Each bead is large, a solid gold disc with a lilac rim. Cell 1: one bead at the left and a drop of ink; cell 2: three beads, the ink stroke joins them; cell 3: five beads; cell 4: all seven beads, the ink line complete; cell 5: the whole ladle moves right by 10% of the cell, short ink tails trail behind each bead; cell 6: the beads strike, each one bursts a small ring of gold flakes, the line snaps between them; cell 7: seven separate short strokes; cell 8: a few gold flakes. The figure fills 80% of the width and 45% of the height. No brush, no hand, no star shapes with points` | `left to right` |
| Q · Thiên La Võng | `thien-la-vong-1` | 192 px, 600 ms | `one round casting net of silk threads that drops from above, spreads and is pulled tight at the ground. The net has about eight thick ink ropes running down from one knot, crossed by three curved ropes, with large open meshes; a gold weight hangs at the end of each rope. Cell 1: a tight ink knot near the top; cell 2: the net opens like a small bell; cell 3: it spreads to 60% of the width in mid air; cell 4: fully open, 84% of the width, the weights reach the ground; cell 5: the lower edge is drawn inward to 60%; cell 6: the net is tight like a closed bag, 35% of the width, the ropes glow lilac; cell 7: the ropes snap into curved pieces; cell 8: a few weights and threads. The meshes are empty and see-through. No spider, no web with a spiral, no magic circle` | `downward, then inward along the ground` |
| W · Tử Môn | `tu-mon-1` | 192 px, 600 ms | `one tall Chinese gate of black ink that stands on the ground and opens a little, violet ink spills out of the gap over the ground. The gate has two heavy door leaves with two gold ring handles, two posts and one curved tiled roof beam. Cell 1: two vertical ink strokes on the ground; cell 2: the posts and the roof beam are painted; cell 3: both closed doors are solid; cell 4: a narrow gap opens, a tongue of violet ink runs out; cell 5: the gap is one third of the width, the ink spreads flat on the ground to both sides in claw-shaped tongues, 84% of the cell wide; cell 6: the ink reaches its widest, three curved hooks rise from it; cell 7: the gate breaks into large ink planks, the pool splits; cell 8: two planks and gold flakes. The gate is 45% of the cell wide and stands in the upper two thirds. Inside the gap there is only plain dark violet: no face, no eyes, no skeleton, no characters on a sign` | `out of the gate, along the ground to both sides` |
| E · Hưu Môn | `huu-mon-1` | 192 px, 600 ms | `one open, light, welcoming gate frame painted with thin gold and lilac brush strokes around an unseen standing person, with a gentle rain of light inside it. The frame is only two slim posts at the far left and far right and one gently curved roof line at the top, no doors. Cell 1: two short gold strokes on the ground; cell 2: the posts grow to half height; cell 3: the posts are full, the roof line is drawn from both ends; cell 4: the roof line closes, the first drops fall from it; cell 5: about twelve long gold drops fall at different heights, left and right of the centre; cell 6: the drops touch the ground and open into small flat rings, the frame is brightest; cell 7: the frame loosens into separate brush strokes that drift upward; cell 8: a few gold flakes. The middle 40% of the width stays empty from top to bottom, so the face and body of the person are visible. Mostly gold and pale lilac, only thin ink accents. No plus sign, no lotus, no light pillar` | `gently downward` |
| R · Bát Môn Kim Tỏa | `bat-mon-kim-toa-1` | 256 px, 1000 ms | `exactly eight small ink gates standing in a wide flat ring, and golden chains that shoot from the gates and lock at one padlock in the middle of the ground. The ring is an ellipse seen from slightly above, 84% of the cell wide and 50% high: three gates at the back, one at the left, one at the right, three in front. Each gate is two posts and a curved roof beam of black-violet ink, about 14% of the cell high, with an empty opening. Cell 1: eight ink dots on the ellipse; cell 2: the back gates rise; cell 3: all eight gates stand; cell 4: a thick golden chain shoots from each gate, half way to the middle; cell 5: the eight chains meet low at the centre of the ground; cell 6: one gold padlock, 12% of the cell wide, snaps shut at the meeting point and the chains are tight; cell 7: the chains break into single links, the gates split; cell 8: a few links and gold flakes. The chains lie low, close to the ground, so a person standing in the centre stays visible above them. Eight gates, eight chains, one padlock. No symbols, no trigrams, no letters, no magic circle` | `inward to the centre` |

Vẽ Tinh La trước, tự xem trên tuyết và nền đêm. Nét mực thấy rõ trên **cả hai** nền ở cỡ thật rồi mới chia bốn chiêu còn lại, mỗi chiêu một `ve_hinh`, tối đa ba agent cùng lúc. Mực chìm trên nền đêm thì làm mép tím nhạt sáng hơn trong prompt, không thêm quầng sáng bằng script.

## Quy tắc chung

- **Không co kéo theo hàng hay cột.** Tách lớp, rồi thu nhỏ đều hoặc dời cả lớp.
- Không cắt ngang một hình bằng một hàng cố định: cách đó làm phẳng đỉnh núi Định Căn. Tách theo mảnh liền nhau.
- Khung 6–7 là mảnh rời sắc nét. Không giữ mảnh lớn ở khung 7 và không để vệt nhạt.
- Ghép thử với nhân vật cao 80 px, bàn chân ở dưới tâm khung 40 px.
- Hình chính cách mép ô ít nhất 8%. Mặt đất cùng một hàng trong cả tám khung. Cả tám khung từ một lượt vẽ.
- Sao nằm trên thân hình chính, cộng vào sau cùng.

## Đạt khi

- [ ] Phóng 3 lần trên tuyết: không mảnh rỗng ruột, vết cắt thẳng, viền lệch màu, sao xám hay phần bị xóa mờ.
- [ ] Chín chiêu việc 1 khớp ảnh `thu-sua-45.png`, cộng sao ở các khung ghi trong bảng.
- [ ] Vạn Tiễn: đếm được từng tên ở khung 4–5, đuôi hình lá gọn.
- [ ] Đúng số lượng: bảy hạt sao, một lưới, một cổng, một khung cổng mở, tám cổng, tám xích và một ổ khóa.
- [ ] Hưu Môn và Bát Môn phủ lên nhân vật vẫn rõ mặt và thân.
- [ ] Năm chiêu Bút thấy rõ trên nền đêm màu tím và trên tuyết ở cỡ thật.
- [ ] Đặt cạnh nhau: Tử Môn khác Thanh Vụ, Hưu Môn khác Thiết Bích Trận, Bát Môn khác Thập Tam Kiếm Ảnh, và cả bộ Bút khác bộ Thương.
- [ ] Khung 1–5 khác nhau rõ, vùng trắng dưới 15%, không cắt mép.
- [ ] Mỗi thư mục có tám WebP, `gen.png` hoặc ghi rõ nguồn, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png`, `tuyet-dem-3x.png` và `kiem-tra.txt`.
- [ ] Dựng lại bảng năm chiêu, atlas 2048×1024 và ảnh W, E, R cho Quyền, Cung, Quạt và Thương. Thêm cho Bút.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit.

## Giữ nguyên

- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- Các chiêu đạt từ trước: `luu-van-thu-6`, `phong-hoi-3`, `tat-phong-hoan-2`, `thanh-phong-bat-tuyet-4`, `ban-nguyet-2`, `cuong-lang-dot-2`, `sa-bao-tram-4`, `huyet-nham-luyen-the-2`, `lac-diep-1`, `xuyen-huyet-3`, `thanh-vu-3`, `hoi-xuan-lien-cham-2`, `bach-mach-quy-nguyen-2`, `son-hoanh-2`, `nham-tiet-1`, `son-bang-2`, `that-thu-quy-nhat-3`, `linh-tien-1`, `truy-hon-tien-1`, `phong-hanh-thuat-2`, `xuyen-van-than-tien-2`, `loan-huyen-1`.
- Bút đạt là đủ 40 chiêu. Khi đó Claude mời chủ dự án duyệt chung một lần.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ánh hồng tím mảnh ở bốn nhân vật.
- Claude giữ hai đề xuất issue game, chờ lệnh đăng: [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), và đặt Sơn Băng ở phía trước người đánh vì vách đá che người nếu đặt đúng tâm.
- Bản thử tới 10 giờ 10 đã sao lưu ở repo riêng tư, bản `drafts-2026-12-27-dot-3-chieu` và `drafts-2026-12-27-chieu-2`. Bản vẽ sau đó chưa sao lưu.
