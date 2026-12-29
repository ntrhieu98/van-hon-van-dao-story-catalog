# Sửa tay cầm B6 và chỗ ghép · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [B6](222-codex-b6-trang-bi.md) ở góc ¾, ảnh tĩnh, đặt cạnh B5. **Chưa đạt, chưa đưa chủ dự án.** Người, áo, cánh và giao diện đã đẹp, giữ nguyên. Lỗi chính là tay cầm. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91), liên quan [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

## Kết quả kiểm

Ảnh chứng cứ: [B5 trên, B6 dưới](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/claude-kiem/b5-tren-b6-duoi.jpg) · [cận tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/claude-kiem/tay.jpg) · [đường cắt ở cổ](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/claude-kiem/duong-cat-co.png) · [mão](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/claude-kiem/mao.jpg) · [icon 40 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/claude-kiem/icon-40.png).

| Câu studio | Kết quả ở góc ¾ |
|---|---|
| 4. Trang bị | **Chưa đạt, cả bảy món.** Dùng chung nắm tay của thế nâng Bút, trong khi cánh tay đang buông. Cẳng tay đi vào nắm tay từ phía ngón cái, song song với cán, nên cổ tay như bị gãy |
| 6. Đồng bộ | **Chưa đạt ở nắm tay.** Da nắm tay trung bình (239,170,140), bàn tay kia (240,186,154), nên nhìn đỏ hơn hẳn. Cung, Bút, Quạt còn vạch đen đứt ở cổ tay |
| 9. Thay đồ | **Chưa đạt.** Mặc Bạch Vân Bào hoặc Tử Vân Bào đều có đường cắt mảnh chạy từ cổ sang tóc, x 379–555, y 212–242, độ đặc chỗ thấp nhất 0,74. Mão nằm trước búi tóc, chưa ôm búi: Tử Kim Quan để búi lòi ra bên phải, Liên Hoa Quan như đặt nổi |
| 2. Dáng | Đạt khi tay không. Có vũ khí thì hỏng theo câu 4 |
| 7, 12. Nổi bật, cân đối | Đạt ở 90 px trên nền cát và nền tối: rõ mặt, tóc, hai chân, đủ phân biệt bảy món. Điểm nghi: Bút cạnh cánh trắng và nửa dưới của Cung trên áo trắng dễ chìm |
| 10. Icon | Đạt: bảy vũ khí nhận ra được ở 40 px. Thương, Trượng, Bút hơi mảnh |
| 1, 3, 5, 8, 11 | Chưa kiểm được: GIF chỉ có hiệu ứng chuyển động, người đứng im |

Lỗi tay theo từng món:

- **Kiếm, Đao:** thành cầm ngược, lưỡi ló ra ở phía ngón út, chuôi chọc lên ống tay áo.
- **Thương, Trượng:** mất thế khuỷu gập, tay dựng cán của B5. Trăng của Trượng sát mặt và chạm tóc mái.
- **Cung:** ngón và ngón cái quay ra trước. Chủ dự án đã dặn mu bàn tay ở trên, ngón ôm xuống dưới.
- **Bút, Quạt:** nắm tay đúng cho thế nâng nhưng cánh tay lại buông.

## Việc 1 · Làm trước: Bạch Vân Bào với Kiếm và Thương

Một thân đứng yên không cầm được cả bảy món. Cần lớp **cánh tay phải của nhân vật** (bên trái hình) riêng cho từng nhóm thế:

| Nhóm | Món | Thế, theo mẫu B5 |
|---|---|---|
| Hạ | [Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/kiem/chech.webp), [Đao](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/dao/chech.webp), [Cung](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/cung-4/chech.webp) | Tay buông, thấy mu tay, ngón ôm xuống dưới. Kiếm và Đao nắm sát chắn kiếm |
| Dựng | [Thương](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/thuong/chech.webp), [Trượng](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/truong/chech.webp) | Khuỷu gập, cẳng tay gần ngang, cán thẳng đứng ngoài mũi giày |
| Nâng | [Bút](../../../assets/imagegen/sheets/characters/ban-thu/b5-but-trung-29/chech.png), [Quạt](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/quat/chech.webp) | Tay nâng trước thân. Mép quạt dưới cằm, ngòi Bút ngoài thân |

