# Phase 1C · Tay cầm vũ khí tự nhiên khi quay phải, trái · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đã duyệt [Phase 1B](143-claude-xin-duyet-phase-1b.md) kèm yêu cầu **tóc xòe ít hơn**. Làm **Bước 0** trước, rồi mới vẽ tay cầm vũ khí.

Chủ dự án: "nhân vật quay sang phải trái cầm vũ khí chưa tự nhiên lắm (studio game review kỹ chỗ này đi)". Issue vẽ: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74). Code: [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319), chờ phase này.

## Bước 0: dọn nhịp thở đã duyệt

Sửa trên bản sao các lớp của `v4-nam-mem-4/dung/`, lưu 16 khung sạch vào `ban-thu/v4-nam-cam-1/dung/`. Giữ nguyên nhịp, biên độ đầu, vai, ngực, đai, nơ và `vi-tri.csv`.

**Tóc hướng xuống xòe ít hơn.** Bề ngang tóc ở y 110–175 đang là 89 px lúc nghỉ, lên 110 px ở khung 5, hở nền giữa tóc và vai. Sửa còn **tối đa 97 px**, mỗi bên ra không quá 4 px. Tóc rủ theo trọng lực, chỉ ngọn lay nhẹ, trễ sau ngực 1–2 khung; gốc và thân lọn áp vào vai. Vẫn phải thấy tóc động, không đứng cứng.

**Sáu vết ở mép**, số khớp [ảnh khoanh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/claude-kiem/vet-con-lai.png), tọa độ trên khung 360:

| Số | Hướng, khung | Ở đâu | Phải thành |
|---:|---|---|---|
| 1 | Phải, 2–6, rõ nhất 3–5 | x 179–185, y 269: khe hở thấy nền giữa gấu áo và quần, cao 1 px | Vải quần nối kín sau gấu |
| 2 | Phải, 3–5 | x 205–212, y 249–270: mẩu quần thẳng đứng thò ra sau gấu | Ống quần nằm gọn sau gấu áo |
| 3 | Phải, 1–7 | Mép trái dải lưng, y 195–240: răng cưa trắng đen | Mép liền như khung 0 |
| 4 | Xuống, 3–6 | x 150–165, y 262–275 và cạnh trong ống quần kia: miếng vá thấy rõ cạnh | Nếp vải liền, không thấy cạnh miếng vá |
| 5 | Xuống, 4–7 | Ngọn dải lưng bên trái, x 168–180, y 212–240: nét cũ còn trên áo. Bên phải tua có vệt chấm mờ | Áo sau dải lưng và tua sạch |
| 6 | Xuống, 3–7 | Mép trong lọn tóc bên phải: viền kem của tay áo dính vào tóc | Mép tóc chỉ có màu tóc |

## Vì sao chưa tự nhiên

1. **Cán chạy dọc cẳng tay.** Tay buông thì cán trong nắm tay gần vuông góc với cẳng tay. Đổi góc −19 chỉ làm vũ khí tránh mặt, không sửa được lỗi này.
2. **Bàn tay mở.** Thế đứng đã duyệt có ngón duỗi, tay hơi ra sau. Nam V3 và `v4-nam-4/` có nắm tay khép trước hông nên trước đây đỡ lộ.
3. **Bảy vũ khí chung một tay.** Thương, Trượng và Quạt cần khuỷu gập.

## Ba thế cầm

[Ảnh mẫu: hàng trên là hiện tại, ba hàng dưới là đề xuất](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5-trang-bi/mau-the-cam.png), dựng bằng `mau-the-cam.py` cùng thư mục. Đường cam là vai, khuỷu, nắm tay. Tọa độ trên khung 360, chân ở y 315. Góc tính từ thẳng đứng, dương là ngả sang phải, theo kim đồng hồ.

| Thế | Vũ khí | Hướng phải: vai, khuỷu, nắm tay | Góc |
|---|---|---|---|
| Hạ kiếm | Kiếm, Đao, Bút, Cung | (168,128) (155,168) (160,203) | Kiếm 130, Đao 125, Bút 130, Cung 112 lật để dây hướng lên |
| Chống | Thương, Trượng | (168,128) (166,168) (222,176) | 7, chuôi chạm đất |
| Trước ngực | Quạt | (168,128) (168,170) (203,150) | 20, lật |

