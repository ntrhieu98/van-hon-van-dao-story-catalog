# Kiểm nam đi bản 15 và Cuồng Lang · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Claude kiểm riêng hai phase theo [bảy câu studio](../../../AGENTS.md#studio-game-review-đồ-họa). Các ảnh thử chỉ có trong workspace. Xem ở cỡ người cao 90 px trên nền map, tốc độ thật rồi chậm ¼. Nếu cần sửa, ghi rõ hướng, khung và chi tiết.

## Phase 3 · Nam đi · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)

- [Bốn hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/so-sanh.png) theo hàng phải, xuống, trái, lên. Xem [đi cạnh nhau](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/so-sanh-1.gif), [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/so-sanh-4.gif), [đổi hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/doi-huong-1.gif) và [đổi hướng chậm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/doi-huong-4.gif). So tay khi đổi nhịp 2 → 3, 6 → 7, lúc nối vòng, gấu áo và độ tương phản của tóc.
- [Tay phóng 4 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/tay.png) mỗi hàng một khung, từ trái qua là cặp lên và xuống bên trái ảnh rồi cặp tương ứng bên phải. [Mép áo và tóc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/edges.png) và [giày](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/shoes.png) không thấy quầng hay đứt viền mới ở vùng đã soi. Tay xa vẫn bị thân che một phần. Kiểm lại độ tự nhiên của ngón ở cỡ nhỏ.
- Theo [yêu cầu bản 15](193-claude-nam-di-ban-15.md), chỉ sửa script từ ba sheet cũ, không gọi ImageGen cho nam. [build.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/build.py) giữ tỉ lệ 0,66 từ cổ tay, chỉnh màu vải, da tay, tóc và mũ giày. So tệp xác nhận `left/` và `nhip/` giống bản 14. [Nhịp phụ kiện](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/nhip/so-sanh-1.gif) và [bản chậm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/nhip/so-sanh-4.gif) để chủ dự án chọn nhịp cũ bên trái hay trễ một khung bên phải trong từng cặp.
- [Tỉ lệ dọc/ngang](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/scale.csv) từ 0,9914 đến 1,0042. [Đo khớp](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/joints.csv) ở cao độ ghép theo `len.csv`, tâm ngang lệch tối đa 6 px ở khuỷu, 4 px ở cổ tay và 1 px ở cổ chân. Chưa đo cao độ giải phẫu độc lập. Điểm cuối ngón theo hàng cuối có alpha trên 128 dịch tối đa 49,9 px kể cả nối vòng.
- [Số đo 1080](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/colors.txt) theo thứ tự tay áo phải, trái, tóc và giày. Hai tay áo và giày lệch mẫu xuống gộp tám khung tối đa 3 mức mỗi kênh. Đo mũ và gót theo từng chân để loại đế đang nhấc. Tóc ở các mốc 5, 50, 95% là 17, 53, 98 so với 16, 51, 101. [Đo cỡ nhỏ và mốc hình](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/small.txt) cho đỉnh 144, đáy 942 khung 0. [Đo mảnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/manh.txt) và [nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/net.txt) đều ok 16/16 khung đi.

## Phase 5 · Cuồng Lang · [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36)

