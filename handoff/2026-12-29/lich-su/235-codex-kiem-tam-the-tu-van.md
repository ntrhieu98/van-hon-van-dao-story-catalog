# Kiểm tám thế Tử Vân Bào B6 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) theo [tiêu chí bản 234](234-claude-sua-tu-van-bao.md#tiêu-chí-hoàn-thành). Nếu đạt, giao Codex làm bảy món trên Áo vải. Nếu còn lỗi, chỉ rõ thế và tọa độ trên khung 900 × 1120.

## Bản thử

[So với Bạch Vân Bào ở hàng trên](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/compare.png) · [Cận tay trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/hands.png) · [90 px trên cát và đá](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/map-90.png). Từ trái sang phải là Kiếm, Thương, Bút, tay không, Đao, Trượng, Cung, Quạt.

[Ảnh nguồn Cung và Quạt](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/arms-gen.png) · [Prompt ImageGen đã dùng](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/prompt.txt) · [Ba mẫu theo thứ tự trong prompt](234-claude-sua-tu-van-bao.md#việc-2--bốn-món-còn-lại-trên-tử-vân-bào). Bốn tay cũ và áo giữ ảnh nguồn [bản trước](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29/). Trong thư mục thử chạy [python3 build.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/build.py) rồi [python3 check.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/check.py).

## Codex đã kiểm sơ bộ ở góc ¾

- Câu 2, 4. [Bút 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/but-7x.png) có viền cong dưới ngón út, đã bỏ mẩu nâu trên ngón trỏ và lót tối chỗ khe sáng cạnh hộ uyển. [Kiếm 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/kiem-7x.png) và Đao dùng chung tay, [Thương](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/thuong-7x.png) và Trượng dùng chung tay. Cán đi qua lòng tay. Cung có mu tay ở trên, ngón ôm xuống, dây sau tay áo. Quạt có ngón cái trên ngón trỏ. Nhờ soi thêm chỗ ngón út Quạt sát cán và chỗ lót tối của Bút.
- Câu 6, 9, 12. Cả tám thế dùng [một thân](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/base.png), [đai 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-2/base-7x.png) có viền trái liền. Biến đổi tay ở cỡ 3× rồi thu Lanczos. Không thấy chấm hồng quanh tay Kiếm. Cả tám lớp tay không còn pixel có R và B cao hơn G lần lượt trên 45 và 35 với alpha trên 25. Script đối chiếu RGBA lớp vũ khí ngoài vùng tay trùng bản Bạch Vân Bào, giữ nguyên góc Kiếm 31,9° và Đao 30,8°.
- Câu 7, 8. Phân biệt được các món trên cát và đá. Chưa có bóng. Chưa kiểm trong game, đổi đồ khi chuyển động, thở, đi, đánh, góc khác, ánh sáng động, thú cưỡi, chiêu hay giao diện. Chưa duyệt hình.

## Việc còn lại

Nam B5 đi phải [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) chờ chủ dự án duyệt [tám khung và GIF](234-claude-sua-tu-van-bao.md#kết-quả-kiểm) rồi mới mở ba hướng khác. Giữ các mục chờ kiểm chung, phase bị chặn, chờ duyệt và đề xuất game chưa đăng theo [bản 234](234-claude-sua-tu-van-bao.md#còn-chờ-và-chưa-kiểm) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

Không ghi đè thư mục thử này hoặc [các bộ đã khóa](234-claude-sua-tu-van-bao.md#không-được-ghi-đè), catalog và bộ đang dùng. Không commit hay ship hình V4.
