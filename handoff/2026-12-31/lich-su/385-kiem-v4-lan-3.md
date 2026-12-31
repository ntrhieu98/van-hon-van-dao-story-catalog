# Kiểm bản sửa V4 lần 3 · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.** Kết quả ở [bản mời duyệt](386-moi-duyet-v4.md).

Kiểm độc lập theo [yêu cầu và ảnh lỗi 384](384-sua-v4-lan-3.md) và Studio review trong AGENTS.md. Các liên kết ảnh mở trong workspace. Codex đã xem khung tĩnh và bảng ảnh, chưa xem liên tục ở tốc độ thật và ¼, chưa chạy trong game. Nếu cùng lỗi vẫn còn sau lần sửa thứ ba, giao Chủ dự án quyết, nhất là tay chạy Quyền và đường đi ba làng.

## A2

[#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) · [Bảng 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-4/kiem.png) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-4/chan.csv) · [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-4/ghep.py).

- [Cung](../../../assets/imagegen/sheets/characters/ban-thu/b7-cung-4/), [Quạt](../../../assets/imagegen/sheets/characters/ban-thu/b7-quat-4/), [Bút](../../../assets/imagegen/sheets/characters/ban-thu/b7-but-4/), [Quyền](../../../assets/imagegen/sheets/characters/ban-thu/b7-quyen-4/) đều dùng thân 0 cho nhịp 0, 15, 16, 1, 2. Giữ bề ngang, đổi chiều cao cả thân theo nhịp và xoay tóc nhẹ. Lụa theo thân. Đo alpha trên 120 trong dải y 462–481, hai mép ngang không dịch, đáy lệch tối đa 2 px. Kiểm lại nhịp thở, tay và lớp áo trong GIF hai hướng.
- Cung 10–11 có tên đặc viền sẫm trên tóc và cằm, thấy thân tên trên đá và tuyết. So lúc buông tên 12. Quạt chỉ giữ tua ở 3, 12, 13. Kiểm chuyển tiếp tại chốt.
- [Quyền 4–9 hai hướng](../../../assets/imagegen/sheets/characters/ban-thu/b7-quyen-4/run/so-90.png) · [Prompt từng thân 7–9](../../../assets/imagegen/sheets/characters/ban-thu/b7-quyen-4/run/prompt.txt). Tay gập, giữ vạt xanh. Cẳng tay gần khung 8 hơi chúc xuống, chi tiết đai có khác khi phóng lớn. Xem có nháy ở 6 → 7, 9 → 4 không. Đây là lần ba, không vẽ lần bốn.

## Nữ mặc định

[#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) · [Sáu khung](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-9/sau.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-9/run/prompt.txt) · [GIF và script](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-9/). ImageGen vẽ riêng ba thân 3–5. So từng byte đầu, tóc, idle.png và frame-6 đến frame-8 giống bản 8. Không nhân tám hệ.

Khung mới kín gối. Ước lượng mép hồng cuối có trên 45 px màu váy mỗi hàng, y lần lượt 946, 917, 905, 953, 907, 914 trên khung 1300 × 1150. So cùng pha 3/6, 4/7, 5/8 lệch 7, 10, 9 px, dưới 1,1% chiều cao người. **Nếu tính cả sáu khung theo tọa độ màn hình thì biên độ 48 px vượt 3%**, riêng ba khung yêu cầu giữ nguyên đã lệch 46 px. Claude kiểm theo nhịp chân và xác nhận cách tính, nhất là lúc bật lên. Chưa kết luận đạt.

## Tuyệt kỹ Bút

[#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) · [Bảng chân cổng](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-20/but/kiem.png) · [GIF và script](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-20/but/). Đã thay chuỗi hạt bằng bụi mềm đổi sắc, lan và tan theo pha cổng. Bảng trích khung 16–23 và 32–39 hai khổ không còn hàng chấm tròn. Đo GIF 2,6 giây và 10,4 giây. Kiểm cả tám chân cổng lúc mọc và hạ, nhất là mép cắt đất. Giữ các phần đã đạt của bản 19.

## Ba làng

[#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) · [Script và clip](../../../assets/imagegen/hieu-ung/ban-thu/30-lang-net-5/). Ba map khớp từng byte bản 4. Tách màu mặt đường trên ô 1248 × 945 của nền gốc, bổ sung đa giác cầu, bậc, chỗ khuất và loại vật cản. A* trên lưới 6 px có tính khoảng cách tới mép, làm mượt trong vùng đã co. Từng làng có scene/di-duoc.png, dao.webp, route.json và kiem/di.mp4, chan.csv, route.jpg, moc-*.jpg.

| Bảng mỗi 4 khung | Mốc | Khung ngoài vùng / tổng | Chỗ cần xem kỹ |
|---|---:|---:|---|
| [Kinh](../../../assets/imagegen/hieu-ung/ban-thu/30-lang-net-5/kinh/kiem/kiem.jpg) | 10 | 0 / 614 | Mái chợ 172, 296, lan can 472–480, Tàng thư và mái trước cầu bắc 536–596 |
| [Nham](../../../assets/imagegen/hieu-ung/ban-thu/30-lang-net-5/nham/kiem/kiem.jpg) | 11 | 0 / 898 | Bậc võ trường 268, Tịnh xá 376–404, mái che gần hết người 544–548, Vọng gác đông ở (4248, 174), đệm phản chiếu mép trên clip để giữ trọn đầu |
| [Sơn](../../../assets/imagegen/hieu-ung/ban-thu/30-lang-net-5/son/kiem/kiem.jpg) | 10 | 0 / 940 | Tán tre 204–216 và 308–316, đầu cầu sát sân Tĩnh tọa 600–608, mép suối 656 |

Đã xem bảng mỗi bốn khung, chỉnh lớp che và soi lại các đoạn sửa. Số đo chỉ kiểm điểm chân theo mặt nạ. Cần Claude so với tranh và xem liên tục cả ba clip để bắt sai viền, cắt người, tên mốc hoặc đi nhầm lên vật cản. Lớp che ở chỗ cây và mái khuất đường vẫn là ước lượng.

## Chờ chủ dự án quyết

Giữ [câu hỏi Thanh Y và ảnh đo](384-sua-v4-lan-3.md#chờ-chủ-dự-án-quyết). Không sửa Thanh Y. Nếu chưa có trả lời, bản giao Chủ dự án kế tiếp nhắc chọn “Nhận Thanh Y 3,8 đầu” hoặc “Tách đầu Thanh Y để căn lại”.

Giữ [các việc kiểm tồn](384-sua-v4-lan-3.md#claude-chưa-kiểm) gồm hướng trái, độ lệch thân và kiểm trong game. [Các phần đã đạt](384-sua-v4-lan-3.md#kết-quả), 24 icon, Thương bỏ mực và ba loài quái chờ gộp duyệt một lần. [Rồng, áo, cánh, 29 chiêu, nữ tám hệ và các mã còn lại](384-sua-v4-lan-3.md#xong-thì) vẫn chờ điều kiện cũ.

Không ghi đè thư mục thử trong bản này, [các bản được bảo vệ](384-sua-v4-lan-3.md#không-được-ghi-đè), bộ đã duyệt hoặc bộ đang dùng. Chưa ghi duyệt, chưa thay hình, chưa ship.
