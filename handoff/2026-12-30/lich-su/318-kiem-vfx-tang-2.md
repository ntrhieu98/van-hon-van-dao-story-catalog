# Kiểm VFX III bản 2 và khung lắp tên · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

[#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) · [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) · [Yêu cầu và prompt nguyên văn](317-sua-vfx-tang.md) · [Việc còn lại giữ theo bảng](../../README.md#việc-và-trạng-thái)

Mở [bản thử](../../../assets/imagegen/hieu-ung/ban-thu/30-vfx-tang-2/index.html) và [so sánh III cũ bên trái, mới bên phải](../../../assets/imagegen/hieu-ung/ban-thu/30-vfx-tang-2/so-sanh.jpg). Kiểm lại từng dòng [bảng lỗi](317-sua-vfx-tang.md#việc-2-vá-hiệu-ứng-bằng-script-103) theo Studio review trước khi mời duyệt.

## Cung

- [Ba dáng](../../../assets/imagegen/hieu-ung/ban-thu/30-vfx-tang-2/ban/dong-tac.jpg) · [Hai hướng ¼×](../../../assets/imagegen/hieu-ung/ban-thu/30-vfx-tang-2/ban/keo-day.gif). ImageGen dùng hình giữa cắt từ ban/goc.png và bản thu nhỏ hero/dung-0.webp. Nguồn mới ban/lap.png, prompt ban/lap.txt, xuất bằng ban/cat.py và cập nhật khop.csv.
- Câu 4, phóng 3× thấy hai đoạn dây về nắm tay phải, chỗ nối khuất trong ngón, một tên vượt cung, hết que thừa. Tên hơi chếch lên về bên phải. Kiểm lại độ nghiêng và cảm giác kéo vì tay lùi ít, chủ yếu nâng lên.
- Câu 3, 12, đối chiếu sáu vùng ở hai chân, đầu, hai đầu cung và tay trái với ban-1 bằng sai khác RGB nhỏ nhất trên khung 1120 × 720, lệch tối đa 1 px mỗi trục. Nét mặt và nếp áo có khác nhẹ. Đã xem ảnh hai hướng trên map, Claude xem liên tục qua 0, 160, 520 ms để chốt độ giật. Ba khung bỏ alpha dưới 16/255, ban-1 và ban-2 giữ nguyên mọi pixel từ 16 trở lên.
- Giữ việc chỉnh độ cong và màu cung cho bộ chính thức như bản 317.

## Sáu chiêu

- [Script](../sua-vfx-2.py) báo OK. Chrome chạy phím 1–6 và L, không ghi nhận lỗi trang hay tải tệp. Chụp 288 mẫu ở 20, 48, 72, 92%, hai hướng, mặc định và ?24, 1024×600, 390×844 và 844×390. Đã xem một phần ảnh, chưa xác nhận bằng mắt mọi tổ hợp.
- Câu 8, 10, 11, xem nhip.jpg, trai.jpg, doc.jpg, ngang.jpg và cham.mp4. Ở 48% vẫn thấy nhân vật chính. Kiểm kỹ Phong Hồi ở 22–24% và 54–80%, phượng cạnh HUD ở 24%, tên trên màn dọc và độ che người bên cạnh khi chạm. Chưa thử với người chơi thứ hai.
- [Đo lại](../../../assets/imagegen/hieu-ung/ban-thu/30-vfx-tang-2/do-phu.csv) ở 1280×720, cả sáu vượt II về số pixel sáng và số cột ở đỉnh. Hai MP4 và hai GIF giải mã hết, du-canh.zip qua unzip -tq.
- Chưa kiểm game thật, FPS, máy thật, nhiều chiêu đồng thời, cảnh báo boss, đêm, thay áo và vùng sát thương.

Giữ nguyên [các bộ cấm ghi đè](317-sua-vfx-tang.md#không-được-ghi-đè), cả bản thử này. Không tự duyệt hay ship hình. Nếu đạt thì gom các mục chờ duyệt theo [bản 314](314-sua-vfx-dai.md#xong-thì), gồm cả #104 và #105. Nếu còn lỗi ghi rõ chiêu, hướng, cỡ, mốc và giao lại theo vòng tự động.
