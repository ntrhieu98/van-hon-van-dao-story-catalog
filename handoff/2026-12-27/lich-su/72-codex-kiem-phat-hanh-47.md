> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Kiểm và phát hành khung hành động người chơi · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lại bộ nam và nữ theo [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47) và [danh sách duyệt](../../duyet.md). Khi đạt, chạy `ship` theo [quy trình](../../../AGENTS.md#vòng-tự-động) và phát hành chung cho game. Hoàn tất khi gói mới có đủ 16 khung (mỗi người 4 ra đòn và 4 thi pháp), đã kiểm nội dung gói và có liên kết phát hành. Giữ nguyên gói `v0.1.4-assets`.

Trong `assets/imagegen/sheets/characters/`, Codex đã chép 8 ảnh `frames/cast-charf-*.png` và [ảnh tổng hợp nữ](../../../assets/imagegen/sheets/characters/nhan-vat/hanh-dong-charf.png) từ `ban-thu/hanh-dong-mac-dinh-5/charf/`, giữ giày trắng. Cả 9 tệp đều khớp từng byte qua `cmp`. SHA-256 và thời điểm sửa của 451 tệp khác trong `frames/` và `nhan-vat/` giữ nguyên.

Lượt này chỉ chép tệp. Điểm nắm vũ khí và prompt gốc vẫn ở `nam-tay.txt` và `prompt.txt` trong thư mục thử nữ. Chưa kiểm lại hình nam, ghép vũ khí, catalog hoặc gói phát hành. Chưa commit hay phát hành.

Không ghi đè các bản thử. Giữ tạo hình nam [#48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48) ở `ban-thu/v4-nam-4/`, chưa làm chuyển động. Giữ [các việc bị chặn và chờ duyệt](../../README.md#việc-và-trạng-thái).

[Bản giao chép khung nữ](71-claude-chep-khung-nu-47.md)
