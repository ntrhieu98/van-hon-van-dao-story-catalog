# Chỉnh màu nữ #47 và xóa vệt đỏ nam V4 #48 · 27/12/2026 lúc 18 giờ 25

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Hai việc, chỉ dùng script, không gọi ImageGen, không chia subagent:

1. [Chỉnh màu và ống chân của người chơi nữ](#việc-1-người-chơi-nữ), [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47).
2. [Xóa vệt đỏ và mảng xám ở nam V4](#việc-2-nam-v4), [#48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48).

Bản thử nằm trong `assets/imagegen/sheets/characters/ban-thu/`, chỉ có trên máy.

## Việc 1: người chơi nữ

Giày đã nhìn ra là giày ở cả 8 khung, dáng và cỡ đầu đạt. Còn bốn chỗ lệch với bộ đi. Trong hai ảnh phóng to, hai hình đầu là khung đi 1 và 3, sau đó là ra đòn 0–3 rồi thi pháp 0–3: [chân](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-3-kiem/chan.png), [mắt](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-3-kiem/mat.png), [đầu](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-3-kiem/dau.png).

| Chỗ | Đang sai | Phải là |
|---|---|---|
| Giày, cả 8 khung | Gần trắng, `246–250, 240–247, 228–235`. Đổi từ đi sang đánh thì giày đổi màu. `check47.py` đang cộng 25 vào G và 45 vào B | Kem như bộ đi, khoảng `243, 222, 188`. Giữ nét viền nâu ở miệng giày |
| Mắt, thi pháp 0 và 2 | Tròng mắt đỏ tươi | Nâu sẫm như khung đi 1. Sáu khung còn lại tròng mắt ngả cam, chỉnh cùng một lượt |
| Hoa cài, cả 8 khung | Hồng, G 179–186 | Cam đào như bộ đi, G khoảng 200–206, B khoảng 140 |
| Mép trước ống chân trước | Thẳng đứng 30 px ở ra đòn 1, 21 px ở ra đòn 3, 19 px ở thi pháp 0. Lần trước ImageGen không sửa được | Cong nhẹ theo bắp chân: dịch mép từng hàng 1–2 px bằng script, giữ nét viền |

Dùng lại sheet `hanh-dong-mac-dinh-3/charf/hanh-dong-charf.png`, sửa bản sao của `check47.py`. Lưu vào `hanh-dong-mac-dinh-4/charf/`, cùng tên tệp như bản thử 3.

### Đạt khi

- [ ] [Script đo](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-3-kiem/do.py): `shoe` có G 215–230 và B 175–200, `flower` có G từ 196 trở lên, `shin-run` từ 14 trở xuống ở cả 8 khung.
- [ ] [Script so với khung đi](../so-voi-khung-di.py): `shoe to shin` vẫn từ 45 trở lên ở cả 8 khung. Hai số đo giày mâu thuẫn nhau thì ưu tiên số này và ghi lại.
- [ ] Phóng 10 lần, không khung nào còn điểm đỏ trong mắt.
- [ ] Đai, tua, tóc, da, dáng và vị trí chân không đổi so với bản thử 3. Đủ ảnh kiểm và GIF như bản thử 3.

```bash
uv run --no-project --with pillow --with numpy python assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-3-kiem/do.py 4
uv run --no-project --with pillow --with numpy python handoff/2026-12-27/so-voi-khung-di.py charf assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-4/charf assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-4/charf/so-voi-khung-di.png
```

## Việc 2: nam V4

Màu áo, tóc, quấn chân và độ rõ ở 90 px đạt. Còn vài chỗ sót khi [phóng 4 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-2-kiem/vet-do.png), chưa đạt tiêu chí "không còn viền hồng hay đỏ" của #48. Bốn cột đầu là `up`, cột năm là `right`.

| Tệp | Vùng x, y | Đang sai | Phải là |
|---|---|---|---|
| `up` | 82–97, 274–292 | Vệt đỏ trong khe tóc | Màu tóc đen |
| `up` | 94–104, 319–336 | Mảng xám bậc thang trên vai áo | Màu áo xung quanh |
| `up` | 275–294, 493–514 và 95–105, 494–508 | Mảng hồng giữa các ngón tay và tay áo | Màu da sẫm hoặc bóng tay áo, không hồng |
| `right` | 247–252, 133–155 | Mảng đỏ sẫm sau lọn tóc mái | Màu tóc đen |
| `left` | Chỗ đối xứng, khoảng x 130–142 | Như `right`, kiểm lại | Màu tóc đen |

Làm từ bốn PNG của `v4-nam-2/`, chỉ sửa các vùng trên. Lưu vào `v4-nam-3/` cùng bộ ảnh kiểm, script và demo như bản 2.

### Đạt khi

- [ ] Phóng 4 lần trên nền sáng và nền tối, năm vùng trên không còn đỏ, hồng hay mảng bậc thang.
- [ ] Ngoài các vùng đó, bốn PNG giống hệt `v4-nam-2/`. Kênh alpha không đổi.

## Khi xong

Giao Claude kiểm cả hai việc. Không commit, không phát hành. Nữ còn chưa đạt ở cùng chỗ giày thì đó là lần thứ ba, Claude sẽ đưa chủ dự án quyết.

## Claude đã kiểm

- **Nam #47 xong:** 8 khung và sheet trong `frames/`, `nhan-vat/` giống hệt bản đã duyệt (`cmp` 9/9). Phát hành khi nữ được duyệt.
- **Nữ:** khoảng cách đỉnh đầu tới cằm khoảng 95% khung đi, chấp nhận, không cần đo lại. Chân trụ lệch 1 px. Kiếm và Trượng nằm trong nắm tay. Không cụt hình, không viền hồng.
- **V4:** đọc rõ ngang V3 trên nền đá ở 90 px. Alpha và khổ hình theo số đo của Codex, chưa đo lại.
- **Chưa kiểm:** GIF chạy liên tục, demo đổi V3/V4, bản sao V3, trong game và trên điện thoại.

## Không được ghi đè

`hanh-dong-mac-dinh-2/`, `hanh-dong-mac-dinh-3/`, `hanh-dong-mac-dinh-3-kiem/`, `v4-nam-1/`, `v4-nam-2/`, `v4-nam-2-kiem/`, `v3-pixel-2026-12-27/`, 9 tệp nam vừa chép, và mọi thứ trong [danh sách trước](64-claude-sua-nu-47.md#không-được-ghi-đè). Giữ nguyên gói `v0.1.4-assets` và [các việc đang chờ](../../README.md#việc-và-trạng-thái).

Bản Codex giao: [kiểm #47 và #48](65-codex-kiem-47-48.md).
