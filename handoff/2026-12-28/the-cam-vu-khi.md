# Phase 1C · Studio duyệt lại phần ghép vũ khí · 28/12/2026

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Chủ dự án xem [bản thứ hai](lich-su/148-claude-xin-duyet-phase-1c.md): "chưa ổn, cần studio duyệt lại phần ghép vũ khí (tham khảo thêm)". Claude duyệt lại và **rút kết luận "đạt" ở câu 4 và 6**. Người, tay, tóc và nhịp thở vẫn giữ. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

**Cần bạn chốt hai điều:**

1. **Thế cầm mới** trong [ảnh so sánh](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/the-moi.png) đã đúng ý chưa? Có [bản cỡ trong game](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/the-moi-90px.png).
2. **Vẽ lại bảy vũ khí ngay trong phase này**, thay vì chờ Phase 10? Claude đề xuất có: chỉ đổi góc thì vũ khí vẫn trông như dán vào.

Trả lời một câu, ví dụ: **"Duyệt thế mới, vẽ lại vũ khí luôn"**. Ảnh chỉ có trên máy chủ dự án.

## Sai ở đâu

| Lỗi | Vì sao | Sửa |
|---|---|---|
| Hướng xuống: Kiếm, Đao, Bút chìa ngang như que cắm vào tay | Claude đặt luật "cán lệch tối đa 40 độ so với phương vuông góc cẳng tay" rồi áp cho mọi hướng nhìn. Nhìn từ trước, lưỡi kiếm hướng về phía người xem nên phải ngắn lại và dốc xuống | Bỏ luật 40 độ. Mũi hạ dốc, dài khoảng 85% |
| Cung nằm ngang như bưng khay, đè lên đai | Xếp Cung chung thế với Kiếm | Dùng cánh tay "Chống": cung dựng đứng bên người, dây quay vào thân |
| Bút cầm như cầm chùy | Như trên | Dùng cánh tay "Trước ngực": ngòi hướng lên |
| Quạt hướng xuống khuất sau tay áo | Quạt mở sang bên | Quạt xòe trước ngực, dưới cằm |
| Thương, Trượng hướng ngang chống lên mu giày | Cán nghiêng 10 độ | Dựng thẳng hơn, chuôi chạm đất ở mũi giày |
| Tay bám đuôi chuôi kiếm, xa chắn kiếm | Điểm nắm lấy theo game cũ | Nắm gần chắn kiếm hơn |
| Vũ khí như dán vào | Ảnh gốc chỉ cao 82–230 px, nét pixel thô, viền đen dày. Chắn kiếm rộng gần bằng đầu | Vẽ lại theo nét V4, mảnh hơn: điều 2 ở trên |

## Tham khảo

- **Mười hai Đạo Ảnh trong catalog**, nguồn sát phong cách nhất. [Ảnh trích sáu người](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/dao-anh.png): khi thu chiêu, kiếm mảnh, mũi hạ dốc, tay nắm sát chắn; khi đứng và đi, vũ khí đeo lưng hoặc hông.
- [Hướng dẫn vẽ người cầm vũ khí của PoseMy.Art](https://posemy.art/blog/drawing-weapon-holding-poses-guide/), đọc qua phần tóm tắt của công cụ tìm kiếm: sức nặng của vũ khí kéo tay xuống.
- [Ghi chép kiếm Võ Đang](https://www.xiulong.it/wushu/Core/wudang-sword-notes-2/), cũng đọc qua tóm tắt: thế mở đầu cầm ngược kiếm áp cẳng tay trái. Claude đã ghép thử kiểu này với tay phải: lưỡi kiếm dựng sau vai, gần giống bản cũ bạn đã chê, nên không chọn.
- Chưa tìm được ảnh game tiên hiệp khác cầm vũ khí lúc đứng yên. Bạn có ảnh game nào thích thì gửi, Claude so thêm.

## Studio game review lại

| Câu | Kết quả |
|---|---|
| 1, 2, 3, 7 | Giữ kết quả ở [bản 148](lich-su/148-claude-xin-duyet-phase-1c.md) |
| 4. Trang bị | **Chưa đạt.** Sáu lỗi đầu ở bảng trên |
| 6. Đồng bộ | **Chưa đạt.** Vũ khí lệch nét với người, lỗi cuối ở bảng trên |

## Số của thế mới

Tọa độ trên khung 360, góc tính theo kim đồng hồ từ thẳng đứng. Điểm nắm trên vũ khí và tỉ lệ nằm trong [the-moi.py](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/the-moi.py). Hướng trái lật gương hướng phải.

| Vũ khí | Cánh tay có sẵn | Góc hướng phải | Góc hướng xuống |
|---|---|---:|---:|
| Kiếm | Hạ kiếm | 142 | −160 |
| Đao | Hạ kiếm | 142 | −158 |
| Bút | Trước ngực | 28 | −40 |
| Cung | Chống | 14, lật | −4 |
| Thương | Chống | 5 | 0 |
| Trượng | Chống | 7 | 0 |
| Quạt | Trước ngực | 14, lật | 62 |

## Chưa kiểm

Ảnh đề xuất chỉ ghép khung 0 bằng vũ khí cũ, Kiếm và Đao bóp hẹp còn 85% để xem dáng mảnh. Chưa có nhịp thở, chưa có GIF, chưa chạy trong game.

## Khi có câu trả lời

- **Duyệt cả hai:** Claude ghi lại, giao Codex vẽ Kiếm V4 trước. Đạt rồi mới vẽ sáu món còn lại và ghép 168 khung vào `v4-nam-cam-3/`. Phase 10 chỉ còn nam đánh kiếm.
- **Chỉ duyệt thế:** Codex ghép lại bằng vũ khí cũ, không vẽ gì mới. Câu 6 để Phase 10.
- **Thế chưa đúng:** ghi món và hướng, Claude ghép thử lại trước khi giao Codex.

Phase 2 vẫn đóng. Việc khác giữ theo [bảng trạng thái](../README.md). Không ghi đè `v4-nam-cam-1/`, `v4-nam-cam-2/`, `v4-nam-the-dung-5/`, `v4-nam-the-dung-5-trang-bi/`, `v4-nam-mem-3/`, `v4-nam-mem-4/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game.
