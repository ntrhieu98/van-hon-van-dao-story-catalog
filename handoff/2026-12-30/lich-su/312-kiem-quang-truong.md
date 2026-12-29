# Kiểm quảng trường Sương Khẩu, sáu chiêu và hai hồn thú · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm theo [yêu cầu 311](311-sua-du-canh-rong.md) và [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa). Các ảnh thử nằm trong workspace, chưa duyệt.

## Du cảnh

[#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) · [Chạy thử](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/index.html) · [ZIP](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/du-canh.zip) · [Clip](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/du-canh.mp4)

- Script 311 báo OK trên bản sao. Đã đối chiếu và giữ phần chỉnh thêm của lượt trước trong `aura.js`, `slash.js`. Chrome không báo lỗi trang hoặc tải tệp trong lần kiểm cuối. ZIP kiểm toàn vẹn, clip 298 khung 25 fps giải mã hết.
- Câu 7, 8, 12. Chạy tăng tốc bằng `village.go` và `tick` đến đủ 11 mốc ở cả hai cỡ. Ảnh dừng thấy mặt và kiếm, không che kín NPC. Xem [18,6%](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/test/) và [24%](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/test24/), `moc-0…10` theo thứ tự trong village.js. Bốn ảnh dao, lo, nha, cau chụp ở nút đường gần nhất (940,500), (564,620), (652,588), (828,708). Ảnh điện thoại [nhỏ](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/mobile.jpg) và [lớn](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/mobile-24.jpg).
- Câu 3, 10, 11. [Sáu chiêu](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/six.jpg) và [cỡ lớn](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/six24.jpg) cạnh đào, phải rồi trái, mỗi hướng 11%, 31%, 46%, 68%. Không thấy cạnh cắt thẳng trong 96 ảnh. Kiểm lại khi chạy thật và ¼×, nhất là Phong Hồi và trăng. Xuyên Vân vẫn thiếu giương cung, chờ duyệt B7 theo #62.

## Nền

[#105](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/105) · 1366×768 ở 18,6% [trước](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/net/truoc.jpg) / [sau](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/hud.jpg) và 24% [trước](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/net/truoc24.jpg) / [sau](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/hud-24.jpg).

[Thư mục net](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/net/) có crop, ref, [prompt nguyên văn](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/net/prompt.txt), raw.png ImageGen 1663×945, ghep.cjs. Ghép duy nhất vùng (560,300)–(1120,618), mềm 24 px gốc, xuất nền và lớp đào 4992×2835. Các lớp nhà dùng chung nền mới. Câu 8, 12, đo tương quan 8 ô 52×52 ở bia, nhà, gốc đào, đèn và đường, lệch tối đa 1 px gốc. Ảnh tĩnh không thấy đường nối rõ. Kiểm khi đi qua bốn mép, nhất là chỗ chuyển độ nét và giàn phơi bên trái bị mất đồ treo. Chưa vẽ tám mảng khác.

## Hồn thú

[#104](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/104) · [So trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-3/so.png) · [Tiêu chí từng kẽ](309-sua-chieu-va-hac.md#việc-2-khử-quầng-104).

Mỗi cặp trái cũ phải mới, nền tối rồi sáng, nguyên cỡ và 200 px. Đã dùng mặt nạ đa giác mềm 1 px cho hạc và công thức alpha riêng cho hồ ly trong clean.py. So nhị phân 10 tệp khác giống hệt. Câu 7, 12, quầng lớn đã sạch, tua và chân còn rõ. Claude soi lại ngọn lông mảnh và hai kẽ dưới ở 100%.

## Còn chờ

Chưa kiểm trong game thật, FPS, ban đêm, thay áo, xem clip ở hai tốc độ hoặc duyệt hình. Giữ nguyên [danh sách cấm ghi đè](311-sua-du-canh-rong.md#không-được-ghi-đè), không ship hình. Nếu đạt, gom [các lựa chọn trong bản 311](311-sua-du-canh-rong.md#xong-thì) để mời chủ dự án một lần. Nếu chưa đạt, ghi hướng, khung và lỗi cụ thể theo vòng tự động. Giữ các việc chờ kiểm chung và phụ thuộc khác ở [bảng việc](../../README.md#việc-và-trạng-thái).
