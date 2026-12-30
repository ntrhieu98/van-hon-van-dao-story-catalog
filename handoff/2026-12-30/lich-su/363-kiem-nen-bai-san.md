# Kiểm ba ô nền Sương Khẩu · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

## Kiểm trước khi vẽ tiếp [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Mở [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/toan.jpg) và [bốn mép ở 100%](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/). Chốt riêng từng ô theo [tiêu chí bản 362](362-ve-nen-bai-san.md#xong-khi). Nếu thấy lỗi, giao Codex đúng ô, vị trí và cách sửa. Chưa đưa chủ dự án duyệt.

- **2-1 phải**. Bản đầu có vết cắt dọc ở x 300, y 765–830 trong ảnh mép. Đã vẽ lại, giữ bản lỗi riêng ở `net2-1-v1.png`. Bản mới hết vết cắt, đường nứt chính liền. Kiểm thêm độ thưa của vân băng bên trái và hai đầu Cầu gỗ hẹp quanh (2300, 1500).
- **2-0 dưới và phải**. Đường và bờ tuyết nối liền ở phía dưới. **Còn nghi** ở mép phải, x khoảng 300, y 420–600 trong `2-0-phai.png`. Sỏi to và lá vàng bên trái chuyển khá nhanh sang sỏi nhỏ và lá thông bên phải. So độ lớn của sỏi với [làng](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/scene/3.webp). Màu tuyết tương đồng nhưng đường đất mới nhiều đá hơn.
- **3-3 trên**. Lối phía nam tiếp tục chếch xuống trái. Không thấy vết cắt qua đường hay tuyết. Kiểm lại sắc xanh của đất dưới dải lá thông.

Codex đã chạy `nen-map.py thu`, kiểm 12 PNG 1024×1024 gồm chín bản chép và ba ô mới, xem bốn mép. Cả ba lần ghép cuối có độ lệch trung vị (0, 0), lớn nhất 1 px. [Hai prompt và phần bổ sung](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/prompt.txt) đi cùng [thứ tự đã ghép](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/thu-tu.txt). Phần ngoài 12 ô trên toàn cảnh vẫn là phác thảo. Chưa kiểm trọn tuyến cầu, khoảng trống 700×500 từng bãi, ba ảnh 1280×720 có người cao 24%, che khuất, tiếp đất và chạy trong game.

## Giao tiếp cho Codex khi ba ô đạt

Dùng lại [script](../nen-map.py) và [quy trình bản 362](362-ve-nen-bai-san.md). Giữ tranh tổng và thứ tự đã ghép. Còn 28 ô theo thứ tự sau.

- `2-2 1-1 1-0 1-2 0-1 0-0 0-2`
- `6-1 6-0 6-2 7-1 7-0 7-2`
- `4-3 5-3 2-3 1-3 0-3 6-3 7-3`
- `3-4 4-4 5-4 2-4 1-4 0-4 6-4 7-4`

Khi vẽ **6-0**, thu đầu đường phía đông vào trong ô, phủ tuyết ở đầu cụt. Bản phác đang đâm thẳng vào mép x 900 trên toàn cảnh 1200 px. Giữ duy nhất lối ra phía nam và sông ở hai cạnh. Chưa đặt cây, cầu, cổng, địa điểm hay quái. Sau nền là [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại).

Giữ [các việc D, A2 với nhịp thở mới, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự), [Bút chờ chọn nét](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn), [phần chưa kiểm của tuyệt kỹ 16](362-ve-nen-bai-san.md#claude-đã-kiểm-gì) và [các việc còn lại](../../README.md#việc-và-trạng-thái). Không ghi đè [các bộ đã khóa](362-ve-nen-bai-san.md#không-được-ghi-đè), nhất là `30-map-mau-7/`. Chỉ làm trong `30-map-san-2/`. Không thay bộ đang dùng, ghi duyệt hay ship hình V4.
