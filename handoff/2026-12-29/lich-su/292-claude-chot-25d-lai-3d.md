# Chốt hướng hình: 2.5D lai 3D · 29/12/2026

> **Bị từ chối.** Chủ dự án: "Chuyển 3D thì thôi không đủ đầu tư". [Bản thay thế](293-claude-ban-thu-theo-mau.md).

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

## Chủ dự án nói gì

> cầm vũ khí di chuyển quá kì · nhân vật và mọi thứ còn khá là nhỏ · chưa rực rỡ giống con game quy-lo-kiem lắm · nét vẽ bớt chibi lại · trang bị vẽ khá là cổ trang, chưa đủ tiêu chuẩn như bộ phim tu tiên như tiên nghịch · loại bỏ thể loại pixel hẳn, build cho giống 2.5D lai 3D · nhân vật vẽ trong game phải gần giống với hình vẽ

Rig 2D **không được duyệt**. [Bản lưu](291-claude-duyet-rig.md).

## Vì sao làm lâu mà chưa đạt

1. **Mỗi lỗi phải vẽ lại từng khung.** Tay, cán, nếp áo mỗi khung mỗi khác. Đến nay đã có 291 bản bàn giao lưu lịch sử và 164 thư mục thử nhân vật.
2. **Duyệt ảnh rời, tới cuối mới xem trong game.** Trượt chân, người nhỏ và cách cầm vũ khí chỉ lộ ra khi chạy thật.
3. **Trong game mất chi tiết.** Người vẽ cao 413 px nhưng chỉ hiện 82 px trên bản đồ. Nền 1600 × 1100 px phủ cả bản đồ nên phóng to là nhòe. Hình pixel V3 còn đứng cạnh hình V4.
4. **Phong cách đổi giữa chừng.** Sáng 29/12 chốt tông lạnh, ít màu; chiều cùng ngày cần rực hơn.

## So các cách làm nhân vật

| Cách | Giống hình vẽ | Linh hoạt | Đổi áo, vũ khí | Kết luận |
|---|---|---|---|---|
| Vẽ từng khung | Cao, nhưng lệch giữa các khung | Tùy từng khung | Vẽ lại gần hết | Dừng cho người chơi |
| Rig cắt mảnh 2D, cách Quy Lộ Kiếm dùng | Cao nhất | Khó xoay người | Cắt lại từng hướng | Phương án dự phòng |
| **Model 3D, render sẵn thành ảnh 2D** | Phụ thuộc model, rủi ro chính là gương mặt | Cao, mọi hướng dùng chung chuyển động | Gắn món mới vào xương rồi render lại | **Đề xuất thử** |
| 3D chạy trực tiếp trong game | Như trên | Cao nhất | Dễ nhất | Chưa làm: phải đổi phần vẽ của game |

Dead Cells làm theo cách thứ ba: họa sĩ của game viết rằng thêm giáp chỉ cần gắn vào model, và chỉnh nhịp đòn hàng chục lần trong vài phút. Người trong Dead Cells chỉ cao khoảng 50 px, nên nó không chứng minh được phần gương mặt ở cỡ lớn. [Bài viết gốc](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-).

Kiếm Đài 3D bị dừng cùng ngày vì người dựng bằng khối hình học, trông như đồ nhựa. Lần này model phải tạo từ hình vẽ đã chọn, không dựng bằng code.

## Đề xuất: một nhân vật, ba cổng

Trong lúc thử thì dừng mọi việc vẽ khác của nhân vật và trang bị.

| Cổng | Làm gì | Ai | Đạt khi | Tối đa |
|---|---|---|---|---|
| 1 | Áo tu tiên mẫu, hai cách phối màu, có hình trước, ngang, sau, [#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) | Codex | Chủ dự án chọn một bản | 2 vòng |
| 2 | Dựng model từ hình đã chọn, render đứng yên cạnh hình vẽ | Chủ dự án tải hình lên dịch vụ dựng 3D, Claude làm Blender | Mặt, tóc, áo nhận ra cùng một người ở cỡ trong game | 2 vòng |
| 3 | Đứng, chạy, chém kiếm, xem **trong game** | Claude | Chân không trượt, tay ôm cán, vải bay, hết cảm giác lạ | 2 vòng |

Cổng 2 trượt thì về phương án dự phòng: rig 2D từ chính hình vẽ, thêm lưới mềm cho vải và tóc. Không sửa tới vòng ba.

**Màu:** nền và bản đồ giữ tông lạnh, dịu; người, vũ khí và chiêu dùng màu rực, có ánh viền. Quy Lộ Kiếm cũng làm nền dịu để chiêu nổi.

**Cỡ:** camera phóng 2 lần, người cao khoảng 20% màn hình thay vì 11,7%. Đổi lại tầm nhìn mỗi chiều hẹp đi 43%, nên phải kiểm đánh boss và vùng báo đòn. Nền cần vẽ lại nét hơn.

**Tỉ lệ người:** #101 thử 6,5–7 đầu; mức đang chốt là 5,5–6.

## Rủi ro

- **Bộ nhớ:** ảnh render nhiều hướng nặng. Ước tính một khung 300 × 420 px tốn 0,5 MB, một áo 180 khung khoảng 90 MB. Vũ khí phải render thành lớp riêng, và chỉ nạp áo đang có mặt.
- **Dịch vụ dựng 3D:** gói miễn phí của [Meshy](https://www.meshy.ai/pricing) theo giấy phép CC BY 4.0, được dùng thương mại nhưng phải ghi nguồn; gói Starter ghi 260.000 đồng mỗi tháng, hình thuộc về người mua. Hunyuan3D-2.1 cần 21 GB VRAM và CUDA để tô màu, máy Mac M4 16 GB không chạy được phần này. Giá và điều khoản của Tripo, VRoid, Mixamo chưa kiểm.
- **Áo rộng và tóc dài** là phần rig tự động dễ hỏng nhất. Đây là suy đoán, cổng 3 sẽ trả lời.

## Đã có để xem ngay

Bản game tạm trên máy chủ dự án: nhịp chạy mới 16 khung, chém Kiếm và đâm Thương 13 khung, phóng 2 lần, thêm chế độ màu rực. Code lưu ở `ban-thu/b6-rig-chay-1/game-tam.patch`, chỉ có trên máy. Đây vẫn là rig 2D cũ, dùng để xem cỡ và màu, không phải hướng mới. Chưa đo lại độ trượt chân trong game.

## Sau khi chủ dự án trả lời

- **"Chốt 2.5D lai 3D"**: Claude giao Codex cổng 1, sửa `docs/nhan-vat-v4.md`, `bang-mau.md` và mục cách vẽ trong `AGENTS.md`.
- **Không đồng ý**: ghi điểm khác, chưa giao việc vẽ nào.

Ba áo B6, ba chiêu R và dáng đi B5 vẫn chờ duyệt, nhưng không cần trả lời trước cổng 1. Giữ nguyên danh sách [không được ghi đè](291-claude-duyet-rig.md#không-được-ghi-đè).
