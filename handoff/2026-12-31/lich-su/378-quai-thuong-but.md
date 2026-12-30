# Ba loài quái, bỏ thủy mặc, chuyển động Bút · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

## Kết quả kiểm cầu gỗ và cửa hang

Claude kiểm [bản 377](377-kiem-cau-va-cua-hang.md) và ghi **đạt cả hai**, nên 31 hình địa điểm và cổng của `30-map-san-4/` đã đủ. Câu 6, 7, 8, 11, 12 đạt trên ảnh ghép: cầu không còn vân kéo, thấy rõ hai chỗ gãy, lớp che lan can đúng; `dia4` đọc ra hang dưới vách đá bị băng bịt; hai PNG không viền màu. **Chưa kiểm:** chạy trong game, bóng chân khi đi, va chạm ở lỗ ván, đường rộng 200 px toàn tuyến.

## Việc cần làm, theo thứ tự

1. **Ba loài quái của map mẫu**, [việc G3](../../2026-12-30/viec-sau-duyet.md#g3-quái-của-map-mẫu), [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111). Ảnh mẫu nét và hướng sáng là quái đã duyệt trong `assets/imagegen/hieu-ung/quai-v4-5/`, prompt theo cách của [đợt quái V4](../../2026-12-27/prompt-ba-luong-v4.md). Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-map-quai-1/`, kèm `prompt.txt`.
2. **[Bỏ VFX thủy mặc](../chu-du-an-quyet.md#bỏ-thủy-mặc)** ở Thương, soát tám tuyệt kỹ, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110). Lưu thư mục mới.
3. **[Chuyển động Bút](../../2026-12-30/viec-sau-duyet.md#p2-chuyển-động)** theo [bản 9 tím](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-3/but/so.jpg), cột trái, không dùng nét mực.
4. Sau đó [D, A2 với nhịp thở mới, L, M, E](../../2026-12-30/lich-su/354-sua-quyen-ve-cung-quat.md#thứ-tự). Tám icon nông sản của việc M đã xong, chỉ còn đồ rơi sáu bậc [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57).

## Xong khi

- [ ] Mỗi việc đạt tiêu chí trong tài liệu dẫn ở trên, có ảnh hoặc GIF để Claude kiểm.
- [ ] Ba loài quái nhận ra được ở cỡ trong game, tách khỏi nền tuyết và đá.
- [ ] Không tuyệt kỹ nào còn lớp mực; rồng, nhịp và phần đã đạt giữ nguyên.

## Tám icon nông sản

Đã đưa lên repo theo [quyết định của chủ dự án](../chu-du-an-quyet.md) và phát hành trong [`v0.1.7-assets`](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/releases/tag/v0.1.7-assets), thư mục `public/assets/items/`. Đưa vào game là việc của [game#141](https://github.com/giathanh/van-hon-van-dao/issues/141).

## Không được ghi đè

`30-map-san-4/`, `30-map-san-3/`, `30-map-mau-7/`, [các bản cần giữ](376-sua-cau-va-cua-hang.md#không-được-ghi-đè) và bộ đang dùng. Chưa duyệt thì không ship hình. [Phần còn lại của tuyệt kỹ 16](../../2026-12-30/lich-su/362-ve-nen-bai-san.md#claude-đã-kiểm-gì) vẫn chưa kiểm.
