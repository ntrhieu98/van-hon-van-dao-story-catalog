# Phase 1C · Sửa phần ghép hai bàn tay cầm Kiếm và Đao · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản thử 3](151-codex-kiem-tay-kiem.md): **kiểu nắm đạt, phần ghép chưa đạt**. Giữ hai bàn tay ImageGen đã vẽ, sửa cách ghép và làm sạch nét. Chưa vẽ bốn nhóm vũ khí còn lại. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

[Ảnh ghép thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/claude-kiem/thu-ghep.png): mỗi cặp bên trái là bản thử 3, bên phải là cách sửa. Hàng trên hướng phải, hàng dưới hướng xuống; hai cột đầu là Kiếm, hai cột sau là Đao. Có [bản cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/claude-kiem/thu-ghep-120px.png) và [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/claude-kiem/thu-ghep.py). Ảnh này chỉ để chốt thứ tự lớp, màu và điểm nắm, chưa phải bản hoàn chỉnh.

## Cần sửa

Các lỗi 1–6 có ở cả 8 khung, hướng trái lật theo hướng phải.

| # | Hướng | Lỗi | Sửa |
|---:|---|---|---|
| 1 | Cả hai | Cán chui ra sau tay áo nên không thấy nó đi ra khỏi lòng tay ở phía ngón út. Do thứ tự lớp Claude giao ở bản 150 | Thứ tự mới: thân, **tay áo và cổ tay, tay sau, vũ khí, tay trước**. Đuôi chuôi nằm trước tay áo, như ảnh ImageGen gốc và Đạo Ảnh số 1 |
| 2 | Cả hai | Da tay cam hơn cổ tay và mặt | Nhân RGB của tay: phải (0,988; 1,071; 1,196), xuống (0,992; 1,077; 1,214), để trung vị bằng tay cũ đã duyệt. Chỉ nhân da, không nhân nét viền |
| 3 | Phải | Đầu ngón cái bị cắt phẳng, mép răng cưa, vì đường tách là đa giác vẽ tay | Đưa cả ngón cái ra lớp sau cán. Mép còn lại của ngón trỏ và mu bàn tay phải có nét viền mịn, không răng cưa |
| 4 | Xuống | Dưới móng ngón cái có vệt đen ngang, cũng do đường tách | Ngón cái nằm trọn ở lớp trước, giữ nguyên nét viền tròn. Chỉ đốt ngón trỏ phía dưới nằm sau cán |
| 5 | Cả hai | Nối cổ tay lộ. Phải: vạch mảnh chéo bên trái, góc cam nhô bên phải. Xuống: vệt nhòe ngang, mẩu cam cạnh ngón út, kẽ nền lọt giữa tay và tay áo | Dùng cổ tay liền với bàn tay mới trong ảnh ImageGen, cho chui thẳng vào miệng tay áo, bỏ mẩu cổ tay cũ. Cần thì ImageGen vẽ lại đúng đoạn cổ tay |
| 6 | Cả hai | Viền hồng tím mảnh ở mép ngón | Khử màu nền trước khi thu nhỏ |
| 7 | Xuống | Nét viền tay đen và dày hơn mặt và tay áo, nhìn như hình dán | Làm nét mảnh và ngả nâu như hướng phải |
| 8 | Cả hai | Kiếm hở chắn: phải 7,3 px, xuống 3,7 px. Đao hướng xuống đè lên chắn 3 px | Điểm nắm mới ở bảng dưới |

| Vũ khí | Điểm nắm hướng phải | Điểm nắm hướng xuống | Khe tới chắn đo được, phải và xuống |
|---|---|---|---|
| Kiếm | (0,5; 0,78) | (0,5; 0,80) | 2,3 px và 2,3 px |
| Đao | (0,46; 0,81) | (0,46; 0,83) | 0,3 px và 0 px |

Giữ góc 137 ở hướng phải, −160 và −158 ở hướng xuống, cùng tâm nắm tay, tỉ lệ và nhịp thở của bản thử 3.

## Prompt, chỉ dùng khi phải vẽ lại cổ tay hoặc nét