- [Sáu tư thế cũ và mới cạnh nam](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/so-sanh.png). Kiểm [chạy](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/move.gif) và [chậm](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/move-cham.gif), [đánh](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/attack.gif) và [chậm](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/attack-cham.gif), [trúng đòn rồi gục](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/down.gif) và [chậm](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/down-cham.gif) trên cát và cỏ theo [tiêu chí Phase 5](../cuong-lang.md#tiêu-chí-hoàn-thành).
- ImageGen đã dùng [prompt đổi nét](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/prompt-1.txt) → [ảnh gốc](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/source.png), [prompt trúng đòn](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/prompt-2.txt) → [ảnh riêng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/source-hurt.png), [prompt chỉnh màu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/prompt-1-sua-1.txt) → [sheet nguồn để xuất](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/source-sua-1.png). [Script xuất](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/export.py) dùng chung tỉ lệ sáu tư thế và bảng màu GIF, không dither.
- Trên ảnh so sánh, sói trúng đòn hạ mõm, co chân trước và ngả lùi, không còn ngửa đầu tru. Kiểm kỹ chân xa, đuôi, độ tách bờm khỏi cát, độ liền nét khi đặt cạnh nam và viền trên [nền kem](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/vien-3x-fff0da.png) lẫn [nền chàm](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/vien-3x-152434.png).
- [Lần cân màu thứ hai](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/prompt-1-sua-2.txt) cho [ảnh này](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/source-sua-2.png), vẫn lệch màu nên giữ lần đầu và dừng theo giới hạn hai lần sửa. [Bảng đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/so-do.txt) và [ghi chú](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/kiem-tra.md) xác nhận năm dáng lệch kích thước tối đa 1,15%, khoảng mắt đến mũi khi bị đánh lệch 1,4%, bão hòa 0,26–0,27 và nét màu ok 6/6. Sau khử viền, dải mép 4 px không còn điểm vượt ngưỡng xanh.
- **Chưa đạt màu lông, chưa đưa Phase 5 duyệt.** So với đứng yên, sai lệch lớn nhất mỗi kênh ở thân/bờm là chạy 19/9, lấy đà 4/7, đánh 14/7, trúng đòn 4/16, gục 36/5. Ngưỡng là 6. Claude xem [vùng đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/vung-do.png), nhất là hông gục trong bóng và bờm gần màu cát, rồi giao cách sửa tiếp theo.

## Tiếp theo

Chưa xem GIF phát liên tục, chưa chạy trong game hoặc thử trang bị trên khung đi. Lỗi sói gục lơ lửng đã ghi ở [kiểm trong game](../phase-v4.md#kiểm-trong-game-28122026). Claude ghi kết quả riêng cho mỗi phase. Phase đạt trước để Chờ duyệt kèm ảnh, giao lại Codex phần còn sửa được. Khi hết việc sửa, mời chủ dự án duyệt và chọn nhịp phụ kiện. Chỉ mở Phase 4 sau khi duyệt Phase 3 và Phase 6 sau khi duyệt Phase 5. Giữ các việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Claude đưa tài liệu còn tồn từ Phase 2 và [duyet.md](../../duyet.md) vào lần `ship` tài liệu khi giao chủ dự án.

## Không được ghi đè

Giữ nguyên cả hai bản thử, [các bộ đã khóa](191-claude-nam-di-trai-len.md#không-được-ghi-đè), `v4-nam-di-14/` kể cả `claude/` và toàn bộ tệp cũ trong `quai-v4-5/`. Không thay bộ đang dùng, commit hay `ship` hình trước lệnh “merge V4”.


## Claude kiểm dở · 29/12/2026

Lượt này dừng vì hết hạn mức, chưa chốt phase nào. Mới xem hai ảnh tĩnh `so-sanh.png` và `tay.png` của nam đi, đối chiếu [bốn lỗi hướng lên của bản 14](193-claude-nam-di-ban-15.md):

| Lỗi bản 14 | Bản 15, trên ảnh tĩnh |
|---|---|
| Bàn tay như nắm đấm | Đã hết ở cả 8 khung: tay thon, ngón thả lỏng |
| Tay áo ám hồng | Đã hết: cùng màu kem với thân |
| Tóc xám, phẳng | Đã có vệt sáng tối, nhưng vẫn trông hơi xám tím hơn ba hướng kia. Cần xem lại ở cỡ 90 px |
| Giày lẫn với ủng | Chưa kết luận được từ ảnh này. Cần mở `shoes.png` |

Cần soi thêm: ở hướng lên, da gần cổ tay ngả vàng hơn hướng xuống, và gấu tay áo có vài mảng kem lệch màu, rõ nhất ở hàng 3, 6 và 7 của `tay.png`.

Còn lại: toàn bộ GIF nam đi, `shoes.png`, `edges.png`, nhịp phụ kiện, và toàn bộ Phase 5 Cuồng Lang. Sau đó viết bản giao mới, cập nhật `handoff/README.md` rồi `ship` tài liệu.
