# Agent Sprite Forge: có cải tiến được đồ họa Vạn Hồn không

Đọc ngày 30/12/2026, bản 1.2.1, commit `b04eff2`. Nguồn: [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge), giấy phép MIT.

## Kết luận

**Không cài cả bộ. Lấy ba kỹ thuật, trong đó hai thứ không tốn lượt vẽ nào.** Cắt đường nối map thì Codex đã tự làm trong `30-map-mau-3/net.py`; hai thứ còn lại thành [việc N](../handoff/2026-12-30/viec-sau-duyet.md#việc-n-nhịp-đòn-và-nhịp-thở-62).

Bộ này làm tốt pixel art cỡ 50–130 điểm ảnh. Hình của mình là nét vẽ mịn, thân cao 520 px, thu về 90 px trong game. Phần lõi của họ (đọc lại lưới điểm ảnh, bảng ít màu, sửa từng ô) không áp vào được. Người vẽ phía sau thường cũng là ImageGen của Codex, nên cài vào không làm nét vẽ đẹp hơn.

## Nên lấy

| # | Kỹ thuật | Mình đang thế nào | Làm gì | Tốn |
|---:|---|---|---|---|
| 1 | **Cắt đường nối giữa hai ô map** theo chỗ hai ô giống nhau nhất | Trộn mềm 144 px, sinh ra đá bóng ma ở map Cầu đá, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111). Bản giao đang nhờ Codex tự viết đúng cách này | Tham khảo hàm `seam()` ở `skills/generate2dmap/scripts/top_down.py`, dòng 764, và cách dùng trong `join()`, dòng 781. Chỉ lấy phần tính đường cắt: `join()` còn ép về ít màu cho pixel art | 0 lượt vẽ |
| 2 | **Nhịp đòn đánh:** lấy đà chậm, khung chém rất ngắn, giữ dáng trúng lâu | Khung chém của Đao dài 75 ms, gần bằng mọi khung khác. Họ khuyên 17–33 ms cho khung chém, 100–200 ms cho dáng giữ | Thử lại nhịp theo bảng dưới, không vẽ thêm | 0 lượt vẽ |
| 3 | **Thở cả người:** gối chùng, hông hạ, ngực xẹp, vai rồi đầu theo sau; đường lên khác đường xuống | Ba dáng chạy 0-1-2-1, chỉ đầu, vai, ngực nhấc; lên và xuống đi cùng một đường | Thêm hai dáng cho nam B7: lúc thở ra gối chùng, hông hạ. Giữ nguyên đầu và bàn chân của mẫu đã duyệt | Họ tốn 4–8 lượt với người; mình ước 2–4 |

Nhịp đề nghị thử. Tổng vẫn 420 ms, thời điểm chém trúng giữ nguyên:

| Đòn | Hiện tại (ms) | Thử (ms) |
|---|---|---|
| Đao, bổ hai tay | 80, 70, **75**, 100, 95 | 80, 70, **40**, 140, 90 |
| Kiếm, chém | 90, 60, **50**, 110, 110 | 90, 60, **40**, 120, 110 |

Chọn 40 ms thay vì dưới 33 ms như họ khuyên: GIF chỉ ghi được bội của 10 ms, và máy chạy 30 FPS vẫn kịp hiện khung chém.

Hai mẹo nhỏ nên thêm vào prompt khi gặp lỗi:

- **Sửa một khung hỏng** thì đính kèm cả khung ngay trước và ngay sau. Prompt **Sửa** của mình chỉ đính kèm một khung mẫu đã duyệt.
- **Khóa độ dài vũ khí và tỉ lệ người bằng chữ**, tính theo đầu, ví dụ "lưỡi dài bằng hai đầu". Đo từ tay tới mũi ở mọi khung trước khi vẽ sạch.

## Đã có, không cần lấy

- Đầu vẽ một lần, dùng cho mọi dáng.
- Hình que chân gần, chân xa khác màu; đo chân trượt; điểm nắm và góc vũ khí theo bảng.
- Kiểm viền màu trên nền sáng và tối, xếp hiệu ứng thành lớp riêng.

## Không nên dùng

| Phần | Vì sao |
|---|---|
| Vẽ pixel, tám hướng, vật xoay | Khác phong cách. Mình dùng một góc chéo, hướng trái lật gương |
| Lấy chuyển động từ clip video | Cần thêm Grok hoặc khóa API trả phí. Dễ quay lại kiểu quá mượt mà chủ dự án đã từ chối |
| Map đi thử trong trình duyệt | Là trang web riêng, gió và nước không xuất sang game được |
| Cài cả năm skill | Trên Claude, skill tự gọi Codex để vẽ, trái phân công trong `AGENTS.md`. Máy có khóa API thì nó dùng luôn, không hỏi từng lần. Tác giả mới thử trên Windows, chưa chạy trên macOS |

## Đã kiểm chứng và chưa

**Đã kiểm:** đọc hướng dẫn, phần giới hạn do tác giả tự ghi và code của các hàm nêu trên; xem ảnh mẫu của họ cạnh nam cầm Đao, nữ chạy và tám tuyệt kỹ của mình; đối chiếu `khung.csv`, prompt và bàn giao hiện có.

**Chưa kiểm:**

- Chưa chạy tool nào của họ trên hình của mình: bước cài thư viện và chạy script bị chế độ auto chặn.
- Nhịp mới ở trên là suy ra từ khuyến nghị của họ, chưa xem trong game.
- Các con số về chất lượng của họ do tác giả tự đo. Ví dụ phần thân dưới chuyển động tăng từ 0 lên 82% là trên một nhân vật pixel.

## Tóm tắt

- **What**: bộ năm skill cho agent vẽ sprite, chuyển động, map và game 2D, kèm script đo và ghép.
- **Why**: mạnh ở quy trình giữ nhân vật nhất quán giữa các khung, đúng chỗ mình hay phải sửa nhiều vòng.
- **Trade-off**: lấy riêng kỹ thuật thì phải tự viết lại vài chục dòng, đổi lại không vướng phong cách pixel và không có skill tự gọi AI khác.
- **Khi nào không dùng**: hình vẽ mịn cỡ lớn như V4 và B7, hoặc khi muốn vẽ đẹp hơn mà vẫn dùng cùng ImageGen.
- **Nguồn**: `painted-motion.md`, `living-idle.md`, `top-down.md`, `known-limitations.md`, `which-ai.md` và `top_down.py` trong repo trên.
