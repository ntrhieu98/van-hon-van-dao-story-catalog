# Ghép lại viền tay Áo vải, cổ tay Bút và mạch của Bách Mạch · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 276](276-codex-kiem-ong-tay-chuoi-va-hai-r.md). Hình ImageGen vẽ đều dùng được, lỗi còn lại chỉ ở bước ghép. **Cả ba phần chỉ dùng script, không gọi ImageGen.**

| Phần | Việc | Lưu vào `assets/imagegen/` | Issue |
|---|---|---|---|
| A | Áo vải: cánh tay dùng viền của chính hình mới vẽ | `sheets/characters/ban-thu/b6-ao-vai-29-17/` | [#98](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/98) |
| B | Bút của hai áo bào: mép cửa tay che lên cổ tay | `sheets/characters/ban-thu/b6-bay-mon-29-13/` và `b6-tu-van-bao-29-10/` | [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) |
| C | Bách Mạch: thấy rõ ống, nối mạch với hoa, hết biến mất đột ngột | `hieu-ung/ban-thu/bach-mach-quy-nguyen-6/` | [#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89) |

Ba phần độc lập, mỗi phần một agent. Xong cả ba thì giao Claude một bản chung. Tọa độ của A và B theo khung 900 × 1240.

## Kết quả kiểm

| Hình | Kết quả | Câu studio chưa đạt |
|---|---|---|
| Áo vải 29-16: màu vải, bọc da nâu, vòng bạc | Đạt, hai tay đã cùng chất liệu | |
| Áo vải 29-16: mép cánh tay | **Chưa đạt**, nặng nhất ở Thương, Trượng, rồi tới Kiếm, Đao. Không thấy ở 90 px | 9, 12 |
| Bạch Vân Bào 29-12: Kiếm, Đao | Đạt: chuôi là một thanh liền, ngón ôm cán. Bốn món cũ trùng từng điểm ảnh với bản trước | |
| Bạch Vân Bào 29-12: Bút | Vạt áo và lòng ống tay đạt. **Cổ tay chưa đạt** | 4, 9 |
| Tử Vân Bào 29-9 | Sáu món đạt. Bút đạt, chỉ còn hai góc vòng vàng cần dọn | |
| Bách Mạch 5 | **Chưa đạt**: hết giống lửa, nhưng nhìn thành chuỗi hạt | 7, 10 |
| Vọng Nguyệt 6 | Đạt: trăng tách khỏi tóc, thấy đủ hai ủng, người rõ trên bốn nền | |
| Xuyên Vân 4 | Đạt từ lượt trước | |

## A. Áo vải: viền cánh tay

[Ảnh lỗi](../../../assets/imagegen/sheets/characters/ban-thu/b6-29-17-loi/ao-vai-vien.png), từ trái sang: Thương 29-16, Thương 29-15, Kiếm 29-16.

Nguyên nhân là yêu cầu "cắt bằng alpha cũ" của bản 275. Dáng nếp áo mới lệch dáng cũ vài điểm ảnh, nên viền đen mới bị cắt cụt, còn mẩu vải và viền cũ thò ra ngoài:

- **Thương, Trượng:** mẩu vải tím cũ và viền kép dưới khuỷu, x 415–440, y 534–575. Mép trên bắp tay mất viền đen, chỉ còn vạch xanh sáng, x 405–425, y 440–505. Hai góc nếp cũ thò ra quanh (390, 510) và (383, 528).
- **Kiếm, Đao:** ba vạch đen, xanh sáng, đen chạy dọc mép trái bọc tay và hai vòng bạc, x 373–402, y 572–655. Mép phải bọc tay cũng có viền kép.
- **Cung, Bút, tay không:** cùng loại viền kép, mảnh hơn.

Hình gốc [kiem-gen.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-16/kiem-gen.png), [thuong-gen.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-16/thuong-gen.png), [cung-gen.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-16/cung-gen.png) có viền sạch và nền trong. Cách sửa:

1. Chép 29-16 sang 29-17. Bắt đầu từ `build.py` của 29-16.
2. Từ đường nối vai tới vòng bạc cổ tay, lấy **cả màu lẫn alpha** từ hình mới. Xóa hẳn cánh tay cũ trong vùng đó, không giữ điểm ảnh cũ nào ở mép. Bỏ điều kiện `mapped alpha > 210` và phép kiểm alpha phải trùng bản trước.
3. Chỉ dời, xoay hoặc phóng đều cả cánh tay cho khớp vai và cổ tay. Bỏ các bước kéo cong từng đoạn (`sword_warp`, `spear_warp`, `bow_warp`, `fit_spear_edge`) nếu không cần, vì chúng làm viền rung. Lệch dáng cũ tới 12 điểm ảnh vẫn được.
4. Bàn tay, vũ khí, thân giữ từ 29-16. Vòng bạc cổ tay che lên chỗ nối với bàn tay. Đường nối vai nằm dưới viền áo, không để hở nền hay lộ hai viền.
5. Tay không và Bút: làm tương tự với cánh tay trong `texture.png`.

Đạt khi:

- [ ] Ảnh cận cánh tay của bảy món và tay không, phóng 6 lần trên nền sáng, xám và tối: chỉ có **một** viền đen liền quanh ống tay, khuỷu, bọc tay và vòng bạc. Vạch xanh sáng nằm trong viền đen.
- [ ] Không hở vai, không hở cổ tay. Bàn tay, vũ khí, thân, tóc, giày trùng từng điểm ảnh với 29-16.
- [ ] Bảy bộ ghép đúng từ các lớp. Có ảnh 90 px và phóng 3 lần trên cát, đá, nền đêm.

## B. Hai áo bào: cổ tay cầm Bút

[Ảnh lỗi](../../../assets/imagegen/sheets/characters/ban-thu/b6-29-17-loi/but-co-tay.png). Hàng trên là Bạch Vân: bản 29-12, bản 29-11, tay không. Hàng dưới là Tử Vân 29-9, tay không, rồi Kiếm của Bạch Vân. Hình tay không ở cả hai áo là mẫu đúng.

- **Bạch Vân Bào:** đỉnh cổ tay phẳng ở y 659, x 633–658, đè lên dải xanh của cửa tay. Lấy dải xanh và viền tối dưới nó từ `tay-khong-b6.png` cùng thư mục, đặt **trên** cổ tay. Thêm bóng nâu mềm khoảng 8 điểm ảnh ở đỉnh cổ tay như hình mẫu.
- **Tử Vân Bào:** vòng vàng bị cắt vuông ở góc trái (633, 670) và góc phải (664, 677), mép dưới có bậc. Lấy trọn vòng vàng và viền tối từ `tay-khong-b6.png`, đặt trên cổ tay.

Đạt khi:

- [ ] Ảnh cận phóng 7 lần của Bút trên hai áo, nền sáng, xám và tối: cổ tay chui vào dưới mép cong của cửa tay, vòng vàng có hai đầu tròn liền viền.
- [ ] Sáu món còn lại và tay không trùng từng điểm ảnh với 29-12 và 29-9. Bút chỉ đổi trong vùng cửa tay và cổ tay.
- [ ] Đủ bảy món × hai áo, dựng lại được bằng một lệnh.

## C. Bách Mạch

[Ảnh lỗi phóng 2 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-29-17-loi/bach-mach.png). Bộ phận trong [gen.png](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-5/gen.png) đẹp, dùng lại. Lỗi nằm ở cách ghép:

- Ba hạt 14 px xếp trên đoạn ống 48 px nên che gần hết ống. Thêm hai hạt phụ thì mỗi mạch thành một con sâu hoặc mô hình phân tử. Trên cỏ và nền đêm không đọc ra kinh mạch.
- Khung 4: nụ hoa nằm lệch khỏi hạt, chồng lên hạt vàng thành một đám rối.
- Khung 4 sang 5: toàn bộ ống và kim biến mất trong một nhịp. Lỗi này do bản 275 bắt giữ nguyên khung 5.

Ghép lại ở 256 × 256, tâm (128, 128). Bán kính tính từ tâm:

| Bộ phận | Số đo |
|---|---|
| Hướng của 12 mạch | Đi từ tâm qua đúng tâm 12 hoa của khung 5, dùng danh sách tọa độ có sẵn trong `build.py`. Không xoay đều 30° nữa |
| Ống | Từ bán kính 52 tới 106, rộng 7 px kể cả viền `#0B4F63`. Uốn chữ S nhẹ, lệch tối đa 5 px mỗi bên |
| Hạt | Ba hạt 10 px, ở hai đầu ống và **đúng tâm hoa**. Bỏ nhánh phụ và hạt phụ |
| Vòng nối | Một đường ống mảnh 4 px đi qua 12 hạt giữa, nối các mạch thành một hình kinh lạc |
| Kim | Dài khoảng 26 px, rộng ít nhất 5 px ở cán, mũi chạm hạt ngoài. Không để cắt ở mép ô |

| Khung | Hình |
|---|---|
| 0 | Hạt trong hiện, ống mọc tới bán kính 65 |
| 1 | Ống tới hạt giữa, vòng nối hiện một nửa mỗi bên |
| 2 | Ống đủ dài, vòng nối khép kín, 12 kim cắm ở hạt ngoài |
| 3 | Vàng `#F2C14E` chảy trong ống từ hạt ngoài tới hạt giữa |
| 4 | Vàng tới hạt trong và khắp vòng nối. Kim rút ra 10 px. Nụ 18 px mọc **thay chỗ hạt giữa**, không nằm cạnh hạt |
| 5 | Hoa của bản 4 giữ nguyên, nằm trên. Phía sau còn đoạn ống vàng ló ra ngoài hoa, chỉ rộng 4 px. Kim không còn |
| 6–7 | Giữ bản 4. Hạt vàng còn lại đọc như mạch vừa vỡ |

Người đứng giữa vẫn phải thấy rõ mặt và thân: các ống phía trên đầu và dưới chân không đè lên người 90 px. Vướng thì đưa đầu trong của riêng ống đó ra xa hơn.

Đạt khi:

- [ ] Ở cỡ thật trên cỏ, tuyết, cát và đêm, khung 2 nhìn ra ngay 12 đường mạch nối thành vòng, có kim cắm. Khoảng ống trống giữa hai hạt dài ít nhất 12 px.
- [ ] Đủ 12 mạch, 12 kim, 12 nụ, 12 hoa. Mỗi nụ trùng tâm hoa của khung sau, lệch không quá 2 px.
- [ ] Từ khung 3 tới 6 không có bộ phận nào biến mất mà không có hình nối tiếp ở khung sau.
- [ ] Tám WebP, lớp `sau-*` và `truoc-*`, GIF 1 giây và chậm ¼, ảnh tám khung trên cỏ, khung 2, 4, 5 trên bốn nền, số đo `do-tuong-phan.py`. Không có dấu cộng trắng.

Ghép xong mà khung 2 vẫn không ra kinh mạch thì dừng, ghi rõ và giao Claude. Không thử thêm kiểu khác.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm:** ảnh cận tay của ba áo trên nền sáng, xám và tối; ảnh 90 px của Áo vải và Bạch Vân Bào; ghép lại bốn lớp của 21 hình đều khớp; so từng điểm ảnh với ba bản trước; tám khung của Bách Mạch và Vọng Nguyệt trên cỏ, khung 2, 4, 5 trên bốn nền; thời lượng từng khung GIF. Một agent `kiem-hinh` soi riêng ba áo cũng thấy viền kép ở Áo vải và cổ tay phẳng của Bạch Vân.
- **Chưa kiểm:** các số đo ghép ở phần C chưa dựng thử. Nhịp hai chiêu mới xem từng khung, chưa xem GIF đang chạy. Chưa xem thay đồ khi đi, dáng đánh và trong game.

## Còn chờ

- **Áo vải đi phải tám khung** ([#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)): đợi phần A đạt, vì khung đi sẽ chép ống tay này. Sau đó mới thử rig 2D theo [cách vẽ nhân vật](../../../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị).
- Phần A và B đạt thì Claude mời chủ dự án duyệt ba áo cùng lúc. Phần C đạt thì mời duyệt ba chiêu: Bách Mạch, Vọng Nguyệt 6, Xuyên Vân 4. Khi mời, nêu đuôi bốn phiến và mũi vàng nhỏ ở khung 4–6 của Xuyên Vân.
- Tóc và giày của hai áo bào, Bút và cỡ vũ khí của B5, V4: đợi chủ dự án duyệt B6.
- Ba hướng đi mới của nam B5 **vẫn chưa được trả lời**, đừng coi là đã duyệt. Bán Nguyệt giữ nguyên, chờ xem chuyển động.
- VFX trên vũ khí, bóng đổ và cỡ nhân vật do code game lo, Codex không vẽ.
- Các việc khác: [bản 273](273-claude-texture-hai-ao-va-ba-r.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-29-16`, `b6-bay-mon-29-12`, `b6-tu-van-bao-29-9`, `b6-29-17-loi`, `bach-mach-quy-nguyen-5`, `vong-nguyet-6`, `assets/imagegen/chieu/` và [danh sách bản 275](275-claude-sua-ong-tay-chuoi-va-bach-mach.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình.
