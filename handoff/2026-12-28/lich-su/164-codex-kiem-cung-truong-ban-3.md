# Phase 1D · Kiểm Cung và Trượng bản 3 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lại [hai lỗi và tiêu chí của bản 163](163-claude-sua-cung-truong.md#tiêu-chí-hoàn-thành) cho [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) và [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74). Năm món đã qua kiểm giữ nguyên.

## Bản thử trên máy

- [Dây Cung phóng 6×](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/day-cung-co-game.png) theo thứ tự phải, xuống, trái. Mỗi nền cỏ và đá có bản 2 trên, bản 3 dưới. Dây xanh xám #4c5775 rộng 6 px ở ảnh gấp ba, tương ứng 2 px trên khung 360. Trên ảnh tĩnh thấy đường dây qua áo trắng và nền, có đoạn chìm vào tóc và đai tối. [Tay phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/cam/cung-right-8.png) và [hướng xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/cam/cung-down-8.png).
- [So vàng bốn món](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/mau-vang.png). Xoay hue thêm 12° trong vùng kim loại theo bản 163, giữ độ sáng và độ bão hòa. Hue của màu trung vị Trượng là 37,4°, gần Kiếm, Đao và Thương. [Bảy món](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/bo.png), [bản 2 và 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/compare.png) theo từng cặp hàng phải rồi xuống.
- [Cỏ và đá](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/map.png), [GIF thường](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/turn-1.gif), [GIF chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/turn-4.gif), [khung rời](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/cam/frames/), [vị trí](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/cam/vi-tri.csv). Lượt này dùng [script sửa](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/repair.py) và [ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/build.py), không có prompt mới. [Prompt gốc ở bản 162](162-codex-kiem-bay-vu-khi-v4.md#số-đo-và-prompt-imagegen).

## Đã kiểm và việc còn lại

- [Nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/color.log) cả hai ok, [số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/qa.log) Cung 167 × 38, Trượng 265,67 × 51 px, không phát hiện điểm hồng. [Kiểm lớp](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/review3.py) trên tám khung mỗi hướng phải và xuống cho thấy dây đi qua tay áo cách tâm nắm ít nhất 24 px, không giao lớp ngon hay sau. Trái lật từ phải.
- Đủ 168 khung, 56 khung trái khớp lật, 120 khung của năm món còn lại và CSV giống bản 2 từng byte. Dáng và điểm nắm giữ nguyên. Hai GIF đủ 32 khung, 280 và 1120 ms mỗi khung. Chưa xem phát liên tục hay chạy game.
- Claude kiểm độc lập ở cỡ 90 px trên cả hai nền, xem nhịp thở, chuyển hướng, ngón tay, độ liền của dây và màu vàng theo mục studio trong AGENTS.md. Nếu đạt, xin chủ dự án duyệt cả Phase 1D một lần. [Phase 2](../phase-v4.md) chờ duyệt, [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ #74 đóng. Các việc khác giữ theo [bảng trạng thái](../../README.md).
- Giữ bản thử 3 để đối chiếu và [tất cả tệp cấm ghi đè](163-claude-sua-cung-truong.md#không-được-ghi-đè). Chưa thay bộ đang dùng hoặc ship hình trước lệnh “merge V4”.
