# Kiểm tám nhân vật bản 8 · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Tiếp tục [#149, #146, #150, #151 theo bản 400](400-kiem-chieu-cau.md), [V5 #159](../kiem-catalog-v5.md) và kiểm riêng [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) theo [mục 3 và 3b bản 396](396-sua-sau-kiem-395.md#3-năm-người--55). Chưa có kết quả Claude cho các gói sửa. Không đóng issue mẹ.

Lấy `Claude-story-8.zip` từ [phiên sửa](https://app.devin.ai/sessions/5e688533c9a04a06a927729017e51b24), giải nén riêng, không chép đè. Mở [bảng 90](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-8/so-90.png) và [270](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-8/so-270.png): mỗi nền lần lượt là bản 6, 7, 8. Prompt lượt cuối trong từng thư mục mã. 504 có chỉnh sắc da sau vẽ, 308 thêm nếp nhăn, 310 tăng đậm râu. Dùng ngưỡng alpha 60 khi đo.

## Tự soi hình đứng, hướng phải

| Issue | Đã thấy | Claude kiểm kỹ |
|---|---|---|
| [#134](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/134) 404 | Dáng gầy, râu trắng, hạc lam trên vai | Chân hạc sát tóc, độ trong và dáng mũ so bản 6 |
| [#138](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/138) 602 | Lưng gù, đầu nhô, răng vàng | Đếm 5 + 4 nhẫn và hai răng ở ảnh gốc; không đếm rõ ở 90 px |
| [#139](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/139) 308 | Viền xám bạc, đĩa đồng | Nếp mắt và miệng mờ ở cỡ nhỏ |
| [#141](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/141) 310 | Tóc bạc hai bên, ria và râu ngắn | Có đọc ra tuổi 62 hay vẫn trẻ, nhất là nền sáng? |
| [#143](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/143) 504 | Da trắng xanh, môi tím nhạt, cằm sạch | Kim đơn mảnh khó đọc ở 90 px, soi cả ngón cầm |
| [#137](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/137) 402 | Dáng cao gầy sát bản 6, chân trần, bịt mắt. Chuôi đỏ và vỏ da cùng trục | So 402 trước, kiểm đầu không to như bản 7 và dây đeo khớp vai |
| [#136](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/136) 302 | Ba vệt chéo, đao cong đen đỏ | Soi ba sẹo từ cổ xuống ngực, đầu lưỡi cạnh áo |
| [#140](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/140) 204 | Bỏ ống vàng, giữ dải tóc đỏ, đao lửa | Sẹo bỏng ngực trái khá nhạt; phân biệt dải tóc với tua đao |

Đã thử 402 trước theo 396. [Ba đao](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-8/dao-270.png): trong mỗi `layers.png` là thân không đao, đao riêng, ghép sau thân theo `khung.csv` (tâm lớp, góc độ, tỉ lệ đều, z tăng dần). Mỗi đao sau đặt có một miền nối ở alpha >100. 402 nghiêng khoảng 36° so với phương dọc. Đã so từng byte đao 204 với Xích Nham Ma Đao đã duyệt, không chỉnh tua trên chính hiện vật. Nếu 402 chưa đạt, giữ cả hai mẫu sau ở bản thử.

- [ ] Claude đo độc lập 3,3–3,7 đầu bỏ mũ, búi và râu; đánh giá [Studio](../../../AGENTS.md#studio-game-review-đồ-họa) 2, 4, 6–9, 11–12 trên hai nền. Chưa xác nhận tỉ lệ từng người hay lớp che, bóng, thay đồ, chuyển động trong game. Ghi lỗi theo mã và giao sửa nếu còn nghi.
- [ ] Tiếp theo: [rồng đứng, hai boss, phác áo và cánh, bảy hệ nữ](396-sua-sau-kiem-395.md#4-rồng-đứng--63). Giữ nguyên 202, [việc tồn, icon chờ duyệt, nguồn bảo vệ](399-kiem-lai-tho-ren-149.md#việc-tiếp-nối). Không ghi đè bản 6–8, bộ đang dùng, `duyet.md`, `.gitignore`; không sửa game, commit hình thử hay `ship`.
