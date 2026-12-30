# Kiểm bản sửa V4 lần 2 · 31/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.** Câu về Thanh Y vẫn chờ, đã chuyển sang [bản 384](384-sua-v4-lan-3.md#chờ-chủ-dự-án-quyết).

## Cần quyết về Lạc Thanh Y

Sau ba lần vẽ, [bản tốt nhất](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-5/lac-thanh-y/idle.png) khoảng 3,77 đầu. Lần đầu khoảng 3,99, lần hai 2,54. Trên ảnh cuối, đỉnh sọ y≈188, cằm ≈527, đế giày ≈1467. Sai số ước khoảng 0,1 đầu. Giới hạn hiện tại là 3,3–3,7. Xem [bảng so năm người](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-5/so.png) trước khi quyết.

Chỉ cần trả lời một câu “Cho Claude kiểm tiếp với Thanh Y 3,77 đầu” hoặc “Giữ trần 3,7 và tách đầu Thanh Y để căn lại”. Đây là quyết định về tỉ lệ, chưa phải duyệt phát hành. Nếu chọn cách thứ hai, Codex tách đầu và tóc sau, ghép lại với thân liền theo mẫu nữ mặc định trước khi chuyển Claude. Vòng tự động dừng ở đây theo quy tắc ba lần.

## Phần Claude kiểm sau quyết định

