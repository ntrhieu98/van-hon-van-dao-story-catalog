# Sửa giày nữ #47, chép khung nam đã duyệt và chỉnh màu nam V4 · 27/12/2026 lúc 18 giờ 15

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Ba việc, làm lần lượt, không chia subagent:

1. [Sửa giày của người chơi nữ](#việc-1-sửa-người-chơi-nữ), [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47).
2. [Chép 8 khung nam đã duyệt](#việc-2-chép-khung-nam-đã-duyệt), #47.
3. [Chỉnh màu và viền nam V4](#việc-3-chỉnh-màu-và-viền-nam-v4), [#48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48).

Đường dẫn dưới đây tính từ `assets/imagegen/sheets/characters/`.

## Việc 1: sửa người chơi nữ

Bản thử 2 chưa đạt vì giày. Giữ nguyên 8 dáng. Đây là lần sửa thứ hai của lỗi giày.

[Ảnh chân phóng to](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-3/loi-lan-2-charf.png): hai hình đầu là bộ đi, các hình sau là bản thử 2.

| Chỗ | Đang sai | Phải là |
|---|---|---|
| Giày, cả 8 khung | Gần trùng màu da, nhìn như chân trần. Cột `shoe to shin` của script chỉ 15–32, ba trong bốn khung đi là 74–102 | Giày kem nhạt, sáng hơn da, có nét viền nâu sẫm ở miệng giày |
| Mắt | Nâu đỏ | Nâu sẫm như bộ đi |
| Đai, tua, hoa cài | Ngả hồng. Đai có B 100–116, bộ đi 93 | Hồng cam như bộ đi, đai khoảng `221, 130, 93` |
| Ra đòn 1, mép trước chân trước | Đường thẳng đứng dài 31 px | Cong nhẹ theo bắp chân như các khung khác |

### Cách làm

1. Sửa giày và mép chân bằng ImageGen, một lượt. Ảnh 1 là `ban-thu/hanh-dong-mac-dinh-2/charf/hanh-dong-charf.png`, ảnh 2 là `nhan-vat/anim-charf.png`.
2. Mắt, đai, tua và hoa chỉnh bằng script, chỉ trên đúng vùng đó. Giày còn lẫn da sau bước 1 thì cũng chỉnh màu vùng giày bằng script, không gọi ImageGen thêm.
3. Cắt lại bằng cách của `check47.py`, tỉ lệ 0,615. Đo lại tọa độ chân và nắm tay trên sheet mới.
4. Lưu vào `ban-thu/hanh-dong-mac-dinh-3/charf/`, cùng tên tệp như bản thử 2.

```text
Edit image 1, a 4 by 2 sprite sheet of one character. Image 2 is the same character's walk sheet and is the only reference for the shoes.
Keep all eight poses, body scale, positions, faces, hands, hair, dress, ribbons and the solid #FF00FF background exactly as they are in image 1. Change ONLY these two details:
1. Shoes, in all eight sprites: the shoes now look like bare skin. Recolor them to the pale ivory cloth slippers of image 2, clearly lighter and less orange than the legs, with a dark brown outline around the whole shoe and along the shoe opening where it meets the skin. Keep every foot in the same place, at the same size and angle.
2. Top row, second sprite: the front edge of the front leg is a ruler-straight vertical line. Give the shin a gentle natural curve.
Empty hands, no weapon, no effects, no shadow, no text. Crisp fine pixel art.
```

### Đạt khi

- [ ] Ở 2× và ở cỡ 84 px, trên nền sáng và nền tối, nhìn ra ngay nhân vật đi giày.
- [ ] [Script so với khung đi](../so-voi-khung-di.py), cột `shoe to shin` từ 45 trở lên ở cả 8 khung. Khung đi 0 chỉ được 23 vì chân sau nằm trong bóng, đừng lấy làm mẫu. Tóc `R-G` vẫn từ 23 trở xuống. Số đo chỉ là chặn dưới, vẫn phải nhìn ảnh.
- [ ] Mắt, đai, tua và hoa khớp bộ đi khi đặt cạnh nhau.
- [ ] 8 dáng không đổi. Bàn chân sau lệch ngang không quá 2 px giữa bốn khung ra đòn, cỡ đầu lệch không quá 5%.
- [ ] Không cụt hình, không viền hồng, không vũ khí. Đủ ảnh kiểm và GIF như bản thử 2.

```bash
uv run --no-project --with pillow --with numpy python handoff/2026-12-27/so-voi-khung-di.py charf assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-3/charf assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-3/charf/so-voi-khung-di.png
```

## Việc 2: chép khung nam đã duyệt

Chủ dự án đã duyệt bản thử 2 của nam, xem [danh sách duyệt](../../duyet.md). Chép nguyên byte, không xuất lại:

- 8 tệp `ban-thu/hanh-dong-mac-dinh-2/char/cast-char-*.png` vào `frames/`.
- `ban-thu/hanh-dong-mac-dinh-2/char/hanh-dong-char.png` vào `nhan-vat/`.

Đạt khi 9 tệp mới giống hệt bản thử (`cmp`) và không tệp nào khác trong `frames/`, `nhan-vat/` thay đổi. Điểm nắm vẫn nằm ở `nam-tay.txt` của bản thử. Chưa đóng gói phát hành, chờ người chơi nữ.

## Việc 3: chỉnh màu và viền nam V4

Chủ dự án chọn **giữ tỉ lệ hiện tại**, [quy cách V4](../../../docs/nhan-vat-v4.md) đã sửa theo. Làm theo tiêu chí của [#48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48). Chỉnh bằng script trên `down`, `left`, `right`, `up` của `ban-thu/v4-nam-1/`, không gọi ImageGen, không sửa tranh lớn và bản UI.

- **Áo:** kéo màu áo về trắng kem của V3. Chỉ trên vùng áo, giữ mặt, tay và hoa văn. Màu áo giữa hiện là `250, 225, 205`, V3 là `239, 228, 213`.
- **Viền hồng:** xem [mép tay áo phóng to](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1-kiem/vien-hong.png). Khử hồng ở dải mép ngoài, rồi làm nét viền ngoài sẫm đều theo màu viền mực `#292536`.
- **Tóc và quấn chân:** bớt nâu, về đen.
- **Cỡ 90 px:** tăng tương phản cho tới khi đọc rõ không kém V3 trên nền bản đồ. Xem [ảnh hiện tại](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1-kiem/so-90px.png), mỗi cặp V3 bên trái, V4 bên phải.

Lưu vào `ban-thu/v4-nam-2/`: bốn PNG, `preview.png`, `preview.gif` và script. Chưa làm bộ chuyển động.

## Khi xong

Giao Claude kiểm cả ba việc, kèm prompt đã dùng. Không commit, không phát hành.

## Claude đã kiểm

- **Nam #47 đạt, chủ dự án đã duyệt.** Giày, hạt ngọc, tua đai và tua trâm có đủ ở 8 khung. Số đo chạy lại trùng với Codex. Kiếm và Trượng nằm trong nắm tay ở bốn khung ra đòn.
- **Nữ:** cỡ mặt ở ba khung đã soi khoảng 95% khung đi, vừa trong ngưỡng. Tóc đúng màu. Vũ khí nằm trong tay.
- **Nam V4:** bốn hướng cao 775–776 px, bản UI tách nền sạch và khớp tranh lớn. Hai góc nghiêng gần như soi gương nhau nên hạt ngọc thấy đủ ở cả hai bên. Bộ đi V3 cũng vẽ như vậy, giữ nguyên.
- **Chưa kiểm:** GIF chạy liên tục, trong game và trên điện thoại.

## Không được ghi đè

`ban-thu/hanh-dong-mac-dinh/`, `ban-thu/hanh-dong-mac-dinh-2/`, `ban-thu/v4-nam-1/`, `ban-thu/v4-nam-1-kiem/`, và mọi thứ trong [danh sách trước](59-claude-hanh-dong-1730.md#không-được-ghi-đè), trừ 9 tệp mới của việc 2. Giữ nguyên gói `v0.1.4-assets` và [các việc đang chờ](../../README.md#việc-và-trạng-thái).

Bản Codex giao: [kiểm nam V4 và #47](63-codex-kiem-v4-nam.md).