1. **Vẽ hai thế trước:** Kiếm và Thương, trên Bạch Vân Bào, góc ¾. Ảnh vào: người giữa trong [robes.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/robes.png) và mẫu B5 cùng món. Vẽ xong chỉ lấy cánh tay, ống tay áo và mảng áo hoặc thân bị lộ ra. Mọi chỗ khác giữ nguyên bản B6.
2. **Vũ khí giữ hình B6**, chiều dài khi người cao 90 px: Kiếm 56, Thương 88. Thứ tự lớp: cánh sau lưng → thân → áo → tay → vũ khí → ngón che cán. Riêng chuôi kiếm phải nằm sau cổ tay hoặc ống tay như B5.
3. **Vá đường cắt.** Nguyên nhân nhiều khả năng ở [b6.js](../../../tools/equipment-preview/b6.js): thân bị đục và áo bị cắt bằng cùng một mặt nạ có mép mờ, nên hai mép mờ chồng nhau vẫn hở. Cho thân lấn vào dưới áo 2–3 px.
4. **Mão:** chân mão ôm chân búi, có vài lọn tóc phủ trước vành, trâm xuyên qua búi như B5. Mão nhỏ hơn búi thì phải có lớp che phần búi thừa.
5. **Tay không** khi đứng nghỉ: thả lỏng theo [B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/tay-khong/chech.webp), không khép nửa nắm.

Hai thế này đạt rồi Claude mới giao năm món và hai áo còn lại. Chưa chia subagent ở lượt này.

Prompt gợi ý, thay phần trong ngoặc theo từng thế:

```text
Edit the provided full-body character. Keep face, hair, body, robe, legs, boots, scale and position identical.
Redraw ONLY the arm on the viewer's LEFT, its wide jade-trimmed white sleeve, and the robe area it uncovers.
[SWORD: arm hangs relaxed, slightly away from the hip. Back of the hand faces the viewer and up, fingers wrap
down around a cylindrical grip, thumb closes on the far side, hand right behind the guard. The grip crosses the
palm, the blade would point down and to the viewer's left, the pommel passes behind the wrist.]
[SPEAR: elbow bent, forearm nearly horizontal toward the viewer's left at waist to chest height. Fist wraps a
perfectly vertical shaft standing just outside the boot. The forearm enters the fist at the wrist, perpendicular
to the shaft. Sleeve hangs from the forearm.]
Anatomically correct wrist, five fingers, same skin tone as the other hand, same dark contour width.
Transparent background, no weapon, no glow, no shadow, no text.
```

### Tiêu chí hoàn thành

- Cận tay: cẳng tay nối vào cổ tay, vuông góc hoặc chéo với cán, ngón ôm vòng. Không vạch đen, không lệch màu da với tay kia.
- Đổi giữa tay không, Kiếm và Thương: mặt, tóc, thân, chân lệch 0 điểm ảnh ngoài vùng tay đã khoanh.
- Không còn đường cắt với cả ba áo, trên nền sáng và nền tối. Chụp cổ và tóc phóng to 6 lần.
- Hai mão nhìn từ góc ¾ ôm búi, cả khi tháo mão thì búi vẫn đủ.
- Có ảnh đặt cạnh B5 và ảnh 90 px trên nền cát, đá. Ghi prompt đã dùng.

Lưu vào thư mục mới `assets/imagegen/sheets/characters/ban-thu/b6-tay-29/`. Các script của B6 đang ghi thẳng vào `b6-trang-bi-29`, nên đổi nơi ghi trước khi chạy.

## Việc 2 · Sau Việc 1: Phase 3, nam đi theo B5

Đang ở trạng thái Sẵn sàng nên giao kèm. Dáng B5 chưa được duyệt, vì vậy chỉ dựng **một hướng, phải, tám khung**, tham khảo [bản 15](../kiem-nam-di-15.md) và mẫu [B5](203-codex-nam-b5.md). Tránh ba lỗi nhỏ đã ghi ở bản 15. Lưu vào `ban-thu/b5-nam-di-29/`, kèm GIF tốc độ thật và chậm ¼ ở 90 px. Không kịp thì giao Việc 1 trước, ghi Việc 2 còn dở.

## Chưa kiểm

- B6: thở, đi, đánh, hướng khác, thú cưỡi, chạy trong game, GIF phát liên tục. Claude xem 8 tổ hợp đồ ở cỡ lớn, chưa xem hết 216. Chưa tự bấm giao diện, chỉ xem ảnh chụp và chạy lại 3 test Node, đều đạt.
- Các mục B5, map, VFX, icon, thi pháp, thiền, kiếm và Cuồng Lang vẫn chờ chủ dự án nhắn kiểm chung, giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái). Bút ba góc cũng còn trong đó.
- Ba đề xuất cho repo game trong [bản 221](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng) chưa đăng, chờ chủ dự án.

## Không được ghi đè

`b6-trang-bi-29`, mọi bản thử B5, các bộ V4, catalog và bộ đang dùng. Không commit hay `ship` hình.
