# Sửa mẫu nam B7, lần 2 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [Quy cách và prompt gốc](../ve-lai-nhan-vat.md) · [Bản Codex giao](295-codex-kiem-b7.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

B7 đi đúng hướng: trong game nhìn rõ mặt, tóc, áo, và 16 dáng là cùng một người. Chưa đưa chủ dự án vì đòn chém nảy lên giữa chừng, dáng chạy chưa đổi chân rõ, và màu với cỡ chi tiết lệch giữa các động tác. Giữ đầu, tóc, áo và cách ghép hiện có; chỉ sửa các mục dưới đây.

Chủ dự án nhắn: “Lưu ý vẽ lại theo kiểu chibi 2.5D (Mapplestory) này đúng với bộ nhân vật story nhé”. Mẫu này vẫn là nam người chơi. Danh sách 50 nhân vật đã có ở [nhân vật theo mã](../nhan-vat-theo-ma.md), chờ mẫu được duyệt mới vẽ.

## Xem lỗi

Trong `assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/trong-game/`, chỉ có trên máy:
[chạy, chém trong game, tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/trong-game/quay.gif) · [năm dáng chém](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/trong-game/chem.png) · [sáu dáng chạy](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/trong-game/chay-6-dang.png) · [đai và giày cạnh nhau](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/trong-game/so-dai-giay.png) · [chạy rồi dừng](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/trong-game/chay-dung-lai.png)

## Cần vẽ lại

Dáng đánh số từ 0 như trong `khung.csv`. Số đo ở cỡ người 520 px, trên ô cũ 960 × 720.

| # | Dáng | Lỗi | Sửa thành |
|---|---|---|---|
| 1 | `chem-2` | Đứng thẳng giữa hai dáng bước thấp. Độ cao đầu y qua năm dáng là 283, 335, **291**, 352, 295, nên người nảy lên rồi rơi xuống | Bước thấp nằm giữa `chem-1` và `chem-3`: đầu y 340–345, x khoảng 514, chân đặt như hai dáng đó, chỉ thân xoay và tay quét qua |
| 2 | `chay-3`, `chay-5` | `chay-3` gần như trùng `chay-0`, `chay-5` giống `chay-2`; chạy như chỉ một chân bước | Chân xa dẫn trước, chân gần đạp sau và thấy rõ cả cẳng chân. Ở mọi dáng, chân xa tối hơn chân gần một bậc |
| 3 | `chay-3` đến `chay-5` | Tay không cầm Kiếm: dáng 3 nắm tay còn trước bụng, dáng 4 và 5 mất hẳn | Tay vung ra sau thân, khuỷu gập, **thấy bàn tay** ló ra sau lưng. Prompt cũ ghi "totally hidden", bỏ câu đó |
| 4 | Chạy, chém | Chi tiết to hơn dáng đứng: hạt ngọc đai 15,7 px khi đứng, 16–19,6 px khi chạy, 20,3–21,7 px khi chém. Giày `chem-1`, `chem-3` dài 104 và 110 px, dáng chạy 90–96 px. Nắm tay `chem-2`, `chem-3` cũng to | Hạt ngọc 15–17 px, nắm tay và bản đai bằng dáng đứng. Giày nhìn ngang dài 88–96 px ở mọi dáng chạy và chém |
| 5 | Kiếm | Lưỡi rộng 9–10 px, vào game còn khoảng 4 px, mảnh hơn hẳn ảnh mẫu `tham-khao/canh.jpg` | Vẽ một Kiếm mới dùng chung: lưỡi rộng 15–16 px, giữ chiều dài 342 px, cán và chỗ nắm cũ |

## Sửa bằng script

| # | Lỗi | Sửa thành |
|---|---|---|
| 6 | Vải đai xanh đậm khi đứng, RGB khoảng (52, 65, 102), nhưng xám khi chạy và chém, (57–69, 59–68, 75–84). Lam ngọc từ (32, 136, 163) thành (32–42, 121–130, 148–157). Quần và giày cũng lệch | Chỉnh thân các dáng về màu dáng đứng, mỗi kênh lệch tối đa 8. Không đụng da, vàng và trắng ngà |
| 7 | Nhịp thở chỉ nhấc 4 px, còn 1,7 px trong game, trông như tượng. Lỗi do số 3–5 px Claude đưa ra | Đầu, vai, ngực nhấc 14–16 px; chân và gấu áo đứng yên; tóc và dải lụa trễ một dáng. Mỗi dáng 400 ms. Co giãn riêng phần từ hông trở lên, không phóng cả người; méo thì vẽ hai thân đứng |
| 8 | Chạy rồi dừng: đầu lùi 37 px và tóc từ bay ngang thành buông thẳng trong một bước | Thêm dáng `noi-0`, 80 ms: thân đứng, đuôi tóc bay nhẹ, đầu ở x khoảng 488 |
| 9 | Phóng to thấy viền chấm trắng quanh ngón tay ở mọi dáng cầm Kiếm | Làm mềm mép mặt nạ ngón trong `ghep.py` hoặc cắt lại theo nét viền |
| 10 | Mũi Kiếm `chem-3` ở x = 956 trên ô rộng 960 | Đổi ô thành **1120 × 720**, tâm hông x = 560, vạch đất vẫn y = 660 |

