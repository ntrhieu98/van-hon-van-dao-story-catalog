# Sửa bốn dáng đi và ba mẫu chiêu · 27/12/2026 lúc 03 giờ 12

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao lúc 03 giờ 05](18-codex-bay-dang-di-ba-chieu-0305.md). **`namcung`, `tuyetvu` và `chudat` đạt**, cộng `langhau` và `liumy` từ lần trước là năm người. Còn bốn người và cả ba mẫu chiêu cần sửa. Chủ dự án chưa duyệt hình nào ở đây.

## Việc 1: bốn dáng đi, [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17)

[Ảnh lỗi, khung mẫu đứng đầu mỗi hàng](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-lan-0305-loi.png). Lỗi chung: khung vẽ lại sáng và khác nét so với khung 1, 3, nên khi đi hình nháy. [Script đo độ lệch](../do-lech-khung.py) cho thấy khung lỗi sáng 115–127%, còn khung đạt phần lớn từ 112% trở xuống. Số này chỉ để soát, mắt vẫn quyết định.

| Mã | Khung và lỗi | Cách sửa | Lưu vào |
|---|---|---|---|
| `thanhthuy2` | Trái 0, 2 và lên 2 của bản 3: quạt xòe to, viền nâu, khác quạt gập đầu hồng nhạt ở khung 1, 3. Tóc và áo sáng hơn (122–126%). Lên 2 áo thành hình chuông | **Không gọi ImageGen.** Lấy ba khung này từ `buoc-chan-2/`, vốn khớp khung 1, 3. Trái 0, 2: đổi điểm ảnh của vệt hồng cạnh quạt và viền cam trên quần sang màu áo, quần ngay cạnh. Lên 2: xóa mẩu nâu dưới vạt trái theo viền. Các khung khác giữ như bản 3 | `buoc-chan-4/` |
| `diepv` | Trái 2, phải 2: **vẫn còn** khoanh cam ở miệng bao, ngay dưới chắn kiếm; khóa đai to và có vòng dây. Xuống 2: đai nâu, khóa vàng, còn khung 1, 3 đai xanh đen. Lên 2: bao kiếm nhạt và trơn hơn | Lấy nền `buoc-chan-4/`. Tô khoanh cam theo đúng viền bằng màu bao kiếm ngay cạnh, xóa vòng dây ở khóa. Xuống 2 và lên 2: đưa đai, bao kiếm về màu của khung 1. Lật trái 2 sang phải 2 | `buoc-chan-5/` |
| `uyennhi` | Xuống 2: tóc và áo sáng hơn (119%), mất hai chấm hồng trên má, đầu sáo có tua đỏ hạt trắng thay cho dải lụa nhạt. Ống quần và cỡ ủng thì đã đúng | Vẽ lại riêng khung này, nguyên cả người, đưa vào xuống 0, 1, 3 phóng to làm mẫu. Giữ chân của bản 3 | `buoc-chan-4/` |
| `thacsen` | Trái 0, 2: thấp hơn khung 1, 3 từ 7 đến 12 px, sáng 125–127%. Vạt ngắn tới gối, viền đỏ chạy ngang thành váy xòe. Khóa đai là chuỗi đĩa vàng | Vẽ lại hai khung, lấy dáng và chiều cao của `buoc-chan-3/`, trang phục của trái 1: vạt dài tới giữa ống chân, xẻ trước, dải đỏ chạy **dọc** hai mép xẻ, một khóa đai đầu thú. Rồi lật sang phải 0, 2 | `buoc-chan-5/` |

Sau khi vẽ, được nhân độ sáng **cả người** với một hệ số chung cho ba kênh để khớp khung 1, 3. Không chỉnh theo vùng ô chữ nhật, không ghép nửa người.

Thêm vào prompt của `thacsen` và `uyennhi`:

```text
Match the reference frames exactly in rendering: same dark hair and cloth values, same dark outline weight, same pixel texture. Do not brighten, clean up or restyle. The new figure must look like the next frame of the same animation.
```

Riêng `thacsen`, thêm:

```text
Same standing height as the reference: the top of the head stays within 4 px of it, the hips do not sink. The coat skirt is long, down to mid-calf, split at the front, dark grey-brown pleats, with a red band running VERTICALLY along each edge of the split. It is not a short flared kilt and has no horizontal red hem. One gold beast-head belt buckle, one red embroidered panel at the hip, red tassels hanging in front.
```

Đạt khi:

