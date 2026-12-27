> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Sửa giày và chi tiết trang phục cho 16 khung hành động · 27/12/2026 lúc 17 giờ 40

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Bản thử 1 của [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47) **đạt phần động tác, chưa đạt phần trang phục**: giày khác hẳn bộ đi, nên mỗi lần ra đòn nhân vật như thay giày. Sửa trên hai sheet đang có, **giữ nguyên cả 16 dáng**, không vẽ lại từ đầu. Đây là lần sửa thứ nhất của lỗi này.

Chỉ có hai người nên không chia subagent. Đường dẫn dưới đây tính từ `assets/imagegen/sheets/characters/`.

## Lỗi cần sửa

Trong hai ảnh này, bốn hình đầu là bộ đi đang dùng, tám hình sau là bản thử 1.

| Người | Ảnh | Đang sai | Phải là |
|---|---|---|---|
| Nam | [loi-lan-1-char.png](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/loi-lan-1-char.png) | Bốt xám liền một khối | Giày thấp màu xanh lam xám, đế sáng, tách rõ khỏi ống quấn chân màu đen |
| Nam | như trên | Mất hạt ngọc xanh lục ở đai, chỉ còn nút vàng | Hạt ngọc xanh lục nằm ngay trên tua vàng |
| Nam | như trên | Tua bạc sau trâm chỉ có ở khung thi pháp 0 | Có ở cả 8 khung |
| Nữ | [loi-lan-1-charf.png](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/loi-lan-1-charf.png) | Bốt cao cổ đế dày, màu gần trùng màu da | Giày vải thấp màu kem, hở cổ chân, mũi tròn hơi cong lên, không gót cao |
| Nữ | như trên | Tua ở đai màu vàng | Chuỗi hạt vàng, tua màu hồng cam |
| Nữ | như trên | Tóc nâu đỏ hơn bộ đi, mắt đỏ cam | Tóc nâu đen, mắt nâu sẫm |

## Cách làm

1. **Sửa bằng ImageGen**, mỗi người một lượt. Ảnh 1 là sheet của bản thử 1 (`ban-thu/hanh-dong-mac-dinh/char/hanh-dong-char.png` hoặc `charf/hanh-dong-charf.png`). Ảnh 2 là sheet đi (`nhan-vat/anim-char.png` hoặc `anim-charf.png`). Bị từ chối vì hai ảnh thì chỉ gửi ảnh 1, vì prompt đã tả đủ.
2. **Màu tóc nữ** còn lệch sau bước 1 thì chỉnh bằng script, chỉ trên vùng tóc. Đừng chạy `khop-mau.py` cho cả người, vì màu áo và da đang đúng.
3. **Cắt lại** bằng cách của `check47.py`, cùng tỉ lệ 0,647 cho nam và 0,615 cho nữ. Đo lại tọa độ bàn chân sau và nắm tay trên sheet mới, vì sửa ảnh có thể làm hình xê dịch.
4. Lưu vào `ban-thu/hanh-dong-mac-dinh-2/char/` và `ban-thu/hanh-dong-mac-dinh-2/charf/`, cùng tên tệp như bản thử 1.

### Prompt cho nam

```text
Edit image 1, a 4 by 2 sprite sheet of one character. Image 2 is the same character's walk sheet and is the only reference for costume details.
Keep all eight poses, body scale, positions, faces, hands, hair shape, robe and the solid #FF00FF background exactly as they are in image 1. Change ONLY these three details, in all eight sprites:
1. Footwear: replace the plain gray boots with the footwear of image 2: low slate-blue shoes with a pale sole and a dark outline, clearly separate from the black wrapped leggings above them. Keep every foot in the same place, at the same size and angle.
2. Belt: add the small emerald green jade bead directly above the golden tassel.
3. Hairpin: the small silver pendant hangs from the back end of the silver hairpin in every sprite.
Empty hands, no weapon, no effects, no shadow, no text. Crisp fine pixel art.
```

### Prompt cho nữ

