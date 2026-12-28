# Duyệt Phase 2 · Nam đi, vung cả hai tay · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Xong.** Chủ dự án trả lời 28/12/2026: "Duyệt Phase 2, bản 13". [Phase 3](../nam-di-ban-15.md).

Bạn chọn cách A: đi thì thả tay trái ra và vung, đứng thì vẫn chắp sau lưng. Codex đã vẽ tay trái cho cả 16 khung và sửa một lần, ra bản 13. Tay phải và chân giữ y nguyên bản 11 mà bạn đã "ok". Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

**Xem hình:**

- [GIF bản 11 cạnh bản 13, tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/ban-11-va-13-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/ban-11-va-13-4.gif): hai cột trái là hướng phải, hai cột phải là hướng xuống. Hàng dưới là cỡ trong game. GIF mở đầu bằng thế đứng rồi mới đi, để bạn xem lúc chuyển có giật không.
- [Ảnh đủ 16 khung, bản 11 và 13](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/so-sanh.png).

Hình chỉ có trên máy bạn vì chưa duyệt.

## Cần bạn trả lời một câu

- **"Duyệt Phase 2, bản 13"** (Claude đề xuất): Codex vẽ tiếp hướng trái và lên theo kiểu này.
- **"Duyệt, thêm khung chuyển"**: nếu bạn thấy lúc từ đứng sang đi, tay trái từ sau lưng hiện ra bị giật. Codex vẽ thêm một khung cho mỗi hướng.
- **Ghi chỗ cần sửa**, nếu vẫn chưa ưng.

Duyệt chỉ mở [Phase 3](../phase-v4.md), hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).

## Kết quả kiểm bản 13

| Câu studio | Kết quả |
|---|---|
| Sống động, dáng | Đạt: lưng thẳng, thong thả, không còn như giấu tay |
| Chuyển động | Đạt trên khung tách: hướng phải, tay trái ra trước ở khung 0–1, ra sau ở 3–6, ngược nhịp tay phải. Hướng xuống hai tay so le |
| Bàn tay | Đạt: tay trái nhìn đúng là tay trái, ngón thả lỏng |
| Đồng bộ | Đạt ở cỡ trong game. [Ba lỗi của bản 12](188-claude-nam-di-ban-13.md#sai-ở-đâu) đã hết: lọn tóc trước vai đủ dài và nhọn, viền thân liền tới đai, cửa tay không còn ám tím |
| Nổi bật | Đạt ở cỡ 90 px trên cỏ, thấy rõ hai tay |
| Trang bị | Chưa ghép vũ khí lên khung đi. Thế cầm Phase 1D không đổi |

[Ảnh phóng 4 lần các chỗ còn sót](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/con-sot.png), không thấy ở cỡ trong game, đã ghi vào [danh sách dọn](../phase-v4.md#ghi-lại-để-sau):

- Phải 5: đốm xám nhỏ giữa các ngón tay trái, do bước khử tím.
- Xuống 4–5: mép sau của đai lộ ra thành góc nhọn nhỏ. Cả 8 khung có vệt nhòe ngắn ngay dưới góc đó.
- Xuống 0–7: vệt ngang rất nhạt trên bắp tay áo trái, chỗ nối tay với vai.

Claude chạy lại mọi bài đo trên bản 13: tay trái, tay phải, áo, vải và lỗ hở, nét màu đều `ok` 16/16, lọn tóc và cửa tay `ok` 8/8.

**Chưa kiểm:** Claude chỉ xem GIF bằng cách tách khung, nên nhịp đi và chỗ chuyển từ đứng sang đi cần mắt bạn; chưa chạy trong game.

## Khi có câu trả lời

- **Duyệt:** Claude ghi câu duyệt vào [duyet.md](../../duyet.md), rồi viết yêu cầu Phase 3 cho Codex theo cách dựng của bản 13, kèm [bài học đồ họa](../phase-v4.md#bài-học-đồ-họa-áp-dụng-từ-phase-3).
- **Thêm khung chuyển hoặc sửa:** Claude giao Codex vào thư mục mới, dựng trên bản 13.

Giữ mọi việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Không ghi đè `v4-nam-di-8/` tới `v4-nam-di-13/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
