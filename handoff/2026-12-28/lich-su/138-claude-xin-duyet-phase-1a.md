# Duyệt Phase 1A · Thế đứng, hạ người, ngồi thiền của nam · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Claude kiểm [bản 5](137-codex-kiem-phase-1a-ban-5.md) của [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) và thấy đạt. Trả lời một câu: **"Duyệt Phase 1A"**, hoặc ghi chỗ cần sửa. Duyệt chỉ mở [Phase 1B: nhịp thở](139-claude-phase-1b-ban-3.md), hình [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).

## Xem gì

- [Ảnh so sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5/so-sanh.png): từ trái sang là mẫu gốc, đứng, hạ người, ngồi thiền, đứng hướng phải. Hàng dưới là cỡ 90 px và bóng đen.
- [GIF đứng, hạ người, ngồi thiền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5/afk.gif).

Ảnh chỉ có trên máy chủ dự án vì chưa duyệt.

## Cần biết khi duyệt

- **Đứng hướng xuống khác mẫu gốc ít.** Một tay đã chắp sau lưng, chân hơi tách, nhưng ở cỡ 90 px nhìn vẫn gần giống. Nếu bạn vẫn thấy khép nép thì ghi "đứng hướng xuống cần mở hơn". Hướng phải khác rõ hơn.
- Bốn hình này là hình tĩnh nên người chưa thở. Nhịp thở làm ở Phase 1B.
- GIF chỉ có một khung chuyển giữa đứng và ngồi, để xem ba dáng có hợp nhau không. Chuyển động mượt làm ở Phase 4.
- Chưa ghép vũ khí, chưa chạy trong game.

## Đã kiểm

- Mép áo cạnh tua vàng là một đường liền, tua hết vệt đen. Đốm mờ cạnh bàn tay đã hết, viền tay áo chạm tay. Xem ở mức phóng 12 lần trên nền xanh và nền tối.
- So với bản 4, hình hạ người chỉ đổi 250 điểm ảnh trong hai vùng cần sửa. Ba hình còn lại trùng từng byte, cả cỡ 800 và 360.
- [Script nét và màu](../do-net-mau.py) đạt 4/4.

## Khi duyệt xong

Claude ghi câu duyệt vào [duyet.md](../../duyet.md), đổi ảnh gốc trong [bản giao Phase 1B](139-claude-phase-1b-ban-3.md) từ `v4-nam-4/` sang `v4-nam-the-dung-5/dung/`, rồi giao Codex. Không thay bộ đang dùng.

Ghi lại cho lúc ghép vũ khí: tâm lòng bàn tay phải của `dung/right` khoảng (95, 470), trên bản 360 là (147, 202).

Việc khác giữ nguyên theo [bảng trạng thái](../../README.md). Không ghi đè `v4-nam-the-dung-1/` đến `v4-nam-the-dung-5/`, `v4-nam-4/`, `v4-nam-mem-1/` đến `v4-nam-mem-3/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game.
