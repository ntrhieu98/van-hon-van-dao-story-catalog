# Vẽ khung ra đòn và thi pháp cho nhân vật mặc định · 27/12/2026 lúc 17 giờ 30

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Vẽ 16 khung theo [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47): mỗi người bốn khung ra đòn và bốn khung thi pháp, nhìn sang phải, **tay không cầm vũ khí**. Game tự đặt vũ khí vào nắm tay.

**Làm người chơi nam trước.** Nam đạt mọi tiêu chí rồi mới vẽ nữ theo cùng cách. Chỉ có hai người nên không chia subagent. Nam chưa đạt sau hai lần vẽ lại thì giao Claude luôn, chưa vẽ nữ.

Đường dẫn dưới đây tính từ `assets/imagegen/sheets/characters/`.

## Ảnh mẫu

| | Nam `char` | Nữ `charf` |
|---|---|---|
| Ảnh 1: khuôn mặt, trang phục, tỉ lệ | [anim-char.png](../../../assets/imagegen/sheets/characters/nhan-vat/anim-char.png) | [anim-charf.png](../../../assets/imagegen/sheets/characters/nhan-vat/anim-charf.png) |
| Ảnh 2: chỉ lấy độ mạnh của động tác ở hai hàng đầu | [cast-lamnghich.png](../../../assets/imagegen/sheets/characters/nhan-vat/cast-lamnghich.png) | như nam |
| Khung chuẩn để so cỡ | `frames/anim-char-right-1.png`, người cao 204 px | `frames/anim-charf-right-1.png`, người cao 191 px |

## Prompt

Dùng prompt trong [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47), mỗi người một lượt, rồi thêm đoạn này vào cuối:

```text
Ảnh 1 là chuẩn: chỗ nào lời tả khác ảnh 1 thì theo ảnh 1. Không lấy khuôn mặt, tóc, trang phục hay vũ khí của ảnh 2.
Tay phải là tay ở gần người xem. Ở cả 4 hình hàng 1, nắm tay này nằm trọn ngoài tay áo, có viền tối bao quanh, không chạm vào mặt, tóc hay đai.
Hai chân đứng trên cùng một đường ngang ở cả 8 hình.
Tóc, áo, đai, giày và da ngăn nhau bằng nét viền tối, không hòa màu vào nhau.
```

## Cắt khung

- Lưu vào `ban-thu/hanh-dong-mac-dinh/char/` và `ban-thu/hanh-dong-mac-dinh/charf/`. Thư mục đã có tệp dở thì kiểm rồi làm tiếp.
- Khung 520×272, nền trong, cùng khổ với `cast-lamnghich-*`. Chân chạm hàng cuối. Tên: `cast-char-attack-0.png` tới `-3`, `cast-char-cast-0.png` tới `-3`; nữ thay `char` bằng `charf`.
- **Một tỉ lệ thu nhỏ cho cả 8 hình** của mỗi người. Chọn tỉ lệ sao cho đầu, đo từ đỉnh trán tới cằm, bằng khung chuẩn. Không chỉnh riêng từng hình.
- Căn bốn khung mỗi hàng theo **bàn chân sau**, không căn theo giữa hình.
- Tách nền và khử viền hồng ở cỡ gốc rồi mới thu nhỏ.

## Ghép thử vũ khí

Lấy `kiem.webp` và `truong.webp` trong `src/client/trang-suc/binh-khi/` của repo game, chỉ đọc. Hình đã đúng cỡ khung đi, không phóng hay thu.

| | Điểm nắm trên hình, theo tỉ lệ rộng và cao | Nghiêng |
|---|---|---|
| Kiếm | 0,50 và 0,84 | theo hướng cẳng tay |
| Trượng | 0,53 và 0,56 | theo hướng cẳng tay |

Đặt điểm nắm vào giữa nắm tay phải, vẽ vũ khí **trên** thân người, rồi vẽ lại phần da của nắm tay trong bán kính 14 px lên trên cùng, đúng cách game đang làm. Ghi tọa độ giữa nắm tay của bốn khung ra đòn vào `nam-tay.txt`: bên game sẽ cần số này.

## Đạt khi

- [ ] Hai PNG gốc `hanh-dong-char.png`, `hanh-dong-charf.png` và đủ 16 khung. Không cụt tay áo, tóc, dải lụa hay chân; không viền hồng trên nền sáng và nền tối.
- [ ] Đúng người trong ảnh 1: mặt, kiểu tóc, trâm hoặc hoa, hoa văn áo, đai có tua, giày. Không hình nào có vũ khí.
- [ ] Cỡ đầu ở cả 8 khung lệch không quá 5% so với khung chuẩn.
- [ ] Bàn chân sau lệch ngang không quá 2 px giữa bốn khung ra đòn.
- [ ] Che chữ vẫn nhận ra bốn khung ra đòn khác nhau: lấy đà tay ở sau vai, chạm thì tay duỗi hết tầm. Xem lại ở cỡ người cao 84 px.
- [ ] Nắm tay phải lộ rõ ở cả bốn khung ra đòn. Kiếm và Trượng nằm đúng trong nắm tay, không lơ lửng.
- [ ] Tóc, áo, đai, giày và da ngăn nhau rõ khi phóng 3×.

Mỗi thư mục có thêm:

- `prompt.txt`: prompt đã dùng.
- `so-sanh.png`: khung chuẩn đặt cạnh 8 khung mới, phóng 2×, trên nền sáng và nền tối.
- `nho.png`: 8 khung ở cỡ người cao 84 px.
- `ghep-vu-khi.png`: bốn khung ra đòn với Kiếm và với Trượng.
- `danh.gif` và `phep.gif`: 90 ms mỗi khung, bắt đầu và kết thúc bằng khung chuẩn. Thêm bản chậm bốn lần.
- `nam-tay.txt`.

Xong thì giao Claude kiểm. Không commit, không phát hành.

## Không được ghi đè

`frames/`, `nhan-vat/`, `review/`, `chan-dung/`, các bản thử cũ, Tần Mặc, `assets/muse/`, `world-v3/`, `assets/imagegen/chieu/`, `assets/imagegen/quai/` và hình trong repo game.

## Claude đã kiểm và chưa kiểm

- Đã xem khung chuẩn của hai người và bốn khung ra đòn của Tần Mặc. Đã đọc cách game đặt vũ khí trong `dressing.ts` và `wardrobe.ts`.
- Khổ 520×272 đủ rộng cho Tần Mặc cầm thương. Chưa thử với tóc và dải lụa của người chơi nữ: chật thì báo khổ cần thiết, không thu nhỏ hình để vừa khung.

## Giữ từ các bản trước

- Chủ dự án đã đồng ý đóng #12, #13 và #17, cả ba đã đóng.
- Sáu sheet hành động gốc trong gói `v0.1.4-assets` vẫn là bản cũ, xem [bản phát hành](58-claude-da-phat-hanh-1718.md#cần-biết). Không sửa hay tải đè gói này.
- Bộ hình mới chưa được thử trong game chạy thật hay trên điện thoại.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).
