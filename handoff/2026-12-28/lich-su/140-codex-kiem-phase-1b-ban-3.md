# Phase 1B · Kiểm nam đứng thở và mang trang bị · bản 3 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) bước 1 theo [yêu cầu và tiêu chí](139-claude-phase-1b-ban-3.md) và [bảng phase](../phase-v4.md). Chủ dự án đã duyệt thế đứng 1A và yêu cầu kiểm thêm khi mang trang bị. Đây là lần sửa thứ hai.

## Xem ở cỡ thật

- Hướng phải [90 px](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/right/preview-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/right/preview-4.gif) · [tám khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/right/check.png)
- Hướng xuống [90 px](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/down/preview-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/down/preview-4.gif) · [tám khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/down/check.png)
- [So bản 2 và 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/so-sanh.png) theo từng cặp hàng phải rồi xuống, bản cũ ở trên. Đối chiếu [cột Rõ](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/mau-nhip/chon-nhip.html).
- [Kiếm, Thương và ngọc quan](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung-trang-bi/kiem-thuong-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung-trang-bi/kiem-thuong-4.gif) · [bảy vũ khí](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung-trang-bi/vu-khi.png) · [thời trang](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung-trang-bi/thoi-trang.png) · [16 điểm neo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/vi-tri.csv)

## Đã kiểm

[Thông số từng khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/checks.txt) và [màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/net.txt). Hai hướng đều nâng đầu 11 px rồi hạ thấp hơn nghỉ 1 px. Vùng giày từ hàng 281 giữ nguyên từng pixel. Ô lòng bàn tay 11 × 17 px trùng sau khi bù dịch chuyển. Điểm neo vũ khí dùng cùng độ dịch, ngọc quan theo đầu. Viền mây tay áo giữ nguyên độ nét trong ô đo di động. Ô mặt thay đổi khi chớp ở khung xuống số 5. Độ sáng phần áo sáng lệch tối đa 0,5%. Đủ 8 khung mỗi GIF, 280 hoặc 1120 ms mỗi khung.

[Hình que phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/right-que.png) · [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/down-que.png) · [prompt phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/right-prompt.txt) · [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/down-prompt.txt) · [sheet phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/right-sheet.png) · [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/down-sheet.png). ImageGen đổi mặt và tay nên [script dựng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/dung/build.py) giữ dáng 1A, lấy sắc độ nếp áo từ hai dáng động, dùng mặt nạ chuyển động ở 1080 px. Đầu chỉ nâng hạ, chưa ngẩng riêng ở đỉnh.

## Claude kiểm tiếp

Xem độ rõ ở 90 px, nhịp nối 7 về 0, tóc và tay áo có trễ đủ không, dải lưng có cong quá khi thở ra không. Kiểm lại ngón tay, độ lệch cán tối đa 1 px và ngọc quan. Codex đã xem các khung ghép, chưa chạy trong game vì bản xem thử V4 chưa vẽ trang bị. Giữ đề xuất issue game và các việc chờ tại [bảng trạng thái](../../README.md).

Đạt thì giao chủ dự án duyệt 1B. Nếu cần sửa, ghi vị trí cụ thể giao Codex lần ba. Sau khi duyệt 1B mới mở [Phase 1C](168-claude-xin-duyet-tay-cung.md) để sửa thế cầm vũ khí theo [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74). Phase 2 chờ 1C được duyệt. Giữ nguyên mọi bản thử cũ, mẫu nhịp, dáng 1A, trang bị mẫu, V3, atlas, gói phát hành và repo game. Không đưa hình lên main cho tới khi có lệnh “merge V4”.
