# Quyết định dùng rig 2D · 29/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Rig 2D là cách cắt nhân vật thành từng mảnh (đầu, tay, áo, chân) rồi cho máy ghép theo bảng khớp, thay vì vẽ lại từng khung. Cần bạn quyết có dùng cách này làm chính không.

## Phản hồi của chủ dự án, 29/12/2026

> tôi nghĩ làm thử ở source game chạy thử tôi xem thế nào, chứ khung tôi chưa thấy ổn lắm, nó không được linh hoạt

**Rig chưa được duyệt.** Bản chạy thử trong game đã dựng trên máy chủ dự án, chờ họ xem. Đề xuất "Dùng rig" bên dưới tạm rút lại cho tới khi sửa xong ba điểm sau.

| Chỗ cứng | Số đo | Hướng sửa |
|---|---|---|
| Chân trượt trên đất | Mặt đất chạy 181 px/giây trên màn hình, người cao 67 px. Mỗi bước chân đẩy được khoảng 31 px, đất trôi khoảng 58 px. Bản vẽ từng khung cũng bị | Tốc độ này là chạy, không phải đi: cần nhịp chạy sải dài hơn |
| Thân trên gần như đứng yên | Trên người cao 413 px, qua tám khung đầu lên xuống 2 px, hông 3 px; thân ngả về sau tối đa 4 độ | Cho hông và đầu nhún theo bước, thân đổ về trước, vai xoay ngược hông |
| Đứng yên và ra đòn chỉ có một hình | Bản xem trước V4 của game giữ nguyên hình đứng khi đánh, chỉ xoay vũ khí | Game cần phát được nhiều khung cho đòn đánh, làm qua issue ở repo game |

- Script đưa hình vào game: `assets/imagegen/sheets/characters/ban-thu/b6-rig-game-1/build.py`, chỉ có trên máy. Chạy được đi trái và phải của Áo vải vẽ từng khung, Áo vải rig và Bạch Vân Bào rig, cầm Kiếm. Code game không đổi.
- Chưa xem được trong game: khung chém và đâm của rig.

## Cần bạn trả lời một câu

- **"Dùng rig"**: từ nay đi và đánh làm bằng rig.
- **"Không dùng rig"**, kèm chỗ bạn thấy chưa ổn: quay lại vẽ từng khung.

Trả lời luôn được các món mời duyệt từ trước, nếu tiện: **"Duyệt ba áo"**, **"Duyệt ba chiêu"**, **"Duyệt dáng đi B5"**, hoặc **"Dùng rig, duyệt hết"**.

"Dùng rig" chỉ là chọn cách làm. Chưa thay bộ đang dùng, chưa đưa hình lên repo, chưa phải lệnh "merge V4".

## Hình cần xem

Hình chỉ có trên máy bạn. Nhìn kỹ nhất ở **tà áo và tóc**: điều kiện bạn cần xác nhận là vải không cứng hơn nam B5.

| Động tác | Tốc độ thật | Chậm ¼ |
|---|---|---|
| Đi tay không | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/moi-duyet-29-15/walk-that.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/moi-duyet-29-15/walk-cham.gif) |
| Đi cầm Kiếm | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/moi-duyet-29-15/sword-that.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/moi-duyet-29-15/sword-cham.gif) |
| Chém Kiếm | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/moi-duyet-29-15/slash-that.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/moi-duyet-29-15/slash-cham.gif) |
| Đâm Thương | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/moi-duyet-29-15/thrust-that.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/moi-duyet-29-15/thrust-cham.gif) |

- **Đi tay không** có bốn người, từ trái sang: nam B5 đã duyệt, Áo vải vẽ từng khung, Áo vải bằng rig, Bạch Vân Bào bằng rig.
- **Ba động tác còn lại** có hai người: Áo vải và Bạch Vân Bào, đều bằng rig.
- Xem gần: [thế đứng giữa hai đòn](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/dung.png) · [tay lần 2 ở trên, lần 3 ở dưới](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/so-tay.png).

## Vì sao đề xuất dùng

