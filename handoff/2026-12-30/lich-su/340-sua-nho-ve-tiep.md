# Sửa bốn chỗ nhỏ rồi vẽ tiếp · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](339-kiem-v5-ba-mau.md). **Đao đạt**, mở được sáu hệ vũ khí. Ảnh ngang đạt bảy trên tám tuyệt kỹ. Trượng, Nữ và Tuyết Lang mỗi món còn một lỗi nhỏ. Màn hình dọc của Kiếm, Quyền, Cung đã hỏng bố cục ba lần nên **dừng sửa**, chờ [chủ dự án quyết](#chủ-dự-án-quyết).

## Thứ tự

| Thứ tự | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | [Trượng, Đao dọc](#tuyệt-kỹ-110): chỉ sửa script | Phiên chính | `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/` |
| 1 | [Tuyết Lang](#tuyết-lang-36): chỉ sửa script | Phiên chính | `assets/imagegen/quai/ban-thu/tuyet-lang-3/` |
| 1 | [Nữ](#nữ-người-chơi-55): vẽ lại một tay ở một dáng | Phiên chính | `b7-nu-3/` |
| 2 | [G1: mảng map thử quanh Cầu đá](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước) | Phiên chính | `30-map-mau-1/` |
| 3 | [B: năm hình chibi sai và 12 NPC](../viec-sau-duyet.md#việc-b-năm-hình-chibi-sai-và-12-npc-106) | `ve_hinh` | `chibi-30-4/` |
| 3 | [C: icon](../viec-sau-duyet.md#việc-c-icon-57) | `ve_hinh` | `30-icon-2/` |
| 4 | [D: làng Sương Khẩu](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56) | Phiên chính | `30-lang-net-1/suong-khau/` |
| 5 | [A2: Trượng và Bút rời, rồi thân sáu hệ](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), theo mẫu `b7-dao-2/` | `ve_hinh` | `b7-<hệ>-1/` |

Chép thư mục cũ sang thư mục mới rồi sửa. Nhóm 1 nhanh nên **làm luôn nhóm 2 trong cùng lượt**, rồi giao Claude kiểm. Xong nhóm nào giao nhóm đó.

## Tuyệt kỹ [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

| Chỗ | Còn sai | Sửa |
|---|---|---|
| Trượng, ngang và dọc | Hết đất nâu, nhưng thân rễ chính **thủng một hàng lỗ**, lộ nền tối. Quanh rễ còn vụn xanh sẫm rời | Bộ lọc `g-r` trong [`tach.py`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/tach.py) xóa luôn phần sáng gần trắng trên rễ và cánh hoa. Giữ lại điểm sáng, lấp lỗ nằm trọn trong rễ, rồi bỏ các mảng rời nhỏ. Sửa cả `re.png` và `re-truoc.png` |
| Đao, dọc | Đuôi vết chém ló ra dưới boss thành một chiếc kim mảnh trong vòng đỏ | Cho vết chém dừng sau lưng boss |
| Đao, ngang và dọc | Vết chém là ba dải màu phẳng, hơi giống hình vector bên cạnh trăng vẽ tay | Làm mềm chỗ chuyển màu 3–4 px. Giữ mép ngoài và dáng hiện tại |

- [ ] Phóng 3 lần `truong-1280` và `truong-390`: rễ liền, không lỗ, không vụn.
- [ ] Sáu chiêu còn lại trong `co/` giữ nguyên từng byte.

## Nữ người chơi [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

[Sáu dáng](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-2/xem/chay-180.png). **Đạt:** tay trái đổi trước sau một lần mỗi vòng, chân trụ khớp giữa hai khung chạm đất, chạy trên mặt đất.

| Chỗ | Còn sai | Sửa |
|---|---|---|
| `chay-1` | Tay phải vọt ra trước rồi về ngay. So với đầu, nắm tay ở −72 px, còn khung 0 và 2 ở −107 và −116. Cỡ 90 px là giật khoảng 6 px trong 80 ms, cầm kiếm vào sẽ thành vung vẩy | Vẽ lại **riêng tay phải của khung này** theo prompt dưới. Đích: nắm tay ở `grip_x` 463 ±8, `grip_y` 440 ±8 |
| Giày | Khung 0–2 đế xám xanh và viền mảnh, khung 3–5 giày kem và viền đậm, nên chớp màu mỗi nửa vòng. PNG 0–2 vẫn là màu cũ | Lấy giày khung 3–5 làm chuẩn, chỉnh 0–2 theo, ghi thẳng vào PNG trong `b7-nu-3/khung/` |

Ảnh 1 `b7-nu-2/khung/chay-1-body.png`, ảnh 2 ghép `b7-nu-2/khung/chay-0-body.png` và `chay-2-body.png`:

```text
Image 1 = the exact body to keep: same pose, legs, skirt, bow, far arm, colors, line and scale. Image 2 = where the near arm sits in the frames just before and after.
Change ONLY the near right arm of image 1. Slope it diagonally BACK from the shoulder like image 2, wide sleeve trailing, loosely closed fist low beside the back of the hip, clearly on SCREEN LEFT of the shoulder. Repaint the skirt cleanly where the old hand was.
Facing SCREEN RIGHT. No head, hair, weapon, shadow or text. Transparent background, wide margin.
```

- [ ] Sáu khung liền nhau: nắm tay phải so với đầu lệch giữa hai khung kề nhau tối đa 20 px trong 0→4, và tối đa 36 px ở chỗ nối 5→0.
- [ ] Giày cùng màu, cùng độ dày viền ở cả sáu khung, hai hướng, cỡ 90 px.

## Tuyết Lang [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36)

[Bảy dáng](../../../assets/imagegen/quai/ban-thu/tuyet-lang-2/soi-khung.jpg). **Đạt:** `03` đã gập đủ bốn chân và khác hẳn `02`, nền hết mảng trắng, vồ rõ nhịp lấy đà. Không cần vẽ lại hình nào.

Còn một lỗi: đầu ở `03` nhỏ hơn `02` khoảng 14% (từ chóp tai tới mũi: 82 và 96 px), nên con sói phồng xẹp khi chạy. **Phóng `03` lên 1,15 lần** từ ảnh ImageGen gốc trong `xuat.py`, giữ bụng ở cùng độ cao với `02`, rồi xuất lại GIF.

Claude bỏ tiêu chí "ngắn hơn 20%" vì nó khiến đầu bị thu nhỏ. Tiêu chí mới:

- [ ] Khoảng cách tai tới mũi ở `02` và `03` lệch tối đa 3%, tô đen vẫn khác hẳn nhau.
- [ ] GIF chạy 1× và ¼×: đầu không đổi cỡ.

Đạt thì mở ba con phải vẽ ở [G3](../viec-sau-duyet.md#g3-quái-của-map-mẫu-chờ-g1) sau khi G1 được duyệt.

## Chủ dự án quyết

Hai câu này không chặn các việc ở trên. Trả lời một câu là đủ, ví dụ: "Hướng này được, màn dọc làm theo A".

1. **Hướng của tám tuyệt kỹ:** [xem ảnh ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/tam-dinh.jpg) và [GIF Kiếm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/kiem-nhe.gif). Đồng ý thì Codex làm chuyển động cho bảy chiêu còn lại.
2. **Màn hình dọc của Kiếm, Quyền, Cung:** [so lần 4 và lần 5](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/so-doc-ba-chieu.jpg). Màn dọc hẹp, nhồi đủ như bản ngang thì kiếm nhỏ dồn đống, đầu thần tướng rời khỏi vai, tên che nửa boss. Năm chiêu kia đã ổn, xem [cả tám](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/tam-dinh-doc.jpg).
   - **A (đề xuất):** màn dọc chỉ giữ vật chính. Kiếm còn một kiếm lớn, Quyền còn cánh tay và nắm đấm, Cung quay về lần 4.
   - **B:** giữ nguyên lần 5.
   - **C:** bỏ bản dọc riêng của ba chiêu này, dùng ảnh ngang thu nhỏ.

## Claude đã kiểm gì

- Ba agent `kiem-hinh` xem 48 ảnh trong `co/`. Phiên chính tự mở lại các chỗ báo lỗi hoặc nghi, cả tám ảnh ngang và tám ảnh dọc, tách khung GIF của Đao, Nữ và Tuyết Lang.
- [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa) chưa đạt: câu 12 ở rễ Trượng, câu 7 và 10 ở ba ảnh dọc, câu 3 và 6 ở Nữ, câu 3 ở Tuyết Lang.
- Đao: xếp tám thân cùng tỉ lệ thấy cỡ thân, đai và giày đồng đều. Đây là nhìn bằng mắt, **chưa đo** được con số 3%.
- Chưa kiểm: chạy trong game, câu 8 và 9, icon khi hồi chiêu, cảm giác GIF ở tốc độ thật vì chỉ xem từng khung.

## Không được ghi đè

`30-tuyet-ky-1/` đến `30-tuyet-ky-5/`, `b7-dao-1/`, `b7-dao-2/`, `b7-nu-1/`, `b7-nu-2/`, `tuyet-lang-1/`, `tuyet-lang-2/` và [danh sách bản 334](334-ve-tiep.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không đưa hình lên repo. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
