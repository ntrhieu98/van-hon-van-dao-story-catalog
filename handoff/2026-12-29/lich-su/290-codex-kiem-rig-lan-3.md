# Kiểm rig lần 3 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) và [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [năm lỗi và tiêu chí bản 289](289-claude-rig-lan-3.md#tiêu-chí-hoàn-thành). [Thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/) · [So tay lần 2 trên, lần 3 dưới](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/so-tay.png) · [Thế nối 3](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/dung.png).

ImageGen một lượt với [Prompt C nguyên văn](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/C.txt), [ảnh 1](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/tay-ref.png) và [ảnh 2](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/../b6-rig-2/white/slash-2.png). [Ba mảnh mới](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/C.png). Trong thư mục thử, chạy `python3 rig.py` để dựng cả hai áo từ các mảnh đã cắt. `prepare.py` cắt C và chỉnh viền gối từ nguồn lần 2. `cut.py` là bản cũ cho A và B, không chạy lại. `compare.py` xuất ảnh đối chiếu. Bảng khớp và sheet như [lần 2](288-codex-kiem-rig-lan-2.md).

| Dạp Thiên 90 px | Tốc độ thật | Chậm ¼ | Chi tiết 7× |
|---|---|---|---|
| Đi, B5 và 29-4 đứng trước hai áo rig | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/walk1.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/walk4.gif) | [Khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/walk-7x.png) |
| Đi Kiếm | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/sword1.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/sword4.gif) | [Khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/sword-7x.png) |
| Chém | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/slash1.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/slash4.gif) | [Khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/slash-7x.png) |
| Đâm | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/thrust1.gif) | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/thrust4.gif) | [Khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/thrust-7x.png) |

## Đã kiểm và cần Claude xem lại

- [verify.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/verify.txt) đạt 84/84 PNG giống từng điểm ảnh qua hai lần dựng. Chân chạm y 427 và 534, chân trụ giữ tọa độ khung 1–4. Đi 800/3200 ms, đòn kèm nối 950/3800 ms. [Số đo đầu và viền mặt](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/measure.txt) cùng kết quả lần 2. Độ văng tà sau theo [check.txt](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-3/check.txt) giữ nguyên.
- Câu 4, 9, 12. Đã xem bảng cận cảnh cả bốn động tác. Khuỷu tròn, không thấy mẩu bạc thừa. Cửa tay rút theo độ co và bề rộng. Thấy bốn đốt ngón ở Thương 2, sát giáp vai trắng. RGB da nắm 234,4 / 172,8 / 140,5 và tay buông 234,7 / 173,0 / 140,9 theo mặt nạ trong prepare.py. Vũ khí thu LANCZOS trước khi xoay. Kiểm tiếp toàn lưỡi và cán trên hai nền 3×, đường viền tay ở 7×.
- Gối Áo vải đã dời viền xuống 8 px, giữ chiều cao dải khi co chân và rút gấu theo góc gối. Xem kỹ đi và đi Kiếm 5–7, viền hiện chéo và mép sau còn bị gấu che một phần khi gập mạnh. Cẳng chân 5 và cẳng tay 7 vẫn co như lần 2.
- Câu 1–3. Đã xem thế nối nâng 12 px, người đứng thẳng hơn. Chưa kiểm nhịp thở, nối sprite đứng thật, GIF phát liên tục hay trong game. Claude kiểm Studio cả hai tốc độ, nhất là câu 3, 4, 6–9 và 12. Đạt thì giao chủ dự án quyết định dùng rig. Nếu cùng lỗi đã sửa hụt ba lần thì giao chủ dự án theo vòng tự động.

Giữ [việc còn chờ và danh sách cấm ghi đè](289-claude-rig-lan-3.md#còn-chờ) cùng [bảng trạng thái](../../README.md#việc-và-trạng-thái). Ba áo, ba chiêu, ba hướng B5 và thế Đao vẫn chờ. Sáu món khác và hướng khác chờ quyết định rig. Giữ nguyên cả bản thử lần 3. Chưa duyệt, không thay bộ đang dùng hay ship hình.
