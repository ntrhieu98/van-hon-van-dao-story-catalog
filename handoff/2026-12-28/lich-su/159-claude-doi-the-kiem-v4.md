# Phase 1D · Đổi ba tư thế và vẽ Kiếm V4 làm mẫu · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đã [duyệt Phase 1C](158-claude-xin-duyet-1c-ban-6.md): "tất cả ổn, ngoại trừ cần chọn những tư thế này: trước phải cung/bút, trước xuống cung", và cho **vẽ lại vũ khí ngay**. Lượt này có hai việc, phiên chính tự làm lần lượt, không chia subagent vì đang thử cách vẽ mới. Sáu vũ khí còn lại chờ Kiếm đạt.

Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) cho việc 1, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) cho việc 2.

## Việc 1 · Ba tư thế chủ dự án chọn

"Trước" là hàng cũ trong [ảnh duyệt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/claude-kiem-6/moi-duyet.png), tức thế của `v4-nam-cam-2/`. **Lấy lại tư thế, không lấy lại nắm đấm rỗng**: bàn tay vẫn phải nắm thật như đã duyệt.

[Claude đã ghép thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/claude-kiem-6/the-chon.png) bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/claude-kiem-6/the-chon.py). Cột 1 là hình chủ dự án chọn, **cột 2 là bản cần làm**, cột 3 và 4 là hai cách đã bỏ.

| Tư thế | Cánh tay và bàn tay | Tâm tay | Góc | Lật | Điểm nắm | Tỉ lệ |
|---|---|---|---:|---:|---|---:|
| Cung phải | Lớp Kiếm phải `right0-*` của bản 6, dùng nguyên | (160, 203) | 112 | 1 | (0,3, 0,5) | 1 |
| Bút phải | Lớp Kiếm phải `right0-*` của bản 6, dùng nguyên | (160, 203) | 126 | 0 | (0,5, 0,72) | 1 |
| Cung xuống | Tay áo Kiếm xuống `down0-*-tay`, **vẽ mới một bàn tay** | (143, 203) | −112 | 0 | (0,3, 0,53) | 1 |

