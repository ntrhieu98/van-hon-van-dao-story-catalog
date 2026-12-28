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

### Làng và hang lần 1

[Làng ghép chồng](../../../assets/imagegen/hieu-ung/ban-do-1/village/lan-1/chong.png) · [Đường nối](../../../assets/imagegen/hieu-ung/ban-do-1/village/lan-1/noi.png) · [Prompt dùng mau.png](../../../assets/imagegen/hieu-ung/ban-do-1/village/lan-1/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/village/lan-1/kiem-tra.txt). Ghép hai nền main thành mẫu, ImageGen một lượt 1663 × 946 rồi phóng lên 4400 × 2500 và tách bằng tach.py thành ground.jpg và ground-east.jpg. Qua cầu tại x 2200 không thấy sọc. Chênh màu trung bình qua mép 2,90 so với trung vị lân cận 3,26. IoU theo màu nước 72,8%, theo khoảng từ bờ trên tới bờ dưới 84,9% trên 4262 cột. Phân vị 95 của lệch bờ trên và dưới là 29 và 35 px. Cần so vùng va chạm và cỏ ven bờ.

[Hang](../../../assets/imagegen/hieu-ung/ban-do-1/cave/lan-1/nen-hang.png) · [Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/cave/lan-1/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/cave/lan-1/kiem-tra.md). Dùng lượt hai 1600 × 1100. Mép đường lệch tối đa 2 px, hồ 3 px và ruộng 7 px. Còn vân chéo ở nền đá. Chưa thử trong game. Tiếp xác định 37 đạo cụ và vẽ mẫu đầu.

### Đạo cụ đang dùng

[Danh sách 37 mã và số lần xuất hiện theo tệp](../../../assets/imagegen/hieu-ung/ban-do-1/props/ma.tsv) · [Ảnh mẫu theo thứ tự mã](../../../assets/imagegen/hieu-ung/ban-do-1/props/mau.png) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/props/thong-ke.py). Đã đối chiếu [main của game](https://github.com/giathanh/van-hon-van-dao/tree/d976f0d7d5d19fa358dc964212af83cbe773af84/src/client) trừ atlas.json. Có đủ 37 ảnh gốc trong `assets/muse/reference/maps/`. Một số ảnh dính mảnh ô cạnh, ví dụ prop2-2 bên phải và prop3-11 phía trên. Chỉ lấy vật chính làm mẫu. Guồng nước prop4-13 xuất hiện ở cả farm.json và village.json.

### Guồng nước

[Lượt 1](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop4-13/so-sanh-3x.png) · [Prompt 1](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop4-13/prompt.txt) · [Lượt 2](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop4-13/lan-2/so-sanh-3x.png) · [Prompt 2](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop4-13/lan-2/prompt.txt). Hai WebP lossless trong suốt 149 × 150 theo ảnh tham chiếu. Lượt 1 thiếu cỏ trái, đế y ≥ 120 giao/hợp 0,892. Lượt 2 có cỏ và gỗ dịu hơn nhưng đá giữa lớn, đế tăng 11,3%, giao/hợp 0,873. Không thấy viền hồng. Chưa đạt phần đế.

[Ghép thử ở làng](../../../assets/imagegen/hieu-ung/ban-do-1/props/thu-lang.png) theo [cách neo trong game](https://github.com/giathanh/van-hon-van-dao/blob/d976f0d7d5d19fa358dc964212af83cbe773af84/src/client/main.ts#L540-L544). Từ trái sang phải là mẫu, lượt 1, lượt 2. Hàng trên nền gốc, dưới nền thử. Atlas ghi 224 × 225, đặt tâm đáy (2440, 1825), tỷ lệ 0,58. Trên nền thử dòng nước chạm bờ cỏ, chưa nối rõ với hồ. Tiếp kiểm mép nước của nền làng tại đây, căn lại đế theo mẫu trước khi nhân rộng. Chưa thử trong game, không thay atlas.

### Guồng nước và mép hồ

[Prompt lần 3](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop4-13/lan-3/prompt.txt) · [Prompt sửa tiếp](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop4-13/lan-3/thu-2/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop4-13/lan-3/thu-2/so-sanh-3x.png) · [Đo đế](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop4-13/lan-3/thu-2/kiem-tra.txt). Lần 3 đầu có giao/hợp 0,837. Chọn bản thử `prop4-13/lan-3/thu-2/prop4-13.webp`, 149 × 150, giữ cỏ trái. Đế y ≥ 120 từ 2.758 lên 2.768 px (+0,36%), giao/hợp 0,894. Toàn hình hẹp hơn 11 px ở alpha ≥ 128.

[Ghép mẫu, trước và sau](../../../assets/imagegen/hieu-ung/ban-do-1/village/lan-2/doi-chieu-b.png) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/village/lan-2/can-b.py) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/village/lan-2/do-b.txt). Giữ nửa tây lần 1, thử nửa đông `village/lan-2/ground-east-b.png` lưu PNG để tránh nén lại. Căn cục bộ từ nền lần 1, không vẽ mới. Dưới cửa xả x 260–279 của nửa đông, trung vị mép nước từ y 1845 về 1813, gốc 1814,5. Sai lệch tuyệt đối trung vị x 180–339 từ 19 về 4 px. Nước đổ vào hồ khi ghép tâm đáy (2440, 1825), tỷ lệ 0,58. Còn cỏ dưới dòng chảy, chưa thử trong game và ở farm. Tiếp `prop2-0` theo ma.tsv, còn 36 mã.

