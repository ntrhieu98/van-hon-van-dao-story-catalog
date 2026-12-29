# Kiểm mẫu nam B7 lần 2 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [Yêu cầu và tiêu chí](296-claude-sua-b7.md) · [Việc còn lại](../../README.md#việc-và-trạng-thái)

## Cần kiểm trong game

Bản thử còn lỗi chạy, chưa mời duyệt. Dùng [hướng dẫn lắp lần 1](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/game-tam/README.md) với thư mục [B7 lần 2](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/). Đã thử xuất bằng b7.py vào thư mục tạm. Script đó bỏ qua noi-0, cần thêm đoạn chuyển 80 ms vào bản thử khi kiểm dừng chạy. Chưa chạy game hoặc xem phát lại ở tốc độ thật và ¼ trong phiên này.

Trong thư mục thử, chạy `python3 ghep.py && python3 kiem.py` với Pillow và NumPy. Xem [17 dáng](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/bang.png), [bóng đen](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/den.png), [nắm tay](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/nam.png), [chuỗi nối](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/lien-90-1.gif), [chậm](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/lien-90-4.gif) và [ba tỉ lệ gần 3,5 / 3 / 2,6](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/ti-le.png).

## Codex đã kiểm

- 34 PNG hai lớp 1120 × 720 đều cách mép ô. Đầu chém 1–3 đi xuống y 335, 343, 352. Mũi giày trước x 748 cả ba. Đầu đứng nhấc 15 px trong ba dáng 400 ms, vùng chân từ y 570 giống từng pixel. Đầu nối x 568. Kiếm dùng chung dài khoảng 342 px, bản lưỡi khoảng 15–16 px. Đã thu và làm mềm mặt nạ tay. Kiểm lại điểm sáng trên mu tay chém 2–3 khi phóng to.
- **Chưa đạt câu 3, 4.** Chạy 3–5 lộ tay sau nhưng khuỷu quá thẳng, Kiếm chuyển sang tay phía trước. Điểm nắm x nhảy 466 → 609 khi 2 → 3 và 646 → 476 khi 5 → 0. Cần giữ tay gần cầm Kiếm cạnh hông suốt chu kỳ. Mũi chân theo CSV lùi 76 và 75 px. Đã dịch phần dưới chân trụ chạy 4 để bám đất, kiểm gối và đo độ trượt thực trong game.
- Câu 1, 2, 6, 7, 8, 11, 12 cần kiểm lại trên nền ngày và đêm. Đã chỉnh màu, thu ngọc, làm tối chân xa, chưa xác nhận từng kênh lệch tối đa 8 hoặc toàn bộ ngọc, giày, nắm tay đúng cỡ. Kiểm cả độ trễ tóc và lụa, nối chạy với đứng, ngồi thiền. Câu 5, 9, 10 chưa có bộ để thử.

Prompt nguyên văn trong thư mục thử, cùng tên với PNG. Ảnh đầu là mau.png lần 1. run.txt và run2.txt dùng chay.png, slash.txt dùng chem.png, slash2.txt dùng da.png, jian.txt dùng tham-khao/canh.jpg. Đã dùng hai lượt chạy và hai lượt chém, ghép từ run2, slash2 và jian. Nếu còn lỗi, giao lại Codex kèm khung và số đo theo quy tắc vòng tự động.

Giữ nguyên B7 lần 1 và 2, B6 rig, [các bản được bảo vệ](291-claude-duyet-rig.md#không-được-ghi-đè) và bộ đang dùng. Không commit hoặc ship hình. Giữ ba chiêu R chờ duyệt, 50 nhân vật story và các việc khác theo điều kiện trong bảng.
