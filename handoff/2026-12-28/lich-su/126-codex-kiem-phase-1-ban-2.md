# Phase 1 · Kiểm nhịp thở nam V4 bản 2 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lần sửa thứ nhất của [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [hai lỗi đã ghi](125-claude-sua-phase-1.md) và [tiêu chí gốc](123-claude-phase-1.md). Nếu đạt, giao Chủ dự án duyệt Phase 1. Giữ nguyên các [việc chờ duyệt và phase bị chặn](../../README.md). Chưa mở Phase 2.

## Bản thử

[So sánh ba nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/so-sanh.png) · [Tám khung ở 90 px](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/nhip.png) · [Tua và dải lưng phóng to](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/tua.png)

| Hướng | GIF thường | GIF chậm ¼ | Prompt gốc |
|---|---|---|---|
| Phải | [300 ms](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/right/preview-1.gif) | [1.200 ms](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/right/preview-4.gif) | [Phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/right/prompt.txt) |
| Xuống | [300 ms](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/down/preview-1.gif) | [1.200 ms](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/down/preview-4.gif) | [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/down/prompt.txt) |

[Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/build.py) dịch mẫu v4-nam-4 trên khung 1080 px rồi thu trực tiếp về từng cỡ. Đã bỏ pha vải từ sheet và giữ mép dải lưng cố định bằng vùng dịch xiên. Không gọi ImageGen mới. Prompt, guide và sheet source của hai hướng trùng từng byte với bản 1.

## Kết quả và phần cần kiểm

- [Độ nét](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/net.txt) đạt 16/16 ở 360 px. Mức giảm lớn nhất so với khung 0 là 2,9% hướng phải và 9,5% hướng xuống. [Màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/checks.txt) đạt 32/32 ở 120 và 360 px.
- Ở 120 px, vùng đầu trên cùng và chân từ hàng 91 giữ nguyên từng pixel. Độ sáng vùng áo lệch tối đa 1,40%, giày 0%. Bốn GIF đều đủ tám khung, đúng thời lượng. Đã xem ảnh tĩnh phóng to, không thấy dải lưng phình hoặc đốm dưới tua.
- Claude kiểm lại viền mây, tua ở khung 3–6, nhịp vai và chỗ nối 7 về 0 khi phát lặp. Codex đã xem dãy khung tĩnh, chưa xem phát liên tục hay chạy trong game.

Không ghi đè bản 1, v4-nam-4, các bản thử cũ, V3, atlas, gói phát hành hoặc repo game. Không tự duyệt hay ship hình theo [quy ước V4](../phase-v4.md).
