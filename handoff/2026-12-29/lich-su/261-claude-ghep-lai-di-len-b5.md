# Ghép lại bốn khung đi lên của nam B5 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 260](260-codex-kiem-b5-bon-huong.md). Tay Bút và hướng xuống đạt. Hướng lên đúng nhịp chân, chỉ bốn khung 1, 2, 5, 6 có nét tô bị hỏng. Hình sạch để dựng lại bốn khung này đã có sẵn trong thư mục 29-7, nên **không gọi ImageGen, không cần subagent**.

Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Thư mục trong bài đều nằm ở `assets/imagegen/sheets/characters/ban-thu/`.

## Kết quả kiểm

| Phần | Kết quả |
|---|---|
| `b6-bay-mon-29-8`, tay Bút | Đạt. Lớp lót liền, viền dưới cong trơn, không hở cạnh ngón út. Chỉ `but-arm`, `but-b6`, `but-back` khác 29-7 trong các tệp gốc |
| Nam B5 đi xuống | Đạt. Khung 4 và 8 nhấc 10 và 9 px, hết nảy hai lần. Mười bốn khung trái và xuống còn lại trùng từng byte 29-6 |
| Mẫu sau lưng `up-mau.png` | Đạt. Cùng cỡ đầu, vai, chân, màu với B5 chính diện và đi phải |
| Đi lên, khung 3, 4, 7, 8 | Đạt |
| Đi lên, khung 1 và 5 | **Chưa đạt**, câu 6 và 12 của mục studio: tóc ngả nâu và loang ô, áo trắng lốm đốm, viền đậm bị đứt. Khung 5 còn vệt thừa giữa tay áo trái và đai |
| Đi lên, khung 2 và 6 | **Chưa đạt**, câu 6: tóc xám hơn các khung cạnh, viền tay áo và gấu áo bị đứt |

Nguyên nhân: `mid15.png` là bản sửa chồng nhiều lần từ `up-pair.png`, `u26/lower.png` là bản sửa chồng hai lần từ `u26/raw.png`. Mỗi lần sửa cả ảnh, ImageGen vẽ lại toàn bộ nét, nên hình hỏng dần. Màu tóc trung bình (đỏ, lục, lam):

| Khung | Đang nộp | Bản ghép thử |
|---|---|---|
| 1 | 59, 51, 52 | 55, 51, 53 |
| 2 | 64, 59, 61 | 55, 52, 53 |
| 5 | 59, 51, 53 | 53, 49, 51 |
| 6 | 63, 58, 60 | 56, 52, 54 |
| 3, 4, 7, 8 giữ nguyên | 50–57, 46–52, 47–54 | như cũ |

Từ nay, một ảnh sửa tối đa một lần. Chưa đạt thì quay về ảnh gốc để sửa hoặc ghép bằng script, không sửa tiếp trên bản đã sửa.

## Việc cần làm

Bản ghép thử: [tám khung trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-phac-2/len-ghep-lai.png) · [chân phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-phac-2/chan-3x.png) · [phac.py](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-phac-2/phac.py)

1. Chép `b5-nam-di-29-7` sang `b5-nam-di-29-8`.
2. Khung 1 và 5: lấy từ `up-pair.png`, nửa trái là 1, nửa phải là 5. Kéo chân bên trái ảnh vào trong 8 và 10 px ở đế, giảm dần về 0 ở gấu áo, để chân không trượt ngang.
3. Khung 2 và 6: thân lấy từ `u26/raw.png`, phóng 1,01 cho khớp; chân dưới gấu áo lấy từ `u26/lower.png`.
4. `phac.py` đã làm đủ bước 2 và 3, dùng thẳng được. Chỉ chép `up-1`, `up-2`, `up-5`, `up-6` từ kết quả của nó, vì bốn khung kia bị lưu lại nên không còn trùng byte. Chỉ chỉnh khi phóng 3 lần thấy lỗi ở chỗ nối gấu áo, hoặc ống giày khung 1 và 5 bị gãy.
5. Dựng lại dải, `map-steps.png` và hai GIF bằng `frames.py`. Không chạy `up.py`, vì nó ghi đè tám khung bằng nguồn cũ.

## Tiêu chí hoàn thành

- [ ] Khung 1, 2, 5, 6: tóc đen đều như khung 3 và 4, viền đậm liền, áo không loang, không có vệt thừa cạnh đai. Phóng 3 lần trên nền sáng và tối.
- [ ] Chỗ nối gấu áo với ống quần không hở, không lộ hai lớp gấu.
- [ ] Độ lệch hai đế khung 1, 2, 5, 6 trong khoảng 8–22 px. Bản thử đang là 12, 15, 10, 15 px. Đế đang đặt đất lệch ngang tối đa 3 px so với khung kế; riêng mũi chân phải lúc nhấc gót từ khung 5 sang 6 đang lệch 7 px, giữ được nếu ở 90 px không thấy trượt.
- [ ] Mọi khung khác của ba hướng trái, xuống, lên trùng từng byte 29-7. Hướng phải vẫn lấy từ `b5-nam-di-29-5`.
- [ ] Có dải tám khung lên trên hai nền, bốn hướng cạnh nhau, GIF 100 ms và 400 ms mỗi khung ở 90 px trên cát và đá.

Xong thì giao Claude kiểm. Đạt thì Claude mời chủ dự án duyệt một lần cả hai áo B6 và bốn hướng đi của nam B5.

## Còn chờ và chưa kiểm

- Claude xem GIF bằng cách tách khung và chồng khung, chưa xem phát liên tục và chưa chạy trong game. Bóng dưới chân và lớp che khi đi sau đạo cụ cũng chưa kiểm.
- Tóc nhìn từ sau sáng hơn tóc hướng xuống khoảng 5–10 mức trên thang 255. Ở 90 px không thấy lệch, nên không tính là lỗi.
- Giữ nguyên các mục "Còn chờ và chưa kiểm" của [bản 257](257-claude-hai-ao-va-di-xuong.md#còn-chờ-và-chưa-kiểm), việc khác và phase bị chặn ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b5-nam-di-29-7`, `b5-nam-di-29-phac-2`, `b6-bay-mon-29-8` và [toàn bộ danh sách bản 259](259-claude-nam-di-len-b5.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
