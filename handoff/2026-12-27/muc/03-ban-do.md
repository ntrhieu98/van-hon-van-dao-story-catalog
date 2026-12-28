# Mục 3 · Bản đồ và đạo cụ (#56)

**Người nhận: Codex.** Luật chung và prompt: [prompt chuẩn](../../../docs/prompt-imagegen.md). Thư mục lưu nằm dưới `assets/imagegen/`, bản thử mới, không ghi đè.

Prompt: **Bản đồ**. Lưu `hieu-ung/ban-do-1/<map>/`.

| Thứ tự | Việc | Số hình |
|---|---|---:|
| 1 | Vực Khởi Nguyên làm mẫu (`dapthien`): nền, lớp mây đảo, tiền cảnh. Hết đá lát lặp, mép răng cưa | 3 |
| 2 | Nền `sect, battlefield, sea, chutuoc, tuyetvuc, thienvan, lathien, dongphugioi, tiencuong`: hết sọc chéo lặp | 9 |
| 3 | Làng `ground`, `ground-east`, nền hang | 3 |
| 4 | Đạo cụ game đang dùng (khóa `prop*`), vẽ V4 | 37 |
| 5 | Lớp xa và tiền cảnh 11 bản đồ còn lại | 22 |

Cắt lại bằng script, lưu `hieu-ung/lam-sach-1/`: `npc4-elder-2, -5, -6, -10`; `gate, house, lantern, pavilion, building2-10, -12, tree2-11, -14, tree3-10`.

## Tiến độ #56

- [Mẫu 1](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/dapthien.webp) đã xuất 1600 × 1100. [Ảnh chồng](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/so-chong.png) và [số đo](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/kiem-tra.txt) cho thấy phần đường giao nhau khớp 94,2% theo IoU, mép trái nhánh bắc lệch 15 px tại y 300. Nửa dưới còn phiến đá dài xếp chéo song song. Chưa kiểm va chạm trong game.
- [Mẫu 2](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-2/dapthien.webp) có [ảnh chồng](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-2/so-chong.png), [prompt](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-2/prompt.txt) và [kết quả đo](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-2/kiem-tra.txt). IoU 94,6%, lệch tối đa 8 px ở bảy lát ngang đường và 11 px ở mép trái nhánh bắc y 300. Còn khe chéo ngắn ở x 1000–1510, y 680–950. Đã hết hai lượt. Lần giao tiếp theo kiểm lại vùng đó, đối chiếu mép đường với ảnh gốc, làm lớp mây đảo và tiền cảnh. Chưa chuyển sang nền khác.

### Cắt ảnh gốc

- [Script](../lam-sach-v4.py) xuất riêng 18 WebP lossless từ `assets/muse/reference/`, gồm 13 mã trên và năm đạo cụ của [bản 84](../lich-su/84-claude-ve-tong-v4.md). Không dùng ImageGen cho bước này. [So sánh từng cặp gốc bên trái, thử bên phải](../../../assets/imagegen/hieu-ung/lam-sach-1/so-sanh.png), [nền sáng](../../../assets/imagegen/hieu-ung/lam-sach-1/sang-3x.png), [nền tối](../../../assets/imagegen/hieu-ung/lam-sach-1/toi-3x.png).
- [Số đo](../../../assets/imagegen/hieu-ung/lam-sach-1/kiem-tra.txt) ghi 16 ảnh có mảnh ô khác, hai ảnh `building2-12` và `prop4-13` chỉ khử tím ở viền. Giữ nguyên cỡ canvas, vị trí và alpha bên trong vùng giữ, kể cả khói lư hương và đá nhỏ. Chưa kiểm hiển thị trong game. Cần xem lại màu ở đế, nhất là chậu cây xanh tím. Bản cắt này không thay cho 37 đạo cụ cần vẽ V4.

### Vực Khởi Nguyên ba lớp

