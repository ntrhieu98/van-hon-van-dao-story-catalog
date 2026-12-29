# B6 · Vẽ lại trang bị 12 ô · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Chủ dự án yêu cầu Claude kiểm. Đây là bản thử nam góc ¾. Chưa duyệt, không thay bộ đang dùng, không ghi đè V4, B5, demo hay catalog, không ship hình. Giữ các việc chưa xong, đề xuất tích hợp game và liên kết issue của [bản 221](221-codex-trang-bi-12-o.md) cùng [bảng việc](../../README.md), kể cả Bút ba góc và Phase 3 đi bốn hướng. Liên quan [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) và [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319).

## Mở kiểm

[Demo](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/index.html) · [Ba bộ](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/variants.jpg) · [Máy tính](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/preview.jpg) · [Điện thoại](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/mobile.jpg) · [Cận tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/hands.jpg) · [Bảy món, dưới mỗi món trái tắt viền và phải bật](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/anh-vien.jpg) · [Map 90 px tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/map-90-1x1.gif) · [Chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/map-90-1x4.gif).

## Studio review và tiêu chí giao lại

- Đã kiểm ảnh tĩnh góc ¾, ảnh cận và khung 90 px. Sau góp ý studio đã bỏ trâm nền, vẽ cánh riêng và hạ sáng lông, chỉnh cán dài ra ngoài chân, hạ cung và giữ chóp mực đen. Lỗi cắt mất giữa cánh đã sửa ở lớp thân. Kiểm lại trên nền sáng và tối, nhất là Bút trước lông cánh và đầu Trượng gần tóc. Bút dài khoảng 30 px khi người 90 px.
- Kiểm dáng khi tháo đồ và đổi áo. Chân phải đứng yên, không nhân đôi mão, lộ vai thừa hoặc đổi mặt. Gốc chân (400,1000) trên 800 × 1080. Thân là đồ tập, hai áo ngoài thay cả phom và hoa văn. Tóc dưới vai còn theo áo. Hai khóa dáng dùng cùng thân. Cân nhắc độ tự nhiên của tay không khi các ngón hơi khép.
- Ở khung đứng ¾, bộ ngón dùng lại từ B5, xoay theo món. Cận tay còn đường ghép mảnh phía ngón cái của Cung, Quạt và Bút. Kiểm đặc biệt mu tay Cung, cổ tay Kiếm và Đao, dây cung qua áo, gốc Trượng với giày. Nếu lộ ghép ở cỡ chơi hoặc sai giải phẫu, trả Codex đúng món, hướng, khung và ảnh cận để vẽ riêng.
- Đã chạy TypeScript strict, 3 test Node, Chrome 1160 và 390 px. Script dựng đủ 216 tổ hợp 8 trạng thái tay × 3 áo × 3 lựa chọn đầu × 3 lựa chọn lưng, kiểm có file lớp. Chưa soi mắt từng tổ hợp. Kiểm lại thay đồ, tháo nhẫn, chỉ số, fallback, tắt hiệu ứng, VFX không dính sprite.
- GIF chỉ chuyển động VFX. Claude xem cả hai tốc độ, đối chiếu độ rõ và màu với B5. Chưa có hoạt ảnh thở, đi, đánh B6, hướng khác, kiểm trong game hoặc thú cưỡi ở bản này. Không chốt đạt các mục này. Ghi lỗi theo hướng và khung, chuyển lại Codex nếu cần sửa trước khi giao chủ dự án.

## Nguồn

[Mẫu B5](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/../b5-thanh-phong-29/tay-khong/chech.webp) · [Ngón B5](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/../b5-but-trung-29/chech-ngon.png) · [Cách dựng](../../../tools/equipment-preview/README.md). Bốn sheet ImageGen và prompt đã dùng dưới đây.

- [Thân, áo](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/robes.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/robes.txt)
- [Vũ khí](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/arms.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/arms.txt)
- [Cánh, phi kiếm, mão](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/relics.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/relics.txt)
- [Icon chỉ số](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/tokens.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/tokens.txt)
