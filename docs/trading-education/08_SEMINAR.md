# 08. KỊCH BẢN TRÌNH BÀY SEMINAR (45–60 PHÚT) & CÂU HỎI THƯỜNG GẶP

> Tài liệu này được viết theo **văn phong lời dẫn tự nhiên** như một người đang đứng trước phòng và giải thích trực tiếp bằng ngôn ngữ đời thường. Bạn có thể đọc trước 2 lượt và dùng làm khung nói cho buổi seminar **55 phút** (linh hoạt 45–60 phút) mà không cần nhớ bất kỳ thuật ngữ kỹ thuật lập trình nào.

---

## Phần A. Kịch bản trình bày chi tiết (55 phút)

### 1. Mở đầu: Làm quen & đặt mục tiêu (5 phút)

- **Nội dung chính:** Giới thiệu 2 chủ đề của buổi hôm nay (**Sổ lệnh – Orders** và **Quản lý vị thế – Positions**) và 3 câu hỏi cốt lõi mà ai cũng sẽ trả lời được sau buổi chia sẻ.
- **Lời dẫn gợi ý:**
  > *"Chào mọi người. Hôm nay mình sẽ cùng nhau tìm hiểu hai phần quan trọng nhất khi giao dịch hàng hóa phái sinh trên **MXPro**: đó là **Sổ lệnh (Orders)** và **Vị thế (Positions)**. Mình sẽ giải thích hoàn toàn từ con số 0 bằng những ví dụ đời thường, dễ hình dung nhất, rồi đối chiếu thẳng vào những gì người dùng thực sự thấy trên màn hình MXPro. Cuối buổi hôm nay, mục tiêu của mình rất gọn: mọi người chỉ cần trả lời chắc 3 câu hỏi — Tôi đang có lệnh nào? Tôi đang giữ vị thế nào? Và làm sao biết chắc mình đã đóng hết rủi ro chưa?"*
- **Câu chuyển tiếp:** *"Để cả phòng cùng nói chung một ngôn ngữ, trước tiên mình đi qua 5 khái niệm nền tảng nhất trong khoảng 8 phút nhé."*

---

### 2. Kiến thức nền tảng về Trading (8 phút)

- **Nội dung chính:** Hợp đồng phái sinh (không phải mua hàng thật về kho); **Buy/Sell** (hành động) vs. **Long/Short/Flat** (trạng thái); **Order – Fill – Position** (ví dụ 10 ly trà sữa); **Ký quỹ** (không phải mức lỗ tối đa); **Lãi/lỗ tạm tính** vs. **Đã thực hiện**.
- **Lời dẫn gợi ý:**
  > *"Mọi người hãy tưởng tượng mình đang đặt mua **10 ly trà sữa** trên điện thoại. Đơn hàng bạn vừa bấm gửi chính là **Order (Lệnh)**. Quán giao đợt 1 được 4 ly, đợt 2 được 3 ly — mỗi đợt giao đó là một **Fill (Khớp lệnh)**. Còn **7 ly đang nằm ngay trên bàn của bạn** lúc này chính là **Position (Vị thế)**. Rất rõ đúng không? Nếu quán chưa giao ly nào, bạn đã có Order nhưng Position vẫn bằng 0, tức là đang **Flat**!"*
  > *"Còn về **Buy/Sell** và **Long/Short**: Buy và Sell là nút bạn bấm; còn Long (vị thế mua, lãi khi giá tăng) và Short (vị thế bán, lãi khi giá giảm) là thứ bạn đang nắm giữ. Có một cái bẫy rất nhiều người mới dính: cứ nghĩ bấm **Sell** là mở **Short**. Không phải đâu nhé! Nếu bạn đang giữ **Long 2** mà bấm **Sell 2**, đó là hành động **đóng Long về Flat**!"*
  > *"Một lưu ý nữa rất quan trọng: **Ký quỹ (Margin)** là tiền đặt cọc bảo đảm, **không phải** mức lỗ tối đa. Vì có đòn bẩy nên giá chỉ cần biến động một chút cũng tạo ra lãi/lỗ lớn so với tiền ký quỹ."*