- **Vì sao Cung xuống cần tay mới:** tay Kiếm xuống nắm theo trục gần thẳng đứng, còn cung nằm chếch, lệch gần 50 độ. Dùng lại thì cung trông như lót sau nắm tay. Xoay cả bàn tay thì gãy cổ tay (cột 4). Tay mới: cổ tay buông từ tay áo, bốn ngón vòng qua thân cung, hàng khớp ngón song song với thân cung, ngón cái khép phía trước. Cách vẽ và prompt theo [bản 150](150-claude-tay-kiem.md#cách-làm), cỡ tay bằng tay Kiếm xuống.
- Hướng trái lật gương hướng phải. Nhịp thở và thứ tự lớp như Kiếm: thân, tay áo, `sau`, vũ khí, `ngon`.
- Bút hướng xuống **giữ** thế trước ngực của bản 6. Năm món còn lại cũng giữ nguyên.
- Lưu `assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-7/`, chép từ bản 6 rồi sửa ở đó.

## Việc 2 · Vẽ lại Kiếm theo nét V4

[Bảy vũ khí đang dùng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/claude-kiem-6/vu-khi-goc.png) là hình pixel nhỏ, viền gần đen `#261820`, trong khi nét viền của người khoảng `#554f51`. Vì vậy vũ khí trông như dán vào. Giữ nhận diện của Kiếm: lưỡi xanh băng có vân, chắn vàng đính ngọc lục, chuôi chàm, đuôi vàng. Đổi sang dáng trường kiếm tiên hiệp mảnh hơn, nét và cách tô như người.

Số đo dưới đây tính trên khung 360, sau khi đã nhân tỉ lệ hướng phải. Vẽ ở cỡ gấp 3 trở lên.

| Phần | Kiếm cũ | Kiếm mới |
|---|---:|---|
| Tổng chiều dài | khoảng 170 px | 165–172 px |
| Bề ngang chắn | khoảng 44 px | 24–30 px |
| Bề ngang lưỡi | khoảng 18 px | 11–14 px |
| Bề dày cán | khoảng 9,5 px | 9–10 px, **giữ** để khớp bàn tay |
| Đoạn cán từ chắn tới đuôi | như cũ | **Giữ**, vì bàn tay lấp vừa đoạn này |

- Điểm nắm nằm đúng tâm tay (160, 203) và (143, 203), góc 137 và −160, như bản 6. Chiều dài thay đổi thì sửa điểm nắm trong `vi-tri.csv`, không dời bàn tay.
- Không sửa lớp tay đã duyệt. Chắn hẹp lại mà lộ mép ngón thì chỉnh hình kiếm.

Ảnh kèm prompt: ảnh 1 là người đang cầm Kiếm ở bản 6, để lấy nét và ánh sáng; ảnh 2 là Kiếm cũ phóng to; ảnh 3 là [tay và kiếm Đạo Ảnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/tay-dao-anh.png), hình 1 và 4.

```text
Image 1 = the character this weapon belongs to: match his line weight, line color, soft cel shading and light direction. Image 2 = the old sprite of the same sword: keep its identity (icy blue blade with engraved pattern, gold guard with a teal gem, dark indigo hilt, gold pommel), not its pixel style. Image 3 = swords of this game's other characters, for proportion.
Draw ONE straight xianxia jian, vertical, tip up, exact front view, no hand, no character. Slender and elegant: long narrow double-edged blade with a clear central ridge, small compact guard about twice the blade width, slim wrapped hilt, small pommel. Smooth clean painted lines, outline thin and dark warm grey like the character's outline, not black. Few clear details that still read when the sword is 60 pixels long. Light from the upper left.
No pixel art, no jagged edges, no thick black outline, no glow, no aura, no tassel, no text.
Uniform solid #FF00FF background.
```

Lưu `assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/kiem/`. Ghép vào người: chỉ thay Kiếm trong một bản sao ở `v4-vu-khi-1/cam/`, hai hướng cộng hướng trái lật, đủ 8 khung.

## Tiêu chí hoàn thành

**Việc 1**

- [ ] Đặt cạnh cột 1 của [ảnh ghép thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/claude-kiem-6/the-chon.png): cùng tư thế, cùng góc vũ khí.
- [ ] Phóng 6 lần: cán bút và thân cung đi xuyên qua lòng tay. Cung xuống đủ bốn ngón, trục nắm lệch thân cung tối đa 10 độ, cổ tay liền tay áo.
- [ ] Dây cung ở trên, không cắt qua ngón. Vũ khí lệch tay tối đa 1 px, không quá y 318, không che mặt.
- [ ] Đủ 168 khung, trái là ảnh lật của phải, [đo nét màu](../do-net-mau.py) `ok`. Mọi khung ngoài ba tư thế này và hướng trái của chúng giống bản 6 từng điểm ảnh.

**Việc 2**

- [ ] Đạt bảng số đo trên. Chạy [đo nét màu](../do-net-mau.py) riêng trên ảnh Kiếm: `ok`, màu viền gần `#554f51` hơn `#261820`.
- [ ] Phóng 6 lần: kiếm và người như cùng một người vẽ, không răng cưa, không viền hồng. Bàn tay vẫn khít cán, khe tới chắn tối đa 3 px.
- [ ] Ở cỡ trong game vẫn nhận ra ngay là kiếm, trên cả cỏ lẫn đường đá.

**Kèm khi giao lại Claude:** ảnh so bản 6 và 7 cho ba tư thế; ảnh so Kiếm cũ và mới ở cỡ lớn và cỡ trong game; GIF quay người thường và chậm ¼; `vi-tri.csv`; prompt đã dùng.

## Đã kiểm và chưa kiểm

- Claude đã ghép thử ba tư thế ở khung 0 và nhìn phóng to: Cung phải, Bút phải ổn. Chưa ghép đủ 8 khung.
- Số đo Kiếm cũ lấy từ ảnh gốc của game nhân tỉ lệ đang dùng, làm tròn.
- [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) và #74 đã sửa theo tư thế được chọn. #319 vẫn chờ #74 đóng. Chưa chạy gì trong game.

## Tiếp theo

- Claude kiểm. Đạt thì giao sáu vũ khí còn lại theo mẫu Kiếm, chia cho subagent. Cung vẽ mới **bỏ mũi tên** khi đứng yên.
- Vẽ Quạt mới nhỏ hơn quạt cũ thì phải vá lại vải ngực ở hướng xuống: miếng vá hiện nay bị kéo sọc, đang nhờ quạt che.
- Đủ bảy món thì chủ dự án duyệt Phase 1D một lần, rồi mới mở [Phase 2](../phase-v4.md#các-phase). Việc khác giữ theo [bảng trạng thái](../../README.md).

## Không được ghi đè

`v4-nam-cam-6/` và [các tệp trong bản 156](156-claude-sua-cung-but.md#không-được-ghi-đè), `src/client/trang-suc/` của repo game. Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
