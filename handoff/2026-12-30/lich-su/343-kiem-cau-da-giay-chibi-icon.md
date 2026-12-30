# Kiểm Cầu đá, giày nữ, chibi và icon · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm bốn phần nhóm 1 theo [yêu cầu lần trước](342-ve-nen-map-lan-2.md) và [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa). Đây là bản thử. Chưa duyệt, chưa chạy trong game, chưa kiểm GIF ở tốc độ thật hoặc ¼ bằng mắt. Chưa thay bộ đang dùng.

## Cầu đá [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

[Toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/toan.jpg) · [600 px](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/xem/600.png) · [nền trống](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/nen-trong.jpg) · [so làng](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/so-lang.jpg) · [GIF 800×450](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/di.gif) · [12 khung qua cầu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/xem/qua.jpg) · [9 ảnh ba cỡ](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/xem/).

- Đã đối chiếu [tranh tổng với làng](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/so-tong.jpg) trước khi làm chín ô. Dùng nguyên hai [prompt G1](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước), ảnh khoi.png + lang.jpg rồi oN.png + mau.png. Dựng bằng khoi.py, net.py, ghep.py theo thứ tự. Nắn lại vị trí sông bằng cách cắt và đổi cỡ cả tranh trước khi chia chín mảnh. Chỉ dời Giếng và Hang trong bản sao bo-cuc.json.
- Câu 6, 7, 11 nhìn rõ bờ sẫm, mặt băng và đường nâu ở 600 px. Kiểm thêm màu hai vòng vì ở xa sông nền còn gần nhau. Câu 8 đã tách [lan can gần](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/roi/cau-truoc.png), kiểm bước qua cầu trên ảnh trích. GIF 58 khung, 14.205.221 byte. So lại màu áo với ảnh tĩnh, đầu cầu trên ở khung 39–43 và độ mờ khi đi sau cây. Chưa thử sáu người ngang cầu.
- Có 5 quái mỗi bãi, gồm 1 con lớn. Kiểm theo màu băng trong phạm vi 60 px quanh 30 điểm chân không phát hiện quái trên sông. Cần kiểm bằng mắt cả khoảng trống chiến đấu và đường đi. Còn G2, G3 chờ chủ dự án duyệt G1.

## Giày nữ [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

[Phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-4/xem/giay-3x.png) · [hai hướng](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-4/xem/chay-hai-huong-90.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-4/xem/) · [khung.csv](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-4/khung.csv).

Dùng thay.py và zoom.py theo [ghi chú](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-4/kiem.md), không có prompt mới. Ghép giày 3–5 vào 0–2, làm mịn tay 0 và 2. Câu 2, 3, 12 đã so ảnh tĩnh, không còn đế nâu. Theo ngưỡng alpha 128 tại x trụ, đáy giày khung 0 và 1 ở y 661 và 660, khớp CSV bản 3. Xem kỹ gót trước khung 2 hơi mềm, viền tay và chỗ chuyển 2→3, 5→0. Chưa kiểm câu 9.

## Chibi [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106)

[17 hình cạnh B7](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-4/ca-nhom.png) · [hình rời](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-4/roi/) · [nguồn và prompt](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-4/). Dùng prompt-107*.txt cho Mạnh Kình, prompt-nhom0.txt tới prompt-nhom3.txt cho bốn sheet, prompt-sua.txt cho Ách và prompt-hat.txt cho Sa Hạt. cat.py cắt theo khoảng trong, tách quầng và ghép bảng.

- **Chưa đạt câu 4** ở [Mạnh Kình](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-4/roi/suong-khau-107.png). Đã sửa sẹo ngang cằm nhưng hai đoạn cán thương sau lưng còn lệch sau bản đầu và hai lần sửa. Không tự duyệt. Claude đối chiếu ba ảnh thu-107-*.png và quy tắc số lượt trước khi giao tiếp.
- Đã thấy bím Vệ Tuyết quấn cổ, Ách giơ năm ngón, Cốt Ma có hai tay, Sa Hạt có bốn chân mỗi bên và hai càng. Kiểm lại viền Sa Hạt trên nền sáng tối, nốt dưới da Ách và hướng mặt Vệ Tuyết còn quay trái. Câu 2, 6, 7, 12 cần đo từng NPC từ đỉnh sọ đến cằm, nhất là ngư phủ, nông dân, trưởng lão và nhạc công ngồi. Chưa xác nhận cả nhóm trong 3,3–3,7 đầu.

## Icon [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57)

[So 40 px](../../../assets/imagegen/hieu-ung/ban-thu/30-icon-2/so-40.png) · [danh sách](../../../assets/imagegen/hieu-ung/ban-thu/30-icon-2/items.json) · [51 icon](../../../assets/imagegen/hieu-ung/ban-thu/30-icon-2/icon/). gop.py gộp 32 + 24 trừ 5 trùng. Dùng phần đầu 48% cây thương đã chọn xoay 45° để đọc được mũi ở cỡ nhỏ. Dùng nền tối, thêm viền từ ô Kim quan cho các ô mới. Câu 10 phân biệt được ba cánh trên bảng. Kiểm thêm độ đồng đều lòng ô và độ rõ khi phủ hồi chiêu. Prompt trong [09](../../../assets/imagegen/hieu-ung/ban-thu/30-icon-2/prompt-09-canh-ngoc.txt), [17](../../../assets/imagegen/hieu-ung/ban-thu/30-icon-2/17/prompt-17-bach-vu.txt), [22](../../../assets/imagegen/hieu-ung/ban-thu/30-icon-2/22/prompt.txt).

## Việc tiếp theo

Sau lượt kiểm, giao lại lỗi cùng [D, làng Sương Khẩu](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56) rồi [A2, Trượng và Bút](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại). Giữ [các việc còn chờ](../../README.md#việc-và-trạng-thái), gồm sửa mép chém Đao và vệt dưới boss khi làm chuyển động, kiểm bóng Tuyết Lang trên map. Không ghi đè bốn bản thử này hoặc [các bản trước](342-ve-nen-map-lan-2.md#không-được-ghi-đè). Không ship hình, không ghi duyệt, chưa có lệnh merge V4.

## Chủ dự án quyết

Hai câu này không chặn việc nào ở trên. Trả lời một câu là đủ, ví dụ: "Hướng này được, màn dọc làm theo A".

1. **Hướng của tám tuyệt kỹ:** [xem ảnh ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/tam-dinh.jpg) và [GIF Kiếm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/kiem-nhe.gif). Đồng ý thì Codex làm chuyển động cho bảy chiêu còn lại.
2. **Màn hình dọc của Kiếm, Quyền, Cung:** [so lần 4 và lần 5](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/so-doc-ba-chieu.jpg), [cả tám chiêu](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/tam-dinh-doc.jpg).
   - **A (đề xuất):** màn dọc chỉ giữ vật chính. Kiếm còn một kiếm lớn, Quyền còn cánh tay và nắm đấm, Cung quay về lần 4.
   - **B:** giữ nguyên lần 5.
   - **C:** bỏ bản dọc riêng của ba chiêu này, dùng ảnh ngang thu nhỏ.

Khi G1 được duyệt, Claude sẽ xin phép sửa hai tọa độ Giếng và Hang trong [issue game #388](https://github.com/giathanh/van-hon-van-dao/issues/388). Issue đó đang ghi vị trí cũ.

