# Kiểm bảy món B6 và bước đi B5 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm theo [yêu cầu 225 và hai prompt ImageGen đã dùng](225-claude-sua-mao-b6.md). Chưa đưa chủ dự án duyệt.

## Bạch Vân Bào ¾ · [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91)

- [B5 và ba trạng thái đầu trên ba áo](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/hats.png). Giữ búi, thu nhỏ và đặt lại hai mão gốc. Kiểm nền giữa cánh sen, chân mão và vị trí trâm.
- [Cận tay trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/hands.png) · [cạnh B5](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/b5-b6.png) · [90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/map-90.png). Theo thứ tự tay không, Kiếm, Thương, Đao, Trượng, Cung, Bút, Quạt. Đã giữ lá giáp gốc, nối viền từ đai xuống tà, rút tua Thương cách tay hơn 3 px ở 90 px. Tám tệp base giống hệt nhau. Giữ chiều dài theo bảng B6.
- Kiểm lại câu 2, 4, 6, 7, 9, 12. Chú ý dây Cung qua tay áo, đuôi Bút trên lớp lót xanh và mép Quạt so với cằm. Đao và Cung dùng tay Kiếm, Trượng dùng tay Thương. [Hai tay nâng mới](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/raised.png) dùng [áo giữa](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/robe.png) và mẫu Bút, Quạt của bản 225. [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/trial.cjs).
- Chỉ mở bảy món trên hai áo còn lại sau khi Claude kiểm đạt năm món mới. Chưa tích hợp giao diện, kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi hay chạy trong game.

## Đi phải · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)

[Tám khung](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-2/frames.png) · [tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-2/right-90-1x.gif) · [¼](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-2/right-90-4x.gif) · [script](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-2/walk.cjs).

- Khung 4 lùi chân trụ, khung 8 vẽ nguyên người từ khung 7 và 1. Giữ sáu dáng khác, lọc viền sáng, cố định tỉ lệ và dời dọc ±1 px. Đã xem từng khung và kiểm mỗi GIF có tám khung, 100 và 400 ms mỗi khung.
- Mũi giày trụ đo ở y 380–435, alpha trên 120, ô 444 px. Hai nửa vòng lần lượt 351 → 301 → 256 → 209 → 159 và 352 → 309 → 266 → 215 → 176. Quy về 90 px, hai bước liên tiếp lệch tối đa khoảng 2,6 px.
- Claude xem phát liên tục hai tốc độ, kiểm câu 3, 8, 12. Khung 8 nâng gối cao, tay xa vươn hơn khung 1, cần kiểm có giật khi chuyển 7–8–1. Soi viền tay và tua ở 1, 5 cùng giày xa khung 4. Chưa kiểm bóng hay trong game. Chưa mở hướng khác khi B5 chưa duyệt.

Giữ mọi mục kiểm chung, các phase bị chặn, việc chờ duyệt ở [bảng trạng thái](../../README.md#việc-và-trạng-thái) và [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng). Không ghi đè bản thử cũ hay mới, bộ V4, catalog hoặc bộ đang dùng. Không ship hình.
