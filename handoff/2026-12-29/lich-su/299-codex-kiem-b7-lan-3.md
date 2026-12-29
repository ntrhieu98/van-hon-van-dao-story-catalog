# Kiểm mẫu nam B7 lần 3 và cỡ bảy vũ khí · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [Yêu cầu, prompt nguyên văn và ảnh nguồn](298-claude-sua-b7-lan-3.md) · [Việc còn lại](../../README.md#việc-và-trạng-thái)

Chủ dự án nhắn “Bộ vũ khí to ra chứ nhỏ thế?”. Kiểm cả hai bản thử dưới đây. Chưa có quyết định duyệt cỡ.

## Mẫu B7

Trong [thư mục lần 3](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/), xem [so kiếm trên hai nền, hàng cũ trước hàng mới](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/so-kiem.png), [17 dáng](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/bang.png), [bóng đen](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/den.png), [tay](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/nam.png), [chuỗi thật](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/lien-90-1.gif) và [chậm](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/lien-90-4.gif). ImageGen mỗi hình một lượt, than3 và tay3 có prompt .txt cùng tên. Ghép bằng ghep.py với Pillow, NumPy và SciPy. Dùng tay sau riêng, không dùng dự phòng.

- Câu 2–4, 12 trên khung tĩnh. Kiếm ở tay gần, x lần lượt 476, 497, 466, 468, 497, 475. Bước lớn nhất 31 px, nối cuối 1 px. Tay xa ló sau ở 3–5, khuất nhiều nhất ở 5. Tóc xoay 0, +3, −3 độ mỗi nửa bước. Không kéo lệch hàng. Đã lọc mảnh rời dưới 200 px. Giày trụ ngang 90, 89, 88 px ở 1, 3, 4. Mũi giày theo CSV lùi 76 và 77 px. Kiểm lại trượt thực, bóng, mép vải 2× và độ rõ tay ở 5.
- Câu 6, 7, 11. Đã cân cả đai đứng theo đích chung. Trung vị vùng mẫu đai lệch tối đa 1 mỗi kênh, vùng tối quần và giày gộp lệch tối đa 3 so với đích. Đo bằng mau.py và so.py, chưa đo riêng từng giày. Kiếm dài khoảng 397 px thay cho 342, tăng bề rộng 65%. Trúng đòn hạ góc từ 32 xuống 28 độ để mũi khỏi xuyên đất. Chém 1 còn 5 px trên đỉnh. kiem.py kiểm riêng vùng hai chân đứng vì kiếm dài lọt vào vùng đo cũ. 34 lớp và thời lượng GIF đã qua kiểm script.
- Chưa xem chuyển động theo thời gian thật hoặc ¼ trong game. Đã chạy thử xuất game-tam/b7.py giữ nguyên vào thư mục trống. [Lắp thử](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/game-tam/README.md) bằng tệp lần 3. Claude kiểm lại câu 1–4, 6–8, 11–12 cả ngày, đêm, điện thoại và sau cây. Sửa vệt kiếm khi thiền trong bản lắp thử và kiểm chiều dài vệt vì đường hiệu ứng cũ dừng ở 315 px từ tay, mũi mới khoảng 346 px. Chưa có thi pháp, thú cưỡi, thay áo và chiêu để kiểm 5, 9, 10.

## Bảy món

[So trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/bo-lon/so.png) · [90 px](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/bo-lon/90.png). Hàng dưới là bản lớn. bo-lon/build.py dùng lớp rời của b6-ao-vai-29-14, giữ neo nắm, xuất bảy lớp và bảy hình ghép. Kiếm, Đao, Thương, Trượng tăng bề ngang 38–56%, chiều dài 2–7% vì sát đất. Cung tăng 28%, Bút dài thêm 17% và rộng thêm 42%, Quạt tăng 17%. Kiểm mép quạt sát cằm, ngón ôm cán và chân Thương, Trượng. Chỉ thử đứng B6, chưa đổi hiệu ứng hoặc lắp sáu món khác lên B7. Cỡ Bút thử vượt quy ước cũ, cần chủ dự án chọn.

Nếu lỗi đổi tay vẫn còn sau lần ba, giao Chủ dự án quyết. Nếu đạt Studio review, mời duyệt cùng [ba tỉ lệ](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/ti-le.png). Giữ ba chiêu R chờ duyệt, 50 nhân vật story và mọi điều kiện khác trong bảng. Không ghi đè B7 lần 1–3, B6, [các bản được bảo vệ](291-claude-duyet-rig.md#không-được-ghi-đè) hay bộ đang dùng. Không commit hoặc ship hình.
