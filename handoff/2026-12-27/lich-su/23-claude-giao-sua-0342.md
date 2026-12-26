# Sửa bốn dáng đi nhóm 3 và ép dẹt một chiêu · 27/12/2026 lúc 03 giờ 42

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao lúc 03 giờ 36](22-codex-sau-dang-di-hai-chieu-0336.md). `thacsen`, `diepv` và chiêu Thập Tam Kiếm Ảnh đạt. **Cả chín người nhóm 1 và nhóm 2 đã đạt.** Nhóm 3 đổi chân đúng, còn lỗi trang phục. Chỉ ba khung cần ImageGen, phần còn lại chạy script. Chủ dự án chưa duyệt hình nào ở đây.

## Việc 1: nhóm 3, [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17)

[Ảnh lỗi, khung đỏ là chỗ sai](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-lan-0336-loi.png). Lấy `buoc-chan-1/` làm nền, lưu vào `buoc-chan-2/`. Khung không có trong bảng giữ nguyên.

| Mã | Khung | Lỗi | Cách sửa |
|---|---|---|---|
| `thienco` | Trái 0 | Mảng xám hình chữ nhật ở gấu áo, ngay trên ủng trước. `walk.png` không có mảng này, nên nó sinh ra ở bước làm tối chân xa | Script. Cắt lại từ `walk.png`, chỉ làm tối đúng điểm ảnh của ủng, không dùng vùng chữ nhật |
| `thienco` | Trái 2 | Mất đuôi đai đen | Script. Cắt đuôi đai của trái 1 theo đúng viền, gắn dưới nút đai, sau ngọc bội |
| `donthien2` | Trái 0 | Mép vạt rách còn ám hồng tím của màu nền, có đốm lạ dưới vạt | Script. Khử ám hồng ở điểm ảnh sát mép về màu vải bên cạnh, xóa đốm rời |
| `donthien2` | Trái 2 | Dây quấn ủng trước sáng thành sọc vàng trắng, ba khung kia là dây nâu sẫm | Script. Hạ sáng riêng các điểm ảnh của dây về màu dây ở trái 0 |
| `char` | Trái 0, 2 | Mất tua vàng và nút ngọc xanh ở đai. Hai tay ở hai khung gần như giống nhau | ImageGen, prompt dưới |
| `char` | Xuống 2 | Tua vàng thành một vệt cam mờ ở bên trái nút | Script. Xóa vệt cam, cắt tua của xuống 0 theo đúng viền, gắn bên phải nút |
| `charf` | Trái 0 | Cả khung nhòe và nhạt, thêu gần mất, chân và giày xa thành nâu, mất phần tua cam dưới hạt vàng, dải lụa eo còn một đầu | ImageGen, prompt dưới |
| `charf` | Lên 0, 2 | Thiếu đầu dải lụa nhô ra ở hông trái mà lên 1, 3 có | Script. Cắt đầu dải của lên 1 theo đúng viền, đặt sau váy và tay áo |

Lật lại cả bốn khung trái sang phải cho bốn người. Gắn phụ kiện bằng script chỉ được dùng cho các dòng ở trên, vì tua, đuôi đai và dải lụa có viền kín.

Prompt cho `char`, đầu vào là sheet của `buoc-chan-1/`:

```text
Edit this 4x4 walking sprite sheet of ONE character. Redraw ONLY row 2, columns 1 and 3 as complete, freshly drawn figures facing left. All other cells stay identical.
Copy the clothes from row 2, column 2 exactly: the dark blue sash with its green jade knot at the front, ONE golden tassel hanging from that knot in front of the robe, the long white robe with light blue cloud embroidery at sleeve and hem, the white ribbon trailing behind the hip. The golden tassel must be fully visible in both cells, not covered by a sleeve.
Column 1: the FAR leg steps forward (left), the NEAR leg trails behind (right). The near arm swings FORWARD, its hand in front of the belly to the left of the body. The far arm is mostly hidden behind the body.
Column 3: the NEAR leg steps forward (left), the FAR leg trails. The near arm swings BACK, its hand behind the hip on the right. The far hand shows in front of the belly.
The far leg has the same hue, about 25% darker. Exactly two hands at most, two legs, grey-blue shoes, white trousers. Head, silver crown and hair keep the same size and position as in column 2. The whole figure including the feet stays narrow: a natural walking step, not a lunge.
Match columns 2 and 4 in rendering: same crisp dark outline, same contrast, same pixel texture. Do not soften or brighten.
Sharp detailed pixel art, flat #FF00FF background, no shadows, lines or text. Do not crop or shift cells.
```

Prompt cho `charf`, đầu vào là sheet của `buoc-chan-1/`:

