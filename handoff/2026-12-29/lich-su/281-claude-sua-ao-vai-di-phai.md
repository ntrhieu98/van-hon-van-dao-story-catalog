# Sửa Áo vải đi phải · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 280](280-codex-kiem-ao-vai-di-phai.md) cho [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). **Dáng, nhịp chân và mặt đạt, giữ nguyên.** Còn sáu lỗi, bốn trong số đó sửa bằng script. Phiên chính tự làm, không chia subagent. Lưu vào `assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/`; thư mục `mau/` ở đó đã có sẵn.

## Kết quả kiểm

| # | Lỗi | Khung | Nguyên nhân | Sửa bằng |
|---|---|---|---|---|
| 1 | Tà áo sau bị cắt ngang, hở nền thành khe. Eo và đầu đai có đường cắt ngang | 6 | `build.py` vá chân của `pass47` vào thân của `clean47`, hai hình khác phom áo | Bỏ vá, dùng cả người của `pass47` |
| 2 | Áo mọc thêm đuôi dài tới gối. [Áo vải](../../../assets/imagegen/mau/nhan-vat/ao-vai.png) chỉ có một vạt ngang giữa đùi. Vạt trước ở khung 4, 5 cũng dài hơn khung 0–3, nên áo đổi phom giữa vòng đi | 0–7 | Lấy theo áo dài của B5; lượt xóa tay vẽ lại cả vạt | ImageGen |
| 3 | Màu nhạt: quần lệch mẫu 44–53 mức, tóc 44–47, giày 37–41, áo 26–34. Quần lẫn vào áo | 0–7 | Vẽ nhạt từ lượt đầu | Script, đã có |
| 4 | Bàn tay buông dính mảng áo quần: 718 trên 1404 điểm ảnh ở khung 2, lộ thành miếng vá tam giác. Lớp tay khung 6 dính cả bàn tay nên khi cầm Kiếm lòi một vệt da. Mép tay áo răng cưa, có mẩu vải thừa ở khuỷu | 1, 2, 6; mép tay 0–7 | Cắt bằng đa giác rộng hơn tay | Script |
| 5 | Chuôi Kiếm đè lên bọc tay. Tay phải nhìn từ mu tay thì chuôi phải nằm phía sau cẳng tay. Vòng bạc cổ tay bị nắm tay cắt đứt. Tay ra trước thì Kiếm chĩa xa, mũi quét 136 px, trông như chèo | 3–5; vòng bạc 0–7 | Sai thứ tự lớp, góc Kiếm vểnh lên | Script, đã thử |
| 6 | Giày xa chỉ còn một mẩu sau gót, đọc thành người một chân | 2 | Đăng ký bóp giày rồi dời 17 px | ImageGen |

Cho qua: tóc gần như giữ một dáng qua tám khung, B5 đã duyệt cũng vậy. Đầu khung 4–7 to hơn khung 0–3 là 3,9%, sửa luôn khi ghép.

Góc Kiếm vểnh khi tay ra trước là do Claude ghi sai ở [bản 279](279-claude-ao-vai-di-phai.md), nay đổi theo bảng dưới.

## Ảnh trong `mau/`

| Ảnh | Dùng làm gì |
|---|---|
| [nguon-0-3.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/mau/nguon-0-3.png), [nguon-4-7.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/mau/nguon-4-7.png) | Hai sheet để sửa tiếp. Ô 6 đã thay bằng `pass47`, đúng chân và liền áo |
| [thu-tu-lop-tay.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/mau/thu-tu-lop-tay.png) | Chuôi, nắm tay, vòng bạc sau khi đổi thứ tự lớp. Vệt da ở khung 6 là lỗi 4 |
| [goc-kiem.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/mau/goc-kiem.png) | Hàng trên là bản cũ, hàng dưới là góc mới |
| [chinh-mau.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/mau/chinh-mau.py), [mau-sau-chinh.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/mau/mau-sau-chinh.png) | Đưa màu về đúng Áo vải, và ảnh kết quả cạnh mẫu |

## Cách làm

**1. Chỉnh màu trước.** Chạy `chinh-mau.py` trên hai sheet nguồn. Mọi bước sau dùng sheet đã chỉnh, không chỉnh lần hai.

**2. Sửa vạt áo, ImageGen.** Mỗi sheet một lượt, ảnh 1 là sheet đã chỉnh màu, ảnh 2 là `ao-vai.png`. Không kèm khối chung vì câu "warm ivory light", "thin outlines" làm hình nhạt đi:

```text
Image 1 = four walking figures of one man, 2x2 grid. Image 2 = the same man's approved outfit.
Edit image 1. Change ONLY the tunic below the belt: it now has an extra long tail of cloth trailing behind the knees. Remove that tail. The tunic is one single layer that ends in one hem at MID-THIGH all the way around, same length in all four cells, as in image 2. The hem lags a little toward SCREEN LEFT with two or three soft folds.
Where the tail was, paint the dark navy trousers continuing down to the silver boot ring, clearly darker than the tunic, or empty transparent background.
Keep everything else identical: pose, head, hair, both arms and hands, belt and its two hanging ends, legs, boots, colors, dark outline, size, position in each cell.
Transparent background. No haze, no shadow, no text.
```

