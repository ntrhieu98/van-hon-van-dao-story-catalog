# Chép 8 khung người chơi nữ đã duyệt, #47 · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đã duyệt người chơi nữ, giữ giày trắng, và duyệt tạo hình nam V4, xem [danh sách duyệt](../../duyet.md). Việc này chỉ chép tệp, không gọi ImageGen.

Chép nguyên byte từ `assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-5/charf/`, không xuất lại:

- 8 tệp `cast-charf-*.png` vào `assets/imagegen/sheets/characters/frames/`.
- `hanh-dong-charf.png` vào `assets/imagegen/sheets/characters/nhan-vat/`.

## Đạt khi

- [ ] 9 tệp mới giống hệt bản thử (`cmp`).
- [ ] Không tệp nào khác trong `frames/`, `nhan-vat/` thay đổi.

Điểm nắm vũ khí vẫn nằm ở `nam-tay.txt` của bản thử. Xong thì giao Claude kiểm và phát hành chung với 8 khung nam, [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47). Không commit, không phát hành.

Nam V4 giữ nguyên ở `v4-nam-4/`, chưa làm bộ chuyển động. Giữ [các việc đang chờ](../../README.md#việc-và-trạng-thái). Không ghi đè gói `v0.1.4-assets` và các bản thử.

Bản trước: [mời duyệt #47 và #48](70-claude-moi-duyet-47-48.md).