### Đèn đá prop2-0

[Prompt 1](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-0/prompt.txt) · [Prompt 2](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-0/lan-2/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-0/so-sanh-3x.png) · [Ba nền bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/so-den.png). Cột trái là gốc, giữa lần 1, phải lần 2. Nền sect, thienvan và village lấy ở giữa ảnh để so màu, không phải tọa độ đặt trong game.

Ưu tiên `prop2-0/prop2-0.webp` lần 1 để kiểm tiếp. Đúng 99 × 150, một cụm, hai cửa đèn và hai vòm, tâm đáy x 49 tại y 149. Đá ấm và sáng hơn gốc. Ở y 137 đế gốc rộng 73 px, lần 1 rộng 58 px, lần 2 rộng 53 px. Cần so đế với vùng va chạm khi đặt thật.

### Giếng prop2-2

[Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-2/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-2/so-sanh-3x.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-2/kiem-tra.txt). Dùng thử `prop2-2/prop2-2.webp` 135 × 150, một cụm, đã loại mảnh gỗ rời bên phải. Đủ hai trụ, dây và một gàu. Tâm đáy y 149 lệch 0,5 px. Đá và gỗ sáng hơn gốc, biên rêu ở y 148 lệch tới 14 px. Chưa thử trong game. Tiếp prop2-3.

### Xe prop2-3

[Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-3/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-3/so-sanh-3x.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-3/kiem-tra.txt). Bản thử 150 × 128 liền khối, hai càng, hai tua, hai túi, một bó, hai hòm và một bánh nhìn thấy. Tâm bánh x 109 → 108,5, đáy y 122 → 125. Còn so chỗ bánh chạm đất và màu gỗ sáng hơn gốc.

### Đối chiếu khung game và va chạm

[37 kích thước](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-de/kich-thuoc.tsv) · [Mẫu cắt theo atlas](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-de/mau/) · [Đặt trên bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-de/so.png) · [Tọa độ](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-de/moc.txt) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-de/so.py).