## Prompt

Ảnh 1 luôn là `b7-nhan-vat-1/mau.png`. Kèm câu mở đầu cũ về thân liền, không đầu, không tóc, không Kiếm; thêm đoạn sau. Đổi cả sheet nếu dáng mới lệch cỡ với dáng cũ.

**Chạy, nửa sau.** Ảnh 2: `chay.png`.

```text
Draw the SECOND half of this run: three bodies, same scale as image 2, facing SCREEN RIGHT.
The FAR leg now leads. Far leg is one shade darker than the near leg in every body.
The free far arm swings BACK behind the torso, elbow bent, and its closed hand is clearly VISIBLE past the back edge of the robe. It must not be hidden and must not be in front of the belly.
1 far foot lands ahead, near leg stretched behind with the whole near shin and boot visible. 2 far foot flat under the hips, knee bent, body lowest, near knee passing. 3 both feet off the ground, far knee forward, near leg pushed straight back.
Sword fist steady beside the hip. Belt, bead, fists and boots exactly the size and color of image 1: dark blue belt, not grey.
```

**Chém.** Ảnh 2: `chem.png`.

```text
Three bodies of one continuous low lunge, same scale, hips at the SAME low height in all three, both feet planted in the same places, front knee deeply bent.
1 fist still pulled back above the rear shoulder. 2 torso turning, sword fist passing across the chest toward screen right, arm half extended, body stays LOW, never standing up. 3 arm fully extended forward and down, free arm stretched behind.
Only the torso and arms change. Belt, bead, fists and boots exactly the size and color of image 1.
```

**Kiếm.** Ảnh 2: `tham-khao/canh.jpg`, chỉ xem độ dày.

```text
One straight Chinese jian alone, horizontal, tip to the right. Same hilt, guard and pommel as the sword in image 1, same total length, blade about 1.6 times wider with a clear bright edge and a darker center ridge. Dark indigo outline #292536. Transparent background. No glow, no hand.
```

## Nộp

Lưu vào `assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/`, đủ các tệp như [mục Nộp gì](../ve-lai-nhan-vat.md#nộp-gì), thêm `noi-0`. Chép B7 lần 1 sang rồi sửa trong thư mục mới. Mỗi lỗi vẽ tối đa hai lượt; chưa đạt vẫn giao lại và ghi rõ.

**Đạt khi:**

- [ ] Đầu ba dáng `chem-1`, `chem-2`, `chem-3` chỉ đi xuống, không nảy lên.
- [ ] Tô đen sáu dáng chạy: phân biệt được 0 với 3, 2 với 5; thấy tay ra trước ở 0–2 và ra sau ở 3–5.
- [ ] Hạt ngọc 15–17 px ở mọi dáng có thấy đai; giày nhìn ngang 88–96 px; màu đai lệch tối đa 8.
- [ ] Ở cỡ 90 px thấy ngay đang thở, chân không nhích.
- [ ] Chạy, dừng, chém rồi đứng lại không giật.
- [ ] Không còn viền trắng quanh ngón; Kiếm dài bằng nhau ở mọi dáng và không chạm mép ô.
- [ ] Chân chạm đất vẫn lùi 76 px mỗi dáng, trượt không quá 4 px.

## Claude đã kiểm

Lắp vào bản game tạm, người cao 24,6% màn hình, 61 khung hình/giây, không có lỗi trang.

- **Đạt:** chân không trượt (game đi 19,25 px mỗi dáng, hình vẽ 19,2 px); cổ không hở; đầu 3,49 đầu; cán Kiếm xuyên qua nắm tay; Kiếm dài đều và giữ 16–18° khi chạy; nhìn rõ ban ngày, ban đêm và trên điện thoại; đứng sau cây thì cây mờ đi, vẫn thấy người; trúng đòn và lật trái đúng.
- **Chưa đạt trong Studio review:** câu 1 (mục 7), câu 2 (4, 6), câu 3 (1, 2, 3, 8), câu 4 (5, 9), câu 6 (6), câu 12 (4).
- **Chưa kiểm:** ngồi thiền trong game, dáng thi pháp chưa có hình, câu 5, 9, 10 chưa áp dụng vì chưa có thú cưỡi, áo khác hay chiêu.
- Hai ảnh chủ dự án gửi có đầu to hơn, khoảng 2,4–2,7 đầu; B7 đang 3,5 đầu theo quy cách. Codex giữ 3,5 và làm lại `ti-le.png` với ba cỡ 3,5, 3 và 2,6 đầu để chủ dự án chọn khi được mời duyệt.

Cách lắp lại nằm ở `b7-nhan-vat-1/game-tam/README.md`.

## Không được ghi đè

`b7-nhan-vat-1`, `b6-rig-mem-1` và [danh sách bản 291](291-claude-duyet-rig.md#không-được-ghi-đè). Không commit hay `ship` hình, không tự duyệt.

## Xong thì

Giao lại Claude kiểm trong game. Đạt thì Claude mời chủ dự án duyệt. Các việc khác giữ nguyên điều kiện trong bảng, gồm ba chiêu R chờ duyệt và các phase đang bị chặn.
