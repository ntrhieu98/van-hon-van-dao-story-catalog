# Kiểm Cốt Đà, Hạ Hầu Trấn và Mã Lục · 01/01/2027

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Theo [bản 406](406-ket-qua-kiem-lai.md), chủ dự án trả lời “ok cứ theo đề xuất” trong [phiên sửa](https://app.devin.ai/sessions/5e688533c9a04a06a927729017e51b24): hạ chuôi Cốt Đà, hạ cổ áo Hạ Hầu Trấn và đếm răng, nhẫn Mã Lục ở ảnh cận. Đây là chốt hướng sửa, không duyệt hình.

Lấy `Claude-3-ma.zip` từ phiên sửa, chỉ lấy `Nguon-3-ma.zip` nếu cần dựng lại. Bản thử nằm dưới `assets/imagegen/sheets/characters/ban-thu/`. Đối chiếu `b7-story-10/so-90.png`, `so-270.png`, `b7-90.png`, `b7-270.png` và ảnh cận, nền sáng/tối, hai hướng theo [tiêu chí Studio](../../../AGENTS.md#studio-game-review-đồ-họa).

| Mã | Thay đổi và điểm cần kiểm |
|---|---|
| [402 · #137](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/137) | Hạ chuôi, giữ trục vỏ và chuôi. Kiểm `402/detail.png`: dây chéo nối qua khoen đến đai vỏ, chuôi không chạm bịt mắt ở 90 px. Giữ nguyên thân và ảnh đao nguồn. |
| [302 · #136](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/136) | Hạ cổ áo để lộ ba sẹo, xoay cả lớp đao để lộ gốc và đoạn cong. Kiểm `302/detail.png`, `302/layers.png`: ba sẹo tách nhau và hai đầu đọc như một đao. Giữ ảnh đao nguồn và viền thân. |
| [602 · #138](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/138) | Không vẽ lại bản 9. `b7-story-9/602/chi-tiet.png`: đếm hai răng vàng, năm nhẫn một tay và bốn nhẫn tay kia. 90 px chỉ cần gợi răng vàng, nhẫn và sống lưng gù, không cần đếm. |

Nguồn và prompt từng lần nằm trong `b7-story-10/{402,302}/prompt.txt`. `rap.py` ghép vùng sửa và gọi `ghep.py`; vị trí, góc và lớp trong từng `khung.csv`. Nguồn dựng thêm: thân và đao `b7-story-8`, mẫu `b7-nhan-vat-4/chuan.png`. Không sửa #140, không thay đao 204 bằng đao 402. Chỉ kiểm hình đứng; chưa kiểm chuyển động, đổi đồ, lớp che, ánh sáng trong game hoặc duyệt phát hành.