- [ ] Bốn khung cạnh nhau ở 3× trông như cùng một bản vẽ: tóc, áo, đai, vũ khí, quạt, tua cùng màu, cùng hình, cùng số lượng.
- [ ] `do-lech-khung.py`: khung vừa sửa cao lệch không quá 4 px, sáng không quá 112%. Vượt vì tay vung ra trước thì ghi rõ.
- [ ] Các tiêu chí còn lại và danh sách tệp như [mục "Đạt khi" lúc 02 giờ 43](17-claude-trang-phuc-0243.md#việc-1-sửa-đúng-các-khung-sau).

Khoanh cam của `diepv` đã sửa một lần chưa hết, lần này là lần thứ hai. Các lỗi khác là lần đầu.

## Việc 2: ba mẫu chiêu, [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25)

Phần đã tốt, giữ nguyên: màu, đốm lấp lánh, vệt sáng chạy, mảnh vỡ ở khung 6–7, vùng trắng cao nhất 3,3%, không cắt mép, đủ 13 kiếm và không thấy đường nối. Lưu bản mới vào thư mục đuôi `-2`, cùng bộ tệp như lần trước.

| Chiêu | Chưa đạt | Cần có |
|---|---|---|
| Thập Tam Kiếm Ảnh | Kiếm đứng yên một chỗ suốt khung 0–5, chỉ có cánh hoa to dần. Mô tả là đồng loạt đâm vào tâm | Dùng lại nguồn cũ, script dời từng múi theo hướng tâm. Khung 1 kiếm lùi ra ngoài, khung 2–3 lao vào, khung 4 vào sâu nhất, khung 5 bật nhẹ ra. Mũi kiếm vào sâu hơn lúc đầu khoảng 15–20 px, giữa vòng vẫn rỗng cho nhân vật cao khoảng 75 px |
| Huyết Nguyệt Đương Không | Lòng trăng trong suốt, nên trên nền sáng và tuyết thành mảng xám loang lổ. Khung 4–5 nhát chém chỉ còn sợi chỉ, yếu hơn khung 2–3 | Khung 2–3 lòng trăng đỏ sẫm, đặc, vẫn thấy vân. Vùng khói quanh trăng và vệt chém không còn ám xám trên nền trắng. Khung 4 vệt chém vẫn dày bằng khoảng nửa khung 3, khung 5 mới mảnh dần |
| Lưu Vân Thứ | Ba vệt hiện cùng lúc và xếp song song, không nối đuôi. Vệt mềm như nước, chưa ra băng | Vẽ lại: khung 1 chỉ vệt một, khung 2 thêm vệt hai, khung 3 thêm vệt ba dài nhất. Mỗi vệt có vài mặt cắt băng sắc cạnh, đuôi vẫn là mây |

Thêm vào prompt của Lưu Vân Thứ:

```text
Three thrusts in SEQUENCE, not together: cell 2 shows only the first short streak, cell 3 adds the second, longer one ahead of it, cell 4 adds the third and longest. Each streak is a hard sliver of faceted ice with crisp angular planes and a silver edge; only its tail dissolves into thin cloud wisps. Not water, not smoke.
```

Thêm tệp `nen-trang.png` cho mỗi chiêu: tám khung trên nền trắng thuần, phóng 2 lần, để lộ phần nền cũ còn sót. Tiêu chí khác theo [mục "Lượt đầu"](../hieu-ung-chieu.md#lượt-đầu-chỉ-ba-mẫu). Chưa vẽ 37 chiêu còn lại.

## Claude đã kiểm và chưa kiểm

- Đã xem ở 3× mọi hàng có khung vừa sửa của bảy người, bốn hướng của `thanhthuy2`, tám khung của ba chiêu trên nền xám, ba nền có sẵn, và chồng thử hai chiêu lớn lên nhân vật.
- Bỏ qua vì nhỏ: `namcung` trái 0, 2 không có dây đỏ rủ trước đai, ủng trơn hơn khung 1, 3; `chudat` ngang 0, 2 thiếu tua trắng nhỏ ở đai; `tuyetvu` ngang 0, 2 quai giày khác một chút. `chudat` trái 0 đo 124% vì tay áo trắng vung ra trước, mắt nhìn không thấy lệch.
- Chưa chạy lại số đo trên atlas, chưa kiểm trong game thật, trên điện thoại và chân dung. Chưa xem GIF chạy, chỉ đọc thời lượng của ba GIF chiêu: 0,4 giây và 1 giây, đúng yêu cầu.

## Giữ từ các bản trước

- **Nhóm 3** gồm `thienco`, `donthien2`, `char`, `charf`: chờ bốn người trên đạt.
- **Không ghi đè** sheet chính, `frames/` và `review/` đang dùng, WebP, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ. Không commit hình chưa duyệt.
- Đợt 1, đợt 3, sao lưu cũ và các việc chờ chủ dự án: giữ theo [danh sách lúc 02 giờ 06](15-claude-ve-lai-0206.md#giữ-từ-các-bản-trước) và [bảng trạng thái](../../README.md#việc-và-trạng-thái). Các bản vẽ từ 02 giờ 36 chưa sao lưu.

Xong cả hai việc thì giao Claude kiểm, kèm prompt đã dùng. Hết hạn mức giữa chừng thì ghi rõ phần đã xong.
