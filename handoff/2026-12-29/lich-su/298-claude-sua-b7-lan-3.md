# Sửa mẫu nam B7, lần 3: nửa sau dáng chạy · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [Quy cách gốc](../ve-lai-nhan-vat.md) · [Bản Codex giao](297-codex-kiem-b7-lan-2.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

Chém, thở, dừng chạy và ngồi thiền đã ổn trong game. Còn **ba dáng `chay-3` đến `chay-5`** phải vẽ lại, và hai lỗi script. Đây là lần sửa thứ ba của lỗi tay khi chạy: lần này vẫn chưa đạt thì Claude phải đưa chủ dự án quyết.

## Xem lỗi

Trong `assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/trong-game/`, chỉ có trên máy:
[quay trong game](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/trong-game/quay.gif) · [chạy](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/trong-game/chay.png) · [giày và răng cưa](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/trong-game/giay-va-rang-cua.png) · [thử đặt tay sau dưới thân](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/trong-game/tay-sau-thu.png)

| # | Chỗ | Lỗi | Sửa thành |
|---|---|---|---|
| 1 | `chay-3` đến `chay-5` | Kiếm nhảy sang tay xa, tay gần duỗi thẳng ra sau. Điểm nắm x: 466 → 609 khi 2 → 3, 646 → 476 khi 5 → 0. Trong game thấy Kiếm đổi tay mỗi nửa bước | Tay gần giữ Kiếm cạnh hông như `chay-0` đến `chay-2`: điểm nắm x 466–497, y 420–465, góc 16–18° |
| 2 | `chay-4` | Script kéo lệch từng hàng nên mép vạt áo, ống giày bị răng cưa; giày trụ còn khoảng 79 px trong khi dáng khác 96 px; có vệt dọc trên quần | Vẽ lại chân trụ đúng chỗ, bỏ đoạn kéo hàng trong `ghep.py`. Được dịch cả người tối đa 12 px |
| 3 | `chay-4` | Hai đốm rời, gần (820, 444) và (483, 660) | Xóa mọi đốm rời dưới 200 px |
| 4 | Quần và giày của chạy, chém, trúng đòn, ngồi | Script kéo mọi mảng xanh về màu đai, nên giày xanh tím, RGB khoảng (55, 60, 95), còn lúc đứng là than (54, 57, 76). Bấm chém thấy giày đổi màu | Tách hai mục tiêu: đai (52, 65, 102); quần và giày (54, 57, 76). Kênh nào cũng lệch tối đa 8 |
| 5 | Chân xa khi chạy | Tô tối theo một đường thẳng dọc nên cắt ngang quần | Tô theo mặt nạ của từng chân |
| 6 | Tóc khi chạy | Cả sáu dáng dùng một đuôi tóc, gần như không động | Dùng tham số `lag` có sẵn, xoay đuôi tóc trễ một dáng, trong khoảng ±3° |

## Cách vẽ lại dáng chạy

Lỗi 1 có phần do prompt lần trước của Claude: bảo tay xa vung ra sau và phải nhìn thấy, máy vẽ liền đưa tay gần ra sau rồi cho tay xa cầm Kiếm. Lần này tách tay xa ra, **ngoại lệ cho riêng ba dáng này**:

1. Vẽ ba thân **chỉ có một tay**, là tay gần cầm Kiếm.
2. Vẽ riêng một tay xa vung ra sau, dùng chung cho cả ba dáng. Script đặt nó **dưới thân, trên đuôi tóc**, xoay quanh vai xa trong khoảng ±12°: dáng 3 ra sau xa nhất, 4 về gần, 5 gần sát thân. Vai nằm khuất sau thân nên không lộ chỗ nối.
3. Nắm tay xa phải ló ra phía trên khuỷu tay gần, tâm nắm tay khoảng x 400–455, y 340–385. Ảnh thử cho thấy dải lụa hiện tại che mất nó, nên ở ba dáng này dải lụa đi thấp hơn, dưới y 390.

**Ba thân.** Ảnh 1: `b7-nhan-vat-1/mau.png`. Ảnh 2: `b7-nhan-vat-2/chay.png`. Ảnh 3: `b7-nhan-vat-2/run2.png`, chỉ để xem chân.

```text
Image 1 = the finished character: copy costume, colors, line weight and light exactly. Boots and trousers are dark charcoal, not blue.
Image 2 = the first half of this run. Copy its torso, its lean and its SWORD ARM exactly.
Image 3 = leg positions only. IGNORE its arms: they are wrong.
Draw three bodies in one row, same scale as image 2, facing SCREEN RIGHT, one common ground line, wide gaps.
Each body has ONLY ONE ARM: the near arm, on the screen-LEFT side of the chest, its wide sleeve overlapping the front of the robe, elbow bent, closed fist beside the near hip, in the same place as in image 2. The other arm is not drawn at all: no second sleeve, no second hand, nothing in front of the belly or behind the back.
The far leg leads. 1 far foot landing flat ahead, near leg stretched behind with its shin and boot visible. 2 far foot flat directly under the hips, that knee slightly bent, body lowest, near knee passing forward with its boot lifted behind. 3 both feet off the ground, far knee forward, near leg pushed straight back.
The far leg is one shade darker than the near leg. The blue ribbon leaves the back of the belt and trails LOW, below the elbow.
Neck, torso, one arm, both legs, boots and robe are one continuous drawing. NO head, NO hair, NO weapon. Clean smooth outlines. Transparent background. No ground, shadow, motion lines or text.
```

