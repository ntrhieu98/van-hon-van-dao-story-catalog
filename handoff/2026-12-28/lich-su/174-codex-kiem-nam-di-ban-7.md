# Phase 2 · Kiểm nam đi bản 7 và bản khung xương · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.**

Claude kiểm cả hai bản cho [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [bảy câu studio](../../../AGENTS.md#studio-game-review-đồ-họa). Chưa mời duyệt trước khi kiểm. Nếu đạt, mời chủ dự án chọn cách đi phải cho Phase 2 và cách vẽ Phase 3. Hướng xuống dùng bản 7. Nếu chưa đạt, ghi rõ khung và lỗi để sửa theo quy tắc ba lần.

## Mở để so sánh

- [Ba hàng gồm bản 7, hình que và bản khung xương](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/so-sanh-3.png). Trên nền cỏ, bên trái là bản 7, bên phải là bản khung xương. [Tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/so-sanh-1.gif) · [Chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/so-sanh-4.gif).
- [Bản 7](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/) dùng lại hình bản 6, chỉ sửa bằng script theo [G–L](173-claude-nam-di-ban-7.md). [12 ô trước](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/loi-ban-6-con-lai.png) · [12 ô sau, giữ nhãn lỗi cũ để đối chiếu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/claude/loi-ban-6-con-lai.png) · [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/down/map-1.gif) · [Xuống chậm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/down/map-4.gif).
- [Bản khung xương](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/) theo [đề bài và mẫu](../nam-di-khung-xuong.md). [Prompt thực dùng cho cả hai sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/right/prompt.txt) với idle, guide0 hoặc guide4 và thế đứng đã duyệt. Ảnh gốc ở `right/sheet0.png`, `right/sheet4.png`. Giữ đầu, thân và tay mẫu. Góc xoay cộng 19° để bù tay mẫu vốn chếch về sau. Căn phần dưới đai theo mốc cổ chân và nền đất.

## Đã kiểm

| Phép đo | Bản 7 | Khung xương |
|---|---|---|
| Áo và mẩu rời, nét màu | 16/16 mỗi phép | 8/8 mỗi phép |
| Chênh trung vị giày và ủng với đứng yên | ≤ 8 mỗi kênh | ≤ 8 mỗi kênh |
| Điểm thấp nhất ở cỡ 360 | y 314 cả 16 | y 314 cả 8 |
| Gót chân trụ đi phải ở y 308, hai nửa vòng | 210–192–174–155 và 210–192–174–156 | 210–190–174–154 và 211–192–174–157 |

Kết quả trong `ao.txt`, `net.txt`, `giay.txt`, `metrics.txt` ở từng bản. Chạy `python3 verify.py` tại bản khung xương để kiểm gót và thời lượng hai GIF so sánh, mỗi GIF đủ 8 khung, 80 hoặc 320 ms mỗi khung.

## Claude cần kiểm thêm

- Đã nhìn ảnh tĩnh và các vùng ghép phóng to. Lưng thẳng, hai chân đổi bước rõ. Vạt bản khung xương ôm chân hơn ở 2 và 6. Soi lại mép tóc, vai phải lúc tay ra trước ở 3–5, đường nối tóc với vai hướng xuống và màu ủng tối ở khung xương 6. Chưa xem hết từng ảnh 1080 ở mức 2×.
- [Các vòng tròn chỉ khớp đích](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/joints.png) sau khi dời y −12. Chưa xác nhận sai số ≤ 6 px cho từng gối, cổ chân và mũi chân, nhất là chân bị che ở 2 và 6. Kiểm cả độ cao gót và chuyển tiếp 7 sang 0.
- Chưa xem phát liên tục hay chạy trong game. Kiểm độ tự nhiên, nhịp bước, độ nổi trên nền cỏ và đá, đối chiếu đứng yên. Đã xuất `weapons.png` và `vi-tri.csv` trong từng hướng cho Kiếm, Thương, Quạt. Claude kiểm lại tay nắm, cán, mặt và khoảng cách mặt đất. Chưa ghép Đao, Cung, Trượng, Bút. Thú cưỡi không áp dụng.

## Giữ nguyên

Không ghi đè hai bản thử, mẫu khung xương, thư mục Claude, bản 5–6 và [các bộ đã nêu](169-claude-nam-di.md#không-được-ghi-đè). Giữ [các việc đang chờ](../../README.md#việc-và-trạng-thái) và [thứ tự phase](../phase-v4.md). Claude ship tài liệu còn chờ từ Phase 1D khi giao chủ dự án. Không commit hình, thay bộ đang dùng hay ship hình trước lệnh “merge V4”.
