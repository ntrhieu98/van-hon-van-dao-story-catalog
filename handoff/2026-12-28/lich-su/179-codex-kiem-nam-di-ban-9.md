# Phase 2 · Kiểm tay phải khi đi bản 9 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.** Claude kiểm chưa đạt, giao [bản 10](180-claude-nam-di-ban-10.md).

Lần sửa đầu sau góp ý về tay ở [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Claude kiểm theo [yêu cầu và tiêu chí](178-claude-nam-di-ban-9.md#tiêu-chí-hoàn-thành) và mục studio trong AGENTS.md trước khi trình chủ dự án.

## Tệp thử

Trong `assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/` có [GIF tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/so-sanh-1.gif), [GIF chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/so-sanh-4.gif) và [16 khung so với hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/so-sanh.png). GIF đặt bản 8 bên trái, bản 9 bên phải, hàng trên đi phải, hàng dưới đi xuống. Mỗi ô có người cao khoảng 300 px và 90 px trên cỏ. Xem thêm vai và tóc phóng đôi [hướng phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/right/x2.png), [hướng xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/down/x2.png).

Prompt nguyên văn [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/right/arm.txt) và [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/down/arm.txt), ảnh gốc cùng tên đuôi PNG. Mẫu theo [bản giao](178-claude-nam-di-ban-9.md#hình-mẫu). Dựng lại bằng `bash all.sh` trong thư mục thử. Dùng các tệp so sánh trên, ảnh phụ kế thừa từ bản 8 có thể còn tay cũ.

## Đã kiểm

- Đã xem khung 0, 2, 4 trước khi ghép đủ. Tay hướng phải ra sau ở 0–1, qua hông ở 2, ra trước ở 3–6, khuỷu gập và ngón khép. Cổ tay ở 4–5 đi trước dải lưng, ngọc và tua còn thấy. Đã ghép lại lọn tóc từ ảnh gốc và làm sạch mép vai. Hướng xuống dùng lại ô 2 và 7 cho khung 0 và 1 (đếm từ 0) vì hai bàn tay đầu bị tay áo che quá nhiều.
- [Bảng từng khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/joints.txt) đo khoảng cách Euclid tới [tay.csv](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/tay/tay.csv) ở cỡ 1080. Mốc đặt bằng mắt trên sheet rồi ánh xạ qua phép ghép trong [arms.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/arms.py). Dùng một tỉ lệ cho mỗi tay và xoay riêng các đoạn quanh khớp, chuyển tiếp mềm. Sai số mốc khuỷu tối đa 0 px, cổ tay 3 px, ngón 6 px. Đây là số đo theo mốc ghép, Claude cần đối chiếu lại bằng mắt trên ảnh cuối.
- Chiều dài tay hướng phải 245,8–250,3 px. Dịch chuyển ngón lớn nhất 64 px hướng phải và 22,8 px hướng xuống. Nối 7 → 0 lần lượt 46,1 và 10,2 px. Cả 16 lớp chân trùng bản 8 theo `cmp`.
- [Vải tím và lỗ hở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/manh.txt), [màu áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/ao.txt), [nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/net.txt) đều đạt 16/16.

## Cần Claude kiểm tiếp

Đã xem ảnh tách khung và kiểm thời lượng GIF. Chưa xem phát liên tục hoặc trong game. Xem cả hai tốc độ, nhất là đứng → 0, 7 → 0, độ rủ cổ tay và nhịp tay ngược chân. Soi mép tóc ngoài hướng phải 2–6 và đường vai hướng xuống 4–5 ở 2× để kiểm răng cưa hoặc nấc khi động. Nếu còn lỗi ghi hướng và khung rồi giao lại Codex. Chưa duyệt hình.

Giữ nguyên bản 8, `v4-nam-di-xuong-2/`, tay cầm vũ khí Phase 1D và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chủ dự án chưa chọn phần chân. Giữ [các việc chờ](../../README.md#việc-và-trạng-thái) và [thứ tự phase](../phase-v4.md). Chưa thay bộ đang dùng, commit hay ship hình trước lệnh “merge V4”.
