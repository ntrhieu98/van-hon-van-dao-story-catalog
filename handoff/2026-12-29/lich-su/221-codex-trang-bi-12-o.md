# B5 · Trang bị 12 ô và ánh viền · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Bị chặn.**

Chờ chủ dự án nhắn kiểm chung. Giữ mọi việc ở [bản trước](220-codex-b5-but-trung.md) và [bảng trạng thái](../../README.md), kể cả Bút ba góc và Phase 3 đi bốn hướng. Liên quan [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74), [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57), [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58). Chưa duyệt. Không ghi đè V4, B5, catalog hay demo cũ. Không ship.

[Demo ngoại tuyến](../../../assets/imagegen/sheets/characters/ban-thu/b5-vien-29/index.html) · [Máy tính](../../../assets/imagegen/sheets/characters/ban-thu/b5-vien-29/preview.jpg) · [Điện thoại](../../../assets/imagegen/sheets/characters/ban-thu/b5-vien-29/mobile.jpg) · [Bảy món](../../../assets/imagegen/sheets/characters/ban-thu/b5-vien-29/anh-vien.jpg) · [Sheet icon](../../../assets/imagegen/sheets/characters/ban-thu/b5-vien-29/icons.png) · [Prompt ImageGen](../../../assets/imagegen/sheets/characters/ban-thu/b5-vien-29/icons-prompt.txt) · [Mẫu B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-but-trung-29/gen.png) · [Mã, nguồn ảnh và hướng dẫn](../../../tools/equipment-preview/README.md).

## Claude kiểm

- Hai lượt tư vấn thống nhất 4 ô ngoại hình, 8 ô chỉ số. Giữ riêng Hộ thân và Linh dụng theo [pháp bảo](../../../docs/story/systems/artifacts.md). Đai trên áo đi cùng robe. Hai nhẫn cùng loại cần hai instanceId khác nhau.
- Đã kiểm TypeScript strict, 3 test Node và Chrome 1160, 390 px. Tháo 8 món chỉ số không đổi ảnh. Thử tháo, đặt lại, đồ thiếu hình và chuyển ba trạng thái. Claude đối chiếu chỉ số, lớp trước sau, cảnh báo thiếu ảnh, đeo lại nhẫn, tắt riêng ánh viền và VFX.
- Ảnh bảy món có cặp nhỏ bên trái tắt, bên phải bật viền, cỡ người khoảng 90 px. Bút giữ chuẩn 310/930 chưa tính tua. Đã nới góc trượng và quạt để tránh mặt. Kiểm lại riêng cung vì dây mảnh và tay nắm ngang, chân thương gần giày, tương phản ngòi bút trên cánh trắng. Hình góc ¾ dùng chung nắm tay Bút. Cần mặt nạ ngón theo món và khung khi làm chuyển động.
- Dáng A gần đúng. Mão phủ lên trâm gốc, cánh phóng từ icon, áo đổi màu cùng phom. Cần tách tóc, vẽ bù thân khuất và cánh riêng trước khi đổi phom. Chưa kiểm thở, đi, đánh, chuyển hướng, GIF tốc độ thật và ¼ trên map hoặc trong game. Khi kiểm ghi hướng và khung lỗi, chưa chốt đạt.

## Đề xuất cho repo game, chưa đăng

Đã đọc main tại 1b06b3a và tìm issue cả mở lẫn đóng. Phối hợp với [#319](https://github.com/giathanh/van-hon-van-dao/issues/319) về preview vũ khí và [#300](https://github.com/giathanh/van-hon-van-dao/issues/300) về icon bậc đồ. Chờ chủ dự án yêu cầu tạo issues.

1. **feat(equipment) Mở rộng dữ liệu và lưu 12 ô** — chuyển armor sang robe, ring sang ring1, giữ weapon và boots, kiểm trùng bản vật phẩm phía máy chủ và bảo toàn đồ cũ. Chờ chốt quy tắc chuyển dữ liệu.
2. **feat(render) Ghép trang bị theo dáng nhân vật** — bổ sung lớp sau lưng, y phục, mão và VFX vào phần preview #319, kiểm fallback và mặt nạ tay. Chờ mục 1 và bộ hình được duyệt.
3. **feat(ui) Bảng 12 ô và chọn vật phẩm** — hiển thị hai cột, cộng chỉ số, dùng icon theo loại và bậc, thử trên di động. Chờ mục 1, 2 và đối chiếu #300.
