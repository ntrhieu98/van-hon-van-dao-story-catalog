# Sửa tiếp sau khi chốt hướng ba mã · 01/01/2027

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Đọc [405: gói riêng, prompt, nguồn và cách kiểm](lich-su/405-kiem-ban-sua.md) và [404: lỗi trước](lich-su/404-sua-sau-kiem-doc-lap.md). Kết quả dưới đây chỉ áp dụng cho ảnh thử. Không coi là duyệt phát hành. Đối chiếu các phiên kiểm [chiêu](https://app.devin.ai/sessions/7b2bc861193a47a698c8620a83895472), [nhân vật, rồng và boss](https://app.devin.ai/sessions/f4bde21d5cfc409690c969409ba67e36), [cánh và nữ](https://app.devin.ai/sessions/9add643d48d34c60b688023a379e0c2c).

Chủ dự án đã chốt hướng sửa ba mã, không duyệt hình. Xem [407: quyết định, gói ảnh và nguồn dựng](lich-su/407-kiem-ba-ma.md), [406: hàng đợi trước khi chốt](lich-su/406-ket-qua-kiem-lai.md).

## Kết quả và tiêu chí lượt tới

Các lỗi áp dụng cho cả hai hướng trừ khi ghi khác. Số trong ngoặc là câu [Studio](../../AGENTS.md#studio-game-review-đồ-họa). Làm một mẫu trước khi nhân rộng. Nếu cùng lỗi đã sửa ba lần, dừng xin hướng xử lý, không vẽ tiếp.

| Issue | Đã kiểm và phần còn thiếu |
|---|---|
| [#146](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/146) | Lưu Vân Thứ 5 (2, 3, 10): đạt phần sửa trên tám GIF ngang/dọc, trái/phải, 1×/¼×. 26 khung, 920/3.680 ms. Đuôi 250–450 ms liền, hai thế thu 520 và 590 ms nối được từ đâm về đứng. Giữ bản thử, chưa xác minh tốc độ, va chạm và lớp che trong game. |
| [#134](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/134) | 404 bản 9 (6, 7, 12): hạc có mỏ và cánh ở 270 px nhưng thành nét xanh ở 90 px. Tách chân đậu vai khỏi tóc và tăng khoảng trống quanh cổ. |
| [#137](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/137) | 402 bản 10 (4, 7, 12): đạt phần ảnh tĩnh sau khi hạ chuôi. Khoảng cách với bịt mắt rõ ở 90 px cả hai hướng; ảnh cận thấy khoen nối dây chéo với vỏ, vỏ và chuôi cùng trục. Giữ bản thử, chưa kiểm hoạt ảnh. |
| [#136](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/136) | 302 bản 10 (4, 7, 12): ba sẹo tách ở 270 px và ảnh cận, ảnh lớp xác nhận một đao cong liên tục. Chưa đạt ở cả hai hướng: sẹo chưa chạy xuống phần ngực trần và nhập thành mảng nhỏ ở 90 px; lớp áo che đến mức chưa đọc được trục chuôi–lưỡi. Mở thêm cổ áo để kéo sẹo xuống ngực, tăng khoảng trống giữa ba sẹo và cho lộ thêm đoạn cong, giữ đao là một lớp riêng. |
| [#138](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/138) | 602 bản 9 (6, 7, 12): đạt tiêu chí mới chủ dự án chốt. Ảnh cận đếm được hai răng vàng và 5 + 4 nhẫn. Ở 90 px vẫn đọc được dáng gù; không yêu cầu đếm ở cỡ này. Giữ bản thử. |
| [#139](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/139) | 308 bản 9 (2, 6, 12): mặt 270 px quá khắc khổ, khó nhận cùng người; ở 90 px vẫn mất nét tuổi. Giữ mắt và dáng môi gốc, giảm nếp nhỏ, ưu tiên mảng mí. Giữ áo viền bạc và đĩa đồng. |
| [#141](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/141) | 310 bản 9 (6, 7, 12): tóc mai, ria và râu đã rõ ở 270 px. 90 px vẫn khó nhận tuổi 62; làm rõ mảng bạc hai bên thái dương và dưới cằm, giữ nguyên ấn. |
| [#143](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/143) | 504 bản 9 (4, 7, 12): kim thẳng và tách ngón ở 270 px, vẫn là vệt mảnh cạnh mặt ở 90 px. Tách đầu cầm với thân kim, giữ da trắng xanh và một kim duy nhất. |
| [#140](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/140) | 204 bản 9 (4, 7, 12): Xích Nham Ma Đao hiện nguyên lưỡi nhưng lơ lửng sau hông, thiếu chốt treo. Vệt bỏng ngực trái còn nhạt ở 90 px. Giữ tệp đao riêng đã duyệt, không vẽ lại hay dùng đao 402. |
| [#148](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/148) | Rồng 5 (1, 5, 8): bốn chân và bóng bám đất, người ngồi trên lưng, vòng 7→0 êm. Khung 0–7 ở 1× gần như đứng im. Vẽ thêm thế phồng ngực và nâng cổ riêng, không co giãn toàn thân; cố định bàn chân, giữ yên ±3 px và hông lệch tối đa 2 px. |
| [#144](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/144) | Cổ Lôi Giao 3 (3, 12): xoay 480–750 ms đỡ giật nhưng 750→880→980 ms giống tua ngược, 1.100→1.190 ms gần trùng. Cần thế hãm riêng, thân cuộn dần, giữ độ dày và tia điện. |
| [#145](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/145) | Thạch Linh 3 (3, 8, 12): hết lặp bước, đã có nén và khuỵu. 1.310 ms lặp thế 1.100 ms, tay bật ngược sau va chạm. Vẽ thế hồi riêng, giữ bóng dưới chân trụ ở 1.400 ms, hạ gối liên tục đến 1.530 ms. |
| [#153](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/153) | Cánh 2 (7, 12): đạt phác tĩnh; hai cánh cân hơn và cánh xa tách tóc ở 90 px, cả hai hướng. Chờ chủ dự án chọn phom trước khi vẽ ba thế vỗ. Chưa kiểm chuyển động và lớp trang bị. |
| [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) | Nữ bản 2: Trượng, Cung, Bút, Quạt, Quyền đạt phần kiểm bản thử. Thương 12→14 thiếu lực đâm; Đao 13→14 bật góc ở 1×, cả hai hướng (3). Chỉ sửa hai hệ này, giữ cỡ vũ khí đã tăng. Đính chính câu 8: GIF bản 1 đã có bóng elip trên bản đồ, không phải thiếu bóng; bản 2 nhấn thêm bóng sát chân trụ, giảm khi rời đất. PNG riêng không có bóng. |

### Bảy hệ nữ · hai hướng, 90/270 px, 42 GIF 1× và ¼×

| Hệ | Câu Studio | Kết quả và yêu cầu |
|---|---|---|
| Thương | 3, 4 | Hai tay nắm rõ. Khung 12→14 mũi tiến quá ít so với thân; vươn người, tay và mũi rồi thu về, không đổi chiều dài cán. |
| Đao | 3 | Khung 13→14 (80 rồi 70 ms) dựng đứng sang ngang khi vai ít chuyển. Thêm thế xoay vai dồn lực, không chỉ xoay lưỡi. |
| Trượng | 3, 4 | Khung 8–10 ngón ôm cán, đầu trượng nổi và ổn định. |
| Cung | 4 | Khung 12–13 kéo sát má, 14 mở ngón, trả dây và tên rời. |
| Bút | 4, 7 | Dài 0,69 người; 6–11 ngòi chúc về trước, 14→15 không đổi điểm nắm đột ngột. |
| Quạt | 4, 7 | Khung 0, 6–11, 16 chốt trước ngực, không che miệng. |
| Quyền | 3, 7 | Khung 0, 12–13 nắm xanh tách áo, 6–11 đọc được hai tay vung. |

## Ràng buộc và việc chuyển tiếp

- Hướng sửa #137, #136 và tiêu chí #138 đã chốt; không yêu cầu chủ dự án trả lời lại. Giữ đao của 402, 302 và 204 riêng, không áp dụng mẫu này cho 204.
- [#149](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/149) đạt phần dọn ảnh, chưa nhân ra 16 NPC. [#142](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/142) giữ tỉ lệ 202, không vẽ lại. [#152](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/152) mới đạt ý tưởng áo đuôi én, chờ chọn phom.
- [#150](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/150) và [#151](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/151): chưa thấy lỗi tái hiện trên GIF, không sửa theo suy đoán. Chưa kiểm trong game: va chạm, lối đi 200 px, khe ván, lớp che, chân trụ, bóng, ánh sáng động, thay trang bị, tốc độ và nối trạng thái.
- Giữ [V5 #159](../2026-12-31/kiem-catalog-v5.md) cho Claude, [66 icon Game #300](https://github.com/giathanh/van-hon-van-dao/issues/300) chờ chủ dự án và [việc tồn 396](../2026-12-31/lich-su/396-sua-sau-kiem-395.md#giữ-lại-cho-lượt-sau). Không đóng issue mẹ.

## Cách giao sửa

Tiếp tục Vân Hạc, rồi Cơ Huyền, Tiêu Hoằng, Trình Dĩ, Hạ Hầu Tranh và phần còn thiếu của Hạ Hầu Trấn. Sau đó là rồng đứng, hai boss, Thương và Đao. Không vẽ lại Cốt Đà hoặc Mã Lục cho những điểm đã đạt. Với mọi bản thử, chưa kiểm trong game: đổi trang bị, trượt chân, lớp che, tốc độ, va chạm, hiệu ứng riêng và ánh sáng động.

Lấy ảnh tham chiếu và prompt từ [405](lich-su/405-kiem-ban-sua.md) và [407](lich-su/407-kiem-ba-ma.md). Với từng mục chưa đạt, giữ nguyên nguồn và thêm yêu cầu ở dòng tương ứng: `Preserve the reference character, scale, costume, camera, lighting and transparent margin. Change only the specified detail or transition. Test silhouette at 90 px. No text, ground or baked shadow.` Không dùng lại khung chạy làm khung hãm hay khung nện làm khung hồi. Lưu riêng trong `assets/imagegen/` tại `sheets/characters/ban-thu/{b7-story-11,boss-noi-01-4,b7-nu-bay-he-3}/` hoặc `quai/ban-thu/toa-ky-rong-6/`. Giao Claude kiểm cả hai hướng, cỡ 90/270 px sáng/tối và GIF 1×/¼× trên bản đồ trước khi xin duyệt.

Không ghi đè [nguồn bảo vệ](../2026-12-31/lich-su/396-sua-sau-kiem-395.md#không-được-ghi-đè), Nữ Kiếm 3, đầu tóc nữ 9, hình đứng hai boss, hình đã duyệt hay bản thử cũ. Không sửa `handoff/duyet.md`, `.gitignore`, HTML sinh tự động hoặc repo game. Không commit, phát hành hay coi bản thử là đã duyệt.