- [Ghép 1600 × 1100](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-3/ghep-thu.png) từ [mây đảo](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-3/may-dao.webp), [nền tách vực](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-3/dapthien-rgba.png) và [tiền cảnh](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-3/tien-canh.png). [Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-3/prompt.txt) · [Đối chiếu](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-3/doi-chieu.png).
- Đã kiểm RGB nền trùng hoàn toàn mẫu 2. Vùng liên thông lớn nhất của đường vàng (R−B > 40, R > 140, G > 110, tám hướng) có 185.908 px đều alpha 255. Giữ cột đá nhỏ bên phải nhánh bắc, làm mềm chân vực. Mây lượt hai chênh hai mép tối đa 2/255. Còn khe ngắn chéo ở nền dưới phải nhưng không chạy xuyên mặt sân. Dùng cách tách này cho bản thử, chưa kiểm va chạm, cuộn nền hay lớp che nhân vật trong game.
- [Chi tiết kiểm mép vực](../../../assets/imagegen/hieu-ung/ban-do-1/dapthien/lan-3/kiem-tra.txt) ghi thêm mặt nạ vàng rộng hơn và đốm sao mờ tại x 1202, y 1035. Xem lại nếu nền trời thay đổi.

### Nền sect

- [Lượt 1](../../../assets/imagegen/hieu-ung/ban-do-1/sect/doi-chieu.png) · [Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/sect/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/sect/kiem-tra.txt). Độ khớp đường 97,2%, hồ trái 97,9%, hồ phải 98,0%. Mép phải nhánh nam lệch 12 px tại y 1050. Đường ngang phía đông còn nhịp khe chéo.
- [Lượt 2](../../../assets/imagegen/hieu-ung/ban-do-1/sect/lan-2/doi-chieu.png) · [Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/sect/lan-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/sect/lan-2/kiem-tra.txt). Dùng làm bản thử tiếp vì đường ngang hết các phiến chéo lặp. Đường khớp 97,0%, hai hồ 98,1% và 98,2%. Sáu lát lệch tối đa 5 px. Tại y 1050 mép phải nhánh nam x 888 thay vì 877, cần soát va chạm. Đã dùng hai lượt. Tiếp `battlefield`, sau đó `sea` theo thứ tự dòng 2. Lấy đúng nền gốc từ `src/client/nen/` của game main.

### Nền battlefield

- [Lượt 1](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/doi-chieu.png) · [Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/kiem-tra.txt). Giữ làm mốc. IoU ước tính đường 87,3%, khe tây 87,4%, đông 89,3%, nam 78,2%. Tại x 900 mép trên đường từ y 618 thành 607.
- [Lượt 2](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/lan-2/doi-chieu.png) · [Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/lan-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/lan-2/kiem-tra.txt). Theo cùng thứ tự là 85,5%, 84,5%, 86,8%, 73,9%. Tại x 900 mép trên đường thành y 600. Cả hai 1600 × 1100 đã bỏ dãy vệt chéo, còn sai hình học. Chưa kiểm va chạm trong game. Đã hết hai lượt, tiếp sea, sau đó chutuoc. Khi sửa battlefield nên giữ đường và khe gốc, chỉ thay phần đất bị sọc.

### Nền sea

- [Đối chiếu](../../../assets/imagegen/hieu-ung/ban-do-1/sea/doi-chieu.png) · [Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/sea/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/sea/kiem-tra.txt) · [Nền thử](../../../assets/imagegen/hieu-ung/ban-do-1/sea/sea.webp). Một lượt ImageGen từ main, xuất WebP lossless 1600 × 1100. Hết hàng đá chéo lặp. Ảnh dưới trái chồng 50%, dưới phải tô cam vùng chỉ có ở gốc, xanh lơ vùng chỉ có ở bản thử.
- IoU theo ngưỡng màu của đường 90,87%, nước bắc 99,42%, nam 98,96%, đông 98,49%. Ở x 1500 mép dưới đường theo mặt nạ từ y 280 thành 266. Hai đầu đường tối nên mặt nạ có thể tính cả cát. Cần kiểm va chạm, chưa thử game. Tiếp chutuoc.