Đọc [atlas](https://github.com/giathanh/van-hon-van-dao/blob/d976f0d7d5d19fa358dc964212af83cbe773af84/src/client/atlas/atlas.json), [vị trí và kích thước đế](https://github.com/giathanh/van-hon-van-dao/blob/d976f0d7d5d19fa358dc964212af83cbe773af84/src/server/scenery.ts) và [lưới 10 px](https://github.com/giathanh/van-hon-van-dao/blob/d976f0d7d5d19fa358dc964212af83cbe773af84/src/server/terrain.ts#L44-L50). Mẫu trong muse đã thu nhỏ. Tiếp các mã sau dùng thêm ảnh trong `kiem-de/mau/` để giữ đúng khoảng trống, nhất là prop3-11, prop4-4, prop4-9. Giữ kích thước gốc của game khi xuất cho atlas.

Cột 1–2 là gốc và V4, cột 3–4 chồng vùng cấm đi riêng của vật. Mô phỏng ở tỉ lệ 0,34 với neo giữa đáy, phóng ảnh kết quả 2×. Đèn lần 1 giữ tâm trên tám ô cấm ở sect, tuyetvuc và dapthien, hai góc đế nhô ra như gốc. Giếng ở dongphugioi và cave có khoảng trống bên phải như gốc, vùng cấm rộng hơn chân giếng. Xe trên sea vẫn có bánh ở mép phải vùng cấm. Chưa chạy game hoặc thử đi quanh vật.

### Thùng gỗ prop2-4

[Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-4/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-4/so-sanh-3x.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-4/kiem-tra.txt) · [Đế trên sea](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-de/thung.png). Đủ ba thùng, nắp, khăn xanh, hai tay nhô và rêu. WebP 150 × 126 liền khối. Đặt vào vùng 215 × 179 tại (0, 1) của khung 217 × 183, đáy y 179 và tâm x 111,5 → 111. Mép phải ở y 153 nhô thêm 9 px. Đã so với 18 ô cấm tại (630, 676), gỗ sáng hơn gốc. Chưa thử khi chơi. Còn 32 mã từ prop2-5, bỏ qua prop4-13.

### Bốn hòm gỗ prop2-5

[Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-5/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-5/so-sanh-3x.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-5/kiem-tra.txt) · [Biển](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-de/sea-5.png). Bốn hòm đủ nẹp và thanh chéo. WebP 150 × 134 và PNG 225 × 201, đáy y 198, tâm x 112,5 → 113,5. Mép trái hàng 170 nhô 10 px, gỗ sáng và rêu xanh hơn. Đã ghép khung atlas tại (162,211) tỉ lệ 0,34 trên 22 ô chặn. Chưa thử trong game.

### Bàn đá prop2-7

[Prompt 1](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-7/prompt.txt) · [Prompt 2](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-7/prompt-2.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-7/so-sanh-3x.png) · [Hai bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-7/thu-ban-do.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-7/kiem-tra.txt). Lượt hai tách hai ghế trước, thu ngang 10% và dọc 6% rồi căn lại. Đủ một bàn, bốn ghế, ba cụm alpha ở PNG atlas 228 × 175 và WebP 150 × 115. [Tâm ghế tại y 120–159](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-de/ghe.txt) lệch ngang khoảng 1,3 và 2,9 px atlas khi đo x 0–74 và 145–227. Chân bàn giữa ngắn hơn 5 px, đá sáng hơn. So trên 18 ô chặn Thiên Vân và 23 ô hang. Chưa thử trong game. Còn 30 mã từ prop2-8, bỏ qua prop4-13.

### Bàn cờ prop2-8

[Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-8/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-8/so-sanh-3x.png) · [Hai bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-8/thu-ban-do.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-8/kiem-tra.txt). Đã đối chiếu bàn đá, hai ghế, bát quân ở ghế phải. PNG atlas 233 × 234 và WebP 149 × 150. Đáy ghế cùng y 198, tâm ngang lệch dưới 2 px, chân bàn giữa ngắn hơn 2 px atlas. Đã chồng 22 ô chặn ở sect và 21 ô Thiên Vân. Đá sáng hơn mẫu, vị trí quân có khác, chưa xác nhận số đường kẻ hay thử va chạm trong game. Tiếp 29 mã từ prop2-9, bỏ qua prop4-13.

### Lư hương prop2-9

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-9/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-9/so-sanh-3x.png) · [Hai bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-9/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-9/kiem-tra.txt). PNG atlas 156 × 234, WebP 100 × 150, một cụm alpha mỗi cỡ. Hai quai, ba chân, một chóp nắp. Chân phải dịch trái 5 px atlas tương ứng 1,7 px bản đồ. Đã chồng 8 ô chặn Chu Tước và 12 ô Động Phủ Giới. Đồng sáng và khói dày hơn mẫu, lề trên nguồn chỉ 4,7%, chưa thấy cụt. Chưa chạy game. Tiếp 28 mã từ prop2-10, bỏ qua prop4-13.

