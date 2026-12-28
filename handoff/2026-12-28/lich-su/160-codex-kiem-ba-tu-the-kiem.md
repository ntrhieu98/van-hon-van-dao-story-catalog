# Phase 1D · Kiểm ba tư thế bản 7 và Kiếm V4 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) và [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) theo [tiêu chí và ảnh mẫu](159-claude-doi-the-kiem-v4.md#tiêu-chí-hoàn-thành). [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) vẫn chờ #74.

## Bản thử trên máy

- [Ba tư thế bản 6 và 7](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/poses.png) theo từng cặp cũ rồi mới. [Cung xuống 6×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-7/cam/cung-down-8.png), [Cung phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-7/cam/cung-right-8.png), [Bút phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-7/cam/but-right-8.png), [vị trí](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-7/cam/vi-tri.csv).
- [Kiếm tách nền 3×](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/kiem/kiem.png), [so cũ và mới](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/sword.png), [phải 6×](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/cam/kiem-right-8.png), [xuống 6×](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/cam/kiem-down-8.png), [vị trí](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/cam/vi-tri.csv). Ảnh 108 × 507 đặt ở 1/3 kích thước, hướng xuống co dọc 0,85.
- [Trên cỏ và đá](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/map.png), [GIF thường](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/turn-1.gif), [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/turn-4.gif). Từng cặp Cung, Bút, Kiếm, cũ bên trái. [Bảy món quay người](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/cam/turn-1.gif). Dùng các ảnh này và frames, các ảnh kiểm bản 6 chép kèm đã cũ.

## Đã kiểm và phần Claude cần xem

[Script kiểm](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/check.py) xác nhận mỗi bộ 168 khung, trái lật phải. 128 khung bản 7 ngoài ba thế và ảnh lật giống bản 6 từng pixel. 144 khung ngoài Kiếm giống bản 7. Vũ khí mới ghép không chạm lớp đầu, đáy tối đa y 313. [Đo màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/color.log) và [đo lại hai hướng xuống sau chỉnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/recheck.log) đều ok. Kiếm riêng có 0% đen, viền #544d4e. Trên khung 360, Kiếm phải dài khoảng 169, chắn 28, lưỡi 13, cán 9–10 px.

Đã xem ảnh tĩnh trên map và tay phóng lớn. Bốn ngón Cung xuống ôm theo thân cung, dây phía trên. Cần Claude xem kỹ mép cổ tay dưới tay áo và chỗ ngón cái ôm cung ở cả tám khung, kiểm góc lệch ≤10°, độ trượt ≤1 px, khe chắn ≤3 px và so Đạo Ảnh. Chưa đo độc lập các khoảng này, chưa kiểm chuyển động theo thời gian thực hay chạy trong game.

## Prompt ImageGen

Kiếm dùng nguyên [prompt việc 2](159-claude-doi-the-kiem-v4.md#việc-2--vẽ-lại-kiếm-theo-nét-v4). [Ảnh gốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/kiem/jian7.png). Tay dùng cận cảnh hàng 3 cột 2 của ảnh ghép thử. [Ảnh gốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-7/hand7.png) và [script tách lớp, ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-7/make7.py).

> Use the attached closeup as style, skin color and wrist reference. Draw an isolated sprite of ONLY the same right hand emerging vertically down from a bare wrist, firmly grasping a straight plain bright GREEN cylindrical rod running diagonally from lower LEFT to upper RIGHT at 22 degrees above horizontal. Replace the old grip entirely. The rod must extend on both sides of the hand and pass THROUGH it. Four distinct curled fingers side by side in a diagonal row parallel to the rod, little finger on right, index on left, thumb crossing index at left. Relaxed wrist above. Same stylized soft cel shading, thin brown outlines, compact chibi proportions. No sleeve, no clothes, no other objects. Uniform solid #FF00FF background. Square closeup.

## Tiếp theo

Nếu chưa đạt, giao Codex đúng hướng và khung lỗi. Nếu đạt, giao sáu món còn lại theo mẫu Kiếm, chia subagent theo AGENTS.md. Cung bỏ mũi tên khi đứng yên. Quạt nhỏ hơn thì vá lại vải ngực hướng xuống. Đủ bảy món mới xin duyệt Phase 1D một lần. [Phase 2 trở đi](../phase-v4.md) và các việc chờ duyệt giữ theo [bảng trạng thái](../../README.md).

Giữ nguyên bản 6, [các tệp đã khóa](156-claude-sua-cung-but.md#không-được-ghi-đè), trang bị repo game và bộ đang dùng. Chưa ship hình khi chưa có lệnh “merge V4”.
