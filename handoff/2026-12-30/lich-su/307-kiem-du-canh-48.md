# Kiểm B7, vũ khí, chibi, Sương Khẩu và Du cảnh 48vh · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm một lượt theo [yêu cầu và các issue #101–106](306-sua-du-canh.md), [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa) và [bảng việc](../../README.md#việc-và-trạng-thái). Có phiên khác đang chỉnh cùng thư mục Du cảnh. Dùng đúng bản con dưới đây để kiểm cỡ 48vh. Chưa duyệt, chưa kiểm trong game thật.

## B7

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [Trước](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/tay-truoc-sau.png) · [16 cổ tay lần 4 phóng ba lần](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-4/co-tay-3x.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-4/)

Chạy ghep.py, kiem.py báo OK, so.py. CSV giống hệt, 14 lớp thân giống từng điểm, chỉ chay-3/4/5 khác ở tay sau. Câu 6 và 12 không thấy vòng xám. Trung vị RGB da nắm sau ở sáu khung lần lượt (244,183,152), (246,187,157), (242,180,148), (243,188,157), (243,188,156), (243,188,156). Claude kiểm lại trên game tạm, tốc độ thật và ¼, hai hướng, ngày đêm và trước sau cây.

## Vũ khí

[#102](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/102) · [So sáng tối](../../../assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-2/so-90.png) · [Prompt đốc](../../../assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-2/A.txt) · [Prompt thương](../../../assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-2/B.txt)

Câu 4, 6, 7, 12. Bảy dây qua ba hàng yêu cầu. Đốc có kiếm và ba vòng, chỉ ghép đĩa 38 × 40 ở (102,483) trước viền. Giữ hai thương, bản Linh đứng đầu bảng. Cả tám PNG trong roi không còn điểm mờ cách hình quá 4 px theo phép đo của so-90.py. Kiểm kỹ lỗ tiêu, nan quạt và dây cung ở bản lớn. Chưa gắn vào người.

## Chibi

[#104](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/104) · [Trước bên trái, sau bên phải](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-2/so.png). Đã chạy khu-quang.py cho 12 hình rồi mask.py riêng Tiên chủ, hạc, hồ ly. Câu 8 và 12 cần xem kỹ kẽ tóc, lụa trắng, lông đuôi và chân trên hai nền. Chưa kiểm chuyển động.

## Sương Khẩu

[#105](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/105) · [Trước sau](../../../assets/imagegen/hieu-ung/ban-thu/30-suong-khau-2/so-1254.jpg) · [Prompt nền](../../../assets/imagegen/hieu-ung/ban-thu/30-suong-khau-2/map-1254.txt) · [Bia rời](../../../assets/imagegen/hieu-ung/ban-thu/30-suong-khau-2/stele-v1.png) · [Prompt bia của phiên song song](../../../assets/imagegen/hieu-ung/ban-thu/30-suong-khau-2/stele-v1.txt) · [Neo](../../../assets/imagegen/hieu-ung/ban-thu/30-suong-khau-2/neo-v1.json)

Nền map-1254.png có bia nứt, vòng đồng tâm, bát đá, không dây hoặc ánh vàng. ImageGen trả 1254 × 1254, dưới 1536, giữ nguyên. Bia rời cùng kiểu nhưng đường nứt khác đôi chút. Câu 8 và 11 kiểm nền ở mức phóng trong demo, chưa dùng bia rời đè lên bia có sẵn.

## Du cảnh

[#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) · [Mở demo](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-2/kiem-48/index.html) · [Máy tính](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-2/kiem-48/hud.jpg) · [Điện thoại](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-2/kiem-48/mobile.jpg) · [Phải](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-2/kiem-48/phai.jpg) · [Trái](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-2/kiem-48/trai.jpg) · [48 ảnh gốc](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-2/kiem-48/kiem/)

Bản con kế thừa UI, ánh sáng, thời tiết và bảng điểm nắm từ bản đang làm song song. Chrome 1366×768 và 390×844 cho ô rộng 369 và 405 px. Người đứng khoảng 24% chiều cao, Khâu Bá thấp hơn. Bước 80 ms theo chiều rộng ô cho khoảng 25 và 27,5 px. Câu 3 cần kiểm trượt khi chạy thật. Câu 10 kiểm hai hướng ở 0, 2, 4, 6 và lúc chuyển khung. Bán Nguyệt bắt đầu ở chem-2. Xuyên Vân cũng lấy mũi kiếm ở chem-2 để thử vị trí, chồng hai lớp 2 px, chưa kiểm bằng cung. Phong Hồi hạ dưới mặt, Sa Bạo Trảm quanh hông. Kiểm thêm đường nối khi thu phóng và nhận diện icon khi hồi chiêu. Chưa kiểm câu 5 và 9.

Giữ các việc bị chặn và chờ duyệt như [bản 306](306-sua-du-canh.md#đừng-làm-lúc-này), gồm #106, #56, #57 và các việc phụ thuộc B7. Đạt thì gom lựa chọn B7, tỉ lệ đầu, cỡ người, thương và icon cùng ba chiêu R cho chủ dự án. Không ghi đè [các bộ cũ](306-sua-du-canh.md#không-được-ghi-đè), không thay hình đang dùng, sửa story, catalog hoặc ship hình.
