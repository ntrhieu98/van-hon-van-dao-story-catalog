# Kiểm lại Lưu Vân Thứ và hai cầu · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Trước hết kiểm [thợ rèn #149 theo bản 399](399-kiem-lai-tho-ren-149.md). Sau đó kiểm các mục dưới theo [bản 396](396-sua-sau-kiem-395.md#codex-làm) và [Studio](../../../AGENTS.md#studio-game-review-đồ-họa). Chỉ dùng script, không vẽ lại, không có prompt mới. Lấy hai gói `Claude-146.zip`, `Claude-150-151.zip` từ [phiên sửa](https://app.devin.ai/sessions/5e688533c9a04a06a927729017e51b24); giải nén riêng từng gói bằng `unzip -n <gói> 'assets/*'` tại gốc repo. Không thay bản đang dùng.

## [#146](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/146) · [Lưu Vân Thứ 4](../../../assets/imagegen/hieu-ung/ban-thu/31-chieu-kiem-4/luu-van-thu/)

- `dong.py` thuôn và mờ đuôi trong 26 px, giữ cỡ 165/125/95 px. `scene.py` giữ thế đâm tới trước 520 ms. Ở `duoi-3x.png` (250–450 ms, hai hướng) không thấy mép đứng hay khoảng trống ở mũi kiếm khi phóng. Xem thêm `cham.png` và `nhip.png`.
- Đã giải mã tám GIF, đối chiếu lật gương từng khung ngang/dọc ở 1× và ¼×. Tổng 920/3680 ms, không còn khung 10 ms. Mốc nguồn 490/610/695 ms; GIF 1× làm tròn mốc cuối thành 700 ms, ¼× giữ chính xác. Đo Chrome ngang phải qua khung ghi màn hình: sáu vòng 1× khoảng 900–933 ms (trung bình 919), hai vòng chậm khoảng 3683 ms.
- [ ] Xem liên tục cả hai chiều và hai cỡ ở hai tốc độ, kiểm liền mạch lúc thu kiếm, độ nổi luồng đầu, mặt thỏ và vòng đỏ qua cả ba nhịp. Chưa kiểm trong game.

## [#150](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/150) và [#151](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/151) · [Hai cầu](../../../assets/imagegen/hieu-ung/ban-thu/31-clip-111-2/)

`clip.py` dựng mô phỏng 667 × 375, người 90 px. Mỗi tuyến có bảng PNG phóng 2×, CSV theo khung và GIF thường/chậm (`-4`). Đã kiểm số khung và thời lượng; ghi nhận sau đây từ bảng hình, không thay cho xem chạy liên tục.

- [ ] `cau-da` (96 khung): kiểm kỹ từ 4200 ms đến hết. Tuyến qua giữa hai trụ cuối gần (5132,1290), ra phía nền tuyết, không đi qua đỉnh trụ xa.
- [ ] `cau-go-sau` và `cau-go-truoc` (72 khung mỗi lượt): vào từ đầu Bắc và ra đầu Nam. Lan can trái che một phần người ở 2220–2520 ms; ở lượt khác người che trụ phải sau khi ra khỏi mặt cầu, khoảng 3720 ms. Soi chân, hai lỗ và lúc đổi hướng.
- [ ] Chưa kiểm va chạm thật, lỗ ván, lớp che và bề rộng thông suốt 200 px trong game. Không coi đây là duyệt map.

## Chuyển tiếp

Claude còn [kiểm V5 #159](../kiem-catalog-v5.md). Codex tiếp tục từ [mục 3 của bản 396](396-sua-sau-kiem-395.md#3-năm-người--55), làm 404 rồi bốn người còn lại, thử 402 trước 302/204, sau đó rồng, hai boss, phác áo và cánh, bảy hệ nữ. Giữ quyết định về 202, viền NPC và [việc tồn, 66 icon chờ duyệt, các nguồn cấm ghi đè](399-kiem-lai-tho-ren-149.md#việc-tiếp-nối). Không ghi đè hai thư mục mới, không sửa game, `duyet.md`, `.gitignore`, không commit ảnh thử, không `ship`. Ghi kết quả từng issue và phần chưa kiểm; không tự duyệt.
