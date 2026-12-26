# Sửa hai dáng đi, vẽ nhóm 3 và chỉnh hai mẫu chiêu · 27/12/2026 lúc 03 giờ 28

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao lúc 03 giờ 18](20-codex-bon-dang-di-ba-chieu-0318.md). `thanhthuy2`, `uyennhi` và chiêu Huyết Nguyệt Đương Không đạt. **Tổng cộng bảy trên chín người đạt**: `namcung`, `tuyetvu`, `chudat`, `langhau`, `liumy`, `thanhthuy2`, `uyennhi`. Hai người còn lại chỉ cần chạy script. Chủ dự án chưa duyệt hình nào ở đây.

## Việc 1: hai dáng đi, không gọi ImageGen, [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17)

[Ảnh lỗi và bản thử màu](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-lan-0318-loi.png)

| Mã | Lỗi | Cách sửa | Lưu vào |
|---|---|---|---|
| `thacsen` | Trái, phải 0 và 2: dáng, vạt áo, khóa đai đã đúng, nhưng màu nhạt và ngả nâu, viền mờ hơn khung 1, 3 | Lấy bản 5, chạy [khop-mau.py](../khop-mau.py) cho trái 0 và 2 với hai khung mẫu trái 1, 3. Lật sang phải 0, 2 | `buoc-chan-6/` |
| `diepv` | Lên 2: tóc nâu đỏ, dải lụa ở đai thành sợi dài mảnh, bao kiếm xám trơn | Lấy lên 2 của `buoc-chan-3/`, vốn đúng tóc, áo và bao kiếm, chỉ thiếu dải lụa. Cắt dải lụa cùng tua của lên 1 theo đúng viền, đặt sau bao kiếm và trước vạt áo, đầu dải bắt đầu ở đai. Các khung khác giữ bản 5 | `buoc-chan-6/` |

`khop-mau.py` dùng một đường cong cho mỗi kênh màu, áp lên cả người. Đây là ngoại lệ mới cho quy tắc "một hệ số chung" lúc 03 giờ 12. Riêng dải lụa của `diepv` là ngoại lệ cho quy tắc không dán phụ kiện, vì dải có viền kín.

## Việc 2: vẽ bước chân nhóm 3, [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17)