### Cờ prop2-10

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-10/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-10/so-sanh-3x.png) · [Hai bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-10/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-10/kiem-tra.txt). Đã thử cờ đỏ đế đá, PNG 139 × 255 và WebP 82 × 150, mỗi cỡ một cụm alpha. Tâm đế tại y 252 lệch trái 1,69 px atlas, khoảng 0,57 px bản đồ. Mỗi nơi hai ô chặn ở Chiến Trường và Chu Tước. Vạt cờ và tua ngắn hơn, lề nguồn 3,1%. Chưa kiểm trong game. Còn 27 mã từ prop2-11, bỏ qua prop4-13.

### So màu ở đế 18 ảnh

[Trái lần 1, phải lần 2](../../../assets/imagegen/hieu-ung/lam-sach-2/so-vat-lieu/so.png) · [Đo](../../../assets/imagegen/hieu-ung/lam-sach-2/so-vat-lieu/so.txt) · [Script](../../../assets/imagegen/hieu-ung/lam-sach-2/so-vat-lieu/kiem.py). Bảng ghi tên, số điểm thấy được đã đổi, số trong đó có alpha ≥240, mức giảm đỏ tối đa và trung vị. Cả 18 ảnh giữ nguyên alpha, đổi 1.182 điểm thấy được, gồm 1.051 điểm có alpha ≥240. Đề xuất dùng lần 2 để thử trên bản đồ. Viền tím giảm ở bốn gấu áo và đế gỗ, vẫn phân biệt được men lam của chậu, lá xanh và đá xám. Thùng prop4-4 thay đổi rõ nhất, giảm đỏ trung vị 55 ở 210 điểm. Chân thùng và lư prop4-9 còn viền nâu đỏ, building2-10 và building2-12 còn ánh hồng trên nền kem. Giữ cả hai bản để đối chiếu với nền thật.

### Trống prop2-11

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-11/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-11/so-sanh-3x.png) · [Hai bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-11/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-11/kiem-tra.txt). PNG 214 × 248, WebP 129 × 150, mỗi cỡ một cụm alpha. Hai dùi, hai tua, ba chân. Đáy y 232, tâm chân trước lệch trái 1,62 px bản đồ. Dùi nhích lên, da và đồng sáng hơn, lề nguồn 6,3%. Đã so 16 ô chặn Chiến Trường và 17 ô Thiên Cương. Chưa chạy game.

### Lầu chuông prop2-12

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-12/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-12/so-sanh-3x.png) · [Bốn vị trí](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-12/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop2-12/kiem-tra.txt). PNG 208 × 246 và WebP 127 × 150, mỗi cỡ một cụm alpha. Đáy y 244, tâm lệch phải 0,41 px atlas, khoảng 0,14 px bản đồ. Lề nguồn 7,4%. Đủ năm tua, một chuông và một chóp. Chuông ngắn hơn và treo cao hơn mẫu. Gỗ sáng hơn, cỏ chân đế ít hơn. Bảng ma.tsv đếm ba lần trong region.ts, khi đối chiếu scenery.ts có bốn vị trí ở sect, lathien, dapthien và bicanh với 15, 14, 16 và 20 ô chặn. Bí Cảnh dùng nền Lạc Thiên. Chưa chạy game. Còn 25 mã từ prop3-0, bỏ qua prop4-13.

### Độ sáng 12 đạo cụ

[So từng cặp](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-mau/so.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-mau/do-sang.tsv) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-mau/doi-chieu.py). So WebP với mẫu muse tại các điểm cùng có alpha ≥240. Trung vị chênh lệch độ sáng có trọng số trên thang 255 đều dương, từ +4,52 ở cờ đến +28,81 ở guồng nước. Xe gỗ +24,83 và đèn đá +24,06. Cần xem các món này chung trên nền trước khi cân màu vì hình dáng và vị trí chi tiết cũng ảnh hưởng phép đo.

### Thử 12 đạo cụ trên hai nền

