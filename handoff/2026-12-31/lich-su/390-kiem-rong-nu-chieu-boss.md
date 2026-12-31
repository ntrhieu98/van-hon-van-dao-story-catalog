# Kiểm rồng, nữ Kiếm, ba chiêu và hai boss · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.** Đã chuyển phần kiểm sang [bản 391](391-nu-kiem-3-va-story.md).

Mở [trang xem chung](../xem-ban-thu.html?v=2) trong workspace, chọn tốc độ, hướng và khổ màn hình. Xem [báo cáo rà soát 236 hình trong gói V4 và các nhóm catalog](../ra-soat-do-hoa.md) cùng [yêu cầu và tiêu chí bản 389](389-sua-rong-nu-chieu.md). Đây là bản thử, chưa duyệt. Chủ dự án yêu cầu rà và gom phần vẽ trong phiên này, kiểm studio trước khi bàn giao.

## Kiểm lại sau khi sửa

- **Rồng cưỡi [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63)** · [Tám dáng](../../../assets/imagegen/quai/ban-thu/toa-ky-rong-2/so.png). Dùng lại đầu 0, tóc trễ một dáng. Đã đối chiếu đầu, yên và viền vạt áo. Soi tiếp chỗ nối bờm dáng 1 và 5 cùng nhịp sóng qua 7→0. Chỉ sửa script.
- **Ba chiêu Kiếm [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)** · [Bản 2](../../../assets/imagegen/hieu-ung/ban-thu/31-chieu-kiem-2/). Giữ nguyên ba art.png. Đã kiểm 24 GIF và bảng khung. Đối chiếu các mốc trong báo cáo, nhất là mảnh gió trên đá, khoảng giữ vòng 330–620 ms và độ rõ năm kiếm trên tuyết. Chạy từng dong.py cùng scene.py ở thư mục cha nếu cần dựng lại.
- **Hai boss bổ sung sau rà soát** · [So cũ và mới](../../../assets/imagegen/sheets/characters/ban-thu/boss-dong-31/doi.png) · [Mười hai ô](../../../assets/imagegen/sheets/characters/ban-thu/boss-dong-31/so.png). Mỗi con thêm năm dáng và một dáng đứng đối chiếu, cùng nhìn phải. So nối với dáng đứng đã duyệt, lực nện, chân trụ, tia điện Lôi Giao. GIF là chuỗi sáu trạng thái đơn. Prompt [Cổ Lôi Giao](../../../assets/imagegen/sheets/characters/ban-thu/boss-dong-31/loi-giao/prompt.txt) và [Thủ Đài Thạch Linh](../../../assets/imagegen/sheets/characters/ban-thu/boss-dong-31/thach-linh/prompt.txt). Chưa có issue riêng cho hai bộ này.
- **Nữ Kiếm [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)** · [So thân](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-2/chay-so-goc.png) · [Hai hướng](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-2/chay-90-toi.png) · [Vận công](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-2/van-90-sang.png). Câu 2–4 và 12 **chưa đạt khi chạy**. Trên cả hai hướng, góc 16–18° nhưng điểm nắm nhảy 12,1 px ở 8→9, 9,9 px ở 9→10, 11,2 px ở 10→11 và 1 px ở 11→6 theo khung.csv nhân 90/1023. Riêng 6→7 của bộ giữ lại đã lệch 5,6 px. Ba dáng mới vẫn có thay đổi nếp váy và đường giày. Cần đối chiếu toàn bộ sáu thân với một vùng nắm chung trước khi giao sửa, tránh dời riêng kiếm khỏi ngón hoặc cắt tay. Vận công dùng −78° để hở mắt và thủ ấn, mũi vượt tóc. Kiểm lại vòng tay và lưỡi ở cả hai hướng. [Thư mục prompt và bảng khung](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-2/) có các tệp chay-3-lan-3.txt, chay-4-lan-3.txt, chay-5-lan-3.txt và van.txt, kèm các lần thử trước.

## Phần còn lại

Đây là lần giao sửa thứ nhất theo bản 389. Phân biệt số lần thử ImageGen nội bộ với số lần giao sửa. Không nhân ra bảy hệ nữ khi mẫu Kiếm chưa đạt. Nếu một lỗi đã qua ba lần sửa mà vẫn còn, chuyển chủ dự án theo AGENTS.md. Claude kiểm độc lập, ghi vị trí lỗi theo từng khung và hướng. Chưa trình duyệt bộ chưa đạt.

Chưa chạy trong game hoặc xem chuyển động liên tục ở hai tốc độ. Còn kiểm thay đồ, độ lệch thân 3%, [các việc kiểm tồn](384-sua-v4-lan-3.md#claude-chưa-kiểm) và các nhóm trong [bảng việc](../../README.md#việc-và-trạng-thái). Giữ phần phác áo và cánh, 26 chiêu, bảy hệ nữ, rồng đứng yên và ba loài cưỡi, các mã story, đạo cụ rời ba làng. Lỗi cắt kiếm nam và thiếu mã thỏ thuộc repo game, xem đề xuất trong báo cáo, chờ lệnh đăng issue.

Không ghi đè bất kỳ bản thử nào ở trên, các [nguồn bảo vệ của bản 389](389-sua-rong-nu-chieu.md#không-được-ghi-đè), hai dáng boss đã duyệt hoặc bộ đang dùng. Không sửa duyet.md, .gitignore hay game. Không ship hình thử.