### Soát đế 18 ảnh

- Soi 16 hàng cuối vùng hữu hình ở 3× trên hai nền [trước](../../../assets/imagegen/hieu-ung/lam-sach-2/de-truoc.png) và [sau](../../../assets/imagegen/hieu-ung/lam-sach-2/de-sau.png), theo thứ tự [bảng số điểm sửa](../../../assets/imagegen/hieu-ung/lam-sach-2/kiem-tra.txt). [Script](../../../assets/imagegen/hieu-ung/lam-sach-2/check.py) giảm phần đỏ và lam cùng vượt xanh lá trên 25 trong dải viền 5 px ở đế. Không dùng ImageGen. 18 bản WebP giữ nguyên alpha lần 1. Viền tím thùng gỗ và gấu áo đã dịu, còn sắc đỏ nâu ở chân thùng, chậu và đế lư. Soát lại màu vật liệu trước khi chọn giữa hai bản. Không thay bộ đang dùng.

### Đối chiếu sea với lưới nước

- [Mép đông gốc bên trái, bản thử bên phải](../../../assets/imagegen/hieu-ung/ban-do-1/sea/kiem-dong/east.png) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/sea/kiem-dong/compare.py) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/sea/kiem-dong/stats.txt). SHA Git của nền gốc khớp [main khi đo](https://github.com/giathanh/van-hon-van-dao/blob/d976f0d7d5d19fa358dc964212af83cbe773af84/src/server/water-map.ts#L367). Hàng trên cho thấy đá viền và bóng cát khác nhau nhưng đường vẫn liền. Hàng dưới đánh dấu mép vùng chặn bằng xanh lơ.
- Đo tâm 17.600 ô 10 × 10 theo cùng ngưỡng màu nước của do.py. Thêm 10, mất 30 tâm nước, cả 40 đã nằm trong vùng chặn. Không có tâm đi được bị nước phủ ở cả hai bản. Chưa kiểm mép từng ô, vật cản khác và nhân vật di chuyển trong game.

### Nền chutuoc

- [Ảnh chồng và so sánh](../../../assets/imagegen/hieu-ung/ban-do-1/chutuoc/doi-chieu.png) · [Prompt và nguồn](../../../assets/imagegen/hieu-ung/ban-do-1/chutuoc/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/chutuoc/kiem-tra.txt) · [WebP](../../../assets/imagegen/hieu-ung/ban-do-1/chutuoc/chutuoc.webp). Một lượt 1600 × 1100 sau đổi cỡ. Hết sọc chéo, đất tối và phẳng hơn. IoU theo mặt nạ màu của đường 93,05%, dung nham bắc 94,30%, nam 93,39%. Ở x 1450 mép dưới đường từ y 268 thành 251.
- Đã đối chiếu 1.558 ô chặn và 51 tâm đạo cụ, chưa tính kích thước đạo cụ. Kiểm lại mép đường và dung nham trong game trước khi chọn. Tiếp tuyetvuc.

### Ghép mép chutuoc và battlefield

Giữ đường và vùng chặn từ nền game, ghép đất từ lượt ImageGen đầu với dải chuyển 24 px. Dùng prompt gốc ở từng mục trên, không gọi vẽ mới. Lấy hai bản ghép dưới đây khi kiểm tiếp. Số đo dùng mặt nạ màu, chưa xác nhận va chạm trong game.

- [Chu Tước](../../../assets/imagegen/hieu-ung/ban-do-1/chutuoc/kiem-mep/chutuoc.webp) · [Mép trước khi ghép](../../../assets/imagegen/hieu-ung/ban-do-1/chutuoc/kiem-mep/edges.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/chutuoc/kiem-mep/stats.txt) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/chutuoc/kiem-mep/compare.py). Trước ghép có 24 tâm ô ngoài lưới chặn mới mang màu dung nham phía bắc và 18 phía nam. Sau ghép cả hai dòng và đường đều lệch 0 điểm ảnh theo mặt nạ. Còn 51 tâm ngoài lưới mang màu dung nham như gốc. Soát thêm các đốm lửa rời trong đất.
- [Battlefield](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/kiem-mep/battlefield.webp) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/kiem-mep/stats.txt) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/battlefield/kiem-mep/compare.py). Đường và ba khe lệch 0 điểm ảnh theo mặt nạ. Tỉ lệ tương phản theo đường chéo ở mẫu đất trống từ 34,59% xuống 27,94%. Còn vài cụm sỏi lặp, cần xem ở cỡ game.

