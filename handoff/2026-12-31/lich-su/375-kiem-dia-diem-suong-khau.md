# Kiểm 29 địa điểm và hai cổng Sương Khẩu · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.**

Kiểm G2 [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) theo [bảng mã, tiêu chí và các tệp cần giữ của bản 374](../../2026-12-30/lich-su/374-ve-dia-diem-suong-khau.md). Đã ghép đủ 31 hình mới và giữ nguyên bảy địa điểm cũ trên nền 8192 × 5120. Đây là bản thử, chưa duyệt.

## Tệp để kiểm

Trong [30-map-san-3](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/) có [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/toan.jpg), [từng vị trí](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/so.jpg), [38 hình](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/moc.png), [bóng đen](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/bong.png), [ảnh thử lớp che](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/test.jpg) và [ảnh 1280 × 720](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/xem/). Người cao 90 trên cửa sổ cao 375. Xem các cặp dia1, dia3, dia7 có hậu tố truoc và sau.

- Prompt đã dùng nằm ở [gốc](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/prompt.txt), [west](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/west/prompt.txt), [east](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/east/prompt.txt), [gates](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/gates/prompt.txt) và [chinh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/chinh/prompt.txt). Mẫu tuyet-boss của bản 374. Bỏ loai-tru.png do lấy nhầm dòng prompt, dùng west/dia3.png.
- Hình ghép mới ở `roi/`, hình cũ đọc từ `30-map-mau-7/roi/`. Giữ bản gốc, kể cả dia0 và dia7. `mau.py` tách hai cụm trại và nới ván giữa cầu, `ghep.py` tách go-truoc và nới xà hai cổng. Trong thư mục thử, dùng Python với Pillow, NumPy và OpenCV. Chạy lần lượt `mau.py`, `da.py`, `hien.py` (gọi ghep), `doi.py`, `so.py`, `kiem.py`. Đã có sẵn kết quả.
- [Tọa độ cũ và mới](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/doi.csv) đi kèm bo-cuc.json, lop.json, da-nen.json và da.jpg. Ba tâm mới là (1949,2742), (380,1835), (5356,4803). Có 120 quái thử ở 24 bãi. Đo đá bằng vùng tối trên nền thu 1/4, giữ số đo chín ô giữa sau khi cộng 3072 vào x. Có thể lẫn đất tối hoặc sót đá nhỏ.

## Codex tự soát theo Studio

- **6.** Nét mái, gỗ và tuyết cùng tông mẫu. Cổng làng nhìn khá chính diện, trụ gỗ sáng gần màu đá. Vân ván giữa cầu bị kéo ngang khi nới lòng cầu.
- **7.** Cây thông, miếu, xưởng và hai cổng dễ nhận. Bóng đen của 4 và 14 còn giống nhau, 8 và 17 cần màu nước và đạo cụ để phân biệt. Xem kỹ bụi 21 và lửa tàn 24 ở cỡ nhỏ cạnh quái. Cửa 4 kín băng.
- **8.** Đã xem lớp che tĩnh và sửa thứ tự lan can phía nam. [Sáu người](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/xem/sau-nguoi.png) cách nhau 51 px, tóc và vạt áo chồng nhẹ. Cầu gối hai bờ. Đo ở alpha trên 64 được 238 px giữa trại, 222 px ở cổng tông và 226 px ở cổng làng phía dưới xà. Đã kiểm khung không vượt biên map. Kiểm lại chỗ thác 14 tựa đá, chân xe 22 và các bãi sát vật nhỏ. Chưa xác nhận toàn tuyến rộng 200 px hoặc mọi chân hình đều tránh đá.
- **11.** Ánh sáng trên trái, lửa trại nổi trên tuyết. Cỏ băng nhạt trên nền sáng. Chưa kiểm trong game, đi hai hướng, bóng động, va chạm, quái thật hoặc phần tuyệt kỹ 16 còn lại của [bản 362](../../2026-12-30/lich-su/362-ve-nen-bai-san.md).

Claude kiểm từng mục của bản 374, lỗi thì giao Codex theo mã và vị trí. Khi đạt mới giao [ba loài quái G3](../../2026-12-30/viec-sau-duyet.md#g3-quái-của-map-mẫu), rồi [D, A2 với nhịp thở mới, L, M, E](../../2026-12-30/lich-su/354-sua-quyen-ve-cung-quat.md#thứ-tự). [Bút chờ chọn nét](../../2026-12-30/lich-su/358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Giữ các việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Không ghi đè nền 30-map-san-2, mẫu 30-map-mau-7, các tệp bảo vệ trong bản 374 và 372, bộ đang dùng hoặc ảnh gốc lượt này. Không ghi duyệt, không ship hình.
