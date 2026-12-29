# Kiểm bốn hướng đi nam B5 và lớp lót tay Bút B6 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm theo [bản 259](259-claude-nam-di-len-b5.md#tiêu-chí-hoàn-thành) và mục studio trong AGENTS.md. Chỉ chủ dự án duyệt. Nếu đạt, mời duyệt một lần hai áo B6 và bốn hướng đi B5.

## Nam B5 · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)

[Bộ thử 29-7](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/) · [So dáng](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/compare.png) · [Mẫu sau](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/up-mau.png) · [Lên](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/up-strip.png) · [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/down-strip.png) · [Cát và đá](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/map-steps.png) · [Bốn hướng 100 ms](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/walk-100.gif) · [400 ms](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/walk-400.gif) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/measurements.txt).

- Xuống thay đúng 4 và 8 từ hai ảnh low trong p48. Hiệu hàng cuối của hai đế theo alpha ≥128 là 10 và 9 px. Mười bốn tệp trái và xuống còn lại trùng từng byte 29-6.
- Lên dùng mid15 (nửa phải là 1), u26/lower, u37/raw, u48/raw-1. Bốn sheet có chiều cao người gốc khác nhau nên [up.py](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/up.py) chuẩn hóa về người cao 828 px rồi thu đồng loạt 50% vào ô 444. Không lọc viền hay co mặt nạ. Đỉnh 14, đáy 427, tâm ngang phần đầu 220,5–223,5. Chênh đế lần lượt 18, 15, 14, 21, 17, 15, 14, 20 px. Tâm đế trụ phải 238–240 ở 1–4, trái 203–205 ở 5–8.
- Đã xem dải tĩnh hai nền, khung trên map 90 px và chi tiết phóng. Hai chân tách, tay đổi bên, trâm và dải lưng bên trái. Kiểm kỹ câu 3, 6, 12 lúc nối 8 sang 1 và 4 sang 5. Tóc khung 1 và 5 hơi ấm và có nhiều vệt sáng hơn khi [phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/up-3x.png). Xem tay gần ở 2 và 6 đã thu đủ chưa, gấu áo và đuôi tóc có giật không. Đã xác nhận mỗi GIF có tám khung đúng thời lượng, chưa xem phát liên tục hay chạy trong game.
- Prompt [mẫu và 1/5](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/up-prompts.txt), [2/6](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/u26/prompts.txt), [3/7](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/u37/prompt.txt), [4/8](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-7/u48/prompt-1.txt). Dựng lại bằng up.py rồi frames.py. pair.py chỉ dùng cho bản thử đầu.

## Bạch Vân Bào · [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91)

[Ảnh 7 lần trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-8/but-check.png) · [Toàn thân](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-8/but-b6.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-8/but-prompt.txt) · [Cách ghép](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-8/but-build.py). Đã ghép một mảng lót từ but-lining.png. Không thấy ô sẫm, bậc gãy hay lỗ cạnh ngón út. Chỉ but-back, but-arm và but-b6 khác trong các tệp gốc 29-7. Kiểm lại đường cong dưới tay và chỗ giáp cán.

Giữ nguyên [việc còn chờ](259-claude-nam-di-len-b5.md#còn-chờ-và-chưa-kiểm), [các bộ cấm ghi đè](259-claude-nam-di-len-b5.md#không-được-ghi-đè) và [bảng trạng thái](../../README.md#việc-và-trạng-thái). Giữ cả hai bộ thử mới, sửa vào bản kế tiếp. Chưa thay bộ đang dùng, chưa duyệt, không ship hình trước lệnh “merge V4”.
