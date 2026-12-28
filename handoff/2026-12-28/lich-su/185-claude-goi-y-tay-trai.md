# Phase 2 · Gợi ý cho tay trái khi đi và khi đứng · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Xong.** Chủ dự án chọn 28/12/2026: "A". [Bản 12](186-claude-nam-di-ban-12.md).

Bạn trả lời [bản 11](184-claude-xin-duyet-nam-di-ban-11.md): "ok nhưng xem lại pose lúc afk đi, di chuyển mà tay trái để sau lưng hơi lạ (studio game review cho gợi ý)". Claude hiểu là tay phải và chân của bản 11 đã ổn, còn tay trái lúc đi và dáng đứng afk cần xem lại. Chưa ghi vào `duyet.md` vì Phase 2 còn sửa. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62).

## Nhìn lại theo mục studio

- **Đi, hướng xuống:** một tay vung, khuỷu kia ghim cứng, nên thân trên lệch và như đang giấu tay.
- **Đi, hướng phải:** tay trái bị thân che hết, nhìn như người một tay.
- **Đứng, hướng xuống:** ổn. Người đứng yên thì chắp tay sau lưng đọc ra ngay là ung dung.
- **Đứng, hướng phải:** cũng không thấy bàn tay trái, vì tay áo phải che đúng chỗ đó.

## Gợi ý

| | Khi đi | Được | Mất |
|---|---|---|---|
| **A (đề xuất)** | Thả tay trái, vung ngược nhịp tay phải, biên độ khoảng ⅔ | Cân, tự nhiên, cả hai hướng đều thấy đủ hai tay | Vẽ thêm 16 lớp tay |
| B | Tay trái gập nhẹ trước bụng, tay áo rủ | Chất thư sinh | Che đai và tua, hướng phải dễ rối với tay phải |
| C | Giữ sau lưng, giảm vung tay phải | Ít việc nhất | Vẫn là điểm bạn thấy lạ |

[GIF nháp cách A, tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/hai-tay-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/hai-tay-4.gif) · [đủ 16 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/hai-tay.png). Claude ghép bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/hai-tay.py) từ lớp tay phải có sẵn, chỉ để xem nhịp, **không phải hình cuối**. Nháp còn ba chỗ Codex phải làm đúng: hướng phải tay trái chưa ló ra trước bụng ở khung 0–1; hướng xuống bàn tay trái che tua vàng ở khung 0–2; vai trái còn vết ghép.

**Khi đứng afk:** đề xuất giữ tay trái sau lưng như đã duyệt ở Phase 1A. Đứng thì chắp tay, bước đi thì thả ra, hai trạng thái phân biệt rõ. Đổi thành buông cả hai tay thì dễ về lại dáng khép nép và phải làm lại 16 khung thở. Nếu muốn chỉnh, chỉ thêm ở hướng phải bàn tay trái ló ra sau eo.

**Nối đứng sang đi:** bắt đầu từ khung 2, lúc hai tay đều ở gần hông, để tay trái đỡ nhảy từ sau lưng ra. Codex làm GIF đứng, đi, đứng để kiểm trước khi giao code game.

## Cần bạn trả lời một câu

- **"Làm A"**: đi vung hai tay, đứng giữ nguyên.
- **"Làm A, sửa cả đứng hướng phải"**: thêm bàn tay trái ló ra sau eo khi đứng.
- **"Làm B"**, **"Làm C"**, hoặc ghi ý khác.

## Khi có câu trả lời

Claude giao Codex bản 12 vào thư mục mới, dựng trên bản 11: giữ nguyên lớp tay phải và chân, chỉ thêm tay trái. Phần sót của bản 11 vẫn ở [danh sách dọn](../phase-v4.md#ghi-lại-để-sau).

**Chưa kiểm:** Claude xem nháp bằng ảnh tách khung, chưa xem phát liên tục; chưa thử với vũ khí hay trong game.

Giữ mọi việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Không ghi đè `v4-nam-di-8/` tới `v4-nam-di-11/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