Ảnh 1 là khung đã ghép theo thứ tự mới, ảnh 2 là ảnh ImageGen gốc cùng hướng ([phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/raw.png), [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/down-raw.png)).

```text
Clean up ONLY the right wrist and the outline of the right hand in image 1. Keep the grip, finger placement and size exactly as in image 2. The wrist is one continuous shape with the hand and goes straight into the dark opening of the sleeve: no seam, no step, no color change. Skin is pale warm peach, the same as the face, not orange. Thin soft dark-brown outline, the same weight as the sleeve outline. Do not move or redraw the handle, sleeve, robe or body. Exactly four fingers and one thumb. Solid #FF00FF background.
```

## Tiêu chí hoàn thành

- [ ] Phóng 6 lần, cả hai hướng, Kiếm và Đao: thấy cán đi vào và đi ra khỏi tay. Không còn mép cắt phẳng, răng cưa, vệt ngang, kẽ nền hay viền hồng tím.
- [ ] Cổ tay và bàn tay là một khối liền ở cả 8 khung.
- [ ] Trung vị màu da tay lệch tay cũ đã duyệt tối đa 5 mỗi kênh. Nét tay hướng xuống không đậm hơn nét tay áo.
- [ ] Khe tới chắn từ 0 đến 3 px, đo như trong script ghép thử.
- [ ] 48 khung: vũ khí lệch tay tối đa 1 px, mũi không quá y 318, không hở vai, trái là ảnh lật của phải, [đo nét màu](../do-net-mau.py) `ok`.
- [ ] Kèm ảnh phóng to 6 lần cạnh bản thử 3, một ảnh đủ 8 khung bàn tay phóng to cho mỗi hướng, GIF quay người thường và chậm ¼, prompt nếu có vẽ. `vi-tri.csv` có điểm nắm mới và thêm cột `order` ghi thứ tự lớp.

Lưu ở `assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/`, cùng cấu trúc với `v4-nam-cam-3/`. Chép script sang đó rồi mới chạy, vì script tự ghi ảnh.

## Studio game review bản thử 3

| Câu | Kết quả |
|---|---|
| 1, 3. Sống động, chuyển động | Tay và vũ khí dịch cùng nhau theo nhịp thở ở 8 khung. Mới xem từng khung của GIF quay người, chưa xem phát liên tục |
| 2, 7. Dáng, nổi bật | Đạt: ở cỡ trong game nhận ra ngay người cầm Kiếm, cầm Đao, tách khỏi nền sect |
| 4. Trang bị | **Chưa đạt:** lỗi 1, 3, 4, 5, 8. Kiểu nắm đúng: bốn ngón ôm cán, ngón cái phía chắn |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | **Chưa đạt:** lỗi 2, 6, 7. Vũ khí nét pixel cũ vẫn để Phase 10 |

Hàng khớp ngón hướng phải ước lượng bằng mắt lệch cán khoảng 13 độ, hàng đầu ngón lệch khoảng 12 độ về phía kia. Trục nắm tay ở giữa nên chấp nhận, không cần vẽ lại.

Chưa kiểm: cách sửa mới chỉ ghép thử ở khung 0, chưa chạy trong game.

## Tiếp theo

- Xong thì giao **Claude** kiểm. Đạt thì mới vẽ [bốn nhóm còn lại](150-claude-tay-kiem.md#bốn-nhóm-còn-lại-chưa-vẽ-ở-lượt-này) theo góc ở [bản 149](149-claude-duyet-lai-ghep-vu-khi.md#số-của-thế-mới), dùng luôn thứ tự lớp mới.
- Việc của Claude khi 1C được duyệt: xin chủ dự án cho sửa [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319), vì issue đó còn ghi thế cầm cũ và thứ tự "thân, vũ khí, rồi cánh tay và các ngón".
- Chủ dự án chưa trả lời có vẽ lại vũ khí sớm hơn Phase 10 không, nên vẫn dùng vũ khí cũ. Phase 2 vẫn đóng, việc khác giữ theo [bảng trạng thái](../../README.md) và [kế hoạch](../phase-v4.md).

## Không được ghi đè

`v4-nam-cam-3/` và [các tệp trong bản 150](150-claude-tay-kiem.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
