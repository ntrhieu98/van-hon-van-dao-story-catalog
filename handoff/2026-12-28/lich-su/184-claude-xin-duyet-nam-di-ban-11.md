# Duyệt Phase 2 · Nam đi, tay phải vung tự nhiên · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Xong.** Chủ dự án trả lời 28/12/2026: "ok nhưng xem lại pose lúc afk đi, di chuyển mà tay trái để sau lưng hơi lạ (studio game review cho gợi ý)". [Gợi ý của Claude](185-claude-goi-y-tay-trai.md).

Bạn chê bản 8: "Chưa ổn, dáng đi tay phải tự nhiên". Codex đã vẽ mới tay phải cho cả 16 khung và sửa ba lần, ra bản 11. Tay giờ vung ra sau rồi ra trước thân, ngược nhịp với chân, khuỷu gập và bàn tay thả lỏng. Đầu, thân và chân giữ như bản 8. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

**Xem hình:**

- [GIF bản 8 cạnh bản 11, tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/ban-8-va-11-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/ban-8-va-11-4.gif): hai cột trái là hướng phải, hai cột phải là hướng xuống. Hàng dưới là cỡ trong game.
- [Ảnh đủ 16 khung, bản 10 và 11](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/so-sanh.png).
- [Bản khung xương](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/so-sanh-3.png), hàng dưới cùng, để chọn kiểu chân. Tay trong ảnh này vẫn là tay cũ.

Hình chỉ có trên máy bạn vì chưa duyệt.

## Cần bạn trả lời một câu

- **"Duyệt Phase 2, bản 11"** (Claude đề xuất): giữ chân bản 8, vạt áo bay theo bước. Codex vẽ tiếp hướng trái và lên theo kiểu này.
- **"Duyệt tay bản 11, chân khung xương"**: chân bước đều và đúng khớp hơn, nhưng áo rủ thẳng nên trông cứng hơn. Codex phải ghép tay mới vào chân này và sửa đuôi tóc, rồi bạn xem lại một lần nữa.
- **Ghi chỗ cần sửa**, nếu vẫn chưa ưng.

Duyệt chỉ mở [Phase 3](../phase-v4.md), hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).

## Kết quả kiểm bản 11

| Câu studio | Kết quả |
|---|---|
| Sống động, dáng | Đạt: lưng thẳng, thong thả, tay trái chắp sau lưng |
| Chuyển động | Đạt trên khung tách: tay ra sau ở phải 0–1, ra trước ở 3–6; khung 7 về 0 không nhảy |
| Trang bị | Chưa ghép lại vũ khí lên khung đi mới. Thế cầm Phase 1D không đổi |
| Đồng bộ | Đạt ở cỡ trong game. Màu da, vải, độ đậm nét và cỡ tay khớp thế đứng |
| Nổi bật | Đạt ở cỡ 90 px trên cỏ |

Trong [tám lỗi A–H](182-claude-nam-di-ban-11.md#sai-ở-đâu) của bản 10, A–F đã hết khi phóng 2 lần. G và H còn sót nhẹ. [Ảnh phóng 4 lần các chỗ còn sót](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/con-sot.png), không thấy ở cỡ trong game:

- Phải 3–6: ngọn tóc sau vai mềm và nhòe hơn tóc gốc. Phải 4–5 còn một vệt tóc mảnh sát tay áo.
- Phải 0: một chấm đen nhỏ ở mép áo dưới đai.
- Xuống 0–1: bàn tay đủ ngón nhưng nếp ngón nhạt. Mép trái đai có nấc nhỏ.
- Cả hai hướng: vạch trắng đứt đoạn dày 1 px ngay dưới đai.

Đã ghi vào [danh sách dọn trước khi "merge V4"](../phase-v4.md#ghi-lại-để-sau). Không sửa thêm trong phase này vì đã đủ ba lần theo [luật phase](../phase-v4.md#luật).

Claude chạy lại [đo tay](../do-tay.py): `ok` 16/16. Đo áo, vải tím và lỗ hở, nét màu là số của Codex, cũng `ok` 16/16.

**Chưa kiểm:** Claude chỉ xem GIF bằng cách tách khung, nên nhịp đi cần mắt bạn; chưa chạy trong game.

## Khi có câu trả lời

- **Bản 11:** Claude ghi câu duyệt vào [duyet.md](../../duyet.md), rồi viết yêu cầu Phase 3 cho Codex theo cách dựng của bản 11.
- **Chân khung xương:** Claude giao Codex ghép tay bản 11 vào `v4-nam-di-xuong-2` ở thư mục mới, bỏ mảng xám ở đuôi tóc khung 2–6, rồi đưa bạn xem lại.
- **Cần sửa:** Claude giao Codex sửa đúng chỗ bạn ghi, trong thư mục mới.

Giữ mọi việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Không ghi đè `v4-nam-di-8/` tới `v4-nam-di-11/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Bàn giao trước: [Codex giao kiểm bản 11](183-codex-kiem-nam-di-ban-11.md).
