# Sửa sau lượt kiểm chung V4 · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 379](379-kiem-tong-v4.md). Phần lớn lỗi sửa được bằng script, chỉ các dòng ghi **Vẽ** mới cần ImageGen. Ảnh chứng cứ nằm trong `assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/` của workspace.

| Nhóm | Kết quả |
|---|---|
| Thương bỏ lớp mực, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) | **Đạt.** Chỉ khung 26–34 màn ngang và 26–32 màn dọc khác bản 16, đúng chỗ bỏ mực. Tám chiêu không còn mảng mực ở năm mốc trong `tam-chieu.jpg` |
| 24 icon đồ rơi, [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57) | **Đạt.** Sáu bộ khớp `DROP_GEAR` trên `main` của game. Thái Hằng là vàng cánh rồng, Khởi Nguyên là trắng lam có vòng sao, 24 px vẫn khác nhau |
| Làng Chiêu Kinh, Thiên Phong Sơn, [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) | **Hình nền đạt,** không thấy mép ghép ở cỡ thật. Còn thiếu lớp che và clip đi |
| Linh Thỏ, Linh Hồ, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) | **Đạt** phần hình tĩnh |
| Tần Mặc, Lạc Thanh Y, Tiêu Chiêu Nguyệt | **Đạt** dáng đứng |
| Tuyết Lang, Huyết Nham Hiệp, hiệu ứng trúng đòn, Hạ Hầu Liệt | Chưa đạt, mỗi phần một hai chỗ nhỏ |
| Tuyệt kỹ Bút, A2 sáu hệ | **Chưa đạt** |

## Việc cần làm, theo thứ tự