**Tay xa.** Ảnh 1: `b7-nhan-vat-1/mau.png`. Ảnh 2: ba thân vừa đạt.

```text
Draw ONE separate arm for the character in image 1, same scale as the bodies in image 2: his far arm swung BACK while running.
The shoulder end is at the right, the elbow is clearly bent and points back and down, the forearm rises slightly and the closed fist is at the left end. The upper arm is complete up to the shoulder, because it will sit behind the torso. Wide ivory sleeve with jade-blue cloud border and gold trim falling back from the wrist.
One shade darker than the near arm. No body, no sword. Transparent background.
```

Tối đa hai lượt cho mỗi hình. Nếu tay xa vẫn không ló ra tự nhiên thì dùng phương án dự phòng: tay xa giữ phía trước thân như `chay.png`, nắm tay hạ từ ngang ngực (dáng 0–2) xuống cạnh đai (dáng 3–5). Khi đó ghi rõ là dùng dự phòng. **Không bao giờ để Kiếm đổi tay.**

## Nộp

Chép B7 lần 2 sang `assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/`, trừ `trong-game/`, rồi sửa trong đó. Nộp đủ các tệp như lần 2, `game-tam/b7.py` giữ nguyên.

**Đạt khi:**

- [ ] Kiếm luôn ở tay gần; giữa hai dáng chạy liền nhau, kể cả 5 → 0, điểm nắm x đổi không quá 35 px.
- [ ] Tô đen: phân biệt được 0 với 3, 2 với 5; thấy tay xa ra trước ở 0–2 và ló sau lưng ở 3–5 (hoặc hạ xuống cạnh đai, nếu dùng dự phòng).
- [ ] Phóng to 2 lần không thấy răng cưa, vệt dọc hay đốm rời ở mọi dáng chạy.
- [ ] Giày trụ nhìn ngang dài 88–96 px. Chân chạm đất vẫn lùi 76 px mỗi dáng, trượt không quá 4 px.
- [ ] Màu đai, quần, giày lệch dáng đứng tối đa 8 mỗi kênh, ở cả 17 dáng.
- [ ] Chém, đứng, dừng, trúng đòn, ngồi: chỉ đổi màu quần và giày.

## Claude đã kiểm

Lắp vào bản game tạm, chạy ngày và đêm, không có lỗi trang khi quay và khi ngồi.

- **Đạt:** chém liền mạch, đầu chỉ đi xuống rồi về; đứng thở nhấc 6,5 px trong game, chân không nhích; dừng chạy qua `noi-0` không còn giật tóc; ngồi thiền và đứng dậy đúng; ngọc đai 14–17 px; Kiếm rộng, rõ; ngón tay hết viền trắng; nhân vật di chuyển 239 px mỗi giây, khớp bước chân; lật trái đúng; ban đêm vẫn rõ mặt và áo.
- **Chưa đạt trong Studio review:** câu 2 và 3 (lỗi 1, 6), câu 4 (1), câu 6 (4), câu 12 (2, 3, 5).
- **Chưa kiểm:** điện thoại và đứng sau cây ở lần 2, lần 1 đã đạt; dáng thi pháp chưa có hình; câu 5, 9, 10 chưa có thú cưỡi, áo khác hay chiêu.
- **Không phải lỗi hình:** khi ngồi, bản game tạm vẫn vẽ vệt sáng của Kiếm trước bụng. Claude sửa trong bản lắp thử lần sau.

Cách lắp: [hướng dẫn lần 1](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-1/game-tam/README.md), thay `b7.py` bằng bản trong `b7-nhan-vat-2/game-tam/` để có `noi-0`; `thien.mjs` chụp dáng ngồi.

## Không được ghi đè

`b7-nhan-vat-1`, `b7-nhan-vat-2`, `b6-rig-mem-1` và [danh sách bản 291](291-claude-duyet-rig.md#không-được-ghi-đè). Không commit hay `ship` hình, không tự duyệt.

## Xong thì

Giao lại Claude kiểm trong game. Đạt thì Claude mời chủ dự án duyệt, kèm [ba tỉ lệ đầu](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-2/ti-le.png) để chọn. [50 nhân vật story](../nhan-vat-theo-ma.md), ba chiêu R và các phase khác giữ nguyên điều kiện trong bảng.
