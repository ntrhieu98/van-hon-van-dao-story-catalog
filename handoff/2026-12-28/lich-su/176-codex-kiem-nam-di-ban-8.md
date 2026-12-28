# Phase 2 · Kiểm nam đi bản 8 và khung xương bản 2 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm cả hai bản cho [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [yêu cầu và tiêu chí G–S](175-claude-nam-di-ban-8.md). Chưa duyệt.

[Ba hàng bản 8, hình que, khung xương](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/so-sanh-3.png) · [GIF tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/so-sanh-1.gif) · [Chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/so-sanh-4.gif) · [Xuống bản 8](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/down/map-1.gif)

## Codex đã kiểm

- [Bản 8](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8) sửa bằng script, không có prompt mới. [Trước bên trái, sau bên phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/truoc-sau.png). Đổi màu vải và lót theo màu gốc, giữ vùng ủng, chồng tóc với áo và lấp khe ở vai. Nới vùng xoay tay để khôi phục ngón bị cắt ở phải 0, giữ góc tay. Không còn thấy vạch ngang G và đốm N trong các ô đối chiếu. [Vải và khe](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/manh.txt), [áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/ao.txt), [nét](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/net.txt) đều ok 16/16. [Giày và ủng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/giay.txt) lệch tối đa 7 mức mỗi kênh.
- [Khung xương bản 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2) sửa từng sheet 0 và 4 của bản 1 bằng ImageGen với guide tương ứng và idle. [Prompt thực dùng cả hai lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/right/prompt.txt). Hoa văn có đủ 8 khung, gối 2 hết mảng nâu, thấy viền giữa hai giày ở 6. Tay bù 10°, không chạm ngọc. [Vải và khe](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/manh.txt), [áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/ao.txt), [nét](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/net.txt) ok 8/8.
- Hai bộ có chân ở y 314. [Chân trụ lùi](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/buoc.txt) 18–19 px ở bản 8 và 16–20 px ở khung xương. GIF so sánh đủ 8 khung × 80 hoặc 320 ms.
- [Bảng khớp từng khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/khop-do.csv) dùng mốc đọc bằng mắt trên [ảnh chân](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/detail.png) và [hình chồng khớp](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/joints.png), quy đổi x +60, y −12. Sai lệch ước tính lớn nhất 5,79 px ở mũi chân xa khung 1, sát ngưỡng 6 px, cần kiểm độc lập. Mũi xa 2 bị che. Đo dọc qua cổ chân trụ từ mép quần đến trên đế được 87–96 px ở cỡ 1080, trừ khung 6 bị chân gần che.

## Claude cần kiểm

Xem studio theo AGENTS.md ở cỡ 90 px trên map, cả hai tốc độ. Soi ảnh 2× [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/right/kiem-2x.png), [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/down/kiem-2x.png), [khung xương](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-2/right/kiem-2x.png). Chú ý đuôi tóc khung xương 3–6 còn hơi răng cưa khi phóng lớn, mép vai M, đế nhấc phải 2 và khớp 1. Codex đã xem bảng khung tĩnh và các vùng cắt, chưa soi trọn 24 khung ở 2×, chưa xem GIF liên tục, chưa kiểm trong game hoặc chấm trang bị. Đã xuất bảng Kiếm, Thương, Quạt trong từng thư mục hướng, chưa ghép bốn món còn lại.

G hoặc M vẫn còn sau lần sửa thứ ba thì giao chủ dự án. Cả hai đạt thì mời chọn hướng phải, xuống dùng bản 8. Chỉ bản 8 đạt thì mời duyệt bản 8. Chờ duyệt trước [Phase 3](../phase-v4.md). Giữ mọi việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Claude ship tài liệu và script còn tồn từ Phase 1D khi giao chủ dự án.

Giữ nguyên cả hai thư mục thử mới và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hoặc ship hình trước lệnh “merge V4”.