Bản sửa lưu ở thư mục mới ghi trong từng mục. Hệ và phần độc lập thì chia `ve_hinh` theo [luật chia việc](../../../AGENTS.md#chia-việc-cho-subagent). Riêng A2 làm xong phần script chung trước rồi mới chia.

### 1. A2, sáu hệ · [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62)

Lưu ở `b7-<hệ>-2/`, cùng cấp với `b7-<hệ>-1/`. Tọa độ theo `frame-*.png` 660 × 560.

**Script chung, sửa trong bản chép của [`ghep.py`](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-1/ghep.py):**

- **Sai cây thương.** Script đang lấy `han-thiet-thuong` (hoa băng). [Bản đã duyệt](../../duyet.md) là `han-thiet-thuong-linh.png`, cây hoa băng để dành cho cấp cao.
- **Khung 12 bị cắt thẳng ở x≈148** ở Thương, Trượng, Quạt, Quyền. Hình trong `source.png` tràn sang ô 11, còn script cắt cứng theo ô 146 px. Lấy theo mảng liền của người, đừng cắt theo ô.
- **Tóc lúc chạy** đang dùng đuôi rủ `ru.png` cho mọi dáng, nên nhìn như đứng yên. Khung 4–9 dùng đuôi bay của [mẫu chạy đã duyệt](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/b7-chay-mau.png), cách chọn đuôi theo `b7-nhan-vat-4/ghep.py`.
- **Viền ngón tay** có đường chấm kem quanh hình bầu dục, vì mặt nạ cắt cứng. [Ảnh phóng](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/a2-phong-to.png). Làm mềm mặt nạ và cắt theo nét ngón.
- **Quyền và Bút chạy:** dùng lại sáu thân `b7-nhan-vat-4/manh/chay-*.png` và `tay-xa.png`. Tay gần vốn đã nắm thấp, tay xa vung trước rồi sau. Cách này bỏ được cánh tay duỗi cứng ở Quyền 7–9 và tay xa đứng một chỗ ở Bút.
- **Vòng chân:** 4/7, 5/8, 6/9 gần giống nhau, nhưng mẫu B7 đã duyệt cũng vậy. Không cần vẽ lại chân.

**Sửa riêng từng hệ:** [đòn Thương, Trượng, Cung](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/a2-don-1.png) · [đòn Quạt, Bút, Quyền](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/a2-don-2.png) · [đứng và vận công](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/a2-dung-van-cong.png)

| Hệ | Khung | Lỗi | Sửa |
|---|---|---|---|
| Thương | 11 | Hở cổ, thấy cổ cụt ở (320–345, 193–208) | Script: hạ điểm đặt đầu |
| Thương | 12 | Đâm mà mũi không vươn hơn lúc đứng, lại chếch lên | **Vẽ:** thân 12 đâm ngang hết tầm, tay sau đẩy ở chuôi, tay trước dẫn giữa cán |
| Trượng | 10, 11 | Thân quay gần chính diện. Khung 10 có vệt vàng xanh nhòe trên váy | **Vẽ** hai thân, giữ góc ba phần tư |
| Trượng | 14 | Trượng dựng lên 65° rồi khung 0 mới hạ về 45°, nên giật | **Vẽ** thân 14 với góc cán nằm giữa khung 13 và 0 |
| Cung | 11 | Hai dây cùng lúc: dây thẳng cũ và dây mới. Dây mới vắt ngang mặt, đầu trên không chạm đầu cung. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/cung-11.png) | Tách dây khỏi hình cung, script vẽ một dây từ đúng hai đầu cung |
| Cung | 10–12 | Tay kéo dưới cằm, tên đi qua giữa nắm tay cầm cung | **Vẽ:** 10 đã móc dây, 11 kéo sát má, 12 mở ngón cùng độ cao |
| Quạt | 0–2, 4–11, 14 | Quạt che miệng hoặc cằm, khung 11 che cả một mắt | Thử script xoay quạt ra trước. Vẫn che thì **vẽ** tay hạ xuống giữa ngực |
| Quạt | mọi khung | Tua xanh cứng thẳng như cán mọc thêm | Tua rủ xuống ở mọi góc quạt |
| Bút | 13 | Cẳng tay cầm bút để trần, mất tay áo | **Vẽ** thân 13 |
| Quyền | 12, 13 | Tay đấm nhòe vàng, mất giáp vai. Đấm 60 ms rồi về thủ ngay | **Vẽ** thân 12 rõ vai và tay áo, thân 13 còn duỗi nửa tay |
| Trừ Bút | 3 | Vận công không theo [`van-cong.png`](../../../assets/imagegen/mau/README.md#ra-đòn-và-vận-công). Cung che nửa mặt, Quạt và Quyền đang ngồi thiền | **Vẽ:** Thương chếch sau lưng, tay trái đẩy ra. Trượng cắm trước người. Cung chĩa lên trời. Quạt giơ trên đầu. Quyền trung bình tấn |

Đao thở ra: chưa thấy lỗi ở hai thân tĩnh. Ghép vào vòng thở năm dáng của Đao rồi nộp GIF.

- [ ] Cây thương trơn. Không còn vết cắt thẳng, hở cổ, hai dây.
- [ ] Mặt thấy đủ mắt, mũi, miệng ở mọi khung của Quạt và Cung.
- [ ] Tô đen năm khung đòn: đoán được từng hệ, khung 12 vươn xa nhất.
- [ ] GIF chạy, đòn, thở ở tốc độ thật và ¼, hai hướng, trên nền map.

### 2. Tuyệt kỹ Bút · [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Tám cổng, nhịp nín và nhịp đen trắng dùng được. Lỗi nằm ở lúc dựng và lúc tan, đều sửa trong [`dong.py`](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-17/but/dong.py). Lưu ở `31-tuyet-ky-18/but/`. Số khung đếm từ 0 trong GIF.

| Khung | Lỗi | Sửa |
|---|---|---|
| 12–18 và 33–40 | `rise()` cắt ngang chân hình, nên mái cổng và núi bị cưa phẳng, treo lơ lửng. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/but-tan.png) | Che chân bằng khe nứt, bụi hoặc mép mờ không đều khi trồi lên. Lúc tan thì nứt vỡ hoặc sụp, không cưa ngang |
| 35–42 | Tám xích vẫn căng thẳng khi cổng đã mất, rồi biến mất trong một khung | Xích chùng, rơi xuống đất, rồi mới tan |
| 26–44 | Dấu đất là bốn nét gấp khúc, nhìn như chân que dưới boss | Vết nứt có bề dày và cạnh sáng tím, giữ tới 2.600 ms |
| 26–29 | Vòng đỏ hóa xám trong nhịp đen trắng | Vẽ vòng đỏ sau bước đổi đen trắng |
| 34–37 | Ổ khóa rơi đè lên mặt boss | Rơi lệch sang bên hoặc tan trước khi chạm mặt |
| 6–25 | Lấy đà gần giống thế đánh, chỉ nhích ngòi bút | **Vẽ** một thân: bút kéo ra sau hông, người xoay, trọng tâm ở chân sau |
| Màn dọc | Hai cổng ngoài bị cắt mép, người che mép trái vòng đỏ. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/but-doc.png) | Dời hai cổng gần vào trong, dời người hoặc boss để thấy trọn vòng đỏ |

