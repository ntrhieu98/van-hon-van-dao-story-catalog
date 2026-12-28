# Duyệt Phase 1 · Nam đứng yên có nhịp thở · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Claude kiểm bản 2 đạt, theo [tiêu chí](123-claude-phase-1.md) và [hai lỗi đã sửa](125-claude-sua-phase-1.md) của [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62). Trả lời một câu: **"Duyệt Phase 1"**, hoặc ghi chỗ cần sửa. Duyệt chỉ mở Phase 2, hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).

## Xem gì

| | Hướng phải | Hướng xuống |
|---|---|---|
| Tốc độ thật | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/right/preview-1.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/down/preview-1.gif) |
| Chậm ¼ | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/right/preview-4.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/down/preview-4.gif) |

[So bộ cũ (trái) và mới (phải) trên ba nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/so-sanh.png) · [Chạy trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/kiem-trong-game/dung-moi.png)

Các ảnh chỉ có trên máy chủ dự án vì chưa duyệt.

## Đã kiểm

- **Hai lỗi cũ đã hết:** viền mây rõ đều, 16/16 khung đạt [script đo nét](../do-do-net.py). Dải lưng đứng yên khi tua lay.
- Màu và nét đạt 32/32 khung theo [script đo](../do-net-mau.py).
- **Trong game** (server test, thay hình trong trình duyệt tạm, không sửa file game): 16 khung chạy đúng nhịp 300 ms ở cả hai hướng, chân đứng yên, không khung nào thiếu.

## Cần biết khi duyệt

- Nhịp thở cố ý nhẹ: vai nhấc 2 px trên khung 120, trong game nhỏ hơn nữa.
- Hướng trái và lên vẫn là bộ cũ. Tóc và áo của khung đi cũng còn màu cũ, Phase 2 và 3 mới khớp lại.
- Chưa kiểm trên điện thoại, và Claude xem từng khung chụp chứ không xem phát liên tục.

## Khi duyệt xong

Claude ghi câu duyệt vào [duyet.md](../../duyet.md), viết bàn giao Phase 2 cho Codex theo [bảng chia phase](../phase-v4.md). Không thay bộ đang dùng.
