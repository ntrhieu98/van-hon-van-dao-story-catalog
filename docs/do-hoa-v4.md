# Yêu cầu đồ họa V4 · Vạn Hồn Vấn Đạo

V4 hướng tới tiên hiệp 2D vẽ tay hiện đại. Khi đứng yên, người chơi thấy rõ nét mặt, nếp áo và chất liệu. Khi di chuyển, mắt vẫn bám được nhân vật. Khi tung tuyệt kỹ, người chơi cảm nhận rõ lực dồn lên, khoảnh khắc trúng đòn và khoảng lắng sau đó. **Hình phải sắc nét ngay trong game, kể cả lúc camera chạy và giao tranh đông.**

Mẫu chuẩn đã duyệt là nam mặc định đứng bốn hướng ở bản thử 4. Theo [quy cách nhân vật V4](nhan-vat-v4.md) và [quyết định giữ V3](adr/0001-thu-phong-cach-nhan-vat-v4.md). Các cảnh thử và ngưỡng đo dưới đây là đề xuất để kiểm trong game. Giữ riêng bản thử, chỉ chủ dự án duyệt thay hình.

## 1. Hướng mỹ thuật chung

- Dùng nét thanh, mảng sáng tối rõ, sắc độ chuyển mềm. Ngọc có độ trong, kim loại có điểm bắt sáng nhỏ, lụa có nếp theo lực kéo. Giữ vùng tối đủ sâu để ánh phép nổi bật. Tránh phủ sương, phát sáng hoặc tăng nét đồng loạt.
- Toàn game theo [tông lạnh, cô tịch, tương phản cao](../assets/imagegen/mau/bang-mau.md#đã-chốt). Trong nền đó, ngọc sáng, kem ngà và vàng ấm là màu nhận diện. Mỗi vùng có ánh sáng, thời tiết và vật liệu riêng. Dành tương phản mạnh nhất cho chủ thể và tín hiệu cần phản ứng.
- Kiểm theo thứ tự người chơi cần thấy khi giao tranh. Trước hết là bản thân và vùng nguy hiểm, tiếp đến là mục tiêu, điểm trúng và trạng thái, cuối cùng mới đến cảnh vật và hạt trang trí.

## 2. Nhân vật, NPC, quái và boss

| Nhóm | Yêu cầu nhìn thấy khi chơi |
|---|---|
| Nam, nữ mặc định | Dáng rõ ở chiều cao 90 px, thân 3,5 đầu theo [bản vẽ mới 29/12](../handoff/2026-12-29/ve-lai-nhan-vat.md). Vũ khí tám hệ khớp tay qua mọi tư thế. Tóc, đai, tà áo và bóng chân theo đúng hướng di chuyển. |
| 12 Đạo Ảnh | Mỗi người có đường nét cơ thể, cách đứng, nhịp ra đòn và vũ khí riêng theo truyện. Nhìn bóng đen vẫn phân biệt được các dáng chính. |
| NPC có tên | Giữ đúng khuôn mặt, màu áo và phụ kiện giữa tranh thoại, chân dung và nhân vật trên bản đồ. Có phản ứng khi bắt đầu và kết thúc đối thoại. |
| Quần chúng | Dùng cử chỉ theo nghề, thay đổi thời điểm bắt đầu và khoảng nghỉ. Tránh cả hàng cùng cúi đầu hoặc cùng nhún người. |
| Quái, hồn thú, boss | Trọng lượng thể hiện qua chân trụ, biên độ và thời gian thu đòn. Boss báo hướng đánh bằng tư thế và dấu trên đất. Chuyển pha có dáng riêng, vẫn thấy vùng né. |

## 3. Bản đồ có chiều sâu

Giữ mặt đất là tranh liền, cùng góc nhìn và tỉ lệ với nhân vật. Tách hậu cảnh, mặt chơi và tiền cảnh. Núi xa dịu màu, lớp gần rõ chất liệu. Chừa khoảng sạch quanh đường đi, cổng, NPC và nơi giao tranh. Vật che phía trước mờ cục bộ khi chắn nhân vật.

Mỗi vùng chọn một chuyển động chính, chẳng hạn mây luồn qua đảo ở Vực Khởi Nguyên. Cho lớp xa trôi chậm, thêm chuyển động nhỏ như lá, nước hoặc vạt cờ lệch nhịp. Khóa mặt đất, bóng chân và mốc tương tác theo thế giới. Đi qua cả bốn mép bản đồ để kiểm khe hở, đường ghép, vật cản và hiện tượng nền trượt dưới chân.

## 4. Kỹ năng và hiệu ứng

Mỗi chiêu có một hình chủ đạo dùng xuyên suốt từ icon, dáng lấy đà, đường bay tới dấu trúng. Phân biệt công, thủ, hồi phục và khống chế bằng hình dạng lẫn chuyển động. Màu là tín hiệu bổ sung. Mỗi chiêu có lớp khói tối nằm dưới nhân vật và lõi sáng nằm trên, theo [mức đã chốt](../assets/imagegen/mau/bang-mau.md#đã-chốt). Vòng vận công dưới chân không dùng màu đỏ, để dành cho báo đòn của boss.

| Loại | Cách thể hiện |
|---|---|
| Đánh thường | Một cung vũ khí gọn, lóe ngắn ở điểm chạm, mục tiêu phản ứng theo hướng lực. Đòn hụt chỉ có vệt đi. |
| Di chuyển | Vệt ngắn phía sau, bụi bật ở chân khi rời và đáp. Giữ thân thật rõ hơn mọi dư ảnh. |
| Thi pháp, đạn | Ánh sáng co về tay, tách khỏi điểm phát rồi đi đúng quỹ đạo. Khi chạm, hiệu ứng bám điểm va chạm. |
| Khiên, hồi phục, khống chế | Khiên khép quanh thân, hồi phục đi lên, trói khóa sát chân. Có dấu bắt đầu, duy trì và kết thúc riêng. |
| Lĩnh Vực, đòn diện rộng | Viền thể hiện đúng phạm vi tác dụng, phần giữa đủ trong để thấy chân. Phân biệt báo trước và đang gây sát thương bằng nhịp và nét viền. |
| Tuyệt kỹ | Dồn lực về một điểm, mở hình đặc trưng của chiêu, bùng sáng đúng lúc trúng rồi tan nhanh. Dành rung camera và nhấn nhịp cho cú đánh quan trọng. |

Tách lớp dưới chân, sau thân, trước tay, va chạm và hạt tàn. Với bộ hiệu ứng tám khung, ghi điểm phát, điểm chạm và thời lượng từng khung riêng với bộ khung nhân vật. Tăng độ tinh xảo theo cảnh giới mà vẫn giữ biên vùng tác dụng. Nhiều chiêu chồng nhau thì giảm hạt, ánh sáng và dư ảnh của đồng minh trước. Luôn giữ cảnh báo địch.

## 5. Chuyển động có lực

Dùng [nhịp và số khung mẫu](nhan-vat-v4.md#nhịp-gif-thử-nghiệm). Đứng có nhịp thở nhỏ. Khi đi, hông chuyển trọng tâm qua chân trụ, tay đánh đối pha, tóc và vải theo sau rồi trở về. Khi đổi hướng, dừng hoặc ngắt chiêu, giữ điểm neo chân và nối từ tư thế hiện tại. Tránh kéo giãn cả hình để giả chuyển động.

Đòn thường dài 420 ms, chủ dự án chốt ngày 29/12/2026, [chia ba pha theo từng vũ khí](../assets/imagegen/mau/README.md#ra-đòn-và-vận-công). Nhịp dài hơn dành cho chiêu.

### Ví dụ thử một đòn nặng 480 ms

| Thời điểm | Tư thế và phản hồi |
|---|---|
| 0–120 ms | Hạ trọng tâm, xoay vai, kéo vũ khí về sau. Phản hồi ngay khi nhận thao tác. |
| 120–200 ms | Chân trụ đẩy thân, vai dẫn tay, đường vung mở nhanh. |
| 200–250 ms | Nếu trúng ở mốc 200 ms, dồn lóe sáng, phản ứng mục tiêu và nhịp khựng hình ngắn vào điểm đó. |
| 250–360 ms | Thân đi hết đà, tóc và áo tiếp tục chuyển động, vệt chém mỏng dần. |
| 360–480 ms | Thu tay, lấy lại thăng bằng, nối sang đứng, đi hoặc đòn kế tiếp theo trạng thái thật. |

Đây là ví dụ dựng thử. Khi tích hợp, căn hình theo sự kiện trúng thực tế. Đòn hụt, bị chặn và chí mạng phải khác nhau. Khựng hình chỉ tác động phần trình diễn cục bộ, giữ xử lý điều khiển và thời gian chiến đấu liên tục. Camera trở về ổn định sau cú nhấn, tránh cộng dồn rung.

## 6. Vật phẩm, tranh và UI/UX

- Vật phẩm có hình khối dễ nhận khi thu về ô túi. Vũ khí gắn đúng tay, cùng kiểu dáng với icon và tranh trang bị. Phân biệt phẩm chất bằng đường viền và ký hiệu. Kiểm icon khi có số lượng, khóa và trạng thái đang dùng.
- Vẽ tranh guofeng riêng cho màn nhân vật và tải cảnh. Giữ vùng an toàn quanh mắt, tay và vũ khí khi cắt theo tỉ lệ màn hình. Chuẩn bị bản trong suốt cho giao diện.
- Dùng gỗ, ngọc và viền vàng mảnh. Chữ tiếng Việt đủ dấu, nền chữ ổn định trên cảnh sáng lẫn tối. Tách chữ và số khỏi tranh nền. Thanh máu, hồi chiêu và vùng chạm giữ nguyên vị trí khi nút đổi trạng thái.
- Nút phản hồi ngay khi nhấn. Đề xuất thử 80–120 ms cho phản hồi nút và 160–240 ms cho mở bảng. Cho phép đóng hoặc đổi tab ngay cả khi đang chuyển cảnh. Nhận đồ hiếm có điểm sáng riêng, cho bỏ qua phần trình diễn.
- Có tùy chọn giảm chuyển động, tắt rung và giảm chớp. Giữ hướng đánh, vùng né, trạng thái và xác nhận thao tác ở mọi mức.

## 7. Giữ độ nét từ ảnh gốc đến màn hình game

**Điều kiện đạt là hình hiển thị ở kích thước chơi thật.** Mở PNG gốc sắc nét mới kiểm được đầu vào.

| Công đoạn | Yêu cầu và cách phát hiện lỗi |
|---|---|
| Chọn độ phân giải | Tính kích thước lớn nhất trên màn hình bằng kích thước hiển thị × mức zoom × tỉ lệ điểm ảnh thực của vùng vẽ. Ví dụ nhân vật cao 90 px giao diện, zoom 1,5×, vùng vẽ 2× cần ít nhất 270 px chiều cao phần thân trong ảnh nguồn. Đo phần có hình, bỏ lề trong suốt. |
| Xuất ảnh | Giữ bản gốc chất lượng cao. Tạo trực tiếp các cỡ cần dùng từ bản gốc, tránh thu nhỏ rồi phóng lại. Kiểm tóc, mắt, mép áo, vũ khí và chữ nhỏ sau nén. Dùng ảnh không mất dữ liệu cho chi tiết bị bệt khi nén. |
| Đóng atlas | Giữ điểm neo sau cắt lề. Chừa khoảng cách và kéo màu mép ra ngoài từng ô đủ cho các mức thu nhỏ. Kiểm trên nền sáng, tối và bản đồ để bắt viền trắng, hồng, đen hoặc màu lọt từ ô bên cạnh. |
| Hiển thị | Khớp kích thước vùng vẽ thực với kích thước hiển thị và mật độ điểm ảnh đã chọn. Tránh kéo giãn canvas độ phân giải thấp bằng CSS. Tính lại khi đổi cửa sổ, xoay máy hoặc đổi màn hình. Vẽ UI và chữ ở độ phân giải đích, độc lập với zoom thế giới. |
| Lọc ảnh | Với V4 painted, thử lọc tuyến tính và các mức ảnh thu nhỏ phù hợp. So nét mảnh khi đứng yên và khi chạy. Kiểm riêng cả hiện tượng răng cưa, lấp lánh và nhòe. Giữ cấu hình pixel art V3 riêng. |
| Camera và chuyển động | Dùng chung phép biến đổi cho nhân vật, đồ cầm và hiệu ứng bám thân. Kiểm khi đi chéo, lia chậm, dừng và đổi zoom. Tránh làm tròn từng lớp độc lập gây rung viền. |
| Hậu kỳ và tải ảnh | Chỉ làm mềm vùng hào quang, sương và đuôi vệt. Giữ lõi chiêu, mặt, thân, chữ và icon sắc nét. Nạp ảnh đúng cỡ trước khi mở cảnh. Kiểm cả lần tải đầu và sau khi chuyển map. |

Khi thiếu hiệu năng, giảm hạt trang trí, số lớp xa và độ phân giải lớp ánh sáng trước. Giữ độ nét nhân vật, UI và cảnh báo. Đo lại sau từng thay đổi.

## 8. Cảnh thử và tiêu chí nghiệm thu

Dựng trước một đoạn chơi liền mạch ở Vực Khởi Nguyên. Nam mặc định đi qua NPC, đổi hướng, đánh hụt rồi đánh trúng, tung tuyệt kỹ khi có vùng cảnh báo, nhặt đồ và mở túi. Dùng cùng đường đi, góc máy và mức zoom giữa các lần so.

- [ ] Chụp PNG trực tiếp từ game ở zoom nhỏ nhất, mặc định và lớn nhất, trên màn hình mật độ thường và cao. Ghi thiết bị, kích thước hiển thị, kích thước vùng vẽ thật, zoom và mức đồ họa. So ảnh nguồn đã đưa về cùng cỡ với ảnh game ở 100%.
- [ ] Xem clip tốc độ thật rồi ¼ khi đi ngang, đi chéo, đổi hướng, dừng và phóng thu. Kiểm viền tóc, hoa văn, đầu vũ khí, đường chân, chữ có dấu và số hồi chiêu. Không có nhòe kéo dài, bóng đôi ngoài chủ ý, rung nét, lọt ô atlas hay trượt chân.
- [ ] Kiểm đòn trúng, hụt, bị chặn và ngắt giữa chừng. Dừng ở khung va chạm để đối chiếu vị trí tay, chiêu, mục tiêu và phản hồi. Khi nhiều chiêu cùng phát vẫn chỉ được vị trí nhân vật và lối né.
- [ ] Thử thao tác liên tiếp, đổi kích thước màn hình, bật giảm chuyển động và chuyển chất lượng thấp. Chữ và icon vẫn rõ, thao tác không bị giữ đến hết animation.
- [ ] Đo cùng cảnh trong bản build thật khi đứng, chạy và giao tranh đông trong 60 giây mỗi trường hợp. Đề xuất mục tiêu 60 FPS trên máy chuẩn và 30 FPS trên máy yếu. Ghi thời gian khung hình ở phân vị 95, các lần khựng và cấu hình máy trước khi chốt ngưỡng.
- [ ] Lưu ảnh và clip so sánh cùng kết quả đo. Ghi riêng phần đã kiểm bằng ảnh tĩnh, GIF và game thật. Chưa có bản tích hợp thì để trạng thái **chưa kiểm trong game**.

Repo catalog giữ hình, quy cách và bản thử. Phần hiển thị, camera, điều khiển và đo hiệu năng thuộc repo game. Đối chiếu [các đầu việc tích hợp](../catalog/2026-12-27/PROMPT-CLAUDE-CODE-UPGRADE-GAME.md) trước khi chia việc.
