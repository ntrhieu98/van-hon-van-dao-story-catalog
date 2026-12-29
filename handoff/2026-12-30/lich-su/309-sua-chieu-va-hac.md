# Vá bản thử Du cảnh và khử quầng hạc · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) · [#104](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/104) · [Bản Codex giao](308-du-canh-tuyet.md) · [Bản 48vh](307-kiem-du-canh-48.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

Claude đã kiểm cả năm phần. **Đạt:** B7 lần 4, bảy vũ khí, nền Sương Khẩu. **Còn hai việc bằng script**, không gọi ImageGen. Xong hai việc này thì Claude mời chủ dự án duyệt một lần.

## Việc 1: vá Du cảnh, #103

Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-hud-3/`. Lấy bản `30-hud-tuyet` làm gốc vì có lớp che mái, bia và cây. Bản vá đã được Claude chạy thử trên một bản sao, xem đạt ở 1366×768, cả hai cỡ người.

```sh
B=assets/imagegen/hieu-ung/ban-thu
mkdir $B/30-hud-3
cp -R $B/30-hud-tuyet/{cast,face,fx,hero,items,scene} $B/30-hud-tuyet/{*.js,*.css,index.html,README.md} $B/30-hud-3/
python3 handoff/2026-12-30/sua-du-canh-3.py $B/30-hud-3
```

| Lỗi | [Script](../sua-du-canh-3.py) sửa thế nào |
|---|---|
| Sa Bạo Trảm, khung 2 và 4, hai hướng: vòng đỏ đè ngang trán, lưỡi vàng che trâm | Ép dẹt vòng còn 0,6, nửa xa nằm sau người |
| Phong Hồi, khung 2: tia gió ở ngang đùi, thấp hơn tay | Nâng lên ngang ngực và tay |
| Vọng Nguyệt, khung 2 và 4: vạch ngang mảnh trên đĩa nước | Chồng hai lớp 1 px |
| Cung sáng mờ hiện trước khi kiếm hạ xuống, và chồng lên lửa của Bán Nguyệt | Chỉ hiện ở `chem-3` của Phong Hồi và Sa Bạo Trảm |
| Đứng sát chân bia thì người biến mất | Hạ mốc lớp che của bia từ 277 xuống 262 |
| Vệt cam như gỉ sét giữa đường | Giảm nửa độ đậm |
| Hai cỡ người nằm ở hai bản thử khác nhau | Một bản: `index.html` là 18,6%, `index.html?24` là 24% |

Nộp thêm:

- `hud.jpg`, `hud-24.jpg` ở 1366×768; `mobile.jpg`, `mobile-24.jpg` ở 390×844.
- Sáu chiêu, hai hướng, khung 0, 2, 4, 6, ở cả hai cỡ.
- README ghi cách mở bản `?24`, và ghi rõ Xuyên Vân chưa có dáng giương cung.
- File ZIP mới.

**Đạt khi:**

- [ ] Script báo `OK`, trang không báo lỗi, đủ 95 ảnh chuyển động.
- [ ] Không chiêu nào che mặt; không còn vạch ngang; cung sáng không hiện trước kiếm.
- [ ] Đứng ở x 14%, y 37–40% vẫn thấy trọn người trước bia.
- [ ] Trên điện thoại, hai cỡ đều không bị HUD che người lúc mở màn.

## Việc 2: khử quầng, #104

Lưu ở `assets/imagegen/sheets/characters/ban-thu/chibi-30-3/`. Chép 12 hình `roi/` của `chibi-30-2`, chỉ sửa hai hình. Mười hình kia giữ từng điểm ảnh.

- **Hồ ly:** ở vùng y > 200, với điểm có alpha dưới 248, không sát điểm đục và độ bão hòa dưới 0,22: nhân alpha với `clip((alpha − 190) / 60, 0, 1)`. Claude đã thử, kẽ sau yên và giữa chân sạch, lông không rách.
- **Hạc: không dùng ngưỡng trên**, đã thử và lông đuôi bị rách. Vẽ mặt nạ đa giác chỉ cho các kẽ có quầng, làm mềm mép 1 px, xóa phần trong mặt nạ. Vùng cần xem, tọa độ ước lượng trên ảnh gốc 524 × 506:

| Kẽ | x | y |
|---|---|---|
| Dưới cánh, trên chùm đuôi | 150–174 | 235–250 |
| Giữa lông trên cùng và chùm đuôi | 90–147 | 258–293 |
| Hai bên tua vàng dưới bụng | 215–270 | 331–374 |
| Giữa các lông bên phải | 174–228 | 347–400 |
| Hai kẽ dưới | 115–147 và 185–205 | 412–450 |

**Đạt khi:**

- [ ] Trên nền `#1c2430`, cỡ gốc, các kẽ trên không còn quầng; ngọn lông đuôi, tua và chân không mất nét.
- [ ] Có `so.png` trước và sau của hai hình trên nền sáng và tối, ở cỡ gốc và 200 px.

