# Sửa ba tuyệt kỹ và lối ra cầu, rồi vẽ ba làng · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](349-kiem-dot-1-ban-9.md). Ba tuyệt kỹ còn lỗi chuyển động. Map có một lỗi cũ mà Claude bỏ sót ở các lượt trước.

| Phần | Kết quả |
|---|---|
| Map, năm cọc | **Đạt**, không cọc nào trên đường |
| Map, đầu cầu phía bắc | **Chưa đạt:** đường đâm vào lan can, người chạy xuyên qua. Xem [việc 1](#1-lối-ra-cầu-phía-bắc-111) |
| Ngư phủ, thương nhân | **Đạt.** Mười hai NPC đã xong phần sửa |
| Sa Hạt | Chân **đạt**. Bước xóa cắt lẹm vào viền càng, xem [việc 2](#2-viền-càng-sa-hạt-106) |
| Kiếm, màn dọc | **Đạt** hai hướng |
| Rễ Bách Mạch | **Đạt** ngang và dọc. Được làm chuyển động |
| Đao | **Chưa đạt:** chân trời, máu quay về đao. Lưỡi sáng trong khe trăng **đạt** |
| Quyền | **Chưa đạt:** thế co tay, lúc sụp. Nhịp chạm, lớp đất, màu dọc **đạt** |
| Thương | **Chưa đạt:** cỡ người, rồng lúc vào. Nền tím, khoảng hở mũi thương, khung chạm dọc **đạt** |

## Thứ tự

| Nhóm | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | [Lối ra cầu](#1-lối-ra-cầu-phía-bắc-111), [viền càng Sa Hạt](#2-viền-càng-sa-hạt-106) | Phiên chính | Ghi ở từng mục |
| 2 | [Đao, Quyền, Thương](#3-chuyển-động-ba-chiêu-110), xong thì [Bách Mạch](#4-chuyển-động-bách-mạch-110) | `ve_hinh`, mỗi agent một chiêu, tối đa ba agent cùng lúc | `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-10/<chiêu>/` |
| 3 | [D: Chiêu Kinh, Thiên Phong Sơn, Huyết Nham Hiệp](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56), ghép theo cách đã sửa ở Sương Khẩu | Phiên chính, từng làng một | `assets/imagegen/hieu-ung/ban-thu/30-lang-net-2/<làng>/` |
| 3 | [A2 thân sáu hệ](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), rồi [L](../do-hoa-con-thieu.md#l-hiệu-ứng-trúng-đòn-và-lên-cấp-58) và [M](../do-hoa-con-thieu.md#m-icon-còn-thiếu-57-10) | `ve_hinh` | `b7-<hệ>-1/`. L và M theo mục của nó |
| 3 | [E: bốn nhân vật chính](../viec-sau-duyet.md#việc-e-nhân-vật-story-bảng-theo-mã), hết bị chặn vì 12 NPC đã đạt | `ve_hinh` | `b7-story-1/` |

Xong nhóm 1 và 2 thì giao Claude kiểm. Nhóm 3 còn sức mới làm, làm được phần nào giao phần đó. Cung, Quạt, Bút vẫn chờ Đao, Quyền, Thương đạt.

## 1. Lối ra cầu phía bắc, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Lưu `30-map-mau-6/`, chép từ `30-map-mau-5/`. Câu 8. Trong [GIF đi qua cầu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-5/di.gif), khung 41 người chạy tới sát lan can xa, khung 42 đã đứng trên thành cầu (đếm từ 0). Nguyên nhân: mặt cầu mở ra ở góc đông bắc, quanh (2060, 1235), nhưng đường lên hai cổng lại bắt đầu **sau lưng lan can**, quanh (1850, 1130). Giữa hai chỗ là một mũi tuyết, nên người chơi đi theo đường sẽ đâm vào lan can.

- Cắt ngắn mũi tuyết: phần dưới tảng đá (2000, 950), trong khoảng x 1850–2045, y 980–1175, đổi thành mặt đường. Lấy chất liệu đường ngay hai bên, mép tuyết mới vẫn gợn như các mép khác. Script ghép không liền thì dùng ImageGen sửa đúng vùng này, ngoài vùng giữ nguyên từng byte.
- Tuyến chính trong `roads` và đường của GIF không đi thẳng (1900, 1360) → (1810, 930) nữa. Sau (1920, 1295) đi (2050, 1240) → (2015, 1120) → (1900, 1005), rồi nối lại tuyến cũ.
- Khoảng cách cọc, vùng cấm cây và quái tính lại theo tuyến mới.

- [ ] Mọi khung GIF: chân ở trên mặt cầu hoặc mặt đất, không chạm và không vượt qua lan can. Chỗ nào người ở sau lan can thì lan can che người.
- [ ] Lối nối từ đầu cầu tới cả đường bắc và đường đông rộng ít nhất 160 px, không thấy vết ghép ở cỡ thật.
- [ ] Nộp `toan.jpg`, `di.gif`, và ảnh cắt 800 px quanh (2000, 1150), bản cũ và bản mới cạnh nhau.

## 2. Viền càng Sa Hạt, [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106)

Lưu `chibi-30-8/roi/`, hình khác chép nguyên từ `chibi-30-7/roi/`. Vùng xóa chấm đen ăn sang viền càng phải, để lại một nấc khuyết quanh (1012, 502). Trả các điểm ảnh của viền càng về như `chibi-30-6`, giữ đầu chân đã sửa. Nhân tiện làm mượt hai góc nhọn ở viền ngay trên đầu chân đó.

- [ ] Viền càng giống `chibi-30-6` từng điểm ảnh. Ngoài đầu chân và viền càng, hiệu ảnh so với `chibi-30-7` bằng 0.

## 3. Chuyển động ba chiêu, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chép từ `30-tuyet-ky-9/<chiêu>/`. Giữ mốc: nín 1.250–1.400 ms, đứng hình 90 ms, tổng 2.600 ms. Tọa độ theo khung GIF, ngang 640×360, dọc 270×584. Số khung đếm từ 0. Những chỗ ghi **đạt** ở bảng trên thì không động vào.

| Chiêu | Câu | Còn sai | Sửa |
|---|---|---|---|
| Đao | 3, 8 | Khung 8–21, hai hướng: đáy trăng và lửa vẫn bị cắt bằng một đường ngang thẳng, ngang y 238, dọc y 315 | Bỏ mặt cắt thẳng. Đáy trăng và lửa **tan dần trong 45 px** vào một lớp sương đỏ sẫm. Mép tan gợn lên xuống 10–15 px, không song song với cạnh màn hình. Dưới sương là nền đất bình thường, không đổi sắc độ đột ngột |
| Đao | 6 | Dải lửa chân trời ngang lặp một mẫu bốn lần như lát gạch | Một dải duy nhất, phủ hết bề ngang, các ngọn cao thấp khác nhau |
| Đao | 10 | Khung 33–37: máu là những cây kim thẳng, đầu cụt. Đọc ra mũi tên rơi, không phải máu chảy | Ba đến năm dải cong chữ S, đầu tròn dày 6–7 px, đuôi vuốt nhọn, lệch nhịp nhau 60–80 ms, bay theo đường cong về **thân lưỡi đao** |
| Đao | 7, 10 | Dọc, khung 35–37: máu đè lên mặt boss và cắt ngang vòng đỏ | Máu xuất phát từ mép nửa trăng **trái**, vòng qua khoảng trống giữa người và boss. Không điểm nào chạm boss hay vòng đỏ |
| Đao | 11 | Lưỡi đao không sáng dần, chỉ có đốm cam ở mũi | Cả lưỡi sáng dần từ 1.950 tới 2.300 ms, mỗi dải máu tới thì sáng thêm một nấc. Bỏ đốm cam |
| Quyền | 2, 3 | Ngang, khung 21–26: nắm đấm dán trước ngực, không có cẳng tay và khuỷu. Mảnh vai phải che nửa dưới mặt thần tướng | Thay bằng một lớp tay co liền khối, xem [prompt](#lớp-tay-co-của-thần-tướng). Mặt thần tướng thấy trọn. Hai khung đấm chuyển từ tay co sang tay duỗi đang có |
| Quyền | 3 | Ngang, khung 38–46: cánh tay còn nguyên khối, tách khỏi vai 25–40 px rồi trôi xuống như hình cắt giấy | Từ 1.900 ms nứt lan khắp người. Bảy mảnh rời **lần lượt**, cách nhau 40–60 ms, bắt đầu từ nắm đấm. Mỗi mảnh rơi nhanh dần và xoay 8–25°. Đá vụn và bụi che các chỗ nối |
| Quyền | 3 | Dọc, khung 38–44: cả cánh tay ngả xuống như một khối | Vỡ thành ít nhất ba mảnh, rơi như bản ngang |
| Thương | 2 | Dọc: người phình to khoảng 25% ngay ở khung 26, rồi nhỏ lại trước khung 34. Nhìn như hai người khác cỡ | Cỡ đầu bằng nhau ở mọi khung, lệch tối đa 3%, lấy cỡ của khung 24. Muốn mũi thương chạm boss thì cho người **lao tới** 35–45 px, không phóng to |
| Thương | 3 | Khung 12: đầu rồng hiện nguyên khối ở giữa mép trái chỉ trong một khung | Từ 450 ms, mõm rồng ló ra ở **góc dưới trái**, rồi cổ và thân trườn theo đường cong lên mép trên. Mỗi khung đầu rồng đi tối đa 45 px cho tới lúc nín |
| Thương | 2 | Đầu rồng nhỏ dần 21–23% từ khung 16 tới 24 | Đo khoảng cách mắt tới lỗ mũi, lệch tối đa 15% giữa mọi khung, kể cả lúc chạm |
| Thương | 7 | Ngang, khung 26–30: gai bờm chạm tóc người. Khung 9–11 có mảnh vụn tím trôi một mình | Nâng rồng cho gai cách tóc ít nhất 8 px, bỏ mảnh vụn trước khi rồng vào |

### Lớp tay co của thần tướng

Lưu `quyen/tay-co.png`, chỉ dùng cho bản ngang. Ảnh 1 là [`than-tuong.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/quyen/than-tuong.png), ảnh 2 là [`nam-dam-phai.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/quyen/nam-dam-phai.png):

```text
Image 1 = the exact stone giant: keep its amber rock material, glowing cracks, facet size, outline and light direction. Image 2 = its fist: keep the same design and size.
Draw ONLY the giant's punching arm (the arm on the viewer's right) as one connected piece in a boxer's wind-up, seen from the same three-quarter angle facing right.
Shoulder plate at the top left. Upper arm hangs down and slightly back. Elbow sharply bent at the bottom, about 60 degrees. Forearm folds back up. Closed fist in front of the shoulder plate, knuckles facing right, just below the height of the giant's chin.
The elbow and the whole forearm must be clearly visible, with an open gap between the forearm and the upper arm. Compact and loaded, ready to punch right.
Isolated arm, fully transparent background, wide margin, nothing cropped. No head, torso, other arm, person, ground, dust, sparks or text.
```

Khi ghép, vai trùng khớp vai của tay duỗi, toàn bộ tay co nằm trong x ≤ 320 ở khung 640, nắm đấm cách mặt thần tướng ít nhất 12 px.

- [ ] Mỗi chiêu nộp GIF ngang tốc độ thật, ngang chậm ¼, dọc tốc độ thật, năm nhịp hai hướng, và ảnh khung chạm cạnh ảnh mẫu.
- [ ] Mỗi chiêu nộp thêm `sua.jpg`: các khung nêu trong bảng, bản 9 ở trên và bản 10 ở dưới. Đao và Thương đủ hai hướng.
- [ ] Đo từng khung và ghi vào `do.csv`: cỡ đầu người, cỡ đầu rồng, khoảng hở máu tới mặt boss.

Đường cắt ở chân trời của Đao đã sửa hai lần. Lần này vẫn còn thì ghi rõ để giao chủ dự án quyết.

## 4. Chuyển động Bách Mạch, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Lưu `30-tuyet-ky-10/truong/`, chép lớp hình từ `30-tuyet-ky-9/truong/`. Chỉ dùng script. Đây là chiêu hồi máu theo [việc O](../viec-sau-duyet.md#việc-o-bách-mạch-quy-nguyên-là-chiêu-hồi-máu-đồng-đội-110): không boss, không vòng đỏ, không đứng hình, không rung.

| Mốc | Chuyện gì xảy ra |
|---|---|
| 0–450 ms | Nền tối dần. Người cầm trượng gõ trượng xuống đất, vòng ngọc hiện dưới chân |
| 450–1.250 ms | Sen nở từ nụ, cánh giữa trước, cánh ngoài sau. Rễ mọc dài từ gốc sen ra ngoài |
| 1.250–1.400 ms | Nín: ánh sáng dồn vào tim sen |
| 1.400–1.900 ms | Ánh ngọc chạy dọc rễ tới từng người, lệch nhau 100 ms. Kim bay tới, vòng dưới chân bừng sáng, số hồi máu bay lên |
| 1.900–2.600 ms | Hai đồng đội từ tư thế khom đứng thẳng dậy. Sen khép và tan thành đốm sáng, cỏ hoa mọc quanh chân |

Chưa có thân khom cho đồng đội thì hạ người 4–6 px và giảm sáng, rồi trả về bình thường. Không kéo giãn hình.

- [ ] Khung 1.600 ms trùng bố cục ảnh tĩnh đã đạt, hai hướng. Mặt ba người không bị che ở mọi khung.
- [ ] Nộp đủ GIF và ảnh năm nhịp như ba chiêu trên.

## Chủ dự án quyết

Không chặn việc nào của Codex. Trả lời được bằng một câu, ví dụ "thở mới".

- **Nhịp thở của nam B7:** bên trái là bản cũ, bên phải là bản mới, cả hông và gối cùng thở. [GIF 180 px](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/tho-180-0-1.gif) · [GIF cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/tho-90-0-1.gif). Claude đề xuất bản mới.

**Map Cầu đá tạm rút khỏi danh sách chờ duyệt** cho tới khi lối ra cầu sửa xong ở bản 6. Duyệt xong, Claude mới xin sửa tọa độ Giếng và Hang ở [game #388](https://github.com/giathanh/van-hon-van-dao/issues/388), kèm vùng chặn của lan can và lối ra ở góc đông bắc cầu.

## Claude đã kiểm gì

- Map: toàn cảnh, năm cọc, 20 khung GIF, phóng to đầu cầu phía bắc. Nền, cầu và đường chạy giống bản 4 từng byte.
- Chibi: bốn ảnh trước và sau, Sa Hạt ở cỡ gốc và ở cao 160 px. Mười bốn hình khác giống bản 6 từng byte.
- Kiếm dọc, Bách Mạch: ảnh hai hướng của Kiếm, ngang và dọc của Bách Mạch, phóng 3 lần chỗ nối.
- Ba chiêu: subagent xem bảng đủ khung của sáu GIF. Phiên chính mở lại 12 khung mỗi GIF, phóng to người và thần tướng.
- **Chưa kiểm:** xem GIF chạy liên tục ở tốc độ thật vì chỉ xem từng khung, Bách Mạch hướng trái, chạy trong game chính, câu 9 thay đồ, clip `di.mp4` của làng.

## Không được ghi đè

`30-map-mau-5/`, `30-tuyet-ky-9/`, `chibi-30-7/` và [danh sách bản 348](348-sua-dot-1-lam-tiep.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
