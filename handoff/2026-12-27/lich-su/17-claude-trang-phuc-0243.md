# Sửa trang phục bảy người và vẽ ba mẫu chiêu · 27/12/2026 lúc 02 giờ 43

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [chín bản lúc 02 giờ 36](16-codex-chin-dang-di-0236.md) theo [catalog #17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17). Cách vẽ nguyên người đã chữa hết vết cắt, mảng xám, tay thừa ở hông và màu chân. **Mạnh Kình và Tịch Dao đạt. Bảy người còn lại sai ở vài khung**, chủ yếu vì trang phục hoặc phụ kiện của khung 0, 2 khác khung 1, 3 nên sẽ nháy khi đi. Chủ dự án chưa duyệt dáng đi.

[Ảnh các lỗi chính, khung mẫu đứng đầu mỗi hàng](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-lan-0236-loi.png). Lỗi của Tô Vấn không có trong ảnh này, xem [ảnh 3×](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thanhthuy2/buoc-chan-2/phong-to.png).

## Việc 1: sửa đúng các khung sau

Lấy bản mới nhất của từng người làm nền, giữ nguyên mọi khung không có trong bảng. Khung ghi theo số 0 đến 3.

| Mã | Nền | Khung và lỗi | Kết quả cần có | Lưu vào |
|---|---|---|---|---|
| `thacsen` | `buoc-chan-3/` | Trái 0, 2: thành váy đỏ, hai khung lại khác nhau | Như trái 1: vạt dài xám nâu xếp nếp, một miếng đỏ thêu ở hông, chùm tua đỏ trước đai, dải viền đỏ. Rồi lật sang phải 0, 2 | `buoc-chan-4/` |
| `namcung` | `buoc-chan-4/` | Trái 0, 2 và phải 0, 2: đai thành đỏ. Phải 0, 2: mất nếp áo trễ vắt ngang bắp tay | Đai bện nâu sẫm như khung 1. Phải 0, 2 có nếp áo trễ như phải 1, vẫn hở vai. Không lật trái sang phải | `buoc-chan-5/` |
| `tuyetvu` | `buoc-chan-2/` | Trái 0, 2: đầu to nhỏ, bề ngang cả tóc là 112, 104, 98, 104 px ở khung 0 đến 3, do co giãn ngang 103,5% và 92%. Hàng phải: trâm chim nhảy từ sau đầu ra trước | Bỏ co giãn ngang, chỉ đổi cỡ đều hai chiều; đầu trái 0, 2 lệch khung 1 không quá 4 px. Rồi lật **cả bốn khung** trái sang phải | `buoc-chan-3/` |
| `chudat` | `buoc-chan-3/` | Hàng phải: bao kiếm lúc sau vạt áo (1, 3), lúc trước vạt áo (0, 2). Xuống 0: thừa một tua tím giữa bao kiếm. Lên 0, 1, 2: thừa tua ở cuối bao | Lật **cả bốn khung** trái sang phải. Xuống 0 bỏ tua đó. Lên 0, 1, 2 xóa tua cuối bao theo viền, giống lên 3 | `buoc-chan-4/` |
| `diepv` | `buoc-chan-3/` | Trái 2: khoanh cam sát chắn kiếm và khóa đai đỏ. Lên 2: mất dải lụa trắng. Xuống 2: mất tua trắng ở cuối bao | Trái 2: miệng bao cùng màu bao kiếm, khóa đai vàng như trái 0, rồi lật sang phải 2. Lên 2 và xuống 2 có đủ như khung 1 | `buoc-chan-4/` |
| `uyennhi` | `buoc-chan-2/` | Xuống 2: ống quần phồng, ủng to hơn hẳn xuống 0, đế ngả xanh | Chân trước cùng cỡ và cùng màu đế với xuống 0, đổi bên | `buoc-chan-3/` |
| `thanhthuy2` | `buoc-chan-2/` | Lên 2: mẩu nâu dưới vạt trái, trông như chân thứ ba. Trái 0, 2: vệt hồng chói giữa quạt và áo, trái 2 còn viền cam trên quần | Lên 2 chỉ có hai ủng. Khe cạnh quạt trong suốt hoặc là vải áo, không còn màu nền | `buoc-chan-3/` |

Vẫn vẽ **nguyên cả người**, một nhân vật mỗi lần gọi ImageGen, theo [cách làm và prompt mẫu lúc 02 giờ 06](15-claude-ve-lai-0206.md#cách-làm-mới). Lần này được sửa thêm khung lên 1 của `chudat`, và thay phải 1, 3 của `chudat`, `tuyetvu` bằng bản lật. Thêm vào prompt đoạn này:

```text
Costume lock: the clothes in the redrawn cells are the SAME clothes as in columns 2 and 4 of that row. Same belt colour, same skirt layers and colours, same panels, tassels, ribbons and trims, attached at the same places. Only legs, arms and the swing of the cloth change. Head and hair keep the same size in all four cells.
Must be visible: [KẾT QUẢ CẦN CÓ, tả bằng tiếng Anh].
```

Đạt khi:

- [ ] Đặt khung 0, 1, 2, 3 cạnh nhau ở 3×: đai, vạt, tua, dải lụa, vũ khí và trâm cùng màu, cùng số lượng, cùng chỗ.
- [ ] Đúng hai tay, hai chân, một vũ khí. Không vết cắt, mảnh rời hay màu nền sót lại.
- [ ] [Script kiểm](../kiem-nhan-vat.py) như cũ: chân ngang đổi ≥55%, ủng gần 90–115%, ủng xa 60–85%, mặt lắc ≤8 px. Muốn mặt bớt lắc thì dời cả người, không co giãn một chiều.
- [ ] Mỗi thư mục có sheet, 16 PNG, `prompt.txt`, `phong-to.png` (lần này đủ 16 khung), `so-sanh.png`, `bon-huong.gif`.

## Việc 2: ba mẫu hiệu ứng chiêu

Làm theo [mục "Lượt đầu"](../hieu-ung-chieu.md#lượt-đầu-chỉ-ba-mẫu), [catalog #25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25): Lưu Vân Thứ, Thập Tam Kiếm Ảnh, Huyết Nguyệt Đương Không. Phong cách, prompt, khổ hình, nơi lưu và tiêu chí nằm trong tệp đó. Đây là cách vẽ mới nên làm xong một mẫu đạt rồi mới làm hai mẫu kia. Không cần chờ việc 1. Chưa vẽ 37 chiêu còn lại.

## Claude đã kiểm và chưa kiểm

- Đã xem đủ 16 khung ở 3× của cả chín người, và hai hàng ngang ở cỡ nhỏ gần cỡ trong game.
- Đã đo lại từ PNG thô, chưa đóng atlas: chân ngang đổi 57–75%, đều đạt. Độ sáng ủng và độ lắc mặt đo từ PNG thô có vài số lệch ngưỡng (`langhau`, `thacsen`, `diepv`, `uyennhi`, `thanhthuy2`, `tuyetvu`), nhưng ngưỡng tính theo atlas nên chưa coi là lỗi. Số atlas là của Codex.
- Bỏ qua vì quá nhỏ: hai chấm đỏ dưới mắt Tiêu Chiêu Nguyệt mất ở khung bước, quần Tịch Dao khung ngang 0 hơi xám hơn khung 2.
- Chưa kiểm trong game thật, trên điện thoại và chân dung. Chín bản lúc 02 giờ 36 chưa sao lưu.

## Giữ từ các bản trước

- Màu chân nhóm 1 đã đạt ở lần sửa thứ ba, không phải chuyển chủ dự án. Lỗi trang phục ở trên là lần sửa thứ nhất. Lỗi hai tua của `chudat` và chân thừa của `thanhthuy2` cũng vậy.
- **Nhóm 3** gồm `thienco`, `donthien2`, `char`, `charf`: chờ bảy người trên đạt.
- **Không ghi đè** sheet chính, `frames/`, `review/`, WebP, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ. Không commit hình chưa duyệt.
- Đợt 1, đợt 3, sao lưu cũ và các việc chờ chủ dự án: giữ theo [danh sách lúc 02 giờ 06](15-claude-ve-lai-0206.md#giữ-từ-các-bản-trước).

Xong cả hai việc thì giao Claude kiểm, kèm prompt đã dùng. Hết hạn mức giữa chừng thì ghi rõ phần đã xong.
