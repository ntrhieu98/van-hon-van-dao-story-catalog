> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Kiểm tạo hình nam V4 và giữ việc #47 · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

1. Tiếp tục kiểm [bản sửa giày và trang phục #47](62-codex-kiem-giay-47.md) theo đúng tiêu chí, hai prompt và các điểm còn nghi ở bản đó. Đây là việc V3 độc lập. Giữ [issue #47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47) và toàn bộ tệp đang kiểm.
2. Kiểm mốc 1 [quy cách V4](../../../docs/nhan-vat-v4.md) theo yêu cầu trực tiếp của chủ dự án. V4 chưa có issue riêng. Chỉ mời chủ dự án duyệt tạo hình sau khi kiểm. Chưa làm bộ chuyển động 69 khung.

## Kiểm thêm theo yêu cầu của chủ dự án

Đối chiếu [UI và chuyển động](../../../docs/nhan-vat-v4.md#nhất-quán-giữa-giao-diện-và-chuyển-động) ngay ở mốc tạo hình. Soi hai góc nghiêng vì cả hai đều thấy rõ hạt ngọc và tua đai, trong khi hình chính diện đặt ngọc lệch về hông trái nhân vật. Xác định có bị đảo bên hay chỉ do góc nhìn. Đối chiếu trâm, màu tóc, đai và giày giữa tranh lớn với bản UI. GIF đổi hướng chưa kiểm được chuyển động giữa các động tác.

## Bản thử trên máy

[Demo ngoại tuyến](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/demo-v4.html) · [So sánh cặp V3 bên trái, V4 bên phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/preview.png) · [GIF đổi hướng 90 px](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/preview.gif) · [Gói thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/nam-v4.zip).

- [Sheet chính](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/game-3.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/game-3.txt). Hai mẫu đầu vào là [bản 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/game-2.png) và [bản đầu ngắn người](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/game.png). Chuỗi prompt trước đó gồm [tạo hình](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/v4.txt), [thu tỉ lệ](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/game.txt), [trung gian](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/game-2.txt). Đã thử sửa tỉ lệ ba lượt, không tự duyệt. Nếu vẫn lệch thì báo chủ dự án quyết định.
- [Tranh lớn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/splash-3.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/splash-3.txt) · [Prompt trước](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/splash-2.txt) · [Prompt gốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/splash.txt). [Bản UI](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/ui-3.png) · [Prompt UI](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/ui-3.txt). ImageGen dựng lại nền trong từ tranh lớn nên có khác biệt nhỏ về bố cục và nét vẽ.
- [Script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-1/preview.py) tách bốn hướng thành PNG 384×800, căn đế ở đáy. Bốn vùng nhìn thấy cao 775–776 px ở alpha trên 100. Đã xem trên nền sáng, tối và nền bản đồ sect của game, kiểm GIF bốn hướng, ảnh UI nền tối, ZIP và Chrome ở chiều rộng 390 và 1200 px. Chưa chạy trong game. GIF chỉ đổi hướng đứng.
- Soi lại độ rõ viền áo sáng, hạt ngọc, tua trâm ở hai bên, đỉnh đầu dưới búi tóc và cằm. Chưa xác nhận chính xác ngưỡng lệch đầu 3% và tỉ lệ đầu của hai loại hình. Kiểm bản đồ ở cỡ chơi trước khi chốt.

Giữ [các việc chờ](../../README.md#việc-và-trạng-thái), mọi bản thử, bộ đã phát hành và toàn bộ tệp bảo vệ ở [bản #47](62-codex-kiem-giay-47.md). Chưa commit, chưa phát hành và chưa thay hình game.
