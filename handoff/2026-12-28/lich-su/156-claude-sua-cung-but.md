# Phase 1C · Sửa tay cầm Cung và vá ngực khi cầm Bút · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản thử 5](155-codex-kiem-bay-vu-khi.md). **Vai, Kiếm, Đao, Thương, Trượng, Quạt và Bút hướng phải đạt: giữ nguyên, không vẽ lại.** Còn hai lỗi, phiên chính tự sửa, không chia subagent. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

Chép `v4-nam-cam-5/` thành `assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/` rồi sửa ở đó.

## Việc 1 · Bàn tay cầm Cung, cả hai hướng, 8 khung

[Bàn tay phóng 9 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/tay-9x.png), cột 3. Ở cùng tỉ lệ người, tay cầm Cung chỉ cao khoảng 13 px, tay cầm Thương cao khoảng 21 px. Ảnh vẽ gốc đẹp, nhưng `extract.py` ép tay nhỏ lại cho vừa đoạn cuốn xanh.

| Hướng | Lỗi |
|---|---|
| Phải | Tay teo nhỏ, dẹt, như tay trẻ con so với cẳng tay |
| Xuống | Tay teo nhỏ, ngón vỡ thành mảnh, kẽ xanh lam chẻ đôi bàn tay, không đọc ra nắm tay |

**Cách sửa: dùng lại bàn tay cầm Thương đã đạt** (`can/`), kèm lớp tay áo `can` tương ứng, không cần vẽ mới. [Claude đã ghép thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/thu-cung.png) bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/thu-cung.py): cột 1 là bản 5, cột 2–4 là tay Thương với cung nâng 4, 7, 10 px, cột 5 là tay gốc phóng to. Chọn trong khoảng cột 3–4.

- Tâm tay giữ (228, 174) hướng phải và (118, 176) hướng xuống. Góc cung giữ 14 và −4.
- Nâng cung 7–10 px so với tay, để mũi tên nằm ngay trên ngón cái, không bị tay che và không cắt qua ngón. Tay được che một phần hoa văn dưới đoạn cuốn xanh.
- Hướng phải có vài chấm tối ở cổ tay, vì chỗ nối hai lớp `sau` và `ngon` còn trong mờ nên lộ cánh cung phía sau. Làm đặc chỗ nối đó trong **bản sao** cho Cung, không sửa lớp `can` đang dùng cho Thương và Trượng.
- Nhịp thở giữ như Cung bản 5: tay và cung dịch cùng nhau.

## Việc 2 · Kẽ thủng ở ngực khi cầm Bút, hướng xuống

[Ảnh trên nền hồng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/ke-nguc.png), hàng 1: một mảng ngực áo bị thủng, thấy nền ở giữa cán bút, lọn tóc và ngón cái. Rõ nhất ở khung 0, 1, 5, 6, 7. [Bỏ bút ra](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/nguc-co-tay.png), hàng 1, thì thấy lỗ hình thang cạnh thẳng ở cả 8 khung.

Nguyên nhân: `assemble.py` xóa nguyên ô chữ nhật (155, 137)–(180, 161) của lớp tay áo để bỏ nắm tay cũ, xóa luôn phần vải ngực trong ô.

Sửa: chỉ xóa đúng hình nắm tay cũ, hoặc đắp lại vải ngực 1B phía sau bàn tay, có nếp nách. Quạt hướng xuống dùng chung ô xóa này, quạt đang che lỗ nên chưa lộ: vá luôn cả hai. Khe nền giữa tay áo rủ và vạt áo phía dưới bàn tay là khe tự nhiên, giữ nguyên.

## Tiêu chí hoàn thành

- [ ] Tay cầm Cung cao 19–22 px trên khung 360 ở cả hai hướng, cùng cỡ tay cầm Thương. Phóng 6 lần thấy đủ bốn ngón ôm cán, cung đi vào và đi ra khỏi tay, không vỡ ngón, không chấm tối ở cổ tay.
- [ ] Mũi tên và dây cung không cắt qua ngón, không bị tay che mất đoạn giữa. Cung không che mặt.
- [ ] Bút và Quạt hướng xuống, **bỏ vũ khí ra**, đặt trên nền hồng: ngực không còn lỗ ở cả 8 khung.
- [ ] Năm món còn lại và Bút hướng phải: khung hình giống bản 5 từng điểm ảnh.
- [ ] Đủ 168 khung: trái là ảnh lật của phải, vũ khí lệch tay tối đa 1 px, đáy không quá y 318, [đo nét màu](../do-net-mau.py) `ok`.
- [ ] Kèm `compare.png` cạnh bản 5, ảnh 8 khung của Cung hai hướng và Bút hướng xuống, GIF quay người thường và chậm ¼ của bảy món, `vi-tri.csv`.

Dùng lại tay Thương không ổn thì mới cắt lại từ `cung/raw.png` ở đúng cỡ 19–22 px. Không gọi ImageGen, trừ khi cả hai cách đều hỏng; khi đó kèm prompt đã dùng.

## Studio game review bản thử 5

| Câu | Kết quả |
|---|---|
| 1, 3. Sống động, chuyển động | Đạt trên 32 khung rời của [GIF quay người](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/turn-khung.png): tay và vũ khí dịch cùng nhau, đổi hướng không lệch cỡ. Claude chưa xem được GIF phát liên tục |
| 2. Dáng | Đạt: [vai](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/vai-8x.png) tròn, xuôi như 1B, hết đỉnh nhọn và chấm trắng |
| 4. Trang bị | **Chưa đạt** ở Cung cả hai hướng. Sáu món kia đạt: cán xuyên qua nắm tay, Bút cầm lỏng, Quạt có ngón trỏ dọc nan |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | **Chưa đạt** ở ngực thủng khi cầm Bút hướng xuống. Màu da khớp. Vũ khí nét pixel cũ vẫn để Phase 10 |
| 7. Nổi bật | Đạt: ở [cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/small.png) nhận ra ngay cả bảy món. [Người phóng to](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/nguoi.png) |

Claude đo lại bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/claude-kiem/xem.py): 56 khung trái là ảnh lật của phải, đáy thấp nhất y 318, lớp tay Kiếm và Đao giống bản 4 từng byte. Số đo vai, màu da và nét lấy theo log của Codex. Góc trục ngón chỉ nhìn bằng mắt, chưa đo. Chưa chạy trong game.

## Tiếp theo

- Xong thì giao **Claude** kiểm Cung, Bút, Quạt. Đạt thì Claude mời chủ dự án duyệt Phase 1C.
- Khi 1C được duyệt, Claude xin chủ dự án cho sửa [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319), vì issue đó còn ghi thế cầm và thứ tự lớp cũ.
- Chủ dự án chưa trả lời có vẽ lại vũ khí sớm hơn Phase 10 không, nên vẫn dùng vũ khí cũ. Phase 2 vẫn đóng, việc khác giữ theo [bảng trạng thái](../../README.md) và [kế hoạch](../phase-v4.md).

## Không được ghi đè

`v4-nam-cam-3/`, `v4-nam-cam-4/`, `v4-nam-cam-5/` và [các tệp trong bản 150](150-claude-tay-kiem.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
