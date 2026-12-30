# Vẽ tiếp 28 ô nền Sương Khẩu, đổi ảnh mẫu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Ô 2-0 **đã đạt**, không vẽ lại nữa. Claude đã kiểm [bản 365](365-kiem-mep-2-0.md): tuyết và cụm đá của v3 đạt, chỉ đất bị sai. Đất đó nay được thay bằng script, xem [mép phải](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/2-0-phai.png), so với [v3](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/2-0-phai-v3.png).

**Nguyên nhân:** lỗi nằm ở cả ô, không riêng dải ghép, nên không thử vá dải ghép. `mau.png` là sân làng, không có đất rừng, chỉ có đá lát hình thoi. ImageGen lấy đúng kiểu đá đó. Từ nay **không dùng `mau.png`** cho các ô nền.

## Việc cần làm, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Phiên chính tự làm trong `assets/imagegen/hieu-ung/ban-thu/30-map-san-2/`, bằng [`nen-map.py`](../nen-map.py). Còn 28 ô, theo thứ tự:

- `2-2 1-1 1-0 1-2 0-1 0-0 0-2`
- `6-1 6-0 6-2 7-1 7-0 7-2`
- `4-3 5-3 2-3 1-3 0-3 6-3 7-3`
- `3-4 4-4 5-4 2-4 1-4 0-4 6-4 7-4`

Mỗi ô:

1. `python3 handoff/2026-12-30/nen-map.py cat X Y` ra `oX-Y.png`.
2. ImageGen vẽ `netX-Y.png` từ `oX-Y.png` và ảnh mẫu ở bảng dưới. Dùng [prompt của bản 364](364-sua-nen-bai-san.md#prompt-vẽ-nét-thay-prompt-2-của-bản-362), tự điền `[EDGES]` và `[PATCHES]`, đổi câu cuối đoạn đầu thành:

   ```text
   Image 2 = a finished tile of the same map: copy its bare ground, trail surface, snow and rocks exactly in texture, scale and sharpness. Do not copy its layout. Never paint regular diamond paving.
   ```

3. `python3 handoff/2026-12-30/nen-map.py noi X Y`, rồi mở `mep/X-Y-*.png` ở 100% và `toan.jpg`.
4. Tuyết, đá, đường và băng đã liền mà **đất** còn khác kiểu hoặc khác màu: đừng vẽ lại, [thay đất bằng script](#thay-đất-bằng-script).
5. Tuyết, đá, đường hoặc băng còn bị cắt: vẽ lại từ `oX-Y.png`, không vẽ chồng lên bản vừa ra. Vẽ lại hai lần vẫn còn thì dừng, giao Claude kèm ảnh mép.

| Ô | Ảnh mẫu, trong `30-map-mau-7/nen/` |
|---|---|
| Hàng 0 | `3-0.png`; ô có đường dài thì `4-0.png` |
| Hàng 1, có sông | `3-1.png` |
| Hàng 2 và 3 | `3-2.png` |
| Hàng 4 | `3-2.png`, thêm vào prompt: `Keep the warm ivory light of image 1.` |

Các [chỗ dễ lỗi của từng ô](364-sua-nen-bai-san.md#chỗ-cần-để-ý-ở-các-ô-sau) vẫn áp dụng.

### Thay đất bằng script

Tạo `datX-Y.txt` cạnh `netX-Y.png`, rồi chạy lại `noi X Y`. Script ghép đất từ ba mảnh đã duyệt cùng vùng, giữ nguyên tuyết và đường. Mẫu là [`dat2-0.txt`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/dat2-0.txt). Tọa độ tính theo `oX-Y.png`, 1280×1280.

| Dòng | Nghĩa |
|---|---|
| `dat 560 620 bac` | Thay cả mảng đất chứa điểm này. `bac` là đất xanh lam phía bắc sông, `giua` là đất xanh rêu phía nam sông |
| `giu 236 653 61 45` | Giữ hình bầu dục này: tâm rồi hai bán kính |

- Mỗi mảng đất bị tuyết ngăn cách cần một dòng `dat`.
- **Mọi tảng đá hay bụi cỏ đứng trên đất, hoặc chạm vào mảng đất, phải có dòng `giu`.** Thiếu thì chỉ còn chỏm tuyết. Ô có sông: kiểm kỹ hàng đá bờ.
- Đổi điểm hoặc vùng thì chỉ cần chạy lại `noi`. Đất đã ghép nằm trong `dat/`; xóa tệp của ô đó nếu muốn ghép lại.

### Xong khi

- [ ] Mọi mục trong [danh sách của bản 362](362-ve-nen-bai-san.md#xong-khi), gồm đủ 40 tệp và ba ảnh 1280×720 có người cao 24%.
- [ ] Đất trong mỗi ô cùng kiểu đá vụn và lá thông với mảnh đã duyệt cùng vùng. Không còn đá lát hình thoi đều ở đất.
- [ ] Không có chỏm tuyết trơ, đá mất chân hay đá bị cắt cụt ở ô có `datX-Y.txt`.
- [ ] `prompt.txt` ghi prompt, ảnh mẫu và `[PATCHES]` của từng ô.

Chưa hết 28 ô thì giao phần đã xong và ghi rõ còn ô nào. Còn sức thì làm tiếp [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại), rồi [các việc D, A2 với nhịp thở mới, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự).

## Claude đã kiểm gì

- 2-0: mép phải, mép dưới, gần cả ô ở 100%, và toàn cảnh. Không còn nhận ra ranh giới với 3-0.
- Thay đất `giua`: chỉ thử trên ô 3-2 đã duyệt, ghi ra ngoài repo. Màu và nét khớp, đá giữ được khi có `giu`. Chưa thử trên ô vẽ mới.
- `nen-map.py thu` đạt. Chín mảnh trong `30-map-mau-7/nen/` không đổi byte nào.
- **Chấp nhận:** mặt đường ở nửa trên của 2-0 còn hơi đều hơn đường của mảnh gốc, nhưng chuyển dần, không thành vạch.
- **Chưa kiểm:** ảnh mẫu mới với ImageGen, họa tiết đất có lặp giữa các ô cạnh nhau không, bãi quái ở các ô chưa vẽ, ảnh có người cao 24%, che khuất, tiếp đất, chạy trong game, [phần còn lại của tuyệt kỹ 16](362-ve-nen-bai-san.md#claude-đã-kiểm-gì).

## Không được ghi đè

`net2-0.png`, `dat2-0.txt`, `net2-1.png`, `net3-3.png`, các bản `-v1`, `-v2`, `-v3`, tranh tổng, và [các bộ đã khóa](362-ve-nen-bai-san.md#không-được-ghi-đè), nhất là `30-map-mau-7/`. Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. [Bút vẫn chờ chủ dự án chọn nét](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Các việc khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
