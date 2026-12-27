# Xuất lại cỡ Linh Thỏ và sửa khung 3 Tinh La · 27/12/2026 lúc 16 giờ 35

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Hai việc nhỏ, độc lập, đều chỉ xử lý ảnh có sẵn, không vẽ mới. Tệp hình chỉ có trên máy.

## Claude đã kiểm Linh Thỏ bản 1

- **Hình gốc đạt.** `gen.png` của `linh-tho-1` đủ sáu dáng, không cụt, không dính nhau, cùng nét vẽ với Linh Hồ. Nền sáng và nền tối không thấy viền hồng. Ở cỡ chơi vẫn nhận ra từng dáng.
- **Bản xuất cho game chưa đạt.** Mốc đùi sau tới khóa vai giãn ra khi chạy và co lại khi thu mình, nên không dùng để căn cỡ được. Căn theo mốc đó làm dáng chạy nhỏ đi và dáng lấy đà to lên, đầu phình ra rồi nhỏ lại trong GIF chạy.

| So với dáng đứng | Chạy | Lấy đà |
|---|---|---|
| Cỡ thân ở `gen.png`, theo căn bậc hai diện tích hình | 99,2% | 97,6% |
| Cỡ thân ở bản game hiện tại | 91,5% | 103,5% |
| Cỡ đầu ở `gen.png` | 97% | 112% |
| Cỡ đầu ở bản game hiện tại | 89% | 119% |

Đầu đo từ ngọc trán, mắt và mũi, đánh dấu bằng mắt trên hình phóng 4 lần. [Ảnh so sánh](../../assets/imagegen/sheets/characters/ban-thu/do-co-linh-tho.png): hàng trên là bản hiện tại, hàng dưới là một tỉ lệ chung. Số đo và ảnh từ `do-co-linh-tho.py` cùng thư mục.

## Việc 1: `linh-tho-2` cho [#35](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/35)

1. Tạo thư mục mới cạnh `linh-tho-1`, dùng lại `gen.png`, `prompt.txt` và hai ảnh mẫu.
2. Trong `extract.py`, bỏ dòng nhân tỉ lệ riêng cho ba dáng đầu. Cả sáu dáng dùng chung `k = 50/339`.
3. Giữ khung 84×64, đường chân và nhịp GIF. Xuất lại đủ các tệp như bản 1, thay số đo đùi–vai bằng số đo diện tích.

Đạt khi:

- [ ] Sáu dáng cùng một tỉ lệ. Cỡ thân đứng, chạy, lấy đà lệch không quá 5% theo căn bậc hai diện tích ở bản game.
- [ ] Dáng đứng, lấy đà và gục chạm cùng đường chân. Không dáng nào chạm mép khung.
- [ ] Có `compare.png`, `50px.png`, sáu PNG tách nền, sáu `*-game.png` và ba GIF kèm bản chậm 1/4.

Điểm nhỏ giữ nguyên, Claude sẽ hỏi chủ dự án khi mời duyệt: chuông vàng trước ngực chỉ có ở dáng đứng; đầu dài khoảng 30% thân thay vì 25%; dáng gục nằm sấp hơn là nằm nghiêng; dây đỏ, tua và chuông theo Linh Hồ, issue không yêu cầu.

## Việc 2: `tinh-la-3` cho [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25)

Làm nguyên theo [bản giao 16 giờ 31](lich-su/50-claude-tinh-la-1631.md): vị trí lỗi, cách sửa và tiêu chí đều ở đó, chưa thay đổi. Đây là chiêu cuối trong 40.

## Khi xong

Giao Claude kiểm cả hai trong một bản. Không commit. Cả hai đạt thì Claude mời chủ dự án duyệt Linh Thỏ và 40 chiêu trong một lần.

## Đã kiểm và chưa kiểm

Claude xem từng dáng phóng to trên nền sáng, nền tối và đo lại độc lập. Chưa xem GIF chạy liên tục, chưa thử trong game.

## Giữ nguyên

- Không ghi đè `linh-tho-1`, bản thử chiêu cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse, `world-v3/` hay hình trong game.
- 39 chiêu đã đạt, các vết nhỏ, hai đề xuất issue game và mốc sao lưu ở [bản 16 giờ 31](lich-su/50-claude-tinh-la-1631.md#giữ-nguyên).
- Các việc chờ khác ở [bảng trạng thái](../README.md#việc-và-trạng-thái).