- **Ví dụ nhanh viết lên bảng:** Long 2 hợp đồng ở giá 100 (mỗi 1 điểm giá = 10 đơn vị). Giá lên 103 → Lãi tạm tính $+60$ (chưa phải tiền bỏ túi). Giá tụt 98 → Lỗ tạm tính $-40$. Chỉ khi đóng vị thế ở 102 mới chốt Lãi đã thực hiện $+40$ (trước phí).
- **Câu chuyển tiếp:** *"Giờ đã nắm chắc gốc rồi, mình đi vào cánh cửa đầu tiên của mọi giao dịch: **Sổ lệnh (Orders)**."*

---

### 3. Sổ lệnh — Orders (10 phút)

- **Nội dung chính:** Quy trình đặt lệnh (chọn hợp đồng → nhập lệnh → ứng dụng kiểm tra hợp lệ & cảnh báo → xác nhận + PIN → lên sàn chờ khớp); 4 loại lệnh MXPro hỗ trợ (`MARKET`, `LIMIT`, `STOP`, `STOP-LIMIT`) kèm ví dụ giá tại mốc 100; các trạng thái lệnh chính; quy tắc sửa & hủy lệnh.
- **Lời dẫn gợi ý:**
  > *"Mình chiếu ảnh Sổ lệnh thật. Mỗi lệnh là một thẻ, không phải một hàng bảng. Thẻ đầu **Dừng/Mua**, **GTC**, **Từ chối**, KL **0/1**, Giá **- / Giá thị trường**, Giá dừng **1,343.5**: lệnh này khớp 0 hợp đồng, không đụng tới vị thế. Hai thẻ sau **Khớp hết** KL **1/1**. Dòng Giá đọc vế trái là giá khớp, vế phải là giá đặt: **1,342 / 1,342** và **1,343.6 / 1,343.6**."*
  > *"Trên MXPro có đúng **4 loại lệnh**. Mốc giá **100** dưới đây chỉ để nhớ cơ chế, không phải số trên ảnh:"*
  > - *"**Thị trường (MARKET):** Khớp ngay lập tức theo giá tốt nhất đang có. Ưu điểm là nhanh, nhược điểm là có thể bị trượt giá."*
  > - *"**Giới hạn (LIMIT):** Chọn đúng mức giá mình muốn, ví dụ đặt Mua ở 97. Ưu điểm là kiểm soát được giá, nhược điểm là giá không về 97 thì lệnh nằm chờ mãi không khớp."*
  > - *"**Dừng (STOP):** Lệnh ngủ chờ, chạm giá dừng mới thức dậy khớp theo thị trường. Ví dụ đang Long 100 thì đặt Bán STOP ở 96 để cắt lỗ — nhưng khi giá rơi nhanh vẫn có thể trượt xuống 95 mới khớp."*
  > - *"**Dừng – Giới hạn (STOP-LIMIT):** Có 2 mức giá: giá dừng (96) và giá giới hạn (95). Rất nhiều người nghĩ đặt STOP-LIMIT là an toàn tuyệt đối, nhưng nếu giá nhảy gáp từ 97 xuống thẳng 92, lệnh kích hoạt ở 96 nhưng không ai mua giá 95 → **lệnh không khớp được và vị thế vẫn còn mở, lỗ tiếp!**"*
  > *"Về **Sửa và Hủy lệnh**: Bạn chỉ hủy được lệnh đang **Chờ khớp** hoặc **Khớp 1 phần**. Còn lệnh đã **Khớp hết** thì không bao giờ sửa hay hủy được nữa. Và nhớ quy tắc đặc thù trên MXPro: ở tiểu khoản **ACM**, lệnh đang **Khớp 1 phần** không sửa được; còn với lệnh con **Chốt lời / Cắt lỗ (TP/SL)**, bạn chỉ sửa được giá chứ không sửa được khối lượng."*