| Thế | Hướng xuống: vai, khuỷu, nắm tay | Góc |
|---|---|---|
| Hạ kiếm | (158,122) (148,165) (143,203) | Kiếm, Đao, Bút −140, Cung −150, đều lật |
| Chống | (158,122) (134,152) (118,176) | 0, lật |
| Trước ngực | (158,122) (143,165) (166,157) | −10 |

- **Hướng trái lật gương hướng phải**, cả người lẫn vũ khí. Hai hình ngang hiện tại đã gần như đối xứng.
- **Hướng xuống làm cùng lượt.** Để kiếm dựng khi nhìn xuống mà chúc mũi khi nhìn ngang thì mỗi lần quay người vũ khí sẽ nhảy.
- Số trên là điểm bắt đầu, được chỉnh tối đa 6 px và 10 độ khi nhìn thấy đẹp hơn. Ghi số cuối vào `vi-tri.csv`.

## Cách làm

1. Lấy các lớp đã dọn ở Bước 0, dùng thân không có tay phải (`right-than.png`, `down-than.png`). Không tách lại từ đầu.
2. Vẽ **sáu cánh tay** bằng ImageGen: ba thế, hai hướng. Ảnh 1 là thế đứng đã duyệt, ảnh 2 là hình que của thế đó. Prompt **Người** trong [prompt chuẩn](../../../docs/prompt-imagegen.md) cộng đoạn dưới.
3. Tách mỗi cánh tay thành hai lớp: tay áo cùng mu bàn tay, và các ngón. Thứ tự: thân, vũ khí, các ngón, tay áo.
4. Vẽ thế Hạ kiếm hướng phải trước, ghép Kiếm xem đạt rồi mới vẽ năm tay còn lại.
5. Áp nhịp thở 1B: tay và vũ khí đi cùng nhau. Riêng Thương, Trượng thì chuôi đứng yên, nắm tay trượt dọc cán.

```text
Image 1 = locked character. Image 2 = arm guide: orange line is shoulder, elbow, fist.
Redraw ONLY his right arm to follow the guide. Closed fist gripping an invisible round handle: four fingers wrapped on one side, thumb closing over them, relaxed wrist. The handle axis crosses the fist, never runs along the forearm. [ARM: hanging, elbow slightly bent | elbow bent 90 degrees, forearm forward | elbow bent, fist at chest height].
Wide sleeve falls from the forearm by gravity, same cloud trim. Exactly one right arm; the left arm stays behind the back. Do not draw any weapon.
Keep everything else identical: face, hair, robe, legs, colors, line weight, canvas, feet baseline. Uniform solid #FF00FF background.
```

Lưu `ban-thu/v4-nam-cam-1/`. Vũ khí dùng hình hiện có của game, chỉ để thử. Vũ khí V4 vẽ ở Phase 10; Thương và Trượng khi đó cao khoảng bằng người.

## Tiêu chí hoàn thành

- [ ] Bước 0: tóc hướng xuống rộng tối đa 97 px ở mọi khung, vẫn thấy lay; hết sáu vết; nhịp thở không yếu hơn bản đã duyệt. Có GIF cạnh `v4-nam-mem-4`.
- [ ] Nắm tay khép quanh cán, cán lệch so với phương vuông góc với cẳng tay tối đa 40 độ. Quạt không tính.
- [ ] Bảy vũ khí × ba hướng: không món nào che mắt, mũi, miệng; không chọc dưới y 318.
- [ ] Không thừa tay, không hở ở vai, không còn dấu tay cũ trên áo.
- [ ] Bóng đen ở cỡ 90 px phân biệt được ba thế cầm.
- [ ] Quay phải, xuống, trái trong một GIF: vũ khí không đổi kiểu cầm.
- [ ] Khi thở, vũ khí lệch tối đa 1 px so với nắm tay; chuôi Thương, Trượng lệch 0 px.
- [ ] Mọi khung `ok` với [script nét màu](../do-net-mau.py). Kèm ảnh ghép, GIF ở cỡ trong game và prompt đã dùng.

## Xong thì giao lại

Giao **Claude** kiểm theo [studio game review](../../../AGENTS.md#studio-game-review-đồ-họa), rồi chủ dự án duyệt. Chưa mở Phase 2 trước khi phase này đạt, vì khung đi cũng cần tay cầm.

Chưa kiểm: ảnh mẫu là hình que đè lên hình tĩnh, chưa có cánh tay thật và chưa chạy trong game.

## Không được ghi đè

`v4-nam-the-dung-5/`, `v4-nam-the-dung-5-trang-bi/`, `v4-nam-mem-3/`, `v4-nam-mem-4/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
