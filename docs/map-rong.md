# Mở rộng bản đồ, địa điểm và quái · tư vấn 30/12/2026

Chủ dự án nhắn: "Map chưa rộng lắm… việc chế độ nhiều người chơi sẽ làm đầy map, cần đẩy rộng và chi tiết nhiều vị trí hơn nữa, quái cũng tăng lớn theo từng thể loại từng cấp ở mỗi map".

**Đã chốt 30/12/2026:** "đồng ý, làm Sương Khẩu làm map mẫu trước". Gồm bãi săn 8192×5120, giữ nguyên cỡ làng, và map mẫu Sương Khẩu. Phần vẽ ở [việc G](../handoff/2026-12-30/viec-sau-duyet.md), [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111). [Chín issue cho repo game](#issue-ở-repo-game) đã tạo. Số quái, số người mỗi kênh và thời gian hồi vẫn là đề xuất, đo ở map mẫu.

Sơ đồ, chỉ có trên máy: [so cỡ các map](../assets/imagegen/hieu-ung/ban-thu/30-map-rong/so-co.png) · [bố cục thử Sương Khẩu](../assets/imagegen/hieu-ung/ban-thu/30-map-rong/so-do-suong-khau.png).

## Kết luận

Nhận xét đúng, và game thật còn chật hơn bản chạy thử. Nên làm ba việc cùng lúc, vì làm riêng từng việc sẽ hỏng:

1. **Bãi săn 8192×5120**, khoảng 44 màn hình, chạy ngang hết 34 giây. Làng giữ 5104×2900 nhưng thêm chi tiết.
2. **132 quái mỗi bãi săn**, gom thành 24 bãi, chia ba vòng từ dễ đến khó.
3. **Chia kênh, mỗi kênh 60 người một map.** Map rộng tới đâu cũng đầy nếu không có trần này.

Chỉ kéo rộng mà không thêm quái, địa điểm thì map trống và người chơi phải chạy bộ. Vì vậy làm trọn **một map mẫu** trước, đo xong mới nhân ra.

## Hiện trạng, đã đọc trong code game

| | Game: Sương Khẩu | Game: 10 map săn còn lại | Bản chạy thử: bãi săn | Đề xuất: bãi săn |
|---|---:|---:|---:|---:|
| Cỡ | 4400×2500 | 1600×1100 | 6656×3780 | **8192×5120** |
| Số màn hình (1303×733 mỗi màn) | 12 | 2 | 26 | **44** |
| Chạy ngang (240 đơn vị/giây) | 18 giây | 7 giây | 28 giây | **34 giây** |
| Quái | 14 | khoảng 6 | 12 | **132** |
| Người trên mỗi màn hình, khi có 60 người | 5 | **32** | 2,3 | **1,4** |

- Cả game có 74 quái thường. Quái hồi sau 6 giây nên một map thường chỉ ra khoảng 1 quái mỗi giây. 40 người cùng săn, mỗi con 6 giây, cần gần 7 con mỗi giây.
- Mọi map dùng chung một phòng, tối đa 200 người. Người thứ 201 bị chuyển sang phòng khác mà không được báo, nên có thể không gặp được bạn. Phần này suy từ code, chưa thử thật.
- Máy chủ gửi mọi thứ trong map cho mọi người, không lọc theo khoảng cách.

## Bố cục mỗi bãi săn

| Phần | Số | Vai trò |
|---|---:|---|
| Trại an toàn | 1 | Hồi máu, bán đồ, nhận nhiệm vụ, điểm hồi sinh |
| Vòng 1, bìa ngoài | 10 bãi quái | Người mới vào map, đi một mình |
| Vòng 2, vùng giữa | 8 bãi quái | Đủ cấp hoặc đi hai người |
| Vòng 3, vùng sâu | 6 bãi quái | Cấp cao của map, đi nhóm, có boss |
| Địa điểm lớn | 6, gồm cả trại | Cao hơn 2 người, nhìn từ xa thấy để định hướng |
| Địa điểm vừa | 12 | Mỗi nơi có một việc: nhiệm vụ, tài nguyên, đường tắt, điểm ngắm |
| Địa điểm nhỏ | 18 | Rương, bia truyện, thảo dược, xác xe hàng |

Trong sơ đồ thử, từ bất cứ đâu chạy tối đa khoảng 6 giây là gặp một địa điểm. Tọa độ nằm trong [`bo-cuc.json`](../assets/imagegen/hieu-ung/ban-thu/30-map-rong/bo-cuc.json). Giữa vòng 2 và vòng 3 có sông với hai cầu, để ranh giới nguy hiểm nhìn thấy được. Cầu và cửa hang phải rộng ít nhất 6 người, tránh kẹt khi đông.

Ba vòng hợp với truyện: Mãng Hoang Lâm vốn chia ngoại vi, trung vực, thâm vực ([bản đồ thế giới](story/world/world-map.md)).

## Quái theo loại và theo cấp

### Bốn bậc, càng cao càng to

| Bậc | Mỗi map | Cỡ so với quái thường | Cách nhận ra | Hồi sau |
|---|---:|---:|---|---|
| Thường | 102 | 1,0 | Màu gốc | 20 giây |
| Tinh anh | 24, mỗi bãi 1 | 1,3 | Đổi màu, thêm một bộ phận: sừng, giáp, vằn | 60 giây |
| Đầu lĩnh | 5 | 1,7 | Hình riêng, có một chiêu báo trước bằng vòng đỏ | 5 phút |
| Boss | 1 | 2,3 trở lên | Tên trên màn hình, nhiều giai đoạn | 30 phút |

Số giây hồi là mốc bắt đầu, phải chỉnh theo số đo ở map mẫu. Bãi vắng hồi chậm và ít con hơn; bãi đông hồi nhanh hơn, thấp nhất 8 giây.

### Sáu vai, để đánh mỗi bãi một khác

| Vai | Hành vi | Người chơi phải làm |
|---|---|---|
| Bầy đàn | Yếu, đi 5–7 con | Dùng chiêu diện rộng |
| Cận chiến | Lao vào, đòn chậm | Né rồi phản đòn |
| Bắn xa | Giữ khoảng cách | Áp sát hoặc nấp |
| Giáp dày | Chậm, trâu | Đánh sau lưng, phá giáp |
| Hỗ trợ | Hồi máu, tăng sức cho bầy | Hạ con này trước |
| Rình | Ẩn dưới tuyết, cát, tán cây | Để ý dấu trên mặt đất |

Mỗi bãi trộn 2–3 vai. Ba tuổi của một loài (non, trưởng thành, già) dùng chung hình gốc, chỉ đổi cỡ, màu và thêm một bộ phận. Nhờ vậy mỗi map vẽ mới khoảng 4–6 loài mà nhìn như hơn 12 loại.

### Phân theo map

Cấp gối nhau để không ai phải chờ một map duy nhất. Trần vẫn là 25, không phá công thức thưởng hiện nay. Loài **in đậm** đã có trong game hoặc truyện, *in nghiêng* là đề xuất mới, phải đối chiếu truyện trước khi vẽ.

| Map | Cấp hiện nay | Cấp mới | Loài |
|---|---|---|---|
| Sương Khẩu | 1–2 | 1–4 | **Linh Thỏ, Linh Hồ, Tuyết Lang, Sương Ưng** non, **Băng Giáp Tê** non |
| Thiên Phong Sơn | 3–4 | 3–6 | **Phong Điêu, Ngân Vũ Hạc, Huyễn Điệp, Thủ Sơn Khôi Lỗi**, *Sơn dương đá, Báo mây* |
| Xích Sa Mạc | 6–8 | 5–9 | **Cuồng Lang Sa Mạc, Sa Hạt, Tàn Binh Cổ Thành**, *Rắn cát*; đầu lĩnh nhắc tới **Sa Long** |
| Huyết Nham Hiệp | 8–10 | 8–11 | **Nham Giáp Quy, Xích Nham Giải, Huyết Nham Tích**, *Dơi tro* |
| Thiên Công Thành, ngoài thành | 10–12 | 10–13 | **Hỏa Tích Dịch, Viêm Giác Câu, Địa Hỏa Khôi Lỗi** |
| Bắc Cương | 11–13 | 11–15 | **Tuyết Lang, Sương Ưng, Băng Giáp Tượng, Băng Giáp Tê**; vùng sâu **Tuyết Linh Miêu** |
| Vạn Tượng Thành, ngoài thành | 13–15 | 13–16 | **Thiên Cơ Khôi Lỗi, U Hồn Quỷ Thị, Tà Tu Quỷ Thị** |
| Diêu Quang Mộng Cảnh | 15–17 | 15–18 | **Mộng Giao, Mộng Thủy Quái, Mộng Cốt Vương**, *Bóng ký ức* |
| Thái Hằng Di Chỉ | 18–19 | 17–20 | **Cốt Ma, Cửu Đầu Mãng, Thủ Đài Thạch Linh** |
| Vạn Linh Cốc | 20–22 | 19–23 | **Thiết Bối Hùng, Thanh Xà Đầm, Lôi Vũ Ưng**, *Vượn cổ mộc, Hươu linh* |
| Vực Khởi Nguyên | 23–25 | 22–25 | **Cửu Vĩ Tàn Hồn, Cổ Hồn Thủ Vực**, *Cốt Ma cấp cao* |

Hai chỗ phải giữ đúng truyện:

- Truyện cấm săn hồn thú từ 10 000 năm, trừ Cốt Ma, con tấn công người trước, hoặc khi Thú Đình cho phép. Trung vực Mãng Hoang Lâm cũng cấm săn. Vùng sâu ở Bắc Cương và Vạn Linh Cốc nên là **thử thách được Thú Đình cho phép**, không phải bãi cày.
- Thiên Công Thành cấm đánh trong thành, nên bãi săn nằm ngoài tường.

## Nhiều người chơi

- **Kênh:** 60 người một map một kênh thì mở kênh mới, tối đa 80 để bạn bè còn vào cùng nhau. Hiện tên kênh, cho đổi kênh khi không đánh. Tổ đội luôn chung kênh. Kênh vắng thì ngừng nhận người rồi đóng.
- **Chỉ gửi thứ ở gần:** gửi người và quái trong khoảng 1,5 màn hình, ngừng gửi khi ra xa 1,8 màn hình để không chớp tắt ở mép.
- **Đông mà vẫn nhìn được:** hiện rõ khoảng 30 người gần nhất. Chiêu của người khác nhỏ và mờ hơn. Tuyệt kỹ của người khác không làm tối màn hình, không rung.
- **Chia thưởng:** cùng đánh một đầu lĩnh hoặc boss thì đều có phần, tránh tranh quái.

## Vẽ thế nào cho đỡ tốn

Không vẽ một bức 8192×5120. Bức đó tốn khoảng 168 MB bộ nhớ khi hiện, và vượt giới hạn ảnh 4096 thường gặp trên điện thoại. Thay vào đó:

- Mặt đất ghép từ 40 mảnh 1024×1024, chỉ giữ khoảng 9–12 mảnh quanh người chơi.
- Mỗi vùng một bộ vật rời: 6 mặt đất, 8 cây và đá lớn, 12 đồ nhỏ, 6 địa điểm lớn. Lật, đổi cỡ, đổi màu để dùng lại.
- Địa điểm lớn vẽ riêng từng cái, không lặp trong cả game.

## Thứ tự làm

1. ~~Chốt cỡ và map mẫu Sương Khẩu.~~ Xong.
2. Repo game làm phần nền: tải theo mảnh, gửi theo khoảng cách, bãi quái.
3. Vẽ bộ vật rời Sương Khẩu, dựng map mẫu.
4. Đo với 60 người giả lập. Đạt thì nhân ra từng map theo thứ tự cấp.

**Map mẫu đạt khi:** người đi một mình gặp quái trong 5 giây ở mọi nơi ngoài trại; 60 người săn cùng lúc, chờ quái không quá 10 giây; điện thoại tầm trung giữ từ 30 khung/giây; người chưa từng chơi chỉ đúng hướng về trại nhờ địa điểm lớn.

## Issue ở repo game

Đã tạo ngày 30/12/2026 theo lệnh "tạo issues".

| Issue | Việc | Bị chặn bởi |
|---|---|---|
| [#382](https://github.com/giathanh/van-hon-van-dao/issues/382) | tải nền theo mảnh quanh người chơi | Không |
| [#383](https://github.com/giathanh/van-hon-van-dao/issues/383) | chỉ gửi người và quái ở gần | Không |
| [#384](https://github.com/giathanh/van-hon-van-dao/issues/384) | chia kênh bản đồ, mỗi kênh khoảng 60 người | 383 |
| [#385](https://github.com/giathanh/van-hon-van-dao/issues/385) | quái theo bãi, hồi theo số người | Không |
| [#386](https://github.com/giathanh/van-hon-van-dao/issues/386) | bốn bậc và sáu vai quái | 385 |
| [#387](https://github.com/giathanh/van-hon-van-dao/issues/387) | giảm hiệu ứng chiêu của người khác khi đông | Không |
| [#388](https://github.com/giathanh/van-hon-van-dao/issues/388) | bãi săn mẫu Sương Khẩu | 382, 383, 385, 386 và bộ hình #111 của repo này |
| [#389](https://github.com/giathanh/van-hon-van-dao/issues/389) | ghi địa điểm đã khám phá, dịch chuyển giữa các trại | 388 |
| [#391](https://github.com/giathanh/van-hon-van-dao/issues/391) | nhân ra mười bản đồ còn lại, mỗi bản đồ một PR | 388 đạt số đo |

Khác bản đề xuất, sau khi đọc code:

- **Kênh nằm trong cùng một phòng,** không tách phòng Colyseus. Chat, bang hội, tổ đội và boss thế giới đều dựa vào việc mọi người ở chung phòng.
- **Bản đồ lớn và dịch chuyển đã có** từ #235 của repo game, nên chỉ thêm phần ghi địa điểm và trại.
- **Hai chỗ sẽ hỏng với bản đồ 8192×5120:** lưới đi lại chia ô 10 không chia hết 8192, và thứ tự vẽ theo chiều cao vượt lớp hiệu ứng từ khoảng y = 3000. Đã ghi trong #388.

## Đã kiểm và chưa kiểm

- **Đã kiểm:** số liệu hiện trạng đọc từ nhánh `main` của game, commit `0fc80f0c`. Đo riêng trên máy này với lưới giả lập: tìm đường chéo map 8192×5120 mất 8,2 ms; một lượt tính 1 430 quái với 200 người mất 2 ms, mà mỗi lượt cách nhau 220 ms. CPU không phải nút thắt.
- **Suy luận, phải đo lại ở map mẫu:** 60 người một kênh, 132 quái, thời gian hồi, 6 giây mỗi con quái, bán kính gửi.
- **Chưa kiểm:** băng thông thật với 60 người, bộ nhớ trên điện thoại, giới hạn ảnh 4096 trên từng máy.

## Tóm tắt

- **What:** bãi săn 44 màn hình, 36 địa điểm, 132 quái bốn bậc sáu vai, chia kênh 60 người.
- **Why:** hiện 60 người vào một map thường là 32 người một màn hình, tranh nhau 6 con quái.
- **Trade-off:** tốn thêm hình, phải sửa mạng và cách tải map trước. Chia kênh làm người chơi không còn thấy tất cả mọi người.
- **Khi nào không dùng:** lúc ít người trực tuyến. Khi đó gộp kênh và giảm số bãi hoạt động, nếu không map sẽ vắng.
- **Nguồn:** [GW2 megaserver](https://www.guildwars2.com/en/news/introducing-the-megaserver-system/) (mở bản sao map theo số người, xếp cùng tổ đội và bang), [Colyseus: tối ưu state](https://docs.colyseus.io/state/optimization), [MapleStory Classic, số quái theo số người](https://meowdb.com/msclassic/es/guides/spawn-engine-respawn-and-map-capacity) (người chơi tự đo, không phải số chính thức).
