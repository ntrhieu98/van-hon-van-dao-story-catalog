# Sửa tám tuyệt kỹ V4, rồi vẽ tiếp · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản V3](335-kiem-vfx-rong.md) của [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110). **Đúng hướng "lớn, lan rộng", chưa đạt.** Giữ độ phủ và bố cục của [ảnh ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-3/tam-dinh.jpg). Phần phải sửa là [bản dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-3/tam-dinh-doc.jpg), mép hiệu ứng và hình bị bóp méo. Gần như chỉ sửa script, không cần vẽ mới. "V4" ở bản này là lượt thử thứ tư của tuyệt kỹ, không phải bộ hình V4.

## Thứ tự

| Thứ tự | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | Sửa tám tuyệt kỹ theo bản này | Phiên chính | `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-4/` |
| 1 | [A1: Đao trong tay người mới](../viec-sau-duyet.md#a1-đao-làm-mẫu) | `ve_hinh` | `b7-dao-1/` |
| 1 | [H: nữ người chơi, đứng và chạy](../do-hoa-con-thieu.md#h-nữ-người-chơi-mẫu-55) | `ve_hinh` | `b7-nu-1/` |
| 1 | [I: Tuyết Lang bảy dáng](../do-hoa-con-thieu.md#i-quái-có-động-tác-mẫu-tuyết-lang-36) | `ve_hinh` | `tuyet-lang-1/` |
| 2 | [G1: mảng map thử quanh Cầu đá](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước) | Phiên chính | `30-map-mau-1/` |
| 3 | [B: năm hình chibi sai và 12 NPC](../viec-sau-duyet.md#việc-b-năm-hình-chibi-sai-và-12-npc-106) | `ve_hinh` | `chibi-30-4/` |
| 3 | [C: icon](../viec-sau-duyet.md#việc-c-icon-57) | `ve_hinh` | `30-icon-2/` |
| 4 | [D: làng Sương Khẩu](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56) | Phiên chính | `30-lang-net-1/suong-khau/` |

Xong phần nào giao phần đó, không đợi đủ. Chép script và các lớp hình của V3 sang V4, bỏ các GIF cũ `chieu-*.gif` và `tam-chieu.gif`.

## Lỗi chung, sửa trước

| Lỗi | Nguyên nhân | Sửa |
|---|---|---|
| Hiệu ứng nằm trong một khung chữ nhật, cách mép màn hình. Thấy ở `kiem.gif` từ 1,60 đến 2,09 giây và mọi ảnh 844×390 | `edge()` làm mờ 32 px quanh lớp hiệu ứng 1280×720 rồi khung hình lùi ra 0,94. Bản 844 dán khung 744 px vào giữa và làm mờ 44 px hai bên | Dựng lớp hiệu ứng rộng hơn khung nhìn ít nhất 80 px mỗi phía ở mức lùi xa nhất, bỏ hai chỗ làm mờ. Bản 844 dựng thật ở tỉ lệ 844×390 |
| Hình bị bóp méo | `box()` ép rộng và cao tùy ý. Bản dọc: Cung còn 0,54 bề ngang gốc, Quyền 0,58, cổng Bút 0,60, sen 0,61, mặt hồ 0,35. Bản ngang: trăng Đao rộng gấp 1,24 nên thành quả trứng, bóng trăng 1,46, tên Cung 1,93. Bản 844 ép cả người lẫn boss rộng thêm 7% | Giữ tỉ lệ gốc, lệch tối đa 5%. Thiếu chỗ thì cho phần phụ tràn mép. Tên và mặt nước cần dài hơn thì kéo dài đoạn giữa, không kéo cả hình |
| Nét script lộ răng cưa, đầu nét cụt | `D.line` vẽ thẳng ở cỡ 1×: khe nứt Kiếm, đường chém Đao, dây đàn Quạt, xích Bút bản dọc, tia chạm | Vẽ ở cỡ 3× rồi thu lại, nét to ở gốc và nhọn dần. Xích dùng hình `xich.png` lặp mắt xích, không kéo giãn |
| Quanh thanh chiêu có ô chữ nhật khi lật trái | `bang.py` dán lại cả vùng 430×104 từ ảnh chưa lật | Lật cảnh trước rồi mới vẽ thanh chiêu lên trên |

## Từng chiêu

Tọa độ theo ảnh 390×844 hoặc 1280×720, hướng phải. Hướng trái lật gương.

| Chiêu | Ngang | Dọc |
|---|---|---|
| **Kiếm** | Cột sáng có hai cạnh dọc cắt thẳng ở x 685 và 931, cho loe và tan dần. Sáu kiếm hàng sau có mũi ở y 335–490, trông như treo lơ lửng: thêm bóng và vết nứt nhỏ ở từng mũi, hoặc hạ xuống. Kiếm ở x 402 đè lên kiếm người chơi lúc 1,15–1,25 giây, dời sang phải. Boss mới lún, chưa thấy giật: tăng lên khoảng 14 px. Cú rơi, dừng 90 ms và vỡ mảnh đã đạt, giữ nguyên | 12 kiếm dính thành hàng rào hai bên. Xếp vòng quanh boss, ba cỡ xa gần, đếm được đủ 12 |
| **Đao** | Trăng phải tròn. Đường vàng thẳng như kẻ thước ở x 895: đổi thành vết chém nhọn hai đầu | Trăng tròn, cao từ 60%, được tràn mép phải. Vết chém như bản ngang |
| **Trượng** | Đạt về bố cục. Mảng đất nâu quanh rễ như dán vào, làm tan mép | Sen giữ tỉ lệ, cánh ngoài được tràn mép. Kim chìm vào cánh sen: làm to gấp đôi, viền tối, đặt ngoài cánh |
| **Quyền** | Bả vai và cẳng tay trái bị cắt phẳng ở x 0–60, y khoảng 355 và 435, có vạch cam ở y 403. Dùng mảnh rời gốc thay cho ảnh cắt sẵn | Nắm đấm lơ lửng ở y 130–260, boss ở y 360–510. Cho thần tướng đấm **chéo xuống**: đầu ở góc trên trái, thân tràn mép trái, nắm đấm chạm ngang ngực boss |
| **Cung** | Tên trong tay ở y 394, tên lớn ở y 419: đưa về cùng một đường. Đầu tên lớn được bay ra khỏi mép. Icon có nền đen răng cưa, cắt lại nền trong suốt | Tên lớn y 265, tay người y 545, ngực boss y 430. Đưa người và boss về gần cùng độ cao, chân khoảng y 600, cả ba nằm trên đường y khoảng 510. Cung cao khoảng 500 px, thấy trọn hai cánh, dây được tràn mép trái, người đứng giữa dây và cung |
| **Quạt** | Bảy dây xiên cắt ngang trăng rồi dừng giữa mặt nước. Cho dây buộc từ bụng trăng xuống đúng bóng trăng, bóng phải nhận ra là lưỡi liềm. Dời hoa và chuỗi ngọc của trăng khỏi cây quạt trên tay người | Dây như bản ngang. Mặt hồ phủ hết bề ngang, không lộ mép răng cưa ở hai bên |
| **Thương** | Đạt | Đầu rồng nằm sau boss, bị mép phải cắt mất mõm, chúc xuống đất. Thu rồng nhỏ lại, cho lao từ trên trái xuống. Thấy trọn đầu, miệng ôm mũi thương và hướng vào ngực boss |
| **Bút** | Đạt về số cổng và cỡ. Mắt xích bị kéo dài như sợi mì, sửa theo lỗi chung | Tám cổng xếp hai hàng như kệ hàng, cao 174 px, xích chỉ còn vạch mảnh. Xếp thành **hành lang hai bên, mỗi bên bốn cổng nhỏ dần về xa**, dẫn tới boss. Cặp gần nhất cao từ 1,6 lần người, được tràn mép nhưng còn thấy mái và cửa |

## Tiêu chí hoàn thành

- [ ] Hết các lỗi trong hai bảng ở 1280×720, 844×390 và 390×844, hai hướng. Mặt boss, mặt người, vòng đỏ và thanh chiêu không bị che.
- [ ] Bản dọc: vật chính cao từ 60% màn hình. Bút đo cặp cổng gần nhất, Thương đo rồng chạy từ mép màn hình tới boss.
- [ ] Bản dọc của Quyền, Cung và Thương: điểm đánh chạm đúng boss.
- [ ] `kiem.gif` ở khung 1,64–2,09 giây: hiệu ứng tới sát bốn mép, không còn khung chữ nhật.
- [ ] Độ phủ bản ngang không thấp hơn [số đo V3](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-3/do-phu-v3.txt) quá 3 điểm.
- [ ] Giao `kiem.gif`, `tam-dinh.jpg`, `tam-dinh-doc.jpg`, `so-v3-v4.jpg` và thư mục `co/`.

Bản dọc: V3 là lần sửa thứ nhất, đây là lần hai. Lần ba vẫn còn cùng lỗi thì Claude giao chủ dự án quyết.

Chưa làm chuyển động bảy chiêu kia trước khi chủ dự án chọn hướng. Các việc còn lại theo cách giao và ảnh đội hình ở [bản 334](334-ve-tiep.md#giao-lại).

## Claude đã kiểm gì

- Phiên chính và ba agent `kiem-hinh` xem ảnh trong `co/` ở hai hướng, tám ảnh đỉnh ngang và GIF Kiếm trên nền tuyết, tách từng khung. Đo độ méo từ `rong.py` và `bang.py`.
- [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa) câu 7, 10, 11: bản ngang tám bóng đen khác nhau, mặt boss đọc được, không cháy trắng. Câu 10 chưa đạt ở bản dọc. Câu 12 chưa đạt vì hình bị bóp.
- Chưa kiểm: chuyển động trong game, câu 2, 4, 8, 9, icon khi hồi chiêu, lượt ¼× của GIF, GIF trên nền đất đỏ chỉ xem một đoạn.

## Không được ghi đè

`30-tuyet-ky-1/` đến `30-tuyet-ky-3/` và [danh sách bản 334](334-ve-tiep.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không đưa hình lên repo.
