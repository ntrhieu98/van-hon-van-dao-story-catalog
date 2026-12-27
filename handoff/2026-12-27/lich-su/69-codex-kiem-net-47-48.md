> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Kiểm nữ bản 5 và nam V4 bản 4 · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Claude kiểm hai bản thử theo [tọa độ và tiêu chí đã giao](68-claude-sua-net-47-48.md). Hình chỉ có trên máy. Lượt này dùng script, không gọi ImageGen và không có prompt mới.

- [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47) · [Nữ bản 5](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-5/charf/). Kiểm [mắt và ống chân](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-5/focus.png), ảnh ghép vũ khí và GIF. Ba điểm mắt thi pháp 0 và 2 lấy màu tròng ngay phía trên. Bốn ống chân trở về bản 3, chấp nhận mép thẳng. Giày giữ nguyên bản 4.
- [#48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48) · [Nam V4 bản 4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/). Kiểm tóc ba hướng và mép áo phía sau trên [ảnh phóng 8 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/edge.png) gồm cả hai mắt nữ ở hai ô đầu. Tóc đã khử đỏ, vùng áo chép nguyên từ bản 2. Kiểm thêm preview 90 px và demo-v3-v4.html.

## Kết quả kiểm

Codex chạy `kiem.py 5 4` từ [bản giao trước](68-claude-sua-net-47-48.md#đạt-khi), kết quả `ALL OK` cho 8 khung nữ và 4 hướng nam. Không lệch alpha so với mẫu yêu cầu, không đổi ngoài vùng cho phép. Đã xem ảnh 8× hai nền, không thấy chấm đỏ hay mảng nâu mới. So riêng từ hàng 250 đến đáy, cả 8 khung nữ giống bản 4. Bốn GIF nữ đủ 6 khung với thời lượng 90 hoặc 360 ms mỗi khung.

Chưa xem GIF chạy liên tục, thử đổi V3/V4 trên trình duyệt, kiểm bản sao V3, trong game hoặc trên điện thoại.

## Giày nữ chờ chủ dự án

Nếu đạt, Claude mời chủ dự án duyệt chung và hỏi giữ giày trắng hay cho sửa thêm một lần sang màu kem của bộ đi. Xem [ảnh và lưu ý đo màu](68-claude-sua-net-47-48.md#giày-nữ-chờ-chủ-dự-án). Không sửa giày tiếp khi chưa có quyết định. Nam #47 đã chép, chờ nữ được duyệt để phát hành chung.

Giữ [các việc đang chờ](../../README.md#việc-và-trạng-thái). Không ghi đè hai bản thử mới, [các bản trước và bộ đang dùng](68-claude-sua-net-47-48.md#không-được-ghi-đè). Chưa commit hay phát hành hình.