### Nền tuyetvuc

[Prompt và nguồn](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/prompt.txt) · [Đo lượt đầu](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/kiem-tra.txt) · [Gốc, lượt đầu, ghép](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/kiem-mep/preview.png) · [WebP ghép](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/kiem-mep/tuyetvuc.webp) · [Số đo ghép](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/kiem-mep/stats.txt). So với game, lượt đầu có 36 tâm ô mới mang màu nước, một nằm ngoài vùng chặn. Giữ đường và hai hồ gốc, thay tuyết từ lượt đầu bằng [script](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/kiem-mep/compare.py). Ba mặt nạ lệch 0 điểm ảnh. Còn vài vệt tuyết cũ gần mép phải, nhất là phía dưới đầu đường đông. Cần kiểm cả kích thước đạo cụ và va chạm trong game. Tiếp thienvan từ main.

Ưu tiên [bản ghép lần 2](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/lan-2/kiem-mep/tuyetvuc.webp) · [So sánh](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/lan-2/kiem-mep/preview.png) · [Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/lan-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/tuyetvuc/lan-2/kiem-mep/stats.txt). Lượt hai hết vân chéo nhưng trước khi ghép có hai tâm mới mang màu nước ngoài vùng chặn. Sau ghép, hai hồ và vùng đá lát liên thông lớn nhất khớp gốc. Các đốm màu rời cùng ngưỡng với đá lát lệch 7.404 px, gồm các vệt tuyết cũ ở hai đầu đường. Đã xem ảnh tĩnh, chưa thử khi chơi.

### Nền thienvan

[Bản ghép](../../../assets/imagegen/hieu-ung/ban-do-1/thienvan/thienvan.webp) · [Gốc, lượt hai, ghép, chồng tâm đạo cụ](../../../assets/imagegen/hieu-ung/ban-do-1/thienvan/preview.png) · [Prompt và nguồn](../../../assets/imagegen/hieu-ung/ban-do-1/thienvan/prompt.txt) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/thienvan/compare.py) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/thienvan/kiem-tra.txt). Lượt đầu có dải sáng chéo và bụi cỏ lặp. Lượt hai giảm vân nhưng mặt nạ đường lát và vùng tối nối biên lệch lần lượt 12.487 và 23.184 px so với gốc. Giữ hai vùng từ gốc, ghép đất lượt hai với dải chuyển 28 px. Đã đọc lại WebP lossless 1600 × 1100, hai mặt nạ lệch 0 px. Còn vân cũ sát mép. Đã chồng 42 tâm đạo cụ, water-map.ts không có mục thienvan. Chưa kiểm kích thước đạo cụ và va chạm trong game. Tiếp lathien từ main.

### Nền lathien

