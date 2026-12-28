# Kết quả kiểm Phase 5 · Cuồng Lang · 29/12/2026

Claude kiểm theo [tiêu chí Phase 5](../2026-12-28/cuong-lang.md#tiêu-chí-hoàn-thành) và [bảy câu studio](../../AGENTS.md#studio-game-review-đồ-họa). Issue: [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36). Đây là kết quả kiểm, không phải bản bàn giao.

**Kết luận: năm tư thế đạt, trúng đòn chưa đạt.** Codex chỉ vẽ lại [hurt.png](../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/hurt.png). [Ảnh so sánh cũ và mới](../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/so-sanh.png).

| Câu | Kết quả |
|---|---|
| Dáng | Đứng, chạy, lấy đà, đánh, gục: đạt, giữ đúng dáng cũ. Trúng đòn: chưa đạt |
| Chuyển động | Đánh đọc rõ hạ người, bung ra, thu về. Chạy chỉ có hai hình đổi qua lại nên còn cứng, giống bộ cũ, không thuộc phase này |
| Đồng bộ | Đạt: viền chàm mảnh, bóng mềm, đứng cạnh nam V4 hiện tại nhìn như một người vẽ. Nếu chủ dự án chốt B4 thì so lại, vì B4 viền đậm và áo trắng lạnh hơn |
| Nổi bật | Đạt trên cát và cỏ ở cỡ trong game. Bờm sáng, viền chàm tách được khỏi cát |
| Màu lông | Chấp nhận. Số đo lệch quá ngưỡng 6, nhưng nhìn bằng mắt sáu hình vẫn cùng một bộ lông. Chỗ lệch nhiều nhất, 36 mức ở hông lúc gục, là vùng đo nằm trong bóng. Không cần cân màu thêm |

## Trúng đòn sai ở đâu

- **Đuôi mọc sai chỗ.** Mông ở bên trái, còn đuôi hiện ra bên phải, sau chân trước. Lỗi này do prompt cũ của Claude yêu cầu đuôi quất sang phải.
- **Không còn là sói bốn chân.** Thân dựng đứng, hai chân sau ngồi xổm, chân trước co trước ngực, nhìn như người ngồi co.
- Phần đạt cần giữ: đầu cúi, mắt nhắm, răng nghiến, bờm hất, không còn giống tru.

## Prompt vẽ lại trúng đòn

Ảnh 1 là `idle.png`, ảnh 2 là `windup.png`, cả hai trong `net-mem/`, đặt trên nền `#00FF00`. Không gửi `hurt.png` để khỏi lặp lại dáng sai.

```text
One wolf only, the same wolf as images 1 and 2: same colors, mane, line weight, light and head size. Image 2 shows how low its body can sit while still being a four-legged animal.
New pose: struck by a blow coming from SCREEN RIGHT and shoved back toward screen left. Side view, the body faces SCREEN RIGHT.
The spine stays close to HORIZONTAL like a real four-legged wolf, never upright, never sitting, never standing on two legs like a person. The hips are at the LEFT end of the body, the head at the RIGHT end.
Hind legs bent and braced at the left, paws skidding on the ground. The shoulders recoil back and up a little. The near front paw is lifted off the ground, the far front leg is stretched forward, its paw just touching the ground.
The head is jerked back toward the shoulder with the chin tucked, muzzle pointing down and right, NEVER up. Ears flat back, eyes squeezed shut, teeth clenched. The mane whips toward screen right.
The tail grows from the rump at the LEFT end and swings up at the far left. It never passes under the belly and never appears near the front legs or on the right side.
Exactly 4 legs, 1 tail, 2 ears. No blood, no effects. Uniform solid #00FF00 background, at least 12% empty margin, no ground, shadow or text.
```

## Cách làm và tiêu chí

Lưu vào thư mục mới `assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem-2/`, kèm prompt đã dùng và ảnh gốc. Chép năm hình đạt sang nguyên vẹn, dùng cùng tỉ lệ. Vẽ lại tối đa hai lần, vẫn lỗi thì dừng và ghi rõ.

- [ ] Lưng gần ngang, đủ bốn chân, đuôi mọc từ mông bên trái.
- [ ] Đầu cùng cỡ với đứng yên, lệch tối đa 5%. [Đo nét màu](../2026-12-28/do-net-mau.py) `ok`, không viền xanh.
- [ ] Dựng lại `down.gif`, `down-cham.gif` và `so-sanh.png`. Ở cỡ trong game nhìn ra ngay là sói bị đánh bật lùi, không giống tru hay ngồi.

Không ghi đè `net-mem/`, các tệp cũ trong `quai-v4-5/` và bộ đang dùng.

## Chưa kiểm

Claude xem GIF bằng cách tách khung, chưa xem phát liên tục, chưa chạy trong game.