Mở [trang xem bản thử trong workspace](../../../assets/imagegen/hieu-ung/ban-thu/studio-31-3.html). Kiểm phần thay đổi theo [bảng lỗi và điều kiện của bản 382](382-sua-v4-lan-2.md) và [12 câu Studio](../../../AGENTS.md#studio-game-review-đồ-họa). Ghi hướng, khung và lỗi còn lại. Cùng một lỗi sửa ba lần chưa được thì giao chủ dự án quyết. Chưa duyệt, chưa ship.

## A2 và Đao

[#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) và [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62). [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-3/ghep.py) xuất các thư mục cùng cấp `b7-{thuong,truong,cung,quat,but,quyen,dao-tho}-3/`. Xem `khung.csv`, `so-{1,4}.gif` và từng vòng thở, chạy, đòn ở hai hướng trên nền map. Đao chỉ có vòng thở.

- Biên độ đầu theo bảng là 10 px ở sáu hệ, 8 px ở Đao. Khung 2 về 0 của sáu hệ chênh 1 px. Kiểm độ đổi cỡ thân, bước chân và góc tay khi nối vòng.
- Thương giữ gốc trái, rộng 820 px. Khung 12 tới x≈755, thấy tua, chỉnh góc theo hai nắm và đưa ngón lên trên. So cả tay trước khung 13 và khi chạy.
- Cung dùng dây 4 px, thêm lõi thân tên 5 px. So đuôi tên và má khung 10–11. Kiểm cằm và trán Quạt 3, 7, 10. Bút chỉnh góc để đầu bút che phần cuối tua ở [4, 7, 11](../../../assets/imagegen/sheets/characters/ban-thu/b7-a2-3/tua.png). Đao dùng lại thân, lớp che tóc và cỡ vũ khí của dáng vác đã duyệt.
- Quyền dùng [sheet thứ hai](../../../assets/imagegen/sheets/characters/ban-thu/b7-quyen-3/ve2/source.png) và [prompt](../../../assets/imagegen/sheets/characters/ban-thu/b7-quyen-3/ve2/prompt.txt). [Lần đầu](../../../assets/imagegen/sheets/characters/ban-thu/b7-quyen-3/ve/prompt.txt) thừa tay, bỏ. Kiểm 7–9 vì tay gần đã ra trước nhưng khuỷu còn khá thẳng, cổ tay ít đổi. So tay 13 với nửa tầm 12.

## Tuyệt kỹ Bút và cột rơi đồ

- [Bút 19](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-19/but/dong.py) · [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110). Núi lên trước, cổng trên có sống núi, dưới có bụi và khe nứt. Cổng hạ trước núi, hai đầu xích rơi về chân boss rồi mới tan, người về thẳng thế thủ. Đếm được tám cổng ở [đỉnh dọc](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-19/but/dinh-doc.png). So ngang và dọc khung 13–17, 37–43, nhất là chỗ xích chồng nhau dưới đất. GIF gộp khung giống nhau, nên đối chiếu thời gian trong khung.csv. Đã kiểm thời lượng 2,6 giây và 10,4 giây ở cả hai hướng. Đây là lần sửa thứ hai lỗi cổng và xích.
- [Cột trên nền tối](../../../assets/imagegen/hieu-ung/ban-thu/31-trung-don-3/nen-toi.png) · [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58). Trừ 18 rồi giãn alpha, giảm dần ở ¼ đầu cột. So lại viền ở khung 1 và 2.

## Ba làng

[Script và bản thử](../../../assets/imagegen/hieu-ung/ban-thu/30-lang-net-4/) · [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56). Từng làng có `scene/route.json` ghi đường, đa giác và đường chân riêng, `scene/dao.webp`, `kiem/route.jpg`, `kiem/di.mp4` và ảnh từng mốc. Ba map giữ nguyên từng byte. Clip dựng ở 12 hình/giây với người khoảng 90 px, 10 mốc Kinh, 11 Nham và 10 Sơn. Có dời mốc và đổi lộ trình theo tranh mới. Kiểm tên mốc còn khớp vị trí, nhất là hai vọng gác và Tịnh xá Nham. Lớp che được khoanh thủ công trên ảnh thu nhỏ, mép đèn và lan can chỉ xấp xỉ. Chưa xác nhận được hết các đoạn sát nhà, mép nước, chân cầu và đình. Cần xem liên tục cả ba clip.

## Bốn vai chính và nữ mặc định

[#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55). [Bảng so](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-5/so.png) có nền sáng, tối, bóng đen, hàng mặt che tóc phóng từ 90 px và hàng cũ → mới. Giữ nguyên Liệt bản 3. Tần Mặc khoảng 3,61 đầu, dây cung mảnh. Chiêu Nguyệt khoảng 3,63 đầu, nốt ruồi rõ khi phóng. Thanh Y đã đổi mắt và cổ tay. Khi che tóc ở 90 px, nét mắt và miệng hai nữ còn khó phân biệt với nữ mặc định. Cần Claude kiểm độc lập câu 2, 6, 7, 12. Prompt đã dùng cho [Mặc](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-5/tan-mac/prompt.txt), [Thanh Y](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-5/lac-thanh-y/prompt.txt), [Chiêu Nguyệt](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-5/tieu-chieu-nguyet/prompt.txt).

[Nữ mặc định 8](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-8/so.png) dùng một đầu và tóc sau riêng. Xem `idle.png` đã ghép, khoảng 3,6 đầu, thay vì ảnh nguồn. Có ba khung thở, sáu chạy, hai hướng và hai tốc độ. Kiểm chênh độ dài váy, giày và nhịp đổi tay giữa hai nửa vòng chạy. Prompt [mẫu](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-8/prompt.txt), [tách lớp](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-8/manh/prompt.txt), [chạy nửa đầu](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-8/chay/prompt.txt), [nửa sau](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-8/chay2/prompt.txt). Chưa làm tám hệ.

## Giữ nguyên và chờ kiểm

Codex đã xem ảnh ghép, các khung chọn và kiểm tệp. Chưa xem liên tục mọi chuyển động ở cả hai tốc độ, chưa đo độ lệch thân 3%, chưa kiểm trong game. Giữ [các việc kiểm tồn](382-sua-v4-lan-2.md#claude-chưa-kiểm). Các phần [đã đạt](382-sua-v4-lan-2.md#kết-quả), 24 icon và Thương bỏ mực chờ gộp duyệt một lần sau Studio. [Rồng, áo và cánh, 29 chiêu, các mã khác và nữ tám hệ](382-sua-v4-lan-2.md#xong-thì) vẫn chờ điều kiện cũ.

Không ghi đè các thư mục dẫn ở trên, [danh sách bảo vệ](382-sua-v4-lan-2.md#không-được-ghi-đè), bộ đã duyệt hoặc bộ đang dùng. Chưa sửa catalog, chưa ghi duyệt, không commit hay ship hình.
