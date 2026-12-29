# Kiểm đồ họa 2.5D theo cảnh chiến đấu · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Bị chặn.**

Chờ chủ dự án nhắn kiểm chung. Giữ [các việc đang mở và thứ tự phase](207-codex-studio-25d.md), [bảng trạng thái](../../README.md) và toàn bộ bản thử cũ. Dừng 3D. Không thay bộ đang dùng hay merge V4. Chỉ tạo bảng đối chiếu từ tệp có sẵn và thử nhịp, không có prompt vẽ mới.

## Map · [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56)

[Ảnh ghép](../map-25d.md) còn gộp nền, đạo cụ xếp thành hàng, trống và rơm hút mắt. Để hậu cảnh mây và đảo nhạt, tách nền đường cùng mặt nạ đi lại, thân vật thể che theo vị trí chân, tán lá tiền cảnh có thể mờ khi che người. Thử đi vòng qua một vật thể trước khi nhân rộng. Bóng sát đế giày theo chân trụ, bóng đổ mềm cùng hướng bóng đạo cụ. Demo hiện dùng một ellipse cố định 29 × 6 theo bán kính, không đổi khi chùng hoặc lướt.

## Màu sắc và ánh sáng tiên hiệp

Chủ dự án yêu cầu “Màu sắc phải có chiều sâu nhé, VFX hiệu ứng phải nổi bật như các tựa game/phim tiên hiệp”. Đề xuất cho bản thử tiếp theo, chưa đổi màu hình gốc.

- Cảnh xa phủ sắc lam xám, bớt nét và bớt tương phản. Mặt đường ấm hơn đá, giữ khe đá tối nhưng giảm chi tiết ngay dưới chân. Chỉ điểm sắc mạnh ở vật tương tác. Áo trắng ngả ngà ở nơi bắt nắng, bóng vải chuyển lam ngọc, đường viền tối phân tách từng lớp. Giữ điểm sáng kim loại hẹp hơn mảng sáng trên vải.
- Kiếm Ảnh dùng nền chàm, thân kiếm lam ngọc, cạnh trắng xanh. Bán Nguyệt dùng đồng sẫm, hổ phách và vàng ngà. Bách Mạch dùng lục sâu, xanh ngọc và nhụy vàng. Phân biệt Xuyên Vân bằng các cổng xanh lục ánh kim và Vọng Nguyệt bằng trăng tím, cánh hồng bạc. Đỏ thuần ưu tiên cho cảnh báo.
- Khi tụ, ánh phản chiếu bắt đầu ở tay và chuôi. Khi phóng, mở vệt chính và chiếu màu lên mép áo hướng về nguồn sáng cùng một vùng nhỏ trên đất. Khi chạm, chớp ngắn ở cạnh mục tiêu rồi tắt lõi trước, để vân khí và hạt sáng tan sau. Tránh tăng sáng cả màn hình. Khi đứng yên chỉ giữ vài hạt chuyển động thưa, không che tay và giày.
- Claude so trước, đỉnh và sau đòn trên đá tối, cỏ và cát sáng. Kiểm cả bản thu nhỏ và thang xám. Cần nhận được hình chiêu bằng đường nét, tách được người khỏi nền, thấy mục tiêu và viền đỏ xuyên suốt. Icon dùng cùng hình và chuyển sắc với chiêu.

## VFX · [#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89)

[Ba mức 115, 120, 125%](../../../assets/imagegen/hieu-ung/ban-thu/studio-25d-29/115-120-125.jpg) lấy từ [demo](../../../assets/imagegen/hieu-ung/ban-thu/van-khi-sau-29/index.html), bật cảnh báo cùng khung, thu nhỏ để đặt cạnh nhau. Các cột thay đổi cả cụm hiệu ứng. Đề xuất dưới đây về từng lớp cần thử riêng.

- Kiếm Ảnh 73, Xuyên Vân 107 và Vọng Nguyệt 94 lóe trắng ở đầu Cuồng Lang. Thử 120% riêng thân kiếm khí, đuôi và cung ngoài, cho đuôi tan trễ. Co lõi trắng, giữ vòng đỏ và số đọc được.
- Bán Nguyệt 77 trùng màu cảnh báo. Giữ cung cam vàng, bỏ tia đỏ sát đất tại mép vòng. Bách Mạch 82 đã sát lề trái, giữ 115% cho tán cây, nhấn cánh hoa hướng lên.
- Tách lớp sau lưng, vệt chính từ tay, lớp trước chân và mảnh tan. Ánh viền chỉ tăng lúc tụ và xả. So lại với đồng đội 35%, sáu chiêu trên cỏ, không nới vùng sát thương. Chưa duyệt cỡ mới.

