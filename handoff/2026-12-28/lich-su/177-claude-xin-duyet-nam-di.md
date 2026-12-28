# Duyệt Phase 2 · Nam đi hướng phải và xuống · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Xong.** Chủ dự án chưa duyệt, 28/12/2026: "Chưa ổn, dáng đi tay phải tự nhiên". Claude giao sửa ở [bản 9](178-claude-nam-di-ban-9.md).

Dáng đi của nam đã xong ở hai hướng, mỗi hướng 8 khung. Hướng phải có hai kiểu để bạn chọn. Hướng xuống chỉ có một kiểu. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

**Xem ba hình:**

- [GIF cỡ lớn, tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/di-lon-1.gif): từ trái sang là bản 8, bản khung xương, hướng xuống. Có [bản chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/di-lon-4.gif).
- [GIF cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/so-sanh-1.gif): bên trái là bản 8, bên phải là bản khung xương.
- [Ảnh đủ 8 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/so-sanh-3.png): hàng trên là bản 8, hàng dưới là bản khung xương.

Hình chỉ có trên máy bạn vì chưa duyệt.

## Cần bạn trả lời một câu

**Hướng phải bạn chọn kiểu nào?** Trả lời một trong ba:

- **"Duyệt Phase 2, bản 8"** (Claude đề xuất): vạt áo bay theo bước chân, hợp chất tiên hiệp hơn. Codex vẽ tiếp hướng trái và lên theo kiểu này.
- **"Duyệt Phase 2, khung xương"**: chân và gối bước đều, đúng khớp hơn, nhưng áo rủ thẳng nên trông cứng hơn. Đuôi tóc còn mảng xám nhòe, Codex phải sửa thêm một lần trước khi sang phase sau.
- **Ghi chỗ cần sửa**, nếu chưa ưng cả hai hoặc chưa ưng hướng xuống.

Hai câu duyệt đều gồm cả hướng xuống bản 8. Duyệt chỉ mở [Phase 3](../phase-v4.md), hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).

## Kết quả kiểm

| Câu studio | Bản 8, phải và xuống | Khung xương bản 2, chỉ hướng phải |
|---|---|---|
| Sống động, dáng | Đạt: lưng thẳng, thong thả, tay trái chắp sau lưng | Đạt |
| Chuyển động | Đạt trên khung tách: hai chân đổi rõ, áo và tóc theo nhịp | Đạt trên khung tách: bước đều, áo ít bay |
| Trang bị | Đạt với đủ bảy vũ khí. [Bốn món Claude ghép thêm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/bon-mon-v4-nam-di-8.png) | Đạt với đủ bảy vũ khí. [Bốn món Claude ghép thêm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/bon-mon-v4-nam-di-xuong-2.png) |
| Đồng bộ | Đạt: hết áo hồng tím, hết đường hở ở vai | **Chưa đạt ở đuôi tóc**, khung 2–6. Áo, ủng, gối đã đúng |
| Nổi bật | Đạt ở cỡ 90 px trên cỏ và đá | Đạt, ở cỡ này khó thấy lỗi tóc |

Claude chạy lại [đo vải tím và lỗ hở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/claude/do-manh.py) và [đo áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.py): bản 8 `ok` 16/16, khung xương `ok` 8/8. Đo nét màu và chân trụ lùi 16–20 px mỗi khung là số của Codex.

**Còn sót ở bản 8**, chỉ thấy khi phóng lớn ảnh gốc 1080, gần như mất ở ảnh 360 và 120 dùng cho game: đuôi tóc hướng phải có vài nét viền rỗng ở khung 2–6; vai hướng xuống có đường đen trắng đứt đoạn dày 1 px; khe tóc hướng xuống có đốm xanh sẫm ở khung 0, 1, 3, 7. Đã ghi vào [danh sách dọn trước khi "merge V4"](../phase-v4.md#ghi-lại-để-sau). [Đuôi tóc ở ảnh 360, phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/toc-360.png): hàng trên là bản 8, hàng dưới là khung xương.

**Chưa kiểm:** GIF mới xem bằng cách tách khung, chưa xem phát liên tục, nên nhịp đi cần mắt bạn; chưa chạy trong game; chưa thử cánh, ngọc quan và vũ khí đeo lưng trên khung đi.

## Khi có câu trả lời

- **Bản 8:** Claude ghi câu duyệt vào [duyet.md](../../duyet.md), rồi viết yêu cầu Phase 3 cho Codex theo cách dựng của bản 8.
- **Khung xương:** Claude ghi câu duyệt, giao Codex bản 3 chỉ sửa đuôi tóc khung 2–6: bỏ mảng xám nhòe và viền rỗng, tóc ngọn nhọn như thế đứng. Kiểm đạt mới mở Phase 3 theo cách khung xương.
- **Cần sửa:** Claude giao Codex sửa đúng chỗ bạn ghi vào thư mục mới.

Giữ mọi việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Không ghi đè `v4-nam-di-8/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Bàn giao trước: [Codex giao kiểm](176-codex-kiem-nam-di-ban-8.md).
