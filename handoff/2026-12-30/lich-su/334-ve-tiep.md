# Sửa tuyệt kỹ, rồi vẽ tiếp các mẫu còn thiếu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án nhắn: "kiểm tra đồ hoạ còn gì để nhờ codex vẽ cho xong không?". Danh sách đủ ở [đồ họa còn thiếu](../do-hoa-con-thieu.md). Bản này giao phần làm được ngay. Mỗi nhóm chỉ vẽ **một mẫu**, đạt rồi mới nhân ra.

## Thứ tự và cách chia

| Thứ tự | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | [Sửa tám tuyệt kỹ](#việc-1-sửa-tám-tuyệt-kỹ-110) | Phiên chính, gần như chỉ sửa script | `30-tuyet-ky-3/` |
| 1 | [A1: Đao trong tay người mới](../viec-sau-duyet.md#a1-đao-làm-mẫu) | `ve_hinh` | `b7-dao-1/` |
| 1 | [H: nữ người chơi, đứng và chạy](../do-hoa-con-thieu.md#h-nữ-người-chơi-mẫu-55) | `ve_hinh` | `b7-nu-1/` |
| 1 | [I: Tuyết Lang bảy dáng](../do-hoa-con-thieu.md#i-quái-có-động-tác-mẫu-tuyết-lang-36) | `ve_hinh` | `tuyet-lang-1/` |
| 2 | [G1: mảng map thử quanh Cầu đá](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước) | Phiên chính | `30-map-mau-1/` |
| 3 | [B: năm hình chibi sai và 12 NPC](../viec-sau-duyet.md#việc-b-năm-hình-chibi-sai-và-12-npc-106) | `ve_hinh` | `chibi-30-4/` |
| 3 | [C: icon](../viec-sau-duyet.md#việc-c-icon-57) | `ve_hinh` | `30-icon-2/` |
| 4 | [D: làng Sương Khẩu](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56) | Phiên chính | `30-lang-net-1/suong-khau/` |

Đường dẫn đủ nằm trong từng việc. Hết lượt thì giao phần đã xong kèm ảnh, việc còn lại giữ `Sẵn sàng`. Không cần đợi xong hết mới giao.

## Việc 1: sửa tám tuyệt kỹ, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Claude kiểm [bản 333](333-kiem-tuyet-ky-2.md): **hướng đúng, chưa đạt**. Tám bóng đen khác hẳn nhau, người có thế riêng, boss không còn hóa trắng. Giữ hình đã vẽ, chép `30-tuyet-ky-2/` sang `30-tuyet-ky-3/` rồi sửa:

| Chiêu | Chỗ sai | Sửa |
|---|---|---|
| Mọi chiêu | Bản dọc 390×844, cả hai hướng, mất vật chính ở mép | Đặt riêng cho bản dọc: vật chính dựng phía trên người và boss, thu theo bề ngang. Quyền phải thấy nắm đấm, Cung thấy trọn cánh cung, Bút đủ 8 cổng |
| Quyền, Cung | Viền sáng quanh người bị cắt thẳng ở mép trái, phải và dưới | Thêm lề trong suốt trước khi làm viền |
| Kiếm | Boss che gần hết lưỡi, nhìn như chuôi kiếm cắm trên đầu | Lưỡi nằm **trước** boss, lệch khoảng 0,4 người để mặt vẫn thấy, mũi cắm trong vòng đỏ. Thấy trọn kiếm cao từ 60% màn hình |
| Kiếm | 1,60 giây mới thấy mũi, khung sau đã cắm xong: không thấy cú rơi | Cho thấy kiếm ở ba vị trí trước khi chạm, tổng 100–130 ms |
| Kiếm | Boss đứng yên khi trúng, kiếm lớn chỉ mờ đi | Boss lún xuống và giật ra sau 150 ms. Kiếm lớn giữ 250 ms rồi nứt thành mảnh |
| Kiếm | Rung màn hình làm hai mép nền kéo thành sọc | Lấy nền rộng hơn khung ít nhất độ rung |
| Kiếm | Chuôi 12 kiếm nhỏ như que diêm | Dùng kiếm nhỏ có chắn tay rõ như kiếm lớn, thu lại, bỏ đốm lửa ở chuôi |
| Đao | Nhát chém nằm giữa người và boss, không trúng ai. Nền chưa bị chẻ | Đường chém đi qua boss. Nền hai bên lệch nhau 12–20 px trong khung đỉnh. Lưỡi đao có viền sáng để tách khỏi trăng |
| Quyền | Nắm đấm đi ngang trên đầu boss | Hạ cả cánh tay cho nắm đấm chạm ngang ngực boss, mặt boss vẫn thấy |
| Cung | Tên lớn bay trên đầu boss, lệch với tên trong tay người | Tên lớn, tên trong tay và ngực boss cùng một đường ngang. Người ở giữa cung lớn và dây |
| Quạt | Trăng chỉ cao khoảng 41% màn hình. Dây đàn đứng rời, không nối gì | Trăng cao từ 60%. Dây nối từ trăng thật xuống bóng trăng dưới nước |
| Cung | Icon còn xanh ngọc trong khi chiêu màu hổ phách | Cắt icon từ hình cung mới |
| Trượng, Thương, Bút | Ảnh ngang đạt | Chỉ sửa bản dọc. Trượng cho kim châm to gấp rưỡi |

**Đạt khi:**

- [ ] Hết các lỗi trong bảng, ở 1280×720, 844×390 và 390×844, hai hướng.
- [ ] `kiem.gif` 1× nhìn ra cú rơi, cú chạm và boss phản ứng mà không cần xem chậm.
- [ ] Giao `kiem.gif`, `tam-dinh.jpg`, thêm `tam-dinh-doc.jpg` cho bản dọc.

Chưa làm chuyển động bảy chiêu kia trước khi chủ dự án chọn hướng.

## Giao lại

- Mỗi việc: GIF hoặc ảnh, prompt thật đã dùng, câu [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa) nào đã kiểm và chưa kiểm. Không giao HTML.
- Thêm một ảnh **đội hình**: nam B7, nữ mới, một NPC và Tuyết Lang trên cùng nền, người cao 24% màn hình. Bốn hình phải như cùng một người vẽ.
- Mỗi lỗi vẽ lại tối đa hai lượt.

## Không được ghi đè

`30-tuyet-ky-1/`, `30-tuyet-ky-2/`, `b7-nhan-vat-4/`, `chibi-30-1/` đến `chibi-30-3/`, và [danh sách bản 330](330-vfx-iii-tuyet-ky.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không đưa hình lên repo.
