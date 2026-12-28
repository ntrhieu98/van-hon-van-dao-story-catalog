# Kết quả kiểm Phase 3 · Nam đi bản 15 · 29/12/2026

Claude kiểm theo [bảy câu studio](../../AGENTS.md#studio-game-review-đồ-họa), tiếp [phần kiểm dở](../2026-12-28/lich-su/194-codex-kiem-nam-di-ban-15.md#claude-kiểm-dở--29122026). Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Đây là kết quả kiểm, không phải bản bàn giao.

**Kết luận: đạt ở cỡ trong game, đưa chủ dự án xem được.** Không cần giao lại Codex lúc này. Còn ba lỗi nhỏ chỉ thấy khi phóng to, dọn trước khi "merge V4".

## Cần chủ dự án quyết trước

Chủ dự án đã chọn hướng dáng B (bán chibi), và [B4](nam-b4.md) đang chờ kiểm. Nếu B4 được duyệt thì 32 khung đi này sai tỉ lệ và phải dựng lại. Vì vậy hỏi dáng trước, rồi mới hỏi duyệt nam đi. Mở Phase 4 theo dáng cũ khi chưa chốt cũng có rủi ro tương tự.

## Bốn lỗi hướng lên của bản 14

| Lỗi | Bản 15 |
|---|---|
| Bàn tay như nắm đấm | Hết ở cả 8 khung |
| Tay áo ám hồng | Hết, liền màu với thân |
| Tóc xám, phẳng | Hết ở cỡ 90 px. Phóng to còn hơi xám tím hơn ba hướng kia |
| Giày lẫn với ủng | Hết khi phóng to: mũ, gót và viền kem rõ. Ở 90 px chân vẫn gần như một khối tối, vì nhìn từ sau chỉ thấy gót |

## Bảy câu studio

| Câu | Kết quả |
|---|---|
| Sống động, dáng | Đạt: lưng thẳng, bước thong thả |
| Chuyển động | Đạt trên khung tách: tay ngược nhịp chân ở bốn hướng, hướng ngang tay vung cả trước lẫn sau thân, đủ hai tay trong vòng đi |
| Trang bị | Chưa kiểm: khung đi chưa ghép vũ khí |
| Đồng bộ | Đạt: bốn hướng là cùng một người, cùng cỡ và màu |
| Nổi bật | Đạt trên nền cỏ ở 90 px. Chưa thử nền đất và đá |
| Thú cưỡi | Không áp dụng |

## Lỗi nhỏ, chỉ ở hướng lên, chỉ thấy khi phóng to

- **Mảng kem hồng có cạnh ngang thẳng ở gấu tay áo**, thấy rõ ở khung 1, 2, 5, 6. Nguyên nhân: trong [build.py](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/build.py), vùng `skin=(r>g+29)&(y>320)` bắt nhầm vải sáng rồi cộng màu da vào. Đo trên sheet C: khung nào cũng có vải bị bắt nhầm, bắt đầu ngay dưới hàng 320. Cách sửa: chỉ nhận da ở dưới cổ tay, hoặc tăng ngưỡng `r-g` để loại vải.
- **Da sát cổ tay ngả vàng** ở khung 2 và 6, do bước cộng riêng `[30,33,6]` cho `i%4==2`.
- Có vài ngọn tóc mảnh dưới mép đai và đốm lẻ cạnh lọn tóc ngoài.

## Nhịp phụ kiện

[Tốc độ thật](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/nhip/so-sanh-1.gif) · [chậm ¼](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/nhip/so-sanh-4.gif). Ở cỡ trong game hai bản chỉ khác 63–174 điểm ảnh mỗi khung, rất khó nhận ra. Đề xuất giữ nhịp cũ đã duyệt, không cần bắt chủ dự án chọn.

## Chưa kiểm

Chỉ xem GIF bằng cách tách khung, nên nhịp phát liên tục và chỗ đổi hướng vẫn cần mắt chủ dự án. Chưa chạy trong game.
