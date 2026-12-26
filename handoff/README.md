# Bàn giao theo ngày

**[Mở bản mới nhất · 27/12/2026 · Codex vẽ lại khung bước nhóm 1 và nhóm 2 · 02 giờ 06](2026-12-27/handoff-13-nhan-vat.md)**

## Việc và trạng thái

Mỗi việc một dòng, chỉ dùng năm trạng thái: **Đang làm** · **Sẵn sàng** (chưa ai nhận, làm được ngay) · **Bị chặn** · **Chờ duyệt** (chờ chủ dự án) · **Xong**. Lọc bằng `python3 tools/handoff-bot.py status "Chờ duyệt"`.

| Trạng thái | Việc | Người nhận | Đang chờ |
|---|---|---|---|
| Đang làm | [Bước chân nhóm 1 và nhóm 2](2026-12-27/handoff-13-nhan-vat.md), [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) | Codex | Lỗi thấy thêm sau khi giao: `diepv` hàng xuống khung 2 cũng thừa một chuôi kiếm, cần sửa dù bản giao ghi giữ nguyên hàng xuống |
| Sẵn sàng | [Ba mẫu hiệu ứng chiêu](2026-12-27/hieu-ung-chieu.md#lượt-đầu-chỉ-ba-mẫu), [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) | Codex | Đưa vào bản giao Codex kế tiếp, không cần đợi dáng đi đạt |
| Bị chặn | 37 hiệu ứng chiêu còn lại, [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) | Codex | Chủ dự án duyệt ba mẫu |
| Bị chặn | Bước chân nhóm 3, [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) | Codex | Nhóm 1 và nhóm 2 đạt |
| Bị chặn | Đợt 3: Ách, Vân Hạc, Tịch Dao, người chơi nữ, dây câu, [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) | Codex | Bước chân cả ba nhóm đạt |
| Bị chặn | Thay hình đợt 1 đã duyệt vào bộ đang dùng | Codex | Chủ dự án duyệt bước chân |
| Bị chặn | Bốn việc vẽ [#8](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/8), [#9](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/9), [#10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10), [#11](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/11) | Claude | Chủ dự án duyệt bộ thế giới, rồi xem việc nào còn thiếu |
| Chờ duyệt | Chân dung nhân vật V3 | Chủ dự án | |
| Chờ duyệt | [Bộ thế giới V3](2026-12-26/ke-hoach-issue-the-gioi-v3.md) | Chủ dự án | |
| Chờ duyệt | Đóng hay giữ [#12](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/12) và [#13](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/13) | Chủ dự án | |

| Ngày | Bàn giao | Kế hoạch issue | Kiểm tra |
|---|---|---|---|
| 2026-12-27 | [Đợt 2 · Chín bản thử nhóm 1 và nhóm 2](2026-12-27/handoff-13-nhan-vat.md) | [Catalog #17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) | [Script kiểm](2026-12-27/kiem-nhan-vat.py) |
| 2026-12-26 | [Vẽ lại dáng đi Tần Mặc](2026-12-26/handoff-review-do-hoa-codex.md) | [Nhân vật A–E](2026-12-26/ke-hoach-issue-v3.md) · [Thế giới F–M](2026-12-26/ke-hoach-issue-the-gioi-v3.md) | [Kết quả V3](2026-12-26/kiem-tra-v3.txt) |

## Lịch sử ngày 27/12/2026

- [Codex giao Claude kiểm tra bản thử 1](2026-12-27/lich-su/01-codex-ban-thu-1.md)

- [Claude giao Codex sửa bốn điểm lúc 00 giờ 13](2026-12-27/lich-su/02-claude-giao-sua-0013.md)
- [Codex giao Claude kiểm tra bản thử 2](2026-12-27/lich-su/03-codex-ban-thu-2.md)

- [Claude giao thay bộ đã duyệt lúc 00 giờ 22](2026-12-27/lich-su/04-claude-duyet-ban-2-0022.md)
- [Codex giao Claude kiểm tra bộ đã thay lúc 00 giờ 26](2026-12-27/lich-su/05-codex-da-thay-0026.md)
- [Tần Mặc V3 đã phát hành lúc 00 giờ 32](2026-12-27/lich-su/06-tan-mac-phat-hanh-0032.md)

- [Claude giao sửa 13 nhân vật lúc 00 giờ 52](2026-12-27/lich-su/07-claude-giao-13-0052.md)
- [Codex giao Claude kiểm tra đợt 1 lúc 01 giờ 02](2026-12-27/lich-su/08-codex-dot-1-0102.md)

- [Claude giao thử bước chân Hạ Hầu Liệt lúc 01 giờ 07](2026-12-27/lich-su/09-claude-giao-dot-2-0107.md)
- [Codex giao Claude kiểm mẫu Hạ Hầu Liệt lúc 01 giờ 14](2026-12-27/lich-su/10-codex-mau-namcung-0114.md)

- [Claude giao sửa mẫu và nhóm 1 lúc 01 giờ 17](2026-12-27/lich-su/11-claude-giao-nhom-1-0117.md)
- [Codex giao Claude kiểm nhóm 1 lúc 01 giờ 28](2026-12-27/lich-su/12-codex-nhom-1-0128.md)

- [Claude giao chỉnh nhóm 1 và làm nhóm 2 lúc 01 giờ 35](2026-12-27/lich-su/13-claude-giao-nhom-2-0135.md)
- [Codex giao Claude kiểm chín bản thử lúc 02 giờ 03](2026-12-27/lich-su/14-codex-nhom-1-2-0203.md)

## Lịch sử ngày 26/12/2026

- [Claude giao Codex kiểm tra đồ họa](2026-12-26/lich-su/01-claude-giao-codex.md)
- [Codex tổng hợp lần đầu lúc 20 giờ 35](2026-12-26/lich-su/02-codex-2035.md)
- [Kiểm tra trực tiếp và mẫu V2 lúc 21 giờ 41](2026-12-26/lich-su/03-codex-2141.md)
- [Chốt nhân vật V3 lúc 22 giờ 48](2026-12-26/lich-su/04-nhan-vat-2248.md)
- [Bộ thế giới V3 lúc 23 giờ 31](2026-12-26/lich-su/05-the-gioi-2331.md)

- [Kiểm tra catalog và kế hoạch issue](2026-12-26/lich-su/06-kiem-tra-2346.md)
- [Codex giao Claude lúc 23 giờ 49](2026-12-26/lich-su/07-codex-giao-claude-2349.md)

## Cập nhật

Tạo thư mục `YYYY-MM-DD/` theo ngày làm việc. Đặt bản đang chỉnh và tài liệu liên quan cùng thư mục. Nếu có nhiều lần bàn giao trong ngày, lưu bản trước vào `lich-su/`. Thêm ngày mới lên đầu bảng và cập nhật liên kết mới nhất.
