# Sửa rìa sáu bản thử, rồi làm tuyệt kỹ đợt 1 · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](345-kiem-lang-cau-da.md). Phần khó đều qua. Còn lại là lỗi rìa, gần hết sửa bằng script.

| Phần | Kết quả |
|---|---|
| Map Cầu đá | **Nền, cầu, màu hai vòng, đá bóng ma: đạt.** Còn ba món đặt sai chỗ, xem [map](#map-cầu-đá-111) |
| Làng Sương Khẩu | **Tranh đạt**, 16 ô cùng nét, đủ nhà, cầu, đào. Còn một khung nhòe quanh quảng trường, xem [làng](#làng-sương-khẩu-56) |
| Nữ khi chạy | Màu chân **đạt**. Viền tay áo **chưa**, đã tìm ra nguyên nhân, xem [nữ](#nữ-55) |
| Chibi | Mạnh Kình, Sa Hạt, nông dân và chín hình không sửa: **đạt**. Còn năm hình, xem [chibi](#chibi-106) |
| Icon | **Đạt** cả 51 icon và sáu ô hồi chiêu |
| Trượng, Bút rời | **Đạt** hình rời. Thế cầm xét khi làm A2 |
| Bách Mạch Quy Nguyên | Đúng ý cứu đồng đội. **Chưa đạt** phần người, vòng, rễ và kim, xem [Bách Mạch](#bách-mạch-quy-nguyên-110) |
| N1 nhịp Đao và Kiếm | **Đạt**, chờ chủ dự án chọn |

## Thứ tự

| Nhóm | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | Năm mục sửa bên dưới | Phiên chính, script trước | Ghi ở từng mục |
| 2 | [P1 màn dọc, rồi P2 đợt 1: Đao, Quyền, Thương](../viec-sau-duyet.md#việc-p-chuyển-động-bảy-tuyệt-kỹ-và-màn-dọc-gọn-110) | P1 phiên chính. P2 ba `ve_hinh`, mỗi agent một chiêu | `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-8/` |
| 2 | [N2 thở cả người](../viec-sau-duyet.md#việc-n-nhịp-đòn-và-nhịp-thở-62) | Phiên chính | `assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/` |
| 3 | [D: ba làng còn lại](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56), chỉ sau khi khung nhòe của Sương Khẩu đã hết | Phiên chính, từng làng một | `assets/imagegen/hieu-ung/ban-thu/30-lang-net-2/<làng>/` |
| 3 | [A2 thân sáu hệ](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), rồi [L](../do-hoa-con-thieu.md#l-hiệu-ứng-trúng-đòn-và-lên-cấp-58) và [M](../do-hoa-con-thieu.md#m-icon-còn-thiếu-57-10) | `ve_hinh` | `b7-<hệ>-1/`. L và M theo mục của nó |

Xong nhóm 1 và 2 thì giao Claude kiểm. Nhóm 3 còn sức mới làm, làm được phần nào giao phần đó.

## Map Cầu đá, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Lưu `assets/imagegen/hieu-ung/ban-thu/30-map-mau-4/`. Giữ nguyên nền, cầu và `da-nen.json`, chỉ đổi vị trí trong `ghep.py`. Tọa độ theo mảng 3072.

| Câu | Còn sai, ở đâu | Sửa |
|---|---|---|
| 8 | Cây thông `cay2` ở (1139, 1746) mọc **trên mặt đá lối vào cầu**, thấy rõ ở [ảnh sáu người](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-3/xem/sau.png). Vùng cấm hiện là ô chữ nhật quanh tâm cầu, hẹp hơn cầu mới | Cấm mọi cây, đồ nhỏ và quái có điểm chân nằm trên alpha của `cau.png` đã ghép, nới thêm 60 px |
| 8 | Cọc mốc `vat3` ở (1665, 905) cắm giữa ngã ba, người chạy bị cọc che | Dời sang tuyết sát mép đường, cách đường chạy trong `duong.json` ít nhất 120 px |
| 6 | Dấu chân `vat6` ở (1530, 2670) là mảng tuyết trắng dán trên đường đất nâu | Dời lên mặt tuyết gần nhất |

- [ ] Script in ra 0 vật có chân trên cầu và 0 vật cách đường chạy dưới 60 px, không tính quái.
- [ ] Nộp lại `toan.jpg`, `xem/600.png`, `xem/sau.png`, chín ảnh ba cỡ và GIF.

## Làng Sương Khẩu, [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56)

Lưu `assets/imagegen/hieu-ung/ban-thu/30-lang-net-2/suong-khau/`, dùng lại 16 ô `netN.png`, **không vẽ lại**.

Quanh quảng trường có một khung nhòe rộng khoảng 72 px: x 1608–1680 và 3360–3432, y 828–900 và 1854–1926 trên `scene/3.webp`. Khung cắt ngang mái lò rèn, sạp chợ, quán trọ, cành đào bên phải và ấm trà. Nguyên nhân: `can.py` cho ô mới mờ dần **trước khi** chạm mảng giữa, nên dải đó lộ tranh cũ vốn đã nhòe.

Sửa: thu vùng giữ lại vào trong 96 px mỗi cạnh, thành x 1776–3264, y 996–1758. Khi đó chỗ chuyển nằm trọn trong phần nét của cả hai tranh.

- [ ] Nộp bốn ảnh cắt 600 × 600 ở cỡ thật, trước và sau, tâm (1644, 1500), (3396, 1450), (2500, 864), (2500, 1890). Không còn dải nhòe, không có nét đôi ở cành đào và mái nhà.
- [ ] Cắt lại `dao.webp`, chạy lại 16 mốc và 12 thoại.

Ba làng kia dùng đúng cách ghép đã sửa này.

## Nữ, [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Lưu `assets/imagegen/sheets/characters/ban-thu/b7-nu-6/`, lấy từ `b7-nu-5/`, chỉ sửa `chay-0` và `chay-2`.

Lần này hỏng vì `sua.py` tìm mép tay áo bằng alpha. Tóc và tay áo nằm **chung một lớp**, nên alpha ở đó đều là 255 và không có mép nào để tô. Phải tìm mép theo **màu**: từ trái sang, điểm chuyển từ tóc (trung bình RGB dưới 110) sang vải (trên 200).

| Khung | Đoạn mép trên tay áo, tọa độ trong `khung/chay-N-body.png` |
|---|---|
| `chay-0` | Từ khoảng (490, 350) xuống (469, 369), (446, 381), (418, 405), (408, 417) |
| `chay-2` | Từ khoảng (490, 336) xuống (477, 345), (417, 381), (406, 393) |

Vẽ một nét liền `#292536` theo mép đó, dày và có khử răng cưa như `chay-1`, đè lên cả các điểm trắng.

- [ ] Nộp ảnh phóng 6 lần tay áo của ba khung 0, 1, 2 cạnh nhau. Nét liền, không còn điểm trắng sát tóc.

Đây là lần sửa thứ ba. Vẫn hỏng thì ghi rõ để Claude giao chủ dự án quyết, không thử thêm cách khác.

## Chibi, [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106)

Lưu `assets/imagegen/sheets/characters/ban-thu/chibi-30-6/roi/`. Hình không có trong bảng chép nguyên từ `chibi-30-5/roi/`.

| Hình | Còn sai | Sửa |
|---|---|---|
| `npc-ngu-phu` | Cá rời hẳn khỏi tay: dưới nắm tay có một mẩu móc cụt, rồi hở nền ở hàng y 352–354 | Kéo một đoạn dây câu ngắn từ nắm tay vào miệng cá. Viền cá dày và sẫm bằng viền người |
| `npc-thuong-nhan` | Mép phải nắm tay (x 78–90, y 213–235) là vết xóa bậc thang, viền dày lệch | Vẽ lại đoạn viền đó thành một nét cong mịn, dày bằng viền quanh |
| `npc-tho-ren` | Khúc gỗ dưới đe vẽ bằng script, vân thô, mép răng cưa, lạc nét với cả hình | Dùng ImageGen vẽ riêng khúc gỗ, prompt bên dưới, ghép vào đúng chỗ cũ |
| `suong-khau-406` Ách | Đầu ngón tay trên cùng còn tím. Vệt cẳng tay là nét gãy khúc, thò ra ngoài viền tay | Đưa đầu ngón về xám tro. Vẽ lại ba, bốn vệt cong thuôn, nằm trọn trong cẳng tay, cùng màu sẫm hơn da |
| `suong-khau-503` Vệ Tuyết | Màu đen của tóc lem thành mảng chéo lên lông mũ bên trái, vành tai và mép áo choàng sát bím | Thu mask về đúng tóc và bím, trả lại màu lông, tai và áo như `chibi-30-4` |

Tiện tay: xóa đốm vụn cạnh lông dưới bên trái của Mạnh Kình quanh (184, 1072), và các chấm đen dưới đầu chân Sa Hạt.

Prompt khúc gỗ, ảnh 1 là `chibi-30-4/roi/npc-tho-ren.png`:

```text
Image 1 = style reference only: outline weight, wood and metal shading, light from the upper left. Draw ONE short chopping-block tree stump to stand under the anvil of image 1, seen from the same slight overhead angle: flat cut top with rings, rough bark side, a little wider than the anvil base.
Clean dark indigo outline #292536, two or three soft shading steps. Isolated object, fully transparent background, nothing cropped. No anvil, person, ground, shadow or text.
```

- [ ] Năm hình có ảnh trước và sau, phóng 2 lần. Thêm `ca-nhom.png` nền sáng và tối.

## Bách Mạch Quy Nguyên, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Lưu ảnh tĩnh vào `30-tuyet-ky-8/truong/`. Giữ sen, rễ nền và thế người tung chiêu.

| Câu | Còn sai | Sửa |
|---|---|---|
| 7 | Ba người là **cùng một nam B7 mặc cùng áo**, nhìn như phân thân | Đồng đội 1 là nữ B7 (`b7-nu-4/chuan.png`). Đồng đội 2 là nam cầm Đao, áo đổi sang đỏ sẫm bằng script |
| 11 | Vòng dưới chân là đĩa đen viền răng cưa, giống dấu chọn mục tiêu | Vẽ ở cỡ 4 lần rồi thu nhỏ. Lòng vòng là ánh ngọc tỏa mềm, bóng chân chỉ nằm sát giày |
| 6 | Nhánh nối là nét gấp khúc phẳng, lạc với rễ sen | Cắt nhánh từ `truong/re.png`, uốn theo đường tới chân từng người, thuôn dần, có gân sáng |
| 10 | Kim xòe **ra ngoài**, màn dọc xếp thành hàng ở mép trên, nên đọc như đang phóng đi | Xoay mũi kim về phía ba người, mỗi người ba đến bốn kim đang bay tới |

- [ ] Che tên và số cộng, nhìn ảnh vẫn thấy ba người khác nhau đang được cứu. Ba mặt không bị che, hai hướng, ba cỡ.

## Chủ dự án quyết

Không chặn việc nào ở trên. Trả lời được bằng một câu, ví dụ "nhịp mới cả hai".

**Nhịp đòn đánh:** bên trái là nhịp cũ, bên phải là nhịp mới, chém nhanh hơn rồi dừng lại lâu hơn. [GIF Đao](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/dao-1.gif) · [GIF Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/kiem-1.gif). Claude đề xuất nhịp mới, vì cú chém thấy có lực hơn mà cả đòn vẫn dài 420 ms.

Map mẫu Cầu đá sẽ mời duyệt sau khi ba món đặt sai chỗ được sửa.

## Claude đã kiểm gì

- Map: nền trống, 600 px, sáu ô nối, ảnh sáu người, hai ảnh 1280, sáu bãi quái, 12 khung GIF. Dùng `lop.json` đối chiếu mọi vật với cầu và đường chạy.
- Làng: toàn cảnh, ảnh giữa làng và sáu ô ở cỡ thật, 16 mốc, cặp trước sau 1920 và 390.
- Nữ: sáu khung phóng 3 lần, tay áo phóng 6 lần, sáu khung GIF mỗi hướng.
- Chibi: tám hình đã sửa và bảng cả nhóm trên hai nền. Subagent soi, phiên chính mở lại.
- Icon, Trượng, Bút, Bách Mạch: phóng 3–4 lần, Bách Mạch xem ngang và dọc hai hướng.
- N1: từng khung hai GIF, thời lượng khớp bảng.
- **Chưa kiểm:** GIF và clip làng ở tốc độ thật vì chỉ xem từng khung, chạy trong game chính, câu 9 thay đồ.

## Không được ghi đè

`30-map-mau-3/`, `30-lang-net-1/`, `30-icon-3/`, `30-tuyet-ky-1/` đến `30-tuyet-ky-7/`, `b7-nu-5/`, `chibi-30-5/`, `b7-vu-khi-story-3/`, `b7-nhan-vat-4/`, `b7-dao-2/`, các tệp N1 trong `b7-nhip-1/` và [danh sách bản 344](344-sua-map-chibi-icon-ve-lang.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
