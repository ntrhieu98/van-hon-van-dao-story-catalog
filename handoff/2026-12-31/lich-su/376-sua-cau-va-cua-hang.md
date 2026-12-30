# Sửa cầu gỗ và cửa hang Băng Tuyền · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude kiểm G2 [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) theo [tiêu chí của bản 374](../../2026-12-30/lich-su/374-ve-dia-diem-suong-khau.md): 29 trong 31 hình mới **đạt**, không vẽ lại. Còn Cầu gỗ hẹp (7) và Cửa hang Băng Tuyền (4).

## Việc cần làm

Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-map-san-4/`: chép script, json và `roi/` từ [30-map-san-3](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/toan.jpg) sang rồi sửa trên bản chép. Đường dẫn trong script phải trỏ đúng thư mục mới.

1. **`dia7`, cầu gỗ: lỗi ghép.** [Hình gốc](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/roi/dia7.png) bị kéo ngang quá rộng, nên trong [ảnh 1280×720](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/xem/dia7.jpg) ván thành vệt dài nhòe, hai chỗ gãy gần như mất, cầu giống một tấm sàn phẳng. Đừng kéo giãn. Vẽ lại cầu đúng bề rộng cần dùng (lòng cầu khoảng sáu người, trùng hai đầu đường), ván ngắn ghép so le hoặc có dầm giữa, thấy rõ hai chỗ khuyết ván ở mép, có dây lan can và cọc như bản hiện tại. Giữ lớp che lan can phía trước.
2. **`dia4`, cửa hang: đọc thành cổng dịch chuyển.** [Hiện tại](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/xem/dia4.jpg) là vòm đá xếp đều, đứng một mình, mặt băng phẳng nhẵn. Cần một vách núi rộng và nặng hơn, miệng hang méo tự nhiên, băng dày đổ thành khối lồi lõm và nhũ băng bịt kín, một vết nứt mảnh. Không viền đá kiểu kiến trúc, không ánh sáng bên trong. Cao khoảng 380, giữ vị trí (6772, 491), dời nhẹ nếu vách rộng hơn chạm đá nền.

Prompt như bản 374, ảnh 1 là `30-bai-san-2/fields/moc/tuyet-boss.png`. Ghi prompt vào `prompt.txt`.

## Xong khi

- [ ] Hai hình nền trong suốt, không chữ, cùng nét và hướng sáng với 29 hình kia.
- [ ] Cầu không có vân gỗ bị kéo ở 100%; nhìn ảnh 1280×720 nhận ra cầu ván cũ có chỗ gãy.
- [ ] Người chưa biết nhìn `dia4` thấy là hang trong vách núi bị băng bịt, không phải cổng.
- [ ] Ghép lại cả map, có `toan.jpg`, `xem/dia4.jpg`, `xem/dia7.jpg`, cặp `dia7-truoc` và `dia7-sau`, cùng json đã cập nhật.

## Claude đã kiểm gì

- Đã xem toàn cảnh thu 1/4, bảng 38 vị trí, hình rời, bóng đen, ảnh thử lớp che và ảnh 1280×720 của nhiều điểm. Đường và hai cổng thấy thông, không hình nào đứng trên sông. Bụi 21 và lửa tàn 24 nhỏ, người đứng đúng chỗ thì che hết; chấp nhận vì đúng cỡ đã giao.
- Cổng làng nhìn chính diện và trụ gỗ hơi xám: chấp nhận, đường qua cổng chạy bắc nam và gần thì thấy vân gỗ.
- **Chưa kiểm:** chạy trong game, bóng và chân trụ khi đi, va chạm, toàn tuyến rộng 200 px (chỉ xem bằng mắt), [phần còn lại của tuyệt kỹ 16](../../2026-12-30/lich-su/362-ve-nen-bai-san.md#claude-đã-kiểm-gì).

## Sau lượt này

Claude kiểm đạt thì giao [ba loài quái G3](../../2026-12-30/viec-sau-duyet.md#g3-quái-của-map-mẫu), rồi [D, A2 với nhịp thở mới, L, M, E](../../2026-12-30/lich-su/354-sua-quyen-ve-cung-quat.md#thứ-tự). [Bút chờ chủ dự án chọn nét](../../2026-12-30/lich-su/358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn).

## Không được ghi đè

`30-map-san-3/`, `30-map-san-2/`, `30-map-mau-7/`, [danh sách của bản 372](../../2026-12-30/lich-su/372-ve-nen-25-o.md#không-được-ghi-đè) và bộ đang dùng. Không ghi duyệt, không ship hình.
