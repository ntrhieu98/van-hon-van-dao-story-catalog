# Phase 2 · Kiểm hai tay nam đi bản 12 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lần sửa đầu theo phương án A của chủ dự án cho [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Dùng [tiêu chí và mẫu](186-claude-nam-di-ban-12.md#tiêu-chí-hoàn-thành) cùng mục Studio game review trong AGENTS.md. Đạt thì giao chủ dự án duyệt Phase 2, chưa đạt thì chỉ rõ hướng và khung để Codex sửa.

## Xem bản thử

- So bản 11 với 12 trên cỏ và ở cỡ lớn qua [ảnh các khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/so-sanh.png), [tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/so-sanh-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/so-sanh-4.gif).
- Đứng thở rồi đi hai vòng từ khung 2 rồi đứng lại ở [tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/dung-di-dung-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/dung-di-dung-4.gif). [Bốn khung tại hai điểm nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/transition.png) cho thấy hướng xuống có nguy cơ giật khi bàn tay từ sau lưng hiện ra ở khung 2 và biến mất sau khung 1. Claude quyết có cần khung chuyển sau khi xem liên tục ở 90 px.
- [Hướng phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/right/arms.png) thấy tay trước bụng 0–1, sau lưng 4–5. Kiểm kỹ chiều ngón cái và lòng bàn tay, nhất là 4–5 vì tóc che cửa tay và ngón sát vạt áo. [Hướng xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/down/arms.png) đã bỏ khuỷu cũ, giữ tua ở trước. Soi vai và mép tua sát ngón ở 2, 6.
- [Prompt nguyên văn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/prompt.txt), [hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/guide.png), [mẫu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/ref.png), [sheet ImageGen](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/left.png). Hướng xuống lật sheet bản 11 lệch bốn ô, ghép ô 0 và 1 cho khung 4. [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/left.py) chạy trong [thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/) bằng `bash run.sh`.

## Đã kiểm

[Khớp](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/joints.txt) trùng tọa độ đích theo phép nắn, chưa đo độc lập bằng mắt trên ảnh. Dịch tối đa kể cả nối vòng 85,6 px phải và 19,3 px xuống. So từng byte đủ 32 lớp tay phải và chân với bản 11. Cả 16 khung đều ok ở [tay trái](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/trai.txt), [tay phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/do-tay.txt), [áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/ao.txt), [vải và lỗ](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/manh.txt), [nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/net.txt). Đã xem ảnh tách khung và kiểm số khung, thời lượng GIF. Chưa xem phát liên tục, chưa thử trong game hoặc với vũ khí.

Giữ nguyên thế đứng, [các bộ đã khóa](186-claude-nam-di-ban-12.md#không-được-ghi-đè) và bản thử 12. Giữ [các việc chờ và bị chặn](../../README.md#việc-và-trạng-thái), [lộ trình và việc dọn sau](../phase-v4.md). Claude ship tài liệu và script khi giao chủ dự án. Không thay hay ship hình trước lệnh “merge V4”.
