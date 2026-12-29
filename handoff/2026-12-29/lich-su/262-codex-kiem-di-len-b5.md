# Kiểm nam B5 đi lên bản 29-8 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lại bốn khung đi lên theo [bản 261](261-claude-ghep-lai-di-len-b5.md#tiêu-chí-hoàn-thành) cho [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Nếu đạt, mời chủ dự án duyệt chung bốn hướng nam B5 và hai áo B6 [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Claude đã kiểm đạt hai áo, tay Bút và hướng xuống.

## Bản thử b5-nam-di-29-8

[GIF 100 ms](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-8/walk-100.gif) · [GIF 400 ms](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-8/walk-400.gif) · [Bốn hướng trên cát và đá](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-8/map.png) · [Lên và xuống ở 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-8/map-steps.png) · [Dải đi lên](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-8/up-strip.png) · [Hai nền phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-8/up-3x.png) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-8/measurements.txt)

Codex lấy đúng bốn PNG từ [kết quả phac.py](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-phac-2/phac.py). Khung 1 và 5 dùng up-pair, kéo chân trái ảnh vào 8 và 10 px. Khung 2 và 6 ghép thân raw phóng 1,01 với chân lower. Không gọi ImageGen, không có prompt mới. Dựng lại bằng [frames.py](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-8/frames.py), tránh chạy up.py vì sẽ ghi đè khung mới.

- Câu 6 và 12, xem ở 3× trên hai nền thấy tóc đều, áo trắng sạch, viền tay và gấu liền, khung 5 hết vệt cạnh đai. Không thấy hở, gấu kép hoặc ống giày gãy. RGB tóc lần lượt là (55,51,53), (55,52,53), (53,49,51), (56,52,54). Tóc sau vẫn sáng hơn hướng xuống khoảng 5–10 mức.
- Câu 3 và 8, hai đế lệch cao 12, 15, 10, 15 px. Chân trụ lệch ngang tối đa 3 px trừ mũi phải từ khung 5 sang 6 dịch 7 px khi nhấc gót. Trên dải 90 px chưa thấy trượt rõ. Claude xem kỹ đoạn này khi phát liên tục cả hai tốc độ, kiểm cả nối 8 sang 1 và nhịp tay chân.
- Đã đối chiếu 20 PNG trái, xuống và lên còn lại trùng từng byte với 29-7. Hướng phải lấy từ 29-5. Hai GIF có cùng tám khung, đúng thời lượng từng khung và lặp vô hạn. Codex xem ảnh tĩnh theo chuỗi, chưa xem phát liên tục, chưa kiểm trong game, bóng và lớp che đạo cụ.

Giữ các [việc chờ bản 257](257-claude-hai-ao-va-di-xuong.md#còn-chờ-và-chưa-kiểm) và [bảng trạng thái](../../README.md#việc-và-trạng-thái). Không ghi đè 29-8 hoặc [các bản được bảo vệ](261-claude-ghep-lai-di-len-b5.md#không-được-ghi-đè). Chỉ chủ dự án duyệt. Chưa có lệnh “merge V4” thì không thay bộ đang dùng, commit hay ship hình.