## Nhân vật và chuyển động · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) · [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62)

[B5](203-codex-nam-b5.md) có hai hướng đứng. Theo phép đo cũ, hướng phải có 82,6% pixel đạt ngưỡng chênh màu trên cát và 66,8% trên đá. Thử nhấn viền sáng cục bộ tóc tối và giày, tập trung texture ở cổ áo, đai và mép tay. Kiểm cỡ 90 px. Chưa có minh chứng đổi được đồ B5.

- Vẽ đủ vùng bị khuất. Tách tóc sau, áo choàng, thân, giày, áo giáp, đai, tay áo, bàn tay, tóc trước và vũ khí. Cán giữa lòng tay và ngón. Đổi thứ tự trước sau theo hướng. Kiểm hai áo và hai vũ khí trên cùng chuyển động, rồi căn đủ bảy vũ khí. Không hở thân hoặc lệch cán khi đổi đồ.
- [22 khung](../../../assets/imagegen/hieu-ung/ban-thu/studio-25d-29/nhip.png) đánh số từ 0 theo từng động tác. Kiếm hướng phải 1 → 2 đổi góc cổ tay gấp, khung 4 mũi kiếm ngắn. Thi pháp phải 4 → 5 kiểm trượt chân, 6 khuất tay xa. Thiền xuống kiểm ngực và tóc 2 → 3 khi nối vòng. Giữ chân trụ qua nhịp đứng, đi, ra đòn, thu về. Tóc và vạt áo trễ khác nhau.
- [So nhịp 1×](../../../assets/imagegen/hieu-ung/ban-thu/studio-25d-29/thi-phap-1.gif) · [¼×](../../../assets/imagegen/hieu-ung/ban-thu/studio-25d-29/thi-phap-4.gif). Trái là GIF cũ, phải chỉ đổi thời lượng, cùng mười hình cũ. Nhãn ghi tổng và năm khung đầu. Từ 1100/600 ms về 720/200 ms theo [phase 4](../../2026-12-28/phase-v4.md). Bản thử 40, 40, 40, 40, 40, 60, 90, 100, 120, 150 ms. Cùng chờ đến mốc 1500 ms để lặp. Cần kiểm tay với lúc chiêu rời tay thực tế, nhất là khi hiệu ứng xuất hiện khoảng 100 ms. Chưa thay nhịp demo hoặc game.

### Bổ sung theo chủ dự án · “Nhân vật phải cân bằng, và vẽ sắc nét”

Dùng [B5 ở 90 px](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-ty-le-b5/map-90.png) làm mốc riêng cho mẫu nam này. Giữ vai vừa, dáng thanh, tránh làm thân trên phình lên khi thêm giáp. Đối chiếu đỉnh đầu, vai, hông, đầu gối và đế giày giữa các hướng. Kiểm trọng tâm khi bước, dồn lực và thu đòn. Cho phép thay đổi tư thế theo trọng lượng vũ khí.

Ở góc nghiêng trên đá, tóc sẫm và đế giày dễ lẫn nền. Ưu tiên tách mảng sáng tối ở mặt, ngón tay ôm cán và mép giày. Giữ hoa văn tập trung ở cổ, tay áo và đai. So ở 90 px trước khi phóng to soi viền. Kiểm rung nét và độ ổn định của tỉ lệ khi phát 1× và ¼× với hai bộ đồ. Mới đối chiếu mẫu tĩnh, chưa vẽ lại.

## UI · [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57)

[16 icon 40 px](../../../assets/imagegen/hieu-ung/ban-thu/studio-25d-29/icon-40.png) phía dưới mô phỏng lớp tối nửa phải và số 3, chưa phải HUD thật. Hàng hai cột 4, 6, 7 lần lượt là Xuyên Huyệt, Hồi Xuân Liên Châm và Bách Mạch. Dùng kim xuyên vòng huyệt, cụm kim bung như sen, cây tỏa rễ. Tránh đặt dấu hiệu phân biệt duy nhất ở tâm. Dùng cùng góc bay, màu nhận diện và hình chính với chiêu trên map. Kiểm khi che tên, thu nhỏ và phủ hồi chiêu.

Claude kiểm liên tục ở tốc độ thật và ¼ trên map, ghi lỗi theo hướng và khung. Codex đã kiểm khung tách, thời lượng GIF, ảnh Chrome của năm chiêu và icon mô phỏng. Chưa kiểm trong game, cảnh đông, thay đồ, va chạm hay độ mượt thực tế. Giữ nguyên việc Cuồng Lang, quái, nữ, thú cưỡi, các nhóm sau phase 11 và các mục chờ duyệt.
