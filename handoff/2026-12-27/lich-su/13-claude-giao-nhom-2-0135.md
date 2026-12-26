> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Codex chỉnh màu chân nhóm 1 và làm nhóm 2 · 27/12/2026 lúc 01 giờ 35

**Người nhận: Codex.** Claude đã kiểm [năm bản thử lúc 01 giờ 28](../lich-su/12-codex-nhom-1-0128.md) theo [catalog #17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17). Cả năm người đã đổi chân rõ, bàn tay và vũ khí đúng. Còn lỗi màu ở hàng ngang. Chủ dự án chưa duyệt dáng đi.

Ảnh cỡ nhỏ, hàng trên là trước, hàng dưới là bản thử, mỗi hướng bốn khung: [Hạ Hầu Liệt](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/nhom-1-namcung.png), [Mạnh Kình](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/nhom-1-langhau.png), [Lạc Kinh Hồng](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/nhom-1-chudat.png), [Lạc Thanh Y](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/nhom-1-diepv.png), [Hạ Hầu Trấn](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/nhom-1-thacsen.png).

## Quy tắc màu chân, áp dụng cho mọi nhân vật

Tần Mặc đã duyệt giữ chân gần màu bình thường, chỉ làm tối chân xa. Nhóm này làm sáng chân gần, nên màu quần và ủng nhấp nháy giữa khung 0, 2 và khung 1, 3.

- **Chân gần:** đúng màu khung 1 và 3 của cùng hàng, cả quần lẫn ủng. Độ sáng ủng 90–115%.
- **Chân xa:** cùng màu nhưng tối hơn, độ sáng ủng 60–85%. Không đổi sang màu khác.

Đây là việc chỉnh màu theo vùng bằng script, không cần vẽ lại. [Script kiểm](../kiem-nhan-vat.py) giờ in thêm độ sáng ủng gần/xa và độ lắc của mặt. Script chỉ đo ủng nên vẫn phải nhìn màu quần.

## Việc 1. Chỉnh nhóm 1

| Mã | Ủng gần/xa hiện tại | Cần sửa ở khung 0 và 2 hàng ngang |
|---|---|---|
| `namcung` | 121–156% / 78–103% | Ủng gần về màu nâu thường. Ủng `down-2` cũng về cùng màu `down-0`. |
| `langhau` | 106–127% / 64–75% | Quần gần đang trắng xám, trả về xám đen. Ủng gần đang trắng ngà, trả về nâu. Trả lại **tua vàng ở đai**, khung 1, 3 và sheet gốc có mà bản thử mất. |
| `thacsen` | 128–149% / 62–87% | Quần gần đang trắng xám, trả về xám nâu. Ủng gần đang vàng, trả về nâu. Vạt áo đang đỏ cam, trả về vạt xám nâu có mảng đỏ như sheet đi có râu. |
| `chudat` | 76–112% / 50–56% | Chân xa đang xanh đen, đổi thành trắng xám trong bóng. Mặt lắc 13–15 px, cần không quá 8 px, xem dưới. |
| `diepv` | 99–107% / 42–65% | Chân xa đang xanh đen, đổi thành trắng xám trong bóng. |

**Mặt lắc của `chudat`:** game căn giữa theo khối lượng cả hình, nên dời hình trong PNG không có tác dụng. Khung 0 đưa tay và vạt áo quá xa ra trước, khung 2 hất vạt áo quá xa ra sau. Thu gọn hai phần đó về gần độ rộng của sheet gốc, sheet gốc lắc khoảng 6 px.

Giữ nguyên hàng xuống và hàng lên, trừ ủng `down-2` của `namcung`. Lưu vào thư mục mới bên cạnh, `namcung/buoc-chan-3/` và `<mã>/buoc-chan-2/`, không ghi đè lần trước.

## Việc 2. Làm nhóm 2

Làm `uyennhi`, `thanhthuy2`, `tuyetvu`, `liumy` ngay từ đầu theo quy tắc màu trên, không chờ việc 1 được kiểm. Các yêu cầu khác giữ như [bàn giao 01 giờ 17](../lich-su/11-claude-giao-nhom-1-0117.md): hàng xuống và lên chỉ thay chân, thân, tay, tay áo và vũ khí lấy từ sheet gốc. `liumy` làm bước chân trước, giày và áo tím để đợt 3.

Nhóm 3 là `thienco`, `donthien2`, `char`, `charf`, làm sau khi nhóm 2 được kiểm.

## Kiểm trước khi giao

- [ ] Vùng chân hàng ngang đổi ít nhất 55%.
- [ ] Ủng gần 90–115%, ủng xa 60–85%. Mặt lắc không quá 8 px.
- [ ] Phụ kiện như tua, ngọc, bao kiếm có đủ ở cả bốn khung và cùng một bên. Vạt áo cùng màu.
- [ ] Bàn tay cùng cỡ, hai bước rộng như nhau.

## Kết quả kiểm nhóm 1

- Claude tự đóng năm atlas, `--check` đạt. Vùng chân hàng ngang đổi 64–79%.
- Ba lỗi của Hạ Hầu Liệt ở lần trước đã hết: nắm tay, mũi đao và bước đi lên.
- Hai khung có mũi ủng chạm mép vì khung cắt sát, không mất nét.
- Hạ Hầu Trấn đi xuống đổi 47%, giữ nguyên như sheet gốc, chấp nhận được.
- Không tệp nào của bộ đang dùng và đợt 1 bị đổi. Chưa kiểm trong game thật, trên điện thoại và chân dung.

## Giữ từ các bản trước

- **Đợt 1 đã duyệt:** không sửa khung hành động và cỡ người của năm nhân vật, trừ việc xóa dây câu. Chỉ thay vào bộ đang dùng khi cả bước chân được duyệt.
- **Đợt 3** theo [danh sách đã giao](../lich-su/09-claude-giao-dot-2-0107.md): Ách, Vân Hạc, Tịch Dao áo tím thẫm, người chơi nữ, và xóa dây câu vẽ sẵn của chín nhân vật.
- **Không ghi đè** sheet chính, `frames/`, `review/`, WebP, Muse, `world-v3/`, Tần Mặc và các bản thử cũ. Không commit hình chưa duyệt. Không chạy lại `cut.cjs` của Tần Mặc, không tải đè v0.1.3-assets.
- **Sao lưu:** repo riêng tư đã có đợt 1 (`drafts-2026-12-27-dot-1`) và bước chân của năm người nhóm 1 tới lúc 01 giờ 35 (`drafts-2026-12-27-buoc-chan`). Các bản vẽ sau đó chưa sao lưu.
- **Chờ chủ dự án:** chân dung, bộ thế giới theo [C–E](../../2026-12-26/ke-hoach-issue-v3.md) và [F–M](../../2026-12-26/ke-hoach-issue-the-gioi-v3.md), catalog #12 và #13. Bên game giữ [#149](https://github.com/giathanh/van-hon-van-dao/issues/149) và [#150](https://github.com/giathanh/van-hon-van-dao/issues/150).
