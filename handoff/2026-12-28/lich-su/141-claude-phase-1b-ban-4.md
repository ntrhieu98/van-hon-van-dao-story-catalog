# Phase 1B · Nam đứng thở: sửa đai, nơ và cách vải lay · bản 4 · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 3](../lich-su/140-codex-kiem-phase-1b-ban-3.md) của [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62): **nhịp thở đạt, còn bốn lỗi ở đai và vải nên chưa giao chủ dự án**. Đây là lần sửa thứ ba, cũng là lần cuối theo [luật phase](../phase-v4.md). Chỉ sửa bốn lỗi dưới, không vẽ lại từ đầu.

## Studio game review bản 3

Theo bảy câu trong [AGENTS.md](../../../AGENTS.md#studio-game-review-đồ-họa). Xem từng khung ở cỡ 90 px [trên nền tông môn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/loi-ban-3/tren-map.png): hàng 1 và 2 là tám khung đứng, hàng 3 là khung đi cũ và Linh Hồ.

| Câu | Kết quả |
|---|---|
| 1. Sống động | Đạt. Vai và đầu nhấc rõ, tóc và tay áo trễ sau ngực |
| 2. Dáng | Khung 0–2 và 7 đạt. **Chưa đạt ở khung 3–6:** áo phồng ngang đùi làm người như ưỡn hông, rõ nhất ở hướng phải |
| 3. Chuyển động | Nối 7 về 0 đạt: đổi ít nhất trong cả nhịp. **Chưa đạt:** dải lưng cong giữa thân, như bị gió thổi ngang thay vì rủ xuống |
| 4. Trang bị | Vũ khí đi theo tay, đạt phần của phase này. Tay chưa nắm cán: [Phase 1C](168-claude-xin-duyet-tay-cung.md) |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | Màu và nét khớp dáng 1A đã duyệt. Khung đi cũ còn ngả nâu ở tóc: Phase 2 |
| 7. Nổi bật | Đạt, tách khỏi cỏ và đường đất |

## Giữ nguyên từ bản 3

Các phần này đã đạt, lấy nguyên số trong `v4-nam-mem-3/dung/pose.py` và `build.py`:

- Đầu nhấc 11 px rồi hạ quá mức nghỉ 1 px, tám khung × 280 ms, chớp mắt ở khung xuống số 5.
- Bàn tay phải và vũ khí: Claude đo lại cả 16 khung, bàn tay trùng từng điểm ảnh với `vi-tri.csv`, đầu cũng khớp. Giữ nguyên tệp này.
- Giày đứng yên, tóc lay trễ, nếp áo ở ngực, mặt và viền mây tay áo.

## Bốn lỗi cần sửa

[Ảnh khoanh lỗi](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/loi-ban-3/loi.png), số trong ảnh khớp với bảng. Tọa độ trên khung 360.

| Số | Ở đâu | Thấy gì | Phải thành |
|---:|---|---|---|
| 1 | Hướng xuống, khung 3–5, hai đầu đai: x 155–167 và 198–208, y 146–174 | Mép đai xé răng cưa, có mảng xám đen loang trong khe giữa tay và eo | Mép đai liền như khung 0, trong khe chỉ có nền trong suốt hoặc tóc phía sau |
| 2 | Hướng xuống, khung 3–5, nơ vàng: x 188–206, y 160–178 | Vòng nơ bị bóp thành hình cái sừng | Nơ và khóa đai giữ nguyên hình khung 0, chỉ dịch theo đai |
| 3 | Hai hướng, khung 3–6, dải lưng xanh | Phồng ở giữa: ở y 215 lệch 11–12 px, ngọn chỉ lệch 5 px, thành chữ S | Gốc đứng yên, càng xuống càng lay nhiều, ngọn lay nhiều nhất 10–12 px |
| 4 | Hai hướng, khung 4–6, thân áo dưới đai | Áo phồng ngang đùi rồi thu lại ở gấu, nhìn như đẩy hông | Đường áo từ đai xuống gấu là một nét mềm, gấu lay nhiều nhất 8 px, không có chỗ phồng ở giữa |

## Nguyên nhân và cách làm

`build.py` kéo giãn một ảnh phẳng. Tay và đai dịch khác nhau nên vùng giữa bị xé (lỗi 1, 2). Độ lay của vải lại mạnh nhất ở y 202–227 rồi bị ép về 0 trước y 277 (lỗi 3, 4). Chỉnh số trong cùng cách làm sẽ không hết, cần **tách lớp**:

1. Tách từ khung nghỉ 1A ở 1080 px, từ sau ra trước: tóc sau, tay trái, quần và giày, thân áo, đai cùng khóa và nơ, dải lưng, ngọc và tua, tay phải, đầu.
2. Chỗ bị lớp trước che thì vẽ bù bằng ImageGen: áo sau tay phải, áo sau dải lưng và tua, ống quần sau gấu áo. Chỉ lấy phần bù, không lấy lại mặt hay tay.
3. Đai, khóa và nơ là **một khối cứng**: chỉ dịch theo hông (4 px), không kéo giãn.
4. Dải lưng, tua và thân áo dưới đai: độ lay = biên độ × (khoảng cách tới gốc ÷ chiều dài)^1,5, gốc bằng 0, ngọn lớn nhất. Dải lưng trễ 2 khung, gấu áo trễ 1 khung như bảng ở [bản 139](../lich-su/139-claude-phase-1b-ban-3.md). Tua xoay quanh hạt ngọc, không kéo giãn.
5. Quần và giày đứng yên dưới gấu áo.
6. Tay phải và tay trái dịch cả lớp, xoay nhẹ quanh vai, không bẻ góc ở vai và khuỷu.

Làm hướng xuống trước vì có đủ bốn lỗi, đạt rồi mới làm hướng phải. Phần vẽ bù dùng prompt sau, nền `#FF00FF`:

```text
Image 1 = locked character. Image 2 = the same image with the area to fill marked in flat green.
Fill ONLY the green area with what lies behind it: [plain ivory robe with soft vertical folds | ivory trousers gathered above the dark boots]. Continue the existing folds, colors #F3E6DA range, thin smoky indigo lines and soft shading of image 1.
Do not add any arm, hand, belt, sash, tassel, pattern or new detail. Everything outside the green area stays identical: face, hair, robe, boots, canvas, position.
```

Lưu `ban-thu/v4-nam-mem-4/dung/`, cùng cấu trúc bản 3, và `v4-nam-mem-4/dung-trang-bi/`. Lưu riêng từng lớp trong `dung/lop/`, bắt buộc có `right-tay-phai.png`, `right-than.png`, `down-tay-phai.png`, `down-than.png`: [Phase 1C](168-claude-xin-duyet-tay-cung.md) dùng lại thân không có tay phải.

## Tiêu chí hoàn thành

- [ ] Phóng 5 lần vùng đai ở cả 16 khung: mép đai liền, không còn mảng xám trong khe, vòng nơ giống khung 0.
- [ ] Đo dải lưng hướng xuống ở y 185, 200, 215 và ngọn: độ lệch so với khung 0 tăng dần, lớn nhất ở ngọn, 10–12 px. Hướng phải làm tương tự.
- [ ] Bóng đen của thân áo không phồng giữa đai và gấu ở khung 4–6.
- [ ] Không hở nền, không thấy hai lớp chồng nhau ở vai, eo, gấu áo.
- [ ] Đặt tám khung lên nền tông môn như ảnh trên, ở cỡ 90 px: khung 3–6 không ưỡn hông, dải lưng rủ xuống.
- [ ] Nhìn GIF 90 px vẫn thấy rõ đang thở, không yếu hơn bản 3. Khung 7 về 0 không giật.
- [ ] Bàn tay vẫn khớp `vi-tri.csv`, giày lệch 0 px, mọi khung `ok` với [script nét màu](../do-net-mau.py).
- [ ] Có GIF tốc độ thật và chậm ¼, ảnh ghép Kiếm và Thương, ảnh so với bản 3 phóng lớn vùng đai, prompt đã dùng.

## Xong thì giao lại

Giao **Claude** kiểm. Đạt thì Claude mời chủ dự án duyệt 1B. Vẫn còn lỗi thì Claude giao chủ dự án chọn, không sửa vòng thứ tư. Không mở Phase 1C hay Phase 2.

## Claude đã kiểm và chưa kiểm

Đã xem 16 khung phóng lớn, bảng thời trang, ảnh ghép Kiếm, Thương và ảnh trên nền map; đo đầu, tay, giày, dải lưng. Vũ khí đi theo tay, ngọc quan đi theo đầu, không che mặt. Thế cầm chưa tự nhiên là việc của Phase 1C. Xem GIF bằng cách mở từng khung, chưa xem lúc chạy liên tục. Chưa chạy trong game, vì bản xem thử V4 chưa vẽ trang bị ([game #319](https://github.com/giathanh/van-hon-van-dao/issues/319)).

Việc khác giữ theo [bảng trạng thái](../../README.md).

## Không được ghi đè

`v4-nam-mem-1/` đến `v4-nam-mem-3/`, `v4-nam-mem-4/loi-ban-3/`, `v4-nam-the-dung-1/` đến `v4-nam-the-dung-5/`, `v4-nam-the-dung-5-trang-bi/`, `v4-nam-4/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