[Bản ghép](../../../assets/imagegen/hieu-ung/ban-do-1/lathien/lathien.webp) · [So sánh](../../../assets/imagegen/hieu-ung/ban-do-1/lathien/preview.png) · [Prompt và nguồn](../../../assets/imagegen/hieu-ung/ban-do-1/lathien/prompt.txt) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/lathien/compare.py) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/lathien/kiem-tra.txt). Một lượt ImageGen. Sau ghép WebP lossless 1600 × 1100, số điểm khác trên mặt nạ đường, vùng tối nối biên và rêu lần lượt là 2, 6 và 0. Còn vệt cũ sát rêu và vách. Đã chồng 37 tâm đạo cụ, water-map.ts không có mục lathien. Chưa kiểm kích thước và va chạm trong game. Đếm các mã riêng trong [src/client](https://github.com/giathanh/van-hon-van-dao/tree/d976f0d7d5d19fa358dc964212af83cbe773af84/src/client) gồm cả village.json và farm.json, bỏ atlas.json, có 37 mã prop và 30 mã beast như dự kiến.

### Nền dongphugioi

[Bản ghép](../../../assets/imagegen/hieu-ung/ban-do-1/dongphugioi/dongphugioi.webp) · [So sánh](../../../assets/imagegen/hieu-ung/ban-do-1/dongphugioi/preview.png) · [Prompt và nguồn](../../../assets/imagegen/hieu-ung/ban-do-1/dongphugioi/prompt.txt) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/dongphugioi/compare.py) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/dongphugioi/kiem-tra.txt). Một lượt ImageGen. WebP ghép 1600 × 1100 giữ nguyên mặt nạ đường vàng, hai hồ, vùng tối nối biên và rêu. Giữ RGB của 562 ô nước chặn. Số tâm ô mới mang màu nước ngoài vùng chặn giảm từ 7 xuống 0. Đã xem bản so sánh chồng 39 tâm đạo cụ. Còn đá lát cũ sát rêu và vách, vài khe ngắn ở nền mới. Chưa kiểm kích thước và va chạm trong game.

### Mẫu làng và hang

[Game main](https://github.com/giathanh/van-hon-van-dao/blob/d976f0d7d5d19fa358dc964212af83cbe773af84/src/client/main.ts#L542-L583) ghép hai nửa làng `src/client/son-thon/village/ground.jpg` và `ground-east.jpg`, mỗi nửa 2200 × 2500. Soát đường nối x 2200 trên bản ghép trước khi tách hai nửa.

Hang dùng bốn loại ô 64 px. Đã dựng [mẫu ghép](../../../assets/imagegen/hieu-ung/ban-do-1/cave/mau-ghep.png) bằng [script](../../../assets/imagegen/hieu-ung/ban-do-1/cave/reference.py) nhận đường dẫn thư mục atlas của game. Đây là mẫu bố cục cho ImageGen, chưa vẽ V4. Trên nền 1600 × 1100, đường ngang y 574–637, hồ x 1056–1311 và y 736–927, ruộng x 192–447 và y 800–927. Khi vẽ lưu riêng, giữ mẫu ghép và script. Chưa kiểm trong game.

### Nền tiencuong

[Bản ghép](../../../assets/imagegen/hieu-ung/ban-do-1/tiencuong/tiencuong.webp) · [So sánh](../../../assets/imagegen/hieu-ung/ban-do-1/tiencuong/preview.png) · [Prompt và nguồn](../../../assets/imagegen/hieu-ung/ban-do-1/tiencuong/prompt.txt) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/tiencuong/compare.py) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/tiencuong/kiem-tra.txt). Một lượt ImageGen. WebP ghép 1600 × 1100 giữ mặt nạ đường, hai hồ, trời và vách, hoa. Giữ RGB của 675 ô nước chặn, không có tâm mới mang màu nước ngoài vùng chặn. Đã xem bản so sánh chồng 44 tâm đạo cụ. Còn hạt cỏ cũ sát đường, viền hoa và vách, vài mảng sáng mờ. Chưa kiểm kích thước và va chạm trong game. Đã có bản thử cả chín nền bước 2. Tiếp [làng và hang](#mẫu-làng-và-hang).
