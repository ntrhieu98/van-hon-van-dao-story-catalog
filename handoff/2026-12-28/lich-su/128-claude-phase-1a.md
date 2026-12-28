# Phase 1A · Thế đứng tự nhiên và ngầu hơn cho nam V4 · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án: "Ảnh nhân vật trong đứng tự nhiên hơn ngầu hơn chút, đứng khép nép quá". Chốt thế đứng trước, vì [nhịp thở](139-claude-phase-1b-ban-3.md) làm trên dáng cũ sẽ phải bỏ. [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62), theo [luật chia phase](../phase-v4.md).

**Lỗi của [dáng hiện tại](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/down.png):** hai chân khép sát, hai tay buông thẳng sát người, vai hẹp và xuôi, trái phải đối xứng như ảnh thẻ.

## Việc cần làm

Vẽ **ba phương án**, mỗi phương án hướng xuống và hướng phải, tổng sáu hình tĩnh. Chưa làm khung động.

| Mã | Thế đứng | Cảm giác |
|---|---|---|
| A · Chắp tay sau lưng | Một tay chắp sau lưng, tay kia buông hờ, ngón tay thả lỏng. Trọng lượng dồn một chân, chân kia bước chếch ra trước | Kiếm tu ung dung, tự tin |
| B · Sẵn sàng | Chân mở rộng bằng vai, một chân lùi chếch. Hai tay hơi rời thân, khuỷu cong nhẹ, một tay ngang hông như sắp rút kiếm | Cảnh giác, có lực |
| C · Ngạo nghễ | Một tay đặt ở đai lưng, tay kia buông. Hông lệch, vai lệch ngược chiều hông, cằm hơi nâng | Phóng khoáng, hơi ngông |

**Chung cho cả ba:**
- Lưng thẳng, ngực mở, vai rộng và hạ xuống. Hai bàn chân cách nhau ít nhất nửa vai, mũi chân mở ra.
- Không đối xứng: đường vai và đường hông nghiêng ngược nhau 3–6 độ, một gối chùng nhẹ.
- Ánh mắt bình tĩnh, tự tin. Không nhíu mày dữ, không cười.
- Tà áo, tay áo và tóc lệch nhẹ về một bên như có gió.
- Hướng phải xoay chếch về người xem 15–25 độ, không nghiêng phẳng, chân trước chân sau.
- **Giữ đúng người:** mặt, tóc, quan hoa sen, áo, đai, tua, viền mây, màu và cỡ đầu theo `v4-nam-4/`. Vẫn 5,5–6 đầu. Phụ kiện đúng bên.
- Tay không cầm gì, nhưng tay thuận phải đủ chỗ để game ghép vũ khí sau này. Ghi lại vị trí bàn tay.

## Cách vẽ

Ảnh 1 `v4-nam-4/<hướng>.png` chỉ dùng cho mặt, trang phục và màu, **không theo dáng**. Ảnh 2 là hình que dựng bằng script. Prompt: khối chung + **Người** + đoạn sau, thay phần trong ngoặc:

```text
Image 1 = face, hair, outfit and colors only, NOT the pose. Follow the pose of image 2.
Confident young swordsman at ease, relaxed but commanding. Weight on one leg, feet clearly apart, toes turned out, open chest, broad relaxed shoulders, shoulder line and hip line tilted in opposite directions. [POSE FROM THE TABLE].
Asymmetric silhouette with clear gaps between arms and torso. Not timid, not at attention, feet not together, arms not hanging straight, not a symmetrical front view.
```

Lưu `ban-thu/v4-nam-the-dung-1/<A|B|C>/<down|right>.png`, cỡ như `v4-nam-4/`, kèm bản 360, hình que và prompt. Tối đa hai lượt vẽ mỗi hình.

## Tiêu chí hoàn thành

- [ ] Đủ sáu hình. Bóng đen của ba phương án phân biệt được ở cỡ 90 px.
- [ ] Hai bàn chân không chạm nhau. Có khoảng hở giữa ít nhất một tay và thân.
- [ ] Đặt cạnh `v4-nam-4/` nhận ra ngay cùng một người, cỡ đầu lệch tối đa 3%. Đủ ngón, không thừa phụ kiện.
- [ ] Hai hướng của một phương án là cùng một thế đứng.
- [ ] Qua [script đo màu](../do-net-mau.py).
- [ ] Một ảnh ghép: dáng cũ, A, B, C cạnh nhau, hai hướng, cỡ lớn và 90 px, trên nền bản đồ.

## Xong thì giao lại

Giao **Claude** kiểm. Claude đưa ba phương án cho chủ dự án chọn một, rồi mới mở [Phase 1B: nhịp thở](139-claude-phase-1b-ban-3.md). Không tự chọn, không mở phase khác.

Chưa kiểm: chưa có hình nào của ba phương án.

## Không được ghi đè

`v4-nam-4/`, `v4-nam-mem-1/`, `v4-nam-mem-2/`, `v4-nam-mem-3/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