- **Câu chuyển tiếp:** *"Khi lệnh đã khớp, nó lập tức tạo ra Vị thế. Vậy ta quản lý và đọc màn hình **Vị thế (Positions)** như thế nào?"*

---

### 4. Quản lý vị thế — Positions (10 phút)

- **Nội dung chính:** Vòng đời vị thế; đọc ảnh Vị thế mở (cột **Giá mua** là giá bình quân, chữ **M/B** là chiều, màu KL theo lãi/lỗ); khối lượng đóng được; lãi/lỗ tạm tính và đã thực hiện; đóng cả dòng và đóng một phần qua **Đóng tất cả**.
- **Lời dẫn gợi ý:**
  > *"Mở ảnh Vị thế mở. Dòng **PL1NYF27** ghi **Giá mua 1,343.5**, **Thị giá 1,342.1** màu đỏ, **KL B6** màu xanh, **Lãi/Lỗ 1,129,180** màu xanh. Chữ **B** là Short 6 hợp đồng. Màu xanh là đang lãi. Thị giá màu đỏ vì giá đang dưới giá mở cửa, không phải vì đang lỗ. Cột tên **Giá mua** nhưng với Short thì đó là giá bình quân, không phải là giá mình đã mua."*
  > *"Khối lượng trên cột KL là vị thế ròng. Phần đang nằm trong lệnh chờ không hiện thành cột riêng. Khi phần đóng được về 0, nút đóng cuối dòng biến mất. Sang Sổ lệnh hủy lệnh chờ thì nút đóng hiện lại."*
  > *"Nếu mua 4 hợp đồng giá 100 rồi mua thêm 6 hợp đồng giá 110, giá bình quân trên cột **Giá mua** là **106**, không phải 105, vì bên 110 nhiều hợp đồng hơn."*
  > *"Và nhớ phân biệt **Đóng toàn bộ** với **Đóng một phần**: Đang Long 5 mà bạn đóng 2 thì vẫn còn **Long 3** đang chạy lãi/lỗ chứ chưa phải hết rủi ro đâu nhé."*
- **Câu chuyển tiếp:** *"Bây giờ mình ghép cả hai phần Orders và Positions lại với nhau qua một ví dụ 7 bước — đây là phần 'đắt giá' nhất buổi hôm nay."*

---

### 5. Mối quan hệ Orders – Fills – Positions qua ví dụ 7 bước (8 phút)

- **Nội dung chính:** Dẫn dắt chậm rãi qua bảng 7 bước từ chương `04_MOI_QUAN_HE_ORDERS_POSITIONS.md` (Flat → Đặt Mua 10 → Khớp 4 @ 100 → Khớp 3 @ 102 → Hủy 3 dư → Đặt Bán 5 chỉ khớp 2 → Hủy 3 chờ và đóng sạch 5 còn lại → Flat).
- **Lời dẫn gợi ý:**
  > *"Mọi người theo dõi cùng mình 7 bước này nhé:*
  > - *Bước 2 đặt Mua 10 → Position vẫn bằng **0** vì chưa khớp.*
  > - *Bước 3 khớp 4 giá 100 → ngay lập tức thành **Long 4**.*
  > - *Bước 4 khớp thêm 3 giá 102 → thành **Long 7**, giá bình quân là **100.86**.*
  > - *Bước 5 mình bấm **Hủy 3 hợp đồng còn lại**: Sổ lệnh chuyển thành **Đã huỷ**, nhưng nhìn sang cột Vị thế xem — **Long 7 vẫn còn nguyên!** Hủy lệnh chỉ hủy 3 hợp đồng chưa khớp thôi.*
  > - *Bước 6 mình đặt Bán 5, mới khớp 2 → Vị thế còn **Long 5**, và trên Sổ lệnh vẫn đang treo **3 hợp đồng chờ bán**.*
  > - *Bước 7 muốn đóng sạch để đi ngủ: Phải **hủy 3 hợp đồng đang chờ đó trước** rồi mới đóng đúng 5 hợp đồng còn lại. Chứ quên hủy mà đặt thêm Bán 5 nữa là thành bán 8, vượt quá Long 5 rất nguy hiểm!"*