[Nền tông môn](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-nen/sect.png) · [Nền làng](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-nen/village.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-nen/do.tsv) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-nen/so.py). Trái là muse, phải là V4, đặt thử cùng vị trí ở 62% cỡ WebP để so màu. Hai cột cuối là trung bình hiệu độ sáng vật trừ nền và trung bình trị tuyệt đối của hiệu đó trên phần alpha ≥240. Đèn đá trên cỏ tông môn giảm tương phản từ 54,8 xuống 39,5. Xe gỗ trên đường đất từ 101,8 xuống 81,4 và guồng nước từ 77,6 xuống 57,3 trên nền này. Còn phân biệt được mái, hai càng xe và vành guồng ở cả hai nền. Giữ màu để kiểm cùng cảnh thật. Vị trí thử không dùng để kết luận va chạm.

### Đèn đá prop3-0

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-0/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-0/so-sanh-3x.png) · [Ba vị trí](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-0/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-0/kiem-tra.txt). PNG 178 × 238, WebP 112 × 150, mỗi cỡ một cụm alpha. Hai vòm, hai mặt đèn và một chóp. Mái ít cong, đá sáng hơn, lề nguồn 9,2%. Hai vị trí làng x 2422 và 3000 có 12 ô chặn mỗi vị trí, Thiên Vân x 767 có 13 ô. Tâm đế lệch trái tối đa 0,93 px bản đồ. Đã xem cả nền cũ và nền thử, chưa chạy game.

### Biển chỉ đường prop3-1

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-1/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-1/so-sanh-3x.png) · [Bốn vị trí](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-1/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-1/kiem-tra.txt). PNG 150 × 229, WebP 98 × 150 đều một cụm alpha. Ba mũi trái–phải–trái, mỗi tấm hai đinh. Gỗ nhạt hơn, chân rộng 56 px ở y 221 so với mẫu 34 px. Lề nguồn 13,2%, dưới 15% trong prompt riêng. Đã so ba vị trí làng gồm x 3561 lật ngang và một vị trí trên nền nông trại dựng theo farm.ts. Lệch tâm đế tối đa 1,99 px ngang và 0,47 px dọc. Chưa chạy game. Còn 23 mã từ prop3-2, bỏ qua prop4-13.

### So đế mười đạo cụ

[Ảnh chồng](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-chan/de.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-chan/do.tsv) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/props/kiem-chan/do.py). So PNG atlas gốc và bản thử đầu mỗi mã có tệp `-atlas.png`, alpha ≥128 ở dải 15% sát đáy vật gốc. Màu kem là phần chung, cam chỉ có ở gốc, xanh chỉ có ở bản thử. Lư hương có độ chồng thấp nhất 71,6%, giếng lần đầu tăng diện tích 24%, bàn đá lệch trọng tâm ngang 3,62 px atlas. Đây là trọng tâm cả dải, khác điểm chạm ba hàng cuối và vị trí va chạm trong game.

### Giếng prop3-2

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-2/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-2/so-sanh-3x.png) · [Làng và nông trại](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-2/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-2/kiem-tra.txt). Một gàu, hai trụ, một xà ngang. PNG 238 × 231 và WebP 150 × 146 đều một cụm alpha. Lề nguồn 13,2%, dưới mục tiêu 15%. Giữ để so. Tâm mép đế lệch phải 1,34 px ở làng (36 ô chặn), trái 3,69 px trên nền dựng lại của nông trại (28 ô). Cần xem lại đá sát đế ở nông trại. Chưa chạy game.

### Xe gỗ prop3-3

[Prompt](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-3/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-3/so-sanh-3x.png) · [Bốn vị trí](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-3/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-3/kiem-tra.txt). PNG 229 × 204 và WebP 150 × 134 đều một cụm alpha. Hai càng, một bao, một cuộn dây. Thiếu đoạn vành bánh xa ló trên thành xe. Lề nguồn 7,1%, cần 15% theo prompt. Gỗ sáng, kém nổi trên nền đá biển. Đã so hai vị trí làng, nông trại và biển, điểm chạm lệch tối đa 0,48 px ngang và 0,92 px dọc, đáy bánh gần lệch ngang tối đa 1,43 px. Chưa chạy game. Sửa vành ở bản riêng, còn 21 mã mới từ prop3-4, bỏ qua prop4-13.

