> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Codex vẽ lại khung bước của nhóm 1 và nhóm 2 · 27/12/2026 lúc 02 giờ 06

**Người nhận: Codex.**

Claude đã phóng to 3 lần [chín bản thử lúc 02 giờ 03](14-codex-nhom-1-2-0203.md) theo [catalog #17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17). **Cả chín chưa đạt**, dù số đo đều đạt. Hướng bước, độ rộng bước và nhịp đổi chân thì đúng, không cần đổi. Chủ dự án chưa duyệt dáng đi.

Lỗi do cách làm: chỉnh màu theo ô chữ nhật và ghép nửa dưới vào sheet gốc để lại vết cắt thẳng, mảng xám, hình mờ chồng lên nhau và bàn tay thừa. Yêu cầu "chỉnh màu theo vùng bằng script" lúc 01 giờ 35 là của Claude, nay bỏ.

Xem lỗi: [hai hàng ngang, chín người](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-lan-0203-ngang.png) · [hàng xuống và lên của nhóm 2](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-lan-0203-truoc-sau.png). Mỗi khung có ghi mã, hướng và số.

## Cách làm mới

1. Mỗi lần ImageGen chỉ sửa **một nhân vật**. Đưa vào sheet nền ở bảng dưới và sheet gốc của người đó trong `nhan-vat/` để giữ màu.
2. Lấy **nguyên cả người** từ kết quả ImageGen cho khung 0 và 2. Không ghép nửa người, không dán riêng tay, tua, quạt hay kiếm. Khung 1 và 3 vẫn lấy từ sheet gốc.
3. Script chỉ được tách nền, cắt khung, đổi cỡ hoặc dời cả người. Nếu ủng còn lệch độ sáng thì nhân cả chiếc ủng, theo đúng đường viền, với một hệ số chung cho ba kênh màu. Không khử màu, không dùng ô chữ nhật.
4. Hàng phải được lật từ hàng trái nếu trang phục và vũ khí cho phép. Hạ Hầu Liệt thì không, vì vai trần chỉ ở một bên.
5. Làm Mạnh Kình trước. Phóng to 3 lần, tự xem hết danh sách ở mục "Kiểm trước khi giao", đạt rồi mới làm tám người còn lại.

Prompt mẫu, thay phần trong ngoặc:

```text
Edit this 4x4 walking sprite sheet of ONE character. Redraw columns 1 and 3 of [ROWS] as complete, freshly drawn figures. Keep the pose, stride width and robe swing of each cell. All other cells stay identical.
Colour: trousers and footwear have the same base colours as columns 2 and 4: [COLOURS]. The near leg uses exactly those colours. The far leg uses the same hues, about 25% darker. Never grey, white, blue or black unless that is the base colour.
Exactly two hands and one of each accessory: [ACCESSORIES], attached at the same place as in columns 2 and 4.
Every garment is one continuous painted shape: no straight cut lines, no transparent overlaps, no patches, no loose pixels.
Sharp detailed pixel art, flat #FF00FF background, no shadows, lines or text. Do not crop or shift cells.
```

## Việc cần sửa

Khung ghi theo số 0 đến 3. "Ngang" là cả hàng trái và phải.

| Mã | Sheet nền | Lỗi ở bản 02 giờ 03 | Màu và phụ kiện phải có |
|---|---|---|---|
| `langhau` | `langhau/buoc-chan-1/` | Ngang 0, 2: thừa một bàn tay thủng ở hông. Đùi trên trắng, gối xám, ủng nửa xám nửa be. Lên 0, 2: vạt áo bị cắt ngang ở hông. | Quần xám đen, ủng nâu, một tua vàng ở đai |
| `namcung` | `namcung/buoc-chan-2/`, riêng `down-2` lấy từ `buoc-chan-3/` vì đã đạt | Ngang 0, 2: vệt xám xanh trên quần và cổ ủng, ủng đổi màu theo đường ngang. | Quần xám nâu, ủng nâu, một tua đỏ ở chuôi đao |
| `thacsen` | `thacsen/buoc-chan-1/` | Ngang 0, 2: vạt áo đổi màu theo đường dọc, có ô xám trên vạt đỏ. Khung 2 đùi trắng. | Quần xám nâu, ủng nâu, vạt xám nâu có mảng đỏ |
| `chudat` | `chudat/buoc-chan-2/`, thân đã bớt lắc | Ngang 0, 2: chân xa xám phẳng, có ô sáng cắt ngang ống chân. Mép vạt sau răng cưa. `right-2`: bao kiếm đứt ở vạt áo. | Quần, ủng trắng ngà, chân xa trắng xám ấm. Một kiếm liền, một tua tím |
| `diepv` | `diepv/buoc-chan-1/` | Ngang 0, 2: chân xa xám phẳng, mép vạt xanh mất màu theo đường ngang. `right-2`: **hai chuôi kiếm**, dải lụa đứt. Lỗi này có từ lần trước, Claude đã bỏ sót. | Váy, ủng trắng ngà. Một kiếm, hai dải lụa trắng |
| `uyennhi` | Hàng 1 của `nhom-2/gen.png` | Ngang 0, 2: đầu dưới cây sáo mờ. Xuống, lên 0, 2: vạt cũ và mới chồng mờ, dải lụa bị cắt. | Quần xanh rêu, ủng vàng nâu ở cả bốn hướng. Một sáo, một tua trắng |
| `thanhthuy2` | Hàng 2 của `nhom-2/gen.png` | Trái, phải 0, 2: đường cắt dọc ở quần, viền vàng quanh quạt. Phải 0, 2: thừa bàn tay mờ. Lên 0, 2: mảnh vuông cạnh quạt và vạt áo. | Quần nâu đen, ủng đen nâu. Một quạt ở cả bốn khung, một ngọc bội |
| `tuyetvu` | Hàng 3 của `nhom-2/gen.png` | Ngang 0, 2: chân xa quần đen và giày xám, giày thành ủng trắng, đốm xanh rời. Lên 0, 2: vạt chồng mờ, mép bị cắt. | Quần trắng ngà, **giày vải trắng xanh có quai, hở cổ chân** như khung 1, 3. Một ngọc xanh, hai dải lụa |
| `liumy` | Hàng 4 của `nhom-2/gen.png` | Ngang 2: mũi ủng gần trắng. Quần xám ở khung 0, tím ở khung 2. Trái, phải 0: ống tay chồng mờ. `down-2`: mảnh vuông ở tay áo. Lên 0, 2: vạt bị cắt ngang. | Quần tím ở mọi khung, ủng đen, một ngọc bội. Giày và áo tím thẫm vẫn để đợt 3 |

Nhóm 1: giữ nguyên các hàng xuống và lên hiện có, trừ hàng lên của `langhau`. Cầm Vân Khanh giữ nguyên hàng xuống.

Lưu vào thư mục mới, không ghi đè: `namcung/buoc-chan-4/`, `buoc-chan-3/` cho bốn người còn lại của nhóm 1, `buoc-chan-2/` cho nhóm 2. Nếu lượt bị ngắt, kiểm tệp đã có rồi làm tiếp.

## Kiểm trước khi giao

Mỗi người có thêm `phong-to.png`: tám khung 0 và 2 của bốn hướng, phóng to 3 lần, không làm mượt. Mở ra xem và ghi kết quả từng dòng:

- [ ] Đúng hai bàn tay, một vũ khí, đủ phụ kiện và cùng một bên ở cả bốn khung.
- [ ] Không có đường cắt thẳng, mảng xám, hình mờ chồng nhau, mảnh rời hay mép răng cưa.
- [ ] Quần và giày của chân gần cùng màu với khung 1 và 3. Chân xa cùng màu, chỉ tối hơn.
- [ ] [Script kiểm](../kiem-nhan-vat.py): vùng chân hàng ngang đổi ≥55%, ủng gần 90–115%, ủng xa 60–85%, mặt lắc ≤8 px.

Đạt số đo mà còn lỗi nhìn thấy thì vẫn là chưa đạt. Màu chân nhóm 1 đã sửa hai lần chưa được, lần tới vẫn hỏng thì chuyển chủ dự án. Khi giao lại, kèm prompt đã dùng.

## Đã kiểm và chưa kiểm

- Đã xem đủ bốn hướng của chín người, phóng to hàng ngang của cả chín, hàng xuống và lên của nhóm 2. Không có hình nào của bộ đang dùng bị đổi sau 01 giờ 36.
- Claude chưa chạy lại số đo và chưa tự đóng atlas, vì hình đã hỏng khi nhìn bằng mắt. Chưa kiểm trong game thật, trên điện thoại và chân dung.

## Giữ từ các bản trước

- **Nhóm 3** gồm `thienco`, `donthien2`, `char`, `charf`: chưa làm, chờ nhóm 1 và nhóm 2 đạt.
- **Đợt 1 đã duyệt:** không sửa khung hành động và cỡ người của năm nhân vật, trừ việc xóa dây câu. Chỉ thay vào bộ đang dùng khi cả bước chân được duyệt.
- **Đợt 3** theo [danh sách đã giao](09-claude-giao-dot-2-0107.md): Ách, Vân Hạc, Tịch Dao áo tím thẫm, người chơi nữ, và xóa dây câu vẽ sẵn của chín nhân vật.
- **Không ghi đè** sheet chính, `frames/`, `review/`, WebP, Muse, `world-v3/`, Tần Mặc và các bản thử cũ. Không commit hình chưa duyệt. Không chạy lại `cut.cjs` của Tần Mặc, không tải đè v0.1.3-assets.
- **Sao lưu:** repo riêng tư đã có đợt 1 (`drafts-2026-12-27-dot-1`) và bước chân của năm người nhóm 1 tới lúc 01 giờ 35 (`drafts-2026-12-27-buoc-chan`), và chín bản thử lúc 02 giờ 03 (`drafts-2026-12-27-buoc-chan-2`). Các bản vẽ sau đó chưa sao lưu.
- **Chờ chủ dự án:** chân dung, bộ thế giới theo [C–E](../../2026-12-26/ke-hoach-issue-v3.md) và [F–M](../../2026-12-26/ke-hoach-issue-the-gioi-v3.md), catalog #12 và #13. Bên game giữ [#149](https://github.com/giathanh/van-hon-van-dao/issues/149) và [#150](https://github.com/giathanh/van-hon-van-dao/issues/150).