- [ ] Không khung nào có mép cưa phẳng. Xích rơi thấy được ở tốc độ thật.
- [ ] Vòng đỏ luôn đỏ, mặt boss luôn trống, cả hai màn.

### 3. Các chỗ nhỏ

| Phần | Lỗi | Sửa | Lưu ở |
|---|---|---|---|
| Huyết Nham Hiệp, [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) | Dải nhòe x≈1780–2280, y≈1000–1880, rõ nhất ở cột cờ và trụ đèn (1830, 1720). [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/nham-nhoe.png) | Script: `can.py` dòng 22 giữ điểm ảnh cũ từ x=1776, mà phần cũ ở đó còn nhòe. Thu vùng giữ lại rồi ghép từ `net5.png`. Soi thêm đỉnh trụ (3205, 1780) | `30-lang-net-3/nham/` |
| Cả ba làng | Chưa có lớp che `scene/dao.webp` như Sương Khẩu, chưa có clip đi hết các mốc | Cắt lớp che mái, cây, cổng từ tranh mới, quay clip | `30-lang-net-3/<làng>/` |
| Tuyết Lang, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) | `approach.png` ngả trắng kem, năm dáng đo được đều xanh băng. Màu trung bình lông 162/184/210 so với khoảng 142/193/223, nên đổi dáng sẽ nháy màu. [Ảnh, hàng ba](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/quai.png) | Script chỉnh màu theo `idle.png`, giữ nguyên nét | `30-map-quai-2/` |
| Trúng đòn, lên cấp, rơi đồ, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) | 16–55% diện tích mỗi hình có lớp mờ alpha 1–17, dễ thành ô vuông mờ khi chồng nhiều đòn. Cột sáng `roi-do-1` cụt đầu | Script: xóa lớp mờ rời khỏi hình, làm mờ dần đầu cột sáng | `31-trung-don-2/` |
| Hạ Hầu Liệt | Đầu quá to: khoảng 2,7 đầu, ba người kia 3,2–3,8. Đo bằng mắt, sai số khoảng 0,1. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude/bon-nhan-vat.png) | **Vẽ:** giữ mặt, tóc, sẹo, đao; kéo dài thân và chân để đạt 3,3–3,5 đầu. Vai vẫn rộng nhất nhóm | `b7-story-2/ha-hau-liet/` |

## Claude chưa kiểm

- Chỉ xem khung tách từ GIF, **chưa xem chuyển động chạy liên tục**. Chưa chạy gì trong game: bóng, lớp che, bám đất, bầy quái, hướng trái, thay đồ.
- Chưa đo độ lệch thân 3% giữa các khung A2, chỉ so bằng mắt.
- [Phần còn lại của tuyệt kỹ bản 16](../../2026-12-30/lich-su/362-ve-nen-bai-san.md#claude-đã-kiểm-gì) và [cầu gỗ, cửa hang](378-quai-thuong-but.md#kết-quả-kiểm-cầu-gỗ-và-cửa-hang) vẫn chưa kiểm trong game.
- Trang xem `trang-390.png`: không sửa. Chủ dự án xem GIF và ảnh, không mở HTML.

## Xong thì

Giao Claude kiểm lại, chỉ phần đã sửa. Phần đã đạt ở bảng đầu chờ gộp vào **một lần** đưa chủ dự án duyệt, chưa ghi duyệt và chưa ship. Vẫn chờ như cũ: [rồng #63](../../2026-12-30/do-hoa-con-thieu.md#k-tọa-kỵ-mẫu-rồng-63) chờ sáu hệ, [áo và cánh](../../2026-12-30/viec-sau-duyet.md#việc-f-áo-có-phom-riêng-và-cánh-biết-vỗ) chờ tám hệ, [29 chiêu](../../2026-12-30/lich-su/330-vfx-iii-tuyet-ky.md) chờ tám tuyệt kỹ, các mã nhân vật còn lại chờ chủ dự án xem bốn người.

## Không được ghi đè

Mọi thư mục trong [bản 379](379-kiem-tong-v4.md), `31-kiem-claude/`, [danh sách cũ](376-sua-cau-va-cua-hang.md#không-được-ghi-đè), bộ đã duyệt và bộ đang dùng.