- **Câu chuyển tiếp:** *"Vậy trên ứng dụng MXPro thực tế, người dùng sẽ thao tác những việc này ở đâu và cần lưu ý gì riêng của MXPro?"*

---

### 6. Thực tế trên MXPro & Tình huống minh họa (9 phút)

- **Nội dung chính:** Bốn tab trên ảnh Quản lý: **Sổ lệnh**, **Vị thế mở**, **Chi tiết vị thế**, **Vị thế đóng** (ảnh cắt còn “Vị thế đó…”). Nhấn đóng vị thế riêng: hệ thống chọn chiều đối ứng và không cho vượt khối lượng còn đóng được. Nút đóng từng dòng không sửa số lượng; đóng một phần trên ACM làm trong **Đóng tất cả**. Chốt các thứ MXPro không có: Trailing Stop, OCO độc lập, đảo chiều nhanh, tự chỉnh đòn bẩy, gắn TP/SL lên vị thế đang mở sẵn.
- **3 tình huống minh họa nhanh:**
  1. **Đã Flat nhưng quên hủy lệnh chờ:** Vừa đóng xong Long 1 thấy Vị thế mở trống nên tắt app, tối giá chạm lệnh Mua Giới hạn cũ → tự mở lại Long 1 ngoài ý muốn.
  2. **Đóng tất cả nhiều vị thế:** Có mã đóng xong, có mã ngoài giờ giao dịch nên thất bại → phải đọc kỹ bảng kết quả xem mã nào còn mở.
  3. **Mạng yếu thấy hai màn hình lệch nhau 1–2 giây:** Sổ lệnh báo Khớp hết nhưng Vị thế mở chưa kịp mất → kéo làm mới màn hình chứ không bấm đóng lặp lại!
- **Câu chuyển tiếp:** *"Đó là toàn bộ những gì cốt lõi nhất. Mình xin chốt lại 3 câu thần chú dễ nhớ trước khi mình cùng hỏi đáp nhé."*

---

### 7. Tổng kết & Hỏi đáp (5–10 phút)

- **3 câu chốt (Takeaways):**
  1. **Đặt lệnh ≠ Có vị thế** — Chỉ khi **Khớp lệnh** mới có vị thế.
  2. **Hủy lệnh ≠ Đóng vị thế** — Hủy lệnh chỉ bỏ phần chưa khớp.
  3. **Flat ≠ Hết việc** — Luôn kiểm tra đủ 3 chỗ: **Vị thế mở = 0**, **Sổ lệnh không còn lệnh chờ**, và **không còn lệnh TP/SL treo**.

---

## Phần B. 12 Câu hỏi thường gặp (Q&A) & Câu trả lời mẫu

### 1. Order và Position khác nhau chỗ nào dễ nhớ nhất?
- **Trả lời ngắn:** **Order** là *yêu cầu mua/bán* bạn gửi đi (có thể chưa khớp), còn **Position** là *số hợp đồng thực tế bạn đang nắm giữ* sau khi lệnh đã khớp. Bạn hủy được Order chưa khớp, nhưng không "hủy" được Position — chỉ có thể **đóng** Position bằng giao dịch ngược chiều.

### 2. Lệnh mới khớp một phần thì vị thế thay đổi ngay chưa?
- **Trả lời ngắn:** **Có, thay đổi ngay lập tức.** Khớp bao nhiêu hợp đồng thì Vị thế mở cập nhật ngay bấy nhiêu, không cần chờ lệnh khớp hết 100%.

### 3. Hủy lệnh có làm mất vị thế đang có không?
- **Trả lời ngắn:** **Không bao giờ.** Nếu lệnh Mua 10 đã khớp 4 rồi bạn bấm Hủy, 6 hợp đồng chưa khớp sẽ bị hủy nhưng **Long 4 đã khớp vẫn giữ nguyên**.

