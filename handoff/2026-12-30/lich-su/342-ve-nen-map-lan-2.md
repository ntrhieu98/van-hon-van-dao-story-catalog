# Vẽ lại nền map Cầu đá, sửa giày nữ, rồi vẽ tiếp · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](../lich-su/341-kiem-g1-v6.md).

| Phần | Kết quả |
|---|---|
| Rễ Trượng, vết chém Đao màn dọc | **Đạt.** 36 ảnh còn lại giống bản 5 từng byte |
| Tuyết Lang chạy | **Đạt.** Tai tới mũi đo trên ảnh phóng 2 lần: `02` 189 px, `03` 193 px, lệch 2,2%. Tô đen vẫn khác hẳn nhau |
| Nữ, tay phải ở `chay-1` | **Đạt.** Tay chếch ra sau đều qua khung 0, 1, 2, chỗ nối vai sạch |
| Nữ, giày | **Chưa đạt**, xem [giày](#giày-của-nữ-55) |
| Mảng map Cầu đá | **Chưa đạt, phải vẽ lại mặt đất**, xem [G1](#g1-lần-2-111) |

## Thứ tự

| Thứ tự | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | [Giày của nữ](#giày-của-nữ-55): chỉ sửa script | Phiên chính | `b7-nu-4/` |
| 1 | [G1 lần 2](#g1-lần-2-111) | Phiên chính | `assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/` |
| 1 | [B: năm hình chibi sai và 12 NPC](../viec-sau-duyet.md#việc-b-năm-hình-chibi-sai-và-12-npc-106) | `ve_hinh` | `chibi-30-4/` |
| 1 | [C: icon](../viec-sau-duyet.md#việc-c-icon-57) | `ve_hinh` | `30-icon-2/` |
| 2 | [D: làng Sương Khẩu](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56) | Phiên chính | `30-lang-net-1/suong-khau/` |
| 3 | [A2: Trượng và Bút rời, rồi thân sáu hệ](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), theo mẫu `b7-dao-2/` | `ve_hinh` | `b7-<hệ>-1/` |

Bốn việc nhóm 1 độc lập, làm cùng lượt rồi giao Claude kiểm. B và C đã chờ qua nhiều lượt, đừng để G1 chặn chúng.

## G1 lần 2, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

[Toàn mảng lần 1](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-1/toan.jpg) đặt cạnh [làng Sương Khẩu đã duyệt](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/scene/3.webp) thì như hai game khác nhau. Làng có tuyết trắng, đường nâu mép rõ, sông nằm giữa hai bờ đá.

| Câu | Còn sai | Sửa |
|---|---|---|
| 6, 11 | Cả năm vân nền đều là vệt gió xéo cùng hướng, nhìn như lông thú hoặc mặt biển. Vòng 2 nhuộm xanh nên trông như nước | Bỏ cách trộn vân. Vẽ mặt đất thành một tranh liền theo [bước 1 và hai prompt mới](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước) |
| 7 | Thu còn 600 px không tách được sông với đất. Đường mòn là vệt hồng, vàng nhòe, không có mép | Sông có hai bờ đá sẫm liền nhau. Đường đất nâu, mép rõ |
| 8 | Lên đầu cầu phía trên, nhân vật giẫm lên trụ lan can gần. Cả cây cầu là một lớp nằm dưới người | Cắt lan can gần thành lớp riêng `cau-truoc.png`, vẽ đè lên người. Dời đường đi vào giữa mặt cầu |
| 8 | Đầu cầu bên phải lửng trên mặt băng. Một đoạn vách chắn ngay chân cầu | Hai đầu cầu gối lên bờ đá. Bỏ đoạn vách đó |
| 7 | Vách đá là nhiều khúc ngắn rải rác, cọc mốc đứng giữa rừng | Vách nối thành một đến hai dải dài. Cọc mốc chỉ đứng cạnh đường, tối đa sáu cái |
| 8 | Quái ở bãi (5597, 1868) và (3830, 1169) đứng trên sông băng | Quái chỉ đứng trên đất, cách mép sông ít nhất 60 px. Tâm bãi giữ nguyên |

Giữ lại: cầu, cây, trạm gác, vách ngắm, giếng, hang, tức mọi hình trong `roi/`. Chúng hợp nét với làng, không vẽ lại.

**Hai điểm được dời**, vì nằm ngay giữa chỗ đánh: Giếng đóng băng sang (3540, 2152), Hang nhỏ sang (6005, 850). Chép `bo-cuc.json` vào `30-map-mau-2/` rồi sửa ở bản chép. Dấu chân lớn phẳng, giẫm lên được, nên giữ nguyên. Bãi x=6005 vượt mép mảng là bình thường, phần còn lại thuộc G2.

**Dừng để tự kiểm một lần:** xong `tong.png` thì đặt cạnh `scene/3.webp` ở cùng cỡ. Còn vệt gió xéo, mép nhòe hoặc sông lẫn vào đất thì vẽ lại tranh tổng, tối đa hai lượt, chưa đi tiếp sang chín ô. Hai lượt vẫn chưa được thì giao Claude kèm ảnh.

- [ ] Đủ [tiêu chí G1](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước).
- [ ] Nộp `nen-trong.jpg` là nền chưa có cây, và `so-lang.jpg` đặt nền mới cạnh làng.
- [ ] GIF dưới 15 MB, màu không nhạt hơn ảnh tĩnh. GIF lần 1 nặng 37 MB và bạc màu.

## Giày của nữ, [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Khung 0–2 vẫn là giày vàng nâu, đế nâu dày. Khung 3–5 là giày trắng kem, đế trắng, viền chàm. Ở 90 px giày vẫn chớp màu mỗi nửa vòng. Chỉnh màu hai lần chưa được vì khác cả hình vẽ, nên **cắt giày từ khung 3–5 dán sang**:

| Giày cần thay | Lấy từ |
|---|---|
| Chân sau của `chay-0`, `chay-1`, `chay-2` | Chân sau của `chay-3`, `chay-4`, `chay-5`, xoay cho khớp cổ chân |
| Chân trước của `chay-1` | Chân trước của `chay-4`, đặt phẳng |
| Chân trước của `chay-0`, `chay-2` | Chân trước của `chay-3`, `chay-5`, xoay cho mũi chếch lên như hiện tại |

- [ ] Phóng 3 lần sáu khung: cùng một đôi giày, cổ chân liền, không còn đế nâu.
- [ ] Điểm chạm đất trong `khung.csv` lệch tối đa 3 px so với bản 3.
- [ ] Viền trên ống tay phải ở khung 0 và 2 đang răng cưa trắng, làm mịn luôn.

## Chủ dự án quyết

Hai câu này không chặn việc nào ở trên. Trả lời một câu là đủ, ví dụ: "Hướng này được, màn dọc làm theo A".

1. **Hướng của tám tuyệt kỹ:** [xem ảnh ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/tam-dinh.jpg) và [GIF Kiếm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/kiem-nhe.gif). Đồng ý thì Codex làm chuyển động cho bảy chiêu còn lại.
2. **Màn hình dọc của Kiếm, Quyền, Cung:** [so lần 4 và lần 5](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/so-doc-ba-chieu.jpg), [cả tám chiêu](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/tam-dinh-doc.jpg).
   - **A (đề xuất):** màn dọc chỉ giữ vật chính. Kiếm còn một kiếm lớn, Quyền còn cánh tay và nắm đấm, Cung quay về lần 4.
   - **B:** giữ nguyên lần 5.
   - **C:** bỏ bản dọc riêng của ba chiêu này, dùng ảnh ngang thu nhỏ.

Khi G1 được duyệt, Claude sẽ xin phép sửa hai tọa độ Giếng và Hang trong [issue game #388](https://github.com/giathanh/van-hon-van-dao/issues/388). Issue đó đang ghi vị trí cũ.

## Claude đã kiểm gì

- Map: toàn mảng, nền chưa có cây ghép từ chín mảnh, một đoạn sông ở cỡ thật, ba ảnh ngang, ba ảnh dọc, 12 khung trích từ GIF. Chưa mở ba ảnh 844×390.
- Tuyệt kỹ: tám ảnh ngang, tám ảnh dọc, phóng to rễ và vết chém. Vết chém Đao vẫn hơi gợn ở hai mép, và ở ảnh ngang còn một vệt mờ dưới chân boss. Hai chỗ này sửa khi làm chuyển động, không cần lượt riêng.
- Nữ: sáu khung phóng to, hai hướng 90 px. Sói: hai dáng phóng 2 lần và chín khung trích từ GIF. Sói trong GIF không có bóng dưới chân, cần xem lại khi đặt lên map.
- **Chưa kiểm:** GIF ở tốc độ thật vì chỉ xem từng khung, chạy trong game, câu 9 thay đồ, bề rộng cầu cho sáu người.

## Không được ghi đè

`30-map-mau-1/`, `30-tuyet-ky-6/`, `b7-nu-3/`, `tuyet-lang-3/`, `30-map-rong/` và [danh sách bản 340](../lich-su/340-sua-nho-ve-tiep.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không đưa hình lên repo. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