### Kiểm đá giếng ở cỡ bản đồ

[So đế](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-2/kiem-da/de.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-2/kiem-da/do.txt) · [Script](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-2/kiem-da/do.py). Hàng trên là làng, dưới là nông trại. Cam chỉ có ở gốc, xanh chỉ có ở bản thử. Sau khi thu nhỏ bằng Lanczos, alpha ≥128, tâm ba hàng cuối lệch +0,01 px ở làng và +3,04 px ở nông trại. Số −3,69 px trước đây đo ba hàng atlas rồi nhân tỉ lệ. Ở nông trại, viên đá dưới phải làm mép trước rộng hơn, nhưng tâm 15 hàng cuối chỉ lệch +0,06 px, độ chồng 79,3%. Giữ neo, thử thu riêng viên đá này. Chưa chạy game.

### Xe gỗ lần 2

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-3/lan-2/prompt.txt) · [Ba bản](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-3/lan-2/so-sanh-3x.png) · [Bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-3/lan-2/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-3/lan-2/kiem-tra.txt). Đã thêm cung vành xa sau thành trái. Càng, bánh gần, bao, dây và điểm chạm giữ nguyên. Qua bốn vị trí, điểm chạm lệch tối đa 0,48 px ngang và 0,92 px dọc so với atlas. Lề nguồn 8,3%, mục tiêu 15%. Gỗ vẫn nhạt trên đá biển.

### Bốn thùng gỗ prop3-4

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-4/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-4/so-sanh-3x.png) · [Nền làng](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-4/thu-ban-do.png) · [Đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-4/kiem-tra.txt) · [Nguồn thêm lề](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-4/source-le.png). Đủ ba thùng dưới và một trên, bốn nắp, một cụm alpha ở cả PNG 206 × 209 và WebP 148 × 150. Lề nhỏ nhất nguồn 11,2%, sau thêm đệm trong suốt 15,7%. Đã xem hai nền 3× và 27 ô chặn ở làng. Tâm ba hàng đáy atlas quy ra bản đồ lệch trái 1,40 px, không lệch dọc. Chưa chạy game. Đối chiếu ma.tsv còn 20 mã chưa có thư mục từ prop3-5.

### Bốn kiện gỗ prop3-5

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-5/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-5/so-sanh-3x.png) · [Ba vị trí](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-5/thu-ban-do.png) · [Kiểm](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-5/kiem-tra.txt) · [Nguồn thêm lề](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-5/source-le.png). Ba kiện dưới, một trên, đủ bốn nắp. Lề nguồn 6,6%, đệm lại 17,2%. PNG 219 × 220 và WebP lossless 149 × 150 mỗi tệp một cụm alpha. Đã so hai atlas village và canh-chung trong main, 27 và 26 ô chặn ở làng, 13 ở nông trại. Tâm ba hàng đáy quy ra bản đồ lệch tối đa 0,52 px ngang và 0,88 px dọc. region.ts liệt kê battlefield và tuyetvuc, chưa thử trên hai nền này, chưa chạy game.

### Lư hương prop3-6

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-6/prompt.txt) · [Hai nền](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-6/so-sanh-3x.png) · [Ba nền bản đồ](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-6/thu-ban-do.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-6/kiem-tra.txt) · [Nguồn đệm](../../../assets/imagegen/hieu-ung/ban-do-1/props/prop3-6/source-le.png)

Đủ hai quai, ba chân, khói liền và sáng hơn mẫu. Lề nhỏ nhất nguồn 6,25%, thêm đệm đạt trên 15%. Atlas 147 × 226 và WebP lossless 98 × 150 mỗi tệp một cụm alpha. Chân giữa giữ y223, chân phải lệch trái 4,3 và lên 4 px atlas, tương đương 1,46 và 1,36 px bản đồ. So gốc trái với thử phải ở 0,34 trên nền lần 2. Hàng đầu là lư ở sect, hai hàng sau là kiện prop3-5 ở battlefield và tuyetvuc. Hai hàng đầu thử giữa bản đồ, hàng cuối theo scenery-anchors.txt. Chưa kiểm va chạm hay chạy game.
