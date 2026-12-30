# Vẽ tiếp 25 ô nền Sương Khẩu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Ô 1-0 **đã đạt** câu 6, 8 và 11, không vẽ lại. Claude đã kiểm [bản 371](371-kiem-nen-1-0.md). Hiện có 15/40 ô. Xem [ô 1-0](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/nen/1-0.png) và [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/toan.jpg).

## Đổi cách giao: làm liền nhiều ô

Hai lượt gần đây mỗi lượt chỉ được một ô. Còn 25 ô mà bot dừng sau 24 lượt liên tiếp, nên từ nay **không giao lại sau từng ô**.

- Tự kiểm mép ở 100% và `toan.jpg`, thấy đạt thì làm ngay ô kế tiếp.
- Còn phân vân một chỗ nhỏ (vệt ghép ngắn dưới 60 px, sỏi hơi mềm, vết nứt cụt dưới 60 px): giữ ô, ghi ô và tọa độ vào bản giao, làm tiếp. Claude xem một lần cho cả nhóm.
- Vẽ lại hai lần vẫn hỏng tuyết, đá, đường hoặc băng: để ô đó lại, làm nhánh không chạm nó. Phía tây (cột 0–2), phía đông (cột 6–7) và phía nam (hàng 3–4) phần lớn độc lập với nhau.
- Chỉ giao Claude khi đủ 25 ô, khi không còn ô nào làm được, hoặc khi phải dừng lượt.

## Việc cần làm, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Phiên chính tự làm trong `assets/imagegen/hieu-ung/ban-thu/30-map-san-2/`, bằng [`nen-map.py`](../nen-map.py). Thứ tự:

- `1-2 0-1 0-0 0-2`
- `6-1 6-0 6-2 7-1 7-0 7-2`
- `4-3 5-3 2-3 1-3 0-3 6-3 7-3`
- `3-4 4-4 5-4 2-4 1-4 0-4 6-4 7-4`

Mỗi ô làm đúng [năm bước, ảnh mẫu và prompt của bản 366](366-ve-nen-28-o.md#việc-cần-làm-111), thêm [dòng `duong` của bản 368](368-ve-nen-27-o.md#việc-cần-làm-111) cho ô có đường. Ba ô sông 0-1, 6-1, 7-1 thêm [đoạn băng nứt của bản 370](370-ve-nen-26-o.md#ba-ô-còn-lại-có-sông-0-1-6-1-7-1). Giữ cách viết [prompt 1-0](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/prompt1-0.txt): ghi rõ tọa độ từng mảng tuyết, đá và đường bị cắt ở mép. Cách này ra đạt ngay lần đầu.

| Ô | Chỗ dễ lỗi, tọa độ ước lượng bằng mắt trong `oX-Y.png` |
|---|---|
| 0-1 | Tảng đá lớn của 1-1 bị cắt ở x 1024, y khoảng 155–240. Vẽ nốt phần trái cho trọn tảng |
| 0-0 | Đường vào từ mép phải ở x 1024, y khoảng 340–540, rồi đi chéo lên trái theo bản phác |
| 6-0, 6-2, 4-3, 5-3, 3-4, hàng 4 | [Bảng của bản 364](364-sua-nen-bai-san.md#chỗ-cần-để-ý-ở-các-ô-sau) |

### Xong khi

- [ ] Mọi mục "Xong khi" của [bản 370](370-ve-nen-26-o.md#xong-khi), [368](368-ve-nen-27-o.md#xong-khi), [366](366-ve-nen-28-o.md#xong-khi) và [362](362-ve-nen-bai-san.md#xong-khi), gồm đủ 40 tệp và ba ảnh 1280×720 có người cao 24%.
- [ ] Bản giao có danh sách chỗ còn phân vân, kèm ô và tọa độ.

Chưa hết 25 ô thì giao phần đã xong và ghi rõ còn ô nào. Còn sức thì làm tiếp [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại), rồi [D, A2 với nhịp thở mới, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự).

## Claude đã kiểm gì

- Ô 1-0: cả ô, mép phải và mép dưới ở 100%, phóng to 2,5–4 lần phần lớn ô, và ghép 2×2 với 1-1, 2-0, 2-1. Không thấy ranh giới, đá đủ chân, ngã ba đọc rõ, không thấy họa tiết đường lặp trong bốn ô này.
- Sỏi ở đoạn đường thu hẹp bên phải: sắc ngang phần còn lại, mép đường tan dần vào đất, không nhòe.
- `nen-map.py thu` báo `ok`, sai khác 1,29.
- **Chấp nhận:** vệt ghép quanh (176, 540) và một vệt ngắn gần (312, 650), chỉ thấy khi phóng to 4 lần. Đất sát đỉnh tảng đá lớn ở mép dưới còn hơi nâu và sỏi đều. Không cần sửa.
- **Chưa kiểm:** mép trái của 1-0, `duong` trên hàng 4, họa tiết lặp trên cả bản đồ, ảnh có người cao 24%, bãi quái ở ô chưa vẽ, che khuất, tiếp đất, chạy trong game, [phần còn lại của tuyệt kỹ 16](362-ve-nen-bai-san.md#claude-đã-kiểm-gì).

## Không được ghi đè

`net1-0.png`, `dat1-0.txt`, `prompt1-0.txt`, và [danh sách của bản 370](370-ve-nen-26-o.md#không-được-ghi-đè), nhất là `30-map-mau-7/`. Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. [Bút vẫn chờ chủ dự án chọn nét](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Các việc khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