Không cần chờ việc 1. Sheet nền là `anim-<mã>.png` trong `assets/imagegen/sheets/characters/nhan-vat/`. Lưu vào `ban-thu/13-nhan-vat/<mã>/buoc-chan-1/`. Bốn người độc lập nên chia cho `ve_hinh` theo [AGENTS.md](../../../AGENTS.md#chia-việc-cho-subagent).

| Mã | Khung vẽ lại | Lỗi ở sheet nền | Phải giữ |
|---|---|---|---|
| `thienco` | Trái 0, 2 | Hai khung cùng một chân bước trước | Tóc và râu trắng dài, mũ sen bạc có trâm ngang, áo trắng viền lông đen, đai đen có một đuôi, một ngọc bội vàng nhạt, ủng đen. Không vũ khí |
| `donthien2` | Trái 0, 2 | Như trên | Mũ trùm đen, mặt trắng trơn **không có mắt mũi miệng**, một lưỡi hái sau lưng, một mặt xương vàng ở đai, vạt rách, ủng đen quấn dây |
| `char` | Xuống, trái, lên 0 và 2 | Trái và lên: cùng một chân bước trước. Xuống và lên: hai chân xoạc sang hai bên | Tóc đen dài, mũ bạc, áo trắng viền mây xanh nhạt, đai xanh đậm, một tua vàng, quần trắng, giày xanh xám |
| `charf` | Trái, lên 0 và 2 | Trái: cùng một chân bước trước. Lên: hai chân xoạc sang hai bên | Tóc đen dài, một hoa vàng nhạt có dải lụa, áo và váy kem viền hồng cam, nơ hồng, một tua vàng, giày trắng. Giữ nguyên độ dài váy |

- Lật **cả bốn khung** trái sang phải cho cả bốn người. Khung không có trong bảng giữ nguyên.
- Xuống và lên của `char`, lên của `charf`: một chân bước thẳng về phía trước hoặc sau, thấy đế giày, như hàng xuống của `charf`. Khung 0 và 2 đổi chân.
- `char` và `charf`: đầu đứng yên ở cùng một chỗ trong bốn khung, vì game đặt lớp trang phục lên hình này.
- Hai người mặc đồ tối: chân xa tối hơn chân gần nhưng vẫn phải thấy rõ khi thu nhỏ còn 75 px.

Prompt, mỗi lần gọi một nhân vật, thay phần trong ngoặc:

```text
Edit this 4x4 walking sprite sheet of ONE character. Redraw columns 1 and 3 of [ROWS] as complete, freshly drawn figures. All other cells stay identical.
Row 2 faces left. Column 1: the NEAR leg trails behind and the far leg reaches forward. Column 3: the NEAR leg reaches forward and the far leg trails. The near leg overlaps the far leg and keeps the normal colour; the far leg has the same hue, about 25% darker. Arms swing opposite to the legs.
[Only for char rows 1 and 4, charf row 4:] The character walks straight toward or away from the viewer, not sideways: one foot steps forward showing its sole, the other stays planted behind. Column 3 uses the opposite foot from column 1.
Costume lock: the clothes in the redrawn cells are the SAME clothes as in columns 2 and 4 of that row. Same belt colour, same skirt layers and length, same panels, tassels, ribbons and trims, attached at the same places. Only legs, arms and the swing of the cloth change. Head and hair keep the same size and position in all four cells.
Must be visible: [PHẢI GIỮ, tả bằng tiếng Anh]. Exactly two hands and one of each accessory.
Match the reference frames exactly in rendering: same dark hair and cloth values, same dark outline weight, same pixel texture. Do not brighten, clean up or restyle. The new figure must look like the next frame of the same animation. The standing height stays within 4 px of columns 2 and 4.
Every garment is one continuous painted shape: no straight cut lines, no transparent overlaps, no patches, no loose pixels.
Sharp detailed pixel art, flat #FF00FF background, no shadows, lines or text. Do not crop or shift cells.
```

Vẽ xong mà màu còn lệch thì chạy `khop-mau.py` trước khi nghĩ tới vẽ lại.

## Đạt khi, cho việc 1 và 2

- [ ] Bốn khung cạnh nhau ở 3× trông như cùng một bản vẽ: tóc, áo, đai, vũ khí, tua cùng màu, cùng hình, cùng số lượng.
- [ ] Đúng hai tay, hai chân. Không vết cắt, mảnh rời hay màu nền sót.
- [ ] [do-lech-khung.py](../do-lech-khung.py): cao lệch không quá 4 px, sáng không quá 112%. [kiem-nhan-vat.py](../kiem-nhan-vat.py): chân ngang đổi ≥55%, ủng gần 90–115%, ủng xa 60–85%, mặt lắc ≤8 px. Vượt thì ghi rõ lý do.
- [ ] Đủ sheet, 16 PNG, `prompt.txt`, `phong-to.png`, `so-sanh.png`, `bon-huong.gif`.

Không cần nâng hay hạ khung để chân ngang nhau: bước đóng atlas của game tự đặt chân mọi khung xuống đáy.

## Việc 3: hai mẫu chiêu, [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25)

| Chiêu | Lỗi | Cách sửa | Lưu vào `hieu-ung/ban-thu/` |
|---|---|---|---|
| Lưu Vân Thứ | Thứ tự ba vệt đã đúng. Nhưng thu về 128 px thì mỗi vệt mảnh và tua tủa như mũi tên lông vũ, mất mặt băng sáng. Khung 6, 7 chỉ còn chấm. Claude đã thử kéo cao 1,7 lần: thành cành thông, nên phải vẽ lại | Vẽ lại với ít chi tiết và mảng lớn, theo prompt dưới. Giữ thứ tự khung | `luu-van-thu-3/` |
| Thập Tam Kiếm Ảnh | Nhịp đâm vào và khoảng rỗng đã đạt. Khung 0–2 có 12 kiếm **cong như đao**, chỉ kiếm trên cùng thẳng. Đốm sáng ở khung 1, 2, 6, 7 có quầng xám trên nền trắng | Không gọi ImageGen. Khung 0–2 dùng múi trên cùng, kiếm thẳng, xoay cho cả 13 vị trí. Bỏ quầng xám quanh đốm, chỉ giữ lõi sáng và viền xanh | `thap-tam-kiem-anh-3/` |

Thay đoạn tả vệt băng trong prompt cũ của Lưu Vân Thứ bằng:

```text
Designed to be read at 128 px per cell, so use FEW, LARGE shapes. Each thrust is ONE solid, smooth, elongated ice crystal blade, like a long narrow diamond: only three or four big flat facets, one of them pale ice-white, one azure, one deep sapphire, with a clean silver edge line. No feathers, barbs, branches, spikes or splinters along its sides. The longest blade is about 22% of the cell in height at its widest point, the shortest about 14%. Behind each blade trails one soft rounded curl of pale cloud, clearly different from the hard crystal.
Cell 7: the blades have broken into 8 to 10 large triangular ice shards, each 6 to 10% of the cell wide, with a visible light and dark facet. Cell 8: 4 or 5 of those shards, smaller but still sharp, each with a tiny glint.
```

Đạt khi: ở 128 px trên nền tuyết và nền đêm vẫn thấy mặt sáng và mặt tối của từng vệt; khung 6, 7 nhìn ra mảnh băng; mọi [tiêu chí ba mẫu](../hieu-ung-chieu.md#lượt-đầu-chỉ-ba-mẫu) khác vẫn đạt. Giữ `nen-trang.png` như lần trước. Vệt chưa ra băng đã sửa một lần, đây là lần thứ hai.

Huyết Nguyệt Đương Không giữ bản `huyet-nguyet-duong-khong-2/`, không sửa. Trăng chỉ chạm đỉnh đầu nhân vật khi [đặt chân vào điểm chém chạm đất](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), khoảng hàng 214 của khung 256 px. Nếu game đặt tâm hình vào giữa người thì trăng che kín, nên điều này phải ghi vào issue game sau khi chủ dự án duyệt.

## Claude đã kiểm và chưa kiểm

- Đã xem ở 4× bốn hướng của bốn người (hàng phải của `diepv`, `thanhthuy2`, `thacsen`, hàng xuống của `thacsen` và hàng lên của `uyennhi` chỉ có subagent xem), hai hàng khó nhất ở 75 px, tám khung của ba chiêu trên nền trắng và chồng thử nhân vật. Đã đọc cách game đóng atlas dáng đi.
- Bỏ qua vì nhỏ ở cỡ thật: `diepv` ngang 2 buông tay khỏi kiếm; `thanhthuy2` trái 2 lộ quần do vạt bay; `uyennhi` xuống 2 má hồng hơi đậm; `langhau` phải 0, 2 cao hơn 6 px.
- Chưa chạy lại số đo trên atlas, chưa xem GIF chạy, chưa kiểm trong game thật, trên điện thoại và chân dung. Các bản từ 02 giờ 36 chưa sao lưu.

## Giữ từ các bản trước

- Không ghi đè sheet chính, `frames/`, `review/`, WebP đang dùng, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ. Không commit hình chưa duyệt. Chưa vẽ 37 chiêu còn lại.
- Đợt 1, đợt 3, sao lưu cũ và các việc chờ chủ dự án: giữ theo [danh sách lúc 02 giờ 06](15-claude-ve-lai-0206.md#giữ-từ-các-bản-trước) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

Xong thì giao Claude kiểm, kèm prompt đã dùng. Hết hạn mức giữa chừng thì ghi rõ phần đã xong.