### 4. Vì sao đã đặt lệnh đóng rồi mà vị thế vẫn còn?
- **Trả lời ngắn:** Thường do 1 trong 3 nguyên nhân: (1) Lệnh đóng là lệnh Giới hạn/Dừng **chưa khớp**; (2) Lệnh đóng mới **khớp một phần**; hoặc (3) Lệnh đóng bị **từ chối** (ví dụ ngoài giờ giao dịch).

### 5. Vì sao vị thế đã về 0 (Flat) mà vẫn còn lệnh chờ?
- **Trả lời ngắn:** Vì Sổ lệnh và Vị thế là hai danh sách độc lập; thao tác đóng vị thế trên MXPro **không tự hủy** các lệnh chờ độc lập khác. Nếu không tự hủy, lệnh chờ đó có thể khớp sau và mở lại vị thế mới.

### 6. Vì sao Sổ lệnh và Vị thế mở đôi khi hiển thị lệch nhau vài giây?
- **Trả lời ngắn:** Do hai màn hình cập nhật theo hai nhịp khác nhau; khi mạng yếu có thể trễ vài giây. Bạn chỉ cần **kéo làm mới màn hình** để kiểm tra lại, tuyệt đối không bấm đóng liên tục gây trùng lệnh.

### 7. Làm sao chắc chắn 100% mình đã đóng hết vị thế?
- **Trả lời ngắn:** Kiểm tra đủ **3 nơi**: (1) **Vị thế mở** không còn dòng hợp đồng đó; (2) **Sổ lệnh** không còn lệnh Chờ khớp / Khớp 1 phần / Lệnh treo nào; (3) tab **Vị thế đóng** đã ghi nhận đúng khối lượng tất toán.

### 8. Giá bình quân thay đổi khi nào?
- **Trả lời ngắn:** Khi bạn **mở thêm khối lượng cùng chiều** ở các mức giá khớp khác nhau (tính theo bình quân gia quyền). Còn khi đóng một phần vị thế, giá bình quân phần còn lại giữ nguyên hay đổi phụ thuộc quy tắc hạch toán phía hệ thống máy chủ *(chưa xác minh được từ ứng dụng MXPro)*.

### 9. Đóng một phần nghĩa là gì? Trên MXPro làm cách nào?
- **Trả lời ngắn:** Là chỉ đóng bớt một phần số hợp đồng đang giữ, phần còn lại tiếp tục mở. Trên MXPro: với **MXV/ACM**, bấm **Đóng tất cả** rồi chỉnh giảm số lượng muốn đóng; với **Futures**, thao tác đóng ngay trên dòng vị thế ở giao diện Futures.

### 10. Lệnh STOP-LIMIT có chắc chắn cắt lỗ thoát được vị thế không?
- **Trả lời ngắn:** **Không chắc chắn.** Nếu thị trường nhảy gáp xuyên qua cả giá dừng lẫn giá giới hạn, lệnh kích hoạt nhưng không có người khớp ở mức giá giới hạn đó → vị thế vẫn còn mở.

### 11. Vì sao có lúc nút Đóng trên màn hình Vị thế mở bị ẩn?
- **Trả lời ngắn:** Vì **khối lượng khả dụng để đóng đang bằng 0** (thường do toàn bộ vị thế đang bị khóa bởi một lệnh chờ đối ứng trên Sổ lệnh). Chỉ cần sang Sổ lệnh hủy lệnh chờ đó là nút Đóng sẽ hiện lại.

### 12. MXPro có Trailing Stop, OCO độc lập hay gắn TP/SL cho vị thế đang mở sẵn không?
- **Trả lời ngắn:** **Không** (trong phạm vi đã khảo sát trên ứng dụng MXPro). MXPro hiện hỗ trợ gắn cặp **TP/SL ngay khi đặt lệnh mở mới**, không có Trailing Stop, không có loại lệnh OCO độc lập, không có nút đảo chiều nhanh và không tự chỉnh đòn bẩy.