```text
Edit this 4x4 walking sprite sheet of ONE character. Redraw ONLY row 2, column 1 as a complete, freshly drawn figure facing left. All other cells stay identical.
Use row 2, column 3 as the exact model for clothes, colours, contrast and outline: cream dress with crisp golden-orange embroidery at the sleeve and hem corner, pink sash with bow, ONE hanging ornament made of a golden bead chain ending in an orange-pink tassel, TWO pink ribbon ends trailing behind the hip, pale flower with ribbon in the hair, same dress length.
Only the legs are swapped: the FAR leg steps forward (left), the NEAR leg trails behind (right) and overlaps it. Skin of the far leg is the same skin tone, only about 20% darker, never brown. Both shoes are cream white, the far one slightly shaded. The near arm swings forward, the far arm back.
Head and hair keep the same size and position as in column 3. Exactly two hands and two legs.
Sharp detailed pixel art with a crisp dark outline, flat #FF00FF background, no shadows, no glow, no blur, no lines or text. Do not crop or shift cells.
```

Màu còn lệch thì chạy [khop-mau.py](../khop-mau.py) với khung 1, 3 cùng hàng. Không bóp ngang khung của `char` quá 5%: bước rộng quá thì vẽ lại bước ngắn hơn.

## Đạt khi, cho việc 1

- [ ] Mỗi dòng trong bảng hết lỗi khi nhìn ở 3×. Bốn khung cùng hướng có cùng số tua, đai, dải lụa.
- [ ] Đúng hai chân, không quá hai tay. Không vết cắt thẳng, mảnh rời hay màu nền sót.
- [ ] [do-lech-khung.py](../do-lech-khung.py): cao lệch không quá 4 px, sáng không quá 112%. [kiem-nhan-vat.py](../kiem-nhan-vat.py): chân ngang đổi ≥55%, ủng gần 90–115%, ủng xa 60–85%, mặt lắc ≤8 px. Vượt thì ghi rõ lý do. `thienco` trái 0 được vượt vì vạt áo phủ vào vùng đo.
- [ ] Đủ sheet, 16 PNG, `prompt.txt`, `phong-to.png`, `so-sanh.png`, `bon-huong.gif`.

## Việc 2: Lưu Vân Thứ, không gọi ImageGen, [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25)

Băng đã rõ mặt sáng, mặt tối và mảnh vỡ đã đạt. Còn một điểm mới: vệt mập như viên đá quý, chưa ra nhát đâm. Claude đã [thử ép dẹt](../../../assets/imagegen/hieu-ung/ban-thu/luu-van-thu-ep-det.png), hàng giữa là tỉ lệ chọn.

- Khung 1–5: thu chiều cao còn 70%, giữ chiều ngang và giữ tâm hàng của vệt. Thu từ `gen.png` để còn nét, không thu từ WebP 128 px.
- Khung 0, 6, 7 giữ nguyên.
- Lưu vào `hieu-ung/ban-thu/luu-van-thu-4/`, đủ tệp như bản 3.
- [ ] Đạt khi vệt dài hơn cao khoảng ba lần, vẫn thấy mặt sáng và mặt tối trên nền tuyết và nền đêm, tâm không nhảy từ khung 5 sang 6.

## Đã chốt đạt, không sửa thêm

- Dáng đi: `namcung`, `tuyetvu`, `chudat`, `langhau`, `liumy`, `thanhthuy2`, `uyennhi` như trước, thêm `thacsen` và `diepv` bản `buoc-chan-6/`.
- Chiêu: `huyet-nguyet-duong-khong-2/` và `thap-tam-kiem-anh-3/`.
- Bỏ qua vì nhỏ ở cỡ thật: `thacsen` trái 0 váy hơi nâu hơn, ủng khung bước cao hơn khung đứng; `diepv` xuống 2 ngọc bội nằm bên kia chuôi kiếm; `donthien2` trái 2 khuất tay xa; `char` lên và xuống nét hơi mềm; kiếm phụ của Thập Tam Kiếm Ảnh mất tua từ khung 3.

## Claude đã kiểm và chưa kiểm

- Tự xem ở 2× hàng trái của cả sáu người, hàng xuống và lên của `diepv` và `char`, hàng lên của `charf`; tám khung của hai chiêu trên nền trắng và nền tối; ảnh tổng hợp ở 75 px. Subagent xem các hàng còn lại.
- Chưa chạy lại số đo, chưa xem GIF chạy, chưa kiểm trong game, trên điện thoại và chân dung. Chưa thử lớp trang phục của `char` và `charf`. Các bản từ 02 giờ 36 chưa sao lưu.

## Giữ từ các bản trước

- Không ghi đè sheet chính, `frames/`, `review/`, WebP đang dùng, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ. Không commit hình chưa duyệt. Chưa vẽ 37 chiêu còn lại.
- Sau khi chủ dự án duyệt chiêu, ghi yêu cầu [đặt chân ở hàng 214 của khung 256 px](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png) cho Huyết Nguyệt vào đề xuất issue game.
- Đợt 1, đợt 3, sao lưu cũ và các việc chờ chủ dự án: giữ theo [danh sách lúc 02 giờ 06](15-claude-ve-lai-0206.md#giữ-từ-các-bản-trước) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

Xong thì giao Claude kiểm, kèm prompt đã dùng. Hết hạn mức giữa chừng thì ghi rõ phần đã xong.
