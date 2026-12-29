# Kiểm mẫu nam B7 trong game tạm · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [Yêu cầu và tiêu chí gốc](294-claude-ve-lai-nhan-vat.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái).

Chủ dự án nhắn “Lưu ý vẽ lại theo kiểu chibi 2.5D (Mapplestory) này đúng với bộ nhân vật story nhé”. Hai ảnh mới ở `tham-khao/kiem.jpg` và `tham-khao/canh.jpg`. Giữ phong cách chibi 2.5D, kiểm từng mã trong [sổ nhân vật](../../../docs/story/registry.md), [hồ sơ](../../../docs/story/characters/) và [ánh xạ hình](../../../data/characters.json) trước khi nhân rộng. B7 là [nam mặc định](../../../docs/nhan-vat-v4.md#mẫu-nam-mặc-định), chưa gán cho nhân vật CHR nào. Claude lập danh sách theo mã và giữ riêng nhận diện, vai trò, tuổi, trang phục và vũ khí từng người. Chờ duyệt mẫu trước khi vẽ tiếp.

## Bản thử trên máy

[Bảng 16 dáng](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/bang.png) · [Tỉ lệ](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/ti-le.png) · [Nền game](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/game.png) · [Chạy](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/chay-180-1.gif) · [Chém](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/chem-180-1.gif).

Trong `assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/` chạy `python3 ghep.py` với Pillow. Prompt nguyên văn cạnh từng sheet, cùng tên đuôi .txt. Thứ tự ảnh nguồn cho a là hai ảnh mục A bản gốc, chuan dùng a và kiem.jpg, lop và dung dùng chuan. Script ghép mau từ lop và dung. chay dùng mau, dung, canh.jpg. buoc và chem dùng mau, chay. da dùng mau, chem. khac dùng mau, dung.

## Claude kiểm và giao sửa

- Đã kiểm 32 PNG RGBA 960 × 720, 16 dòng khung.csv, 12 GIF cỡ 90 và 180, hậu tố 1 là tốc độ thật và 4 là chậm. Đứng 1040 ms, chạy 480 ms, chém 420 ms cộng hai đoạn đứng 260 ms. Ghép hand lên body cùng gốc. Tọa độ mũi chân đánh dấu thủ công. Khung bay và thiền để trống chân trụ.
- Câu 1, 2, 6, 12. Đầu chung khoảng 149 px trên 520 px. Đứng dùng một thân tăng cỡ đều dưới 1% tạo ba nhịp, vai lên khoảng 4 px. Chưa rõ nhịp thở ở 90 px. Giày cao hơn mẫu. Chưa xác nhận sai số tay chân 3%.
- Câu 3, 8. Chạy 0–1 và 3–4 lùi 76 px theo mũi giày, chưa đo trượt chân thật. Dáng 0 và 3 còn giống nhau, tay xa khuất 4–5 dù đã vẽ thêm buoc. Cần làm rõ chân đổi bên và tay vung sau. Kiểm giật đầu 1–2 và chém 3–4, đặc biệt chỗ nối cổ và đường kiếm thu về. Bảng den.png phân biệt được ba nhóm động tác.
- Câu 4, 7, 11. Một kiếm xuyên suốt, góc chạy 16–18°. Cán lộ ít, cần soi ngón ở chém 0 và 2, kiểm mũi chém 3 sát mép phải. Đã xem mặt và áo trên hai nền và ảnh ghép map 180 px. Chưa kiểm ánh viền, bóng, che cảnh, GIF theo thời gian thực và trong game. Câu 5, 9, 10 chưa áp dụng.
- Lắp bản tạm, kiểm Studio đầy đủ, ghi lỗi theo khung và giao Codex sửa trước khi mời duyệt. Chưa duyệt. Giữ nguyên mọi bộ đang dùng, B7 lần 1 và [danh sách bảo vệ](../ve-lai-nhan-vat.md#không-được-ghi-đè). Không ship hình. Các việc khác giữ điều kiện trong bảng, gồm ba chiêu R chờ duyệt và các phase đang chặn.