## Kết quả kiểm

| Phần | Studio review | Kết quả |
|---|---|---|
| B7 lần 4, #101 | 1–4, 6–8, 12 | **Đạt.** `khung.csv` giống lần 3; lớp thân chỉ khác ở `chay-3` đến `chay-5`; hai nắm tay cùng màu da, hết vòng xám. Chạy trong Du cảnh: mỗi 80 ms đi 19,0 px (cỡ 18,6%) và 25,0 px (cỡ 24%), khớp bước chân; quay đầu không giật |
| Bảy vũ khí, #102 | 4, 6, 7, 12 | **Đạt.** Đủ bảy dây đàn, đọc được kiếm và ba vòng gió, thương cấp Linh giản dị thấy rõ, không còn điểm mờ cách hình quá 4 px, lỗ tiêu và dây cung còn nguyên. Chưa kiểm tay nắm |
| Nền Sương Khẩu, #105 | 8, 11, 12 | **Đạt**, trừ cỡ ảnh: bia nứt đúng kiểu, hết dây thừng, bố cục giữ nguyên. Ảnh 1254 px, dưới mục tiêu 1536 do giới hạn công cụ, màn hình rộng sẽ hơi mềm |
| Boss và hồn thú, #104 | 8, 12 | Mười hình đạt. Tiên chủ còn vệt rất nhẹ trong kẽ lụa, không thấy ở cỡ game. **Chưa đạt:** hạc, và hồ ly khi phóng to |
| Du cảnh, #103 | 3, 4, 7, 8, 10, 11 | **Chưa đạt:** các lỗi ở việc 1. Đạt: Bán Nguyệt, Bách Mạch, tên game, khung gỗ ngọc, lớp che của mái, đèn và Khâu Bá |

- **Xuyên Vân** chưa chấm được điểm phát vì đang bắn bằng kiếm. Chờ dáng giương cung sau khi B7 được duyệt.
- **Bản 48vh** (`30-hud-2/kiem-48`) không có lớp che nên người đè lên mái nhà. Không phát triển tiếp, chỉ giữ cỡ 24% sang bản mới.
- **Chưa kiểm:** game thật, ban đêm với B7 lần 4, thay đồ, clip `suong-khau.mp4`, chuyển động của 12 hình chibi.

## Không được ghi đè

`30-hud/`, `30-hud-2/`, `30-hud-tuyet/`, `30-suong-khau-2/`, `chibi-30-1/`, `chibi-30-2/`, `b7-nhan-vat-1` đến `b7-nhan-vat-4`, `b7-vu-khi-story-1`, `b7-vu-khi-story-2` và [danh sách bản 306](306-sua-du-canh.md#không-được-ghi-đè). Không sửa story, catalog hay bộ đang dùng. Không commit hay `ship` hình, không tự duyệt.

## Xong thì

Giao lại Claude kèm kết quả từng tiêu chí. Đạt thì Claude mời chủ dự án chọn một lần: B7 và tỉ lệ đầu, cỡ người 18,6% hay 24%, một trong hai cây thương, một trong hai bộ icon, nền Sương Khẩu, 12 boss và hồn thú, cùng [ba chiêu R](../../2026-12-29/moi-duyet-ba-ao-va-ba-chieu.md). Các việc bị chặn giữ nguyên trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