- Bạch Vân Bào dùng lại nguyên chuyển động của Áo vải. Thêm áo chỉ cần vẽ bộ mảnh của áo đó, không vẽ lại từng khung.
- Tay, vũ khí và chân bám cùng một bảng khớp ở mọi khung, nên không lệch giữa các áo.
- Đổi lại: mỗi hướng nhìn cần một bộ mảnh riêng, và các động tác xoay người mạnh có thể vẫn phải vẽ tay. Mới thử hướng phải.

## Kết quả kiểm

Năm lỗi của [bản 289](289-claude-rig-lan-3.md) đã hết ở cỡ trong game: khuỷu tròn, da tay cùng màu, vũ khí hết răng cưa, viền gối Áo vải đủ bề ngang, thế đứng thẳng người. Chạy lại `verify.py`: 84 trên 84 hình giống nhau qua hai lần dựng.

| Câu studio | Kết quả |
|---|---|
| 2. Dáng | Đạt |
| 3. Chuyển động | **Chưa đạt trong game**: chân trượt, thân trên cứng. Xem từng khung thì đòn có lấy đà, dồn lực, thu về |
| 4. Trang bị | Đạt ở cỡ trong game. Phóng 7 lần còn một lỗi, ghi dưới đây |
| 6. Đồng bộ | Đạt |
| 7. Nổi bật | Đạt |
| 9. Thay đồ | Đạt với hai áo, Kiếm và Thương |
| 12. Cân đối, sắc nét | Đạt |
| 1, 8 | Chưa kiểm: rig chưa có nhịp thở và bóng |
| 5, 10, 11 | Không áp dụng |

**Còn lại, chỉ thấy khi phóng to:**

- Nắm tay cầm vũ khí nằm sau miệng ống tay, thay vì chui ra từ trong ống. Rõ nhất ở Bạch Vân Bào, khung chém 0 và 4, Thương 1 và 4. Sửa bằng cách tách lòng ống tay thành lớp riêng nằm dưới bàn tay, làm trước khi nhân ra món khác.
- Áo vải, khung đi 5–7: sau gối ló một mảng vải xám khi chân gập mạnh.
- Bạch Vân Bào, khung đi 3 và 4: thấy quần trắng giữa hai tà, vì áo xẻ hông.

**Chưa kiểm:** GIF phát liên tục (Claude chỉ xem được từng khung và thời lượng), hướng trước và sau, sáu vũ khí còn lại, nối với hình đứng thật, khung đánh của rig trong game.

## Đang chờ bạn từ trước

- [Ba áo B6 và ba chiêu R](../moi-duyet-ba-ao-va-ba-chieu.md), [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91), [#98](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/98), [#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89).
- [Nam B5 đi trái, xuống, lên](268-claude-duyet-but-va-hai-ao.md#hình-cần-xem), mục 3, [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

Đao không cần trả lời nữa: bạn đã chốt [vác vai khi đứng nghỉ, hạ thấp khi đi và đánh](../review-goi-tu-the-animation.md). Trong ba áo, Đao còn đang vẽ hạ thấp và sẽ đổi sau khi B6 được duyệt, [#99](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/99).

## Sau khi bạn trả lời

1. **Dùng rig:** Claude ghi vào [duyet.md](../../duyet.md), sửa đoạn "Rig 2D đang chờ thử" trong [AGENTS.md](../../../AGENTS.md), rồi giao Codex sửa miệng ống tay và làm sáu vũ khí còn lại, [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62). Một món đạt rồi mới làm tiếp.
2. **Không dùng rig:** Claude giao Codex vẽ từng khung theo [bản 285](285-claude-don-kiem-thuong-va-rig.md).
3. **Duyệt ba áo:** mở việc Đao vác vai, đổi Bút và cỡ vũ khí của B5, V4.

Các mục chờ kiểm chung và phase bị chặn giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-rig-3`, `moi-duyet-29-15` và [danh sách bản 289](289-claude-rig-lan-3.md#không-được-ghi-đè). Không commit hay `ship` hình.