```text
Edit image 1, a 4 by 2 sprite sheet of one character. Image 2 is the same character's walk sheet and is the only reference for costume details.
Keep all eight poses, body scale, positions, hands, hair shape, dress, ribbons and the solid #FF00FF background exactly as they are in image 1. Change ONLY these four details, in all eight sprites:
1. Footwear: replace the ankle boots with the footwear of image 2: low cream cloth slippers, bare ankles, rounded slightly upturned toes, thin flat sole. The cream is paler and yellower than the skin, with a dark outline between shoe and skin. Keep every foot in the same place, at the same angle.
2. Belt ornament: a short chain of gold beads ending in one coral pink tassel, not a gold tassel.
3. Hair color: very dark brown, almost black, as in image 2, with no red tint.
4. Eyes: dark brown, not orange or red.
Empty hands, no weapon, no effects, no shadow, no text. Crisp fine pixel art.
```

## Đạt khi

- [ ] Giày, hạt ngọc, tua đai và tua trâm của cả 16 khung khớp bộ đi khi đặt cạnh nhau ở 2×. Giày nữ tách rõ khỏi da.
- [ ] [Script so với khung đi](../so-voi-khung-di.py) cho mỗi khung mới: giày nam `B-R` từ 0 trở lên (bản thử 1 là −5,1 tới −7,5); tóc nữ `R-G` từ 23 trở xuống (bản thử 1 là 27,5 tới 29,8, bộ đi là 19,0 tới 21,4). Số đo chỉ là chặn dưới, vẫn phải nhìn ảnh.
- [ ] 16 dáng không đổi so với bản thử 1. Bàn chân sau lệch ngang không quá 2 px giữa bốn khung ra đòn, cỡ đầu lệch không quá 5% so với khung chuẩn.
- [ ] Không cụt hình, không viền hồng trên nền sáng và nền tối, không vũ khí.
- [ ] Đủ các ảnh kiểm như [bản giao lần trước](59-claude-hanh-dong-1730.md#đạt-khi), thêm ảnh xuất từ script trên cho mỗi người.

Chạy script từ thư mục gốc repo:

```bash
uv run --no-project --with pillow --with numpy python handoff/2026-12-27/so-voi-khung-di.py char assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/so-voi-khung-di.png
```

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit, không phát hành.

## Claude đã kiểm bản thử 1

Đạt, giữ nguyên khi sửa:

- **Động tác:** ở cỡ 84 px vẫn phân biệt được bốn khung ra đòn. Khung lấy đà kéo tay ra sau hông thay vì sau vai; Claude chấp nhận vì đường vung vẫn rõ.
- **Nắm tay:** lộ rõ ở cả tám khung ra đòn, điểm nắm nằm giữa nắm tay. Kiếm và Trượng nằm trong tay, không lơ lửng.
- **Cỡ người:** đã soi mặt cạnh thước ở nam (đánh 0, 2; phép 0, 3) và nữ (đánh 0; phép 0, 3), cỡ mặt ngang khung chuẩn.
- **Chân trụ:** theo số đo của Codex, lệch 1 px. Tóc nam hơi ấm hơn bộ đi nhưng gần khung đi 0, không cần sửa.

**Chưa kiểm:** chưa xem GIF chạy liên tục, chưa đo cỡ mặt ở các khung còn lại, chưa thử trong game hay trên điện thoại.

## Không được ghi đè

`ban-thu/hanh-dong-mac-dinh/`, `ban-thu/hanh-dong-47-1/`, và mọi thứ trong [danh sách lần trước](59-claude-hanh-dong-1730.md#không-được-ghi-đè).

## Giữ từ các bản trước

- Sáu sheet hành động gốc trong gói `v0.1.4-assets` vẫn là bản cũ, xem [bản phát hành](58-claude-da-phat-hanh-1718.md#cần-biết). Không sửa hay tải đè gói này.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).

Bản Codex giao: [lúc 17 giờ 32](60-codex-kiem-hanh-dong-1732.md).
