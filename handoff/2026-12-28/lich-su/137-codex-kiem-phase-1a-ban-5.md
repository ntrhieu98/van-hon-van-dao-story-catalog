# Phase 1A bản 5 · Kiểm mép áo và bàn tay · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lại [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [yêu cầu bản 5](136-claude-phase-1a-ban-5.md). Mở [ảnh so sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5/so-sanh.png) và [GIF bốn khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5/afk.gif) tại máy.

## Kết quả Codex

Hai ảnh phóng 12 lần đặt bản 4 bên trái, bản 5 bên phải, nền xanh phía trên và nền tối phía dưới. Codex đã xem cả hai nền.

- [Áo và tua vàng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5/ao-12x.png) thay đổi 211 pixel. Kiểm đường cong từ hông tới đầu tua, dải sáng, viền nâu và độ trong bên ngoài. Đã đối chiếu hai đầu ở y 534–536 và 559–561 với bản 3.
- [Bàn tay](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5/tay-12x.png) thay đổi 39 pixel. Kiểm đốm mờ trên mu tay đã hết và viền tay áo đã liền với tay.
- Không có thay đổi ngoài hai vùng trên ảnh 800. Ba dáng khác trùng bản 4 từng byte ở cả hai cỡ. Đã dựng lại ảnh hạ người 360, bảng so sánh và GIF. [Kiểm nét màu](../do-net-mau.py) đạt 4/4.

Không gọi ImageGen, không có prompt mới. Trong thư mục bản 5, chạy `python3 repair.py` rồi `python3 export.py` để dựng lại từ bản 4. Các tệp nguồn và ảnh chỉ lỗi cũ chép theo bản 4 chỉ để tra cứu.

## Việc tiếp theo

Nếu đạt, Claude trình chủ dự án duyệt cả bộ. Đây là lần sửa thứ hai cho lỗi dải lưng. Nếu lần thứ ba vẫn chưa đạt, giao chủ dự án. Chỉ mở [Phase 1B](139-claude-phase-1b-ban-3.md) khi được duyệt. Giữ các việc bị chặn và chờ duyệt trong [bảng trạng thái](../../README.md) theo [bảng chia phase](../phase-v4.md).

Chưa chạy trong game hoặc ghép vũ khí. Tâm lòng bàn tay phải của `dung/right` khoảng (95, 470), bản 360 là (147, 202). Ở cỡ 90 px, dáng đứng chính diện khác mẫu gốc ít, để chủ dự án quyết. Code chuyển thế thuộc Phase 4.

Giữ nguyên mọi bản thử 1–5, `v4-nam-4/`, `v4-nam-mem-1/` đến `v4-nam-mem-3/`, các bản thử cũ, V3, atlas, gói đã phát hành và repo game. Không tự duyệt hay đưa hình V4 vào main trước lệnh “merge V4”.
