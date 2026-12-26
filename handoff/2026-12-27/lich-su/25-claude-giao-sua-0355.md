# Sửa nốt nhóm 3 và xóa dây câu, chỉ dùng script · 27/12/2026 lúc 03 giờ 55

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao lúc 03 giờ 47](24-codex-nhom-3-ban-2-0347.md). **Lưu Vân Thứ bản 4 đạt**, nên cả ba mẫu chiêu đã đạt và chờ chủ dự án duyệt. Bốn người nhóm 3 còn lỗi nhỏ. Cả hai việc dưới đây chạy script, **không gọi ImageGen**. Chủ dự án chưa duyệt hình nào ở đây.

## Việc 1: nhóm 3, [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17)

[Ảnh lỗi, khung đỏ là chỗ sai](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-lan-0347-loi.png). Lấy `buoc-chan-2/` làm nền, lưu vào `buoc-chan-3/`. Khung không có trong bảng giữ nguyên.

| Mã | Khung | Lỗi | Cách sửa |
|---|---|---|---|
| `charf` | Trái 0 | Vẽ lại vẫn ra bộ váy khác: nơ mất hai quai, tua hồng đỏ lệch ra mép trước, thẻ vàng rời như tua thứ hai, thêm dây vàng chéo ra sau, vạt váy mất viền cam | Ghép theo [mục dưới](#ghép-charf-trái-0) |
| `charf` | Trái 2 | Mảnh rời vài điểm ảnh gần (122, 156), giữa tóc và dải lụa | Xóa mảnh |
| `char` | Trái 0, 2 | Ống ủng xanh sáng, khung 1 và 3 gần đen, nên ủng nháy màu khi đi | Hạ ống ủng, không đụng bàn ủng và quần, về màu ống ủng khung 1, 3. Chân xa tối hơn chân gần khoảng 20% |
| `char` | Xuống 2 | Còn vệt xám nâu chéo ở vạt áo bên trái nút, bóng của tua cũ | Lấy màu vải hai bên lấp vệt, giữ dải đai xanh |
| `thienco` | Trái 2 | Đuôi đai đã có nhưng là khối đen phẳng, mép răng cưa, viền sáng lởm chởm | Bỏ đuôi đang dán. Cắt đuôi đai của **trái 0** theo viền, giữ màu và độ trong ở mép, đặt dưới ngọc bội |
| `donthien2` | Trái 2 | Dây quấn ủng trước vẫn nâu cam, sáng hơn ba khung kia | Hạ tiếp cả dây và mảng cam quanh dây về màu ủng trước của trái 0 |
| `donthien2` | Lên 0 | Đuôi cán liềm chìm vào vạt áo, mất đầu bịt | Cắt đoạn cuối cán có đầu bịt của lên 1, nối thẳng theo cán, đặt trên vạt áo |
| `donthien2` | Lên 2 | Vệt hồng tím ở mép trái đai, cột 70, hàng 126–127 và quanh đó | Đổi về màu vải bên cạnh |

Lật lại cả bốn khung trái sang phải cho bốn người.

### Ghép `charf` trái 0

Claude đã [ghép thử, hình đầu tiên bên trái](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-charf-ghep-thu.png): trang phục khớp hẳn với ba khung kia. Vệt đỏ đen quanh cẳng chân là lỗi của bản ghép thử, không chép lại.

1. Lấy nguyên khung trái 2, đã xóa mảnh rời, từ đầu tới viền gấu váy. Bỏ hai chân.
2. Lấy hai cẳng chân và giày của `buoc-chan-2` trái 0, cắt theo viền dưới gấu váy. Dời chân trước khoảng 5 px sang trái, chân sau khoảng 3 px sang phải.
3. Đặt chân **sau** lớp váy. Chỗ hở dưới gấu thì kéo dài màu da và viền của cẳng chân lên theo hướng chân, chỉ trong bề ngang của chân.
4. Chân trước là chân xa, sẫm hơn. Giữ màu da, không ngả xám: lấy tông chân xa của trái 2.

Tay của trái 0 và trái 2 sẽ giống nhau, chấp nhận để trang phục không đổi. Váy phủ gần hết vùng đo, nên mức đổi chân của `charf` hàng ngang được dưới 55%; bản ghép thử đo được 33%. Khi đó phải nhìn ra chân nào ở trước trong ảnh 75 px.

### Đạt khi

- [ ] Mỗi dòng trong bảng hết lỗi khi nhìn ở 3×. Không vết cắt thẳng, mép răng cưa, mảnh rời hay màu nền sót.
- [ ] Bốn khung cùng hướng có cùng số tua, đai, dải lụa. Đúng hai chân, không quá hai tay.
- [ ] [do-lech-khung.py](../do-lech-khung.py), truyền thư mục `frames/`: cao lệch không quá 4 px, sáng không quá 112%. [kiem-nhan-vat.py](../kiem-nhan-vat.py): chân ngang đổi ≥55%, ủng gần 90–115%, ủng xa 60–85%, mặt lắc ≤8 px.
- [ ] Ngoại lệ: `charf` như trên; `thienco` trái 0 vì vạt áo phủ vùng đo; ủng gần của `char` được xuống tới 80% vì ống ủng được làm tối.
- [ ] Đủ sheet, 16 PNG, `prompt.txt` ghi cách sửa, `phong-to.png`, `so-sanh.png`, `bon-huong.gif`, và một ảnh 75 px gộp bốn người.

## Việc 2: xóa dây câu và phao, [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17)

Phần này của đợt 3 không phụ thuộc bước chân nên làm luôn. Game tự vẽ dây câu, hình có sẵn dây sẽ thành [hai dây, xem hàng cuối](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/day-cau.png). Sửa `cast-<mã>-life-0.png` và `cast-<mã>-life-1.png`:

| Nguồn | Mã |
|---|---|
| `ban-thu/13-nhan-vat/<mã>/frames/`, bản đợt 1 đã duyệt | `langhau`, `chudat`, `uyennhi` |
| `review/frames/`, chỉ đọc | `namcung`, `thanhthuy`, `tuyetvu`, `liumy`, `thienco`, `donthien` |

- Lưu 18 khung vào `ban-thu/13-nhan-vat/day-cau-1/`, giữ tên tệp và khổ hình. Kèm `so-sanh.png` trước và sau ở 3×.
- Xóa mọi điểm ảnh của dây và phao, gồm cả đoạn dây chùng dọc cần của `chudat`. Dây đè lên áo, chân hay giày thì lấp bằng màu bên cạnh, không để lỗ.
- Giữ nguyên cần câu, đầu cần, tay và áo.
- Không sửa `diepv`, `thacsen`, `lamnghich`.
- [ ] Đạt khi không còn dây hay phao, đầu cần còn nguyên, và điểm ảnh ngoài vùng dây không đổi so với nguồn.

## Đã chốt đạt, không sửa thêm

- Dáng đi: chín người nhóm 1 và 2 theo [danh sách lúc 03 giờ 42](23-claude-giao-sua-0342.md#đã-chốt-đạt-không-sửa-thêm).
- Chiêu: `huyet-nguyet-duong-khong-2/`, `thap-tam-kiem-anh-3/`, `luu-van-thu-4/`.
- Bỏ qua vì nhỏ ở cỡ thật, ngoài các điểm đã ghi lúc 03 giờ 42: `char` trái 0, 2 có tua dài và thấp hơn khung 1, 3, trái 0 khuất tay xa; `char` lên 0 có chấm kem ở mép tóc.

## Claude đã kiểm và chưa kiểm

- Hai subagent xem các hàng của bốn người. Claude tự mở lại hàng trái của cả bốn, `char` xuống, `charf` và `donthien2` lên, và xem hàng trái ở cỡ khoảng 75 px. Đã chạy lại `do-lech-khung.py`: khớp số Codex ghi, 16 khung phải đúng là ảnh lật.
- Lưu Vân Thứ: xem tám khung trên nền trắng, tuyết và đêm; GIF đủ tám pha.
- Chưa chạy lại `kiem-nhan-vat.py`, chưa xem GIF chạy, chưa kiểm trong game, trên điện thoại, chân dung và lớp trang phục của `char`, `charf`. Các bản từ 02 giờ 36 chưa sao lưu.

## Giữ từ các bản trước

- Không ghi đè sheet chính, `frames/`, `review/`, WebP đang dùng, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ. Không commit hình chưa duyệt. Chưa vẽ 37 chiêu còn lại.
- Phần còn lại của đợt 3, gồm Ách, Vân Hạc, Tịch Dao áo tím thẫm và người chơi nữ, chờ nhóm 3 đạt. Xem [danh sách đã giao](09-claude-giao-dot-2-0107.md#đợt-3-chi-tiết).
- Sau khi chủ dự án duyệt chiêu, ghi yêu cầu [đặt chân ở hàng 214 của khung 256 px](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png) cho Huyết Nguyệt vào đề xuất issue game, rồi chờ lệnh đăng.
- Đợt 1, sao lưu cũ và các việc chờ chủ dự án: giữ theo [danh sách lúc 02 giờ 06](15-claude-ve-lai-0206.md#giữ-từ-các-bản-trước) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

Xong thì giao Claude kiểm. Hết hạn mức giữa chừng thì ghi rõ phần đã xong.