**3. Sửa giày xa khung 2, ImageGen.** Cắt riêng ô 2, ảnh 2 là `mau/b5-0-3.png` trong thư mục `b6-ao-vai-di-29`:

```text
Image 1 = the single frame to fix. Image 2 = pose guide only: look at its bottom left figure.
Edit image 1. Change ONLY the FAR boot: it is hidden behind the near leg. Move it so the far foot is passing forward: its shin shows just to the SCREEN RIGHT of the near boot, heel lifted, toe pointing down to the right, sole a little above the ground, one tone darker than the near boot. About half of the far boot must be visible. Nothing remains behind the near heel.
Keep everything else identical. Transparent background. No shadow, no text.
```

**4. Xóa tay, ImageGen.** Dùng lại prompt `clean` cũ trên sheet của bước 2 và 3. **Chỉ lấy phần nằm dưới cánh tay gần** từ hình đã xóa tay, nới 3 px, mép mềm 1–2 px; mọi chỗ khác giữ sheet gốc. Như vậy vạt áo, tóc, tay xa, chân không đổi vì lượt xóa. Khớp vị trí hai hình trước khi ghép.

**5. Cắt tay sát viền.** `tay-N` dừng ở hết vòng bạc cổ tay. `ban-tay-buong-N` chỉ có da và viền của da. Không lớp nào mang theo áo, quần, tóc phía sau. Tay gần khung 6 lấy từ khung 2 rồi khớp theo bảng, vì tay trong `pass47` hơi lùi ra sau.

**6. Ghép.** Giữ phép khớp cũ, bỏ đoạn vá riêng cho khung 2 và 6. Đầu khung 4–7 thu 3–4%.

- Tay không: `than` → `tay` → `ban-tay-buong`.
- Cầm Kiếm: `than` → `kiem` → `ban-tay-nam` → `tay`. Vòng bạc nằm trên cổ tay. Không cần lớp `ngon`, vì nhìn từ mu tay thì cả bàn tay nằm trước chuôi.

| Khung | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Góc Kiếm dưới phương ngang, độ | 47 | 47 | 48 | 54 | 58 | 56 | 50 | 47 |

Mũi chúc xuống theo sức nặng khi tay ra trước, chỉ quét 93 px. Giữ tỉ lệ 0,414 và điểm nắm cũ.

ImageGen tối đa ba lượt mỗi bước. Hỏng cả ba thì giữ bản tốt nhất, ghi khung lỗi rồi giao Claude.

## Tiêu chí hoàn thành

- [ ] Tám khung chỉ có một vạt áo ngang giữa đùi, không đuôi, dài bằng nhau. Không còn khe hở hay đường cắt ngang ở khung 6.
- [ ] `python3 handoff/2026-12-29/do-mau-di.py right-0.png ... right-7.png` in `DAT`: mỗi vùng màu lệch mẫu tối đa 12 mức, bề ngang đầu lệch tối đa 3%.
- [ ] Mở riêng từng `ban-tay-buong-N`, `tay-N`: không có điểm ảnh áo hay quần nằm ngoài tay, mép không răng cưa. Phóng 6 lần khung 2 và 6 không thấy miếng vá hay vệt da thừa.
- [ ] Chuôi không đè lên bọc tay ở khung nào. Vòng bạc cổ tay liền. Mũi Kiếm không chạm đất.
- [ ] Khung 2 thấy khoảng nửa giày xa ở phía trước ống chân gần.
- [ ] Các tiêu chí khác của [bản 279](279-claude-ao-vai-di-phai.md#tiêu-chí-hoàn-thành) vẫn đạt: khớp lệch tối đa 8 px, giày trụ ở y 427, ghép lại đúng từng điểm ảnh bằng một lệnh.

**Nộp:** như [bản 279](279-claude-ao-vai-di-phai.md#tiêu-chí-hoàn-thành), thêm ảnh so `ao-vai.png` cạnh khung 1, 4, 6 cùng chiều cao, và ảnh phóng 6 lần tay cầm Kiếm đủ tám khung.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm:** tám khung tay không và cầm Kiếm phóng 3–5 lần; từng lớp thân, tay, bàn tay; ghép lại 16 hình khớp từng điểm ảnh; màu, bề ngang đầu, thời lượng bốn GIF; tám khung ở cỡ 90 px trên Đạp Thiên. Đã chạy thử `chinh-mau.py` và thứ tự lớp mới trên hình cũ. Sau chỉnh màu, mọi vùng lệch tối đa 12 mức, trừ quần khung 6 lệch 16 vì đang bị vá.
- **Chưa kiểm:** hai prompt mới ở bước 2 và 3 chưa chạy. GIF xem từng khung, chưa xem phát liên tục. Chưa chạy trong game.

## Còn chờ

- **Chủ dự án:** [ba áo và ba chiêu](../moi-duyet-ba-ao-va-ba-chieu.md), ba hướng đi mới của nam B5, Đao vác vai hay hạ thấp. Chưa có câu trả lời, đừng coi là đã duyệt.
- **Khi mẫu này đạt:** mở [đòn Kiếm và Thương](../ra-don-kiem-thuong.md), Claude viết yêu cầu thử rig 2D.
- Các việc khác: [bản 279](279-claude-ao-vai-di-phai.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-di-29`, `b6-ao-vai-di-29-2/mau` và [danh sách bản 279](279-claude-ao-vai-di-phai.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình.
