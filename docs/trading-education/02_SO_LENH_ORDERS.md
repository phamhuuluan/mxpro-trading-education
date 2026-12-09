# 02. HIỂU VỀ SỔ LỆNH (ORDERS)

> Chương này lấy **ảnh chụp màn Sổ lệnh thật** của MXPro làm chuẩn giao diện. Ảnh chụp lúc **21:35 ngày 08/12/2026**, tiểu khoản **ACM**. Mọi nhãn, thứ tự và con số trong các mục “trên ảnh” đều đọc từ ảnh đó.
>
> Con số trên ảnh dùng để tập đọc màn hình. Đây không phải khuyến nghị mua hoặc bán.
>
> Phần kiến thức loại lệnh (Thị trường, Giới hạn, Dừng, Dừng – Giới hạn) là cơ chế ứng dụng MXPro. Những thao tác **không xuất hiện trên ảnh** được ghi rõ *Có trên ứng dụng, không có trong ảnh* hoặc `[CẦN XÁC MINH]`.

---

## 1. Toàn cảnh màn hình Sổ lệnh

![Màn Sổ lệnh MXPro, tiểu khoản ACM, 21:35 ngày 08/12/2026](images/so-lenh.png)

| Số | Khu vực trên ảnh | Nhìn thấy gì |
|---|---|---|
| ① | Thanh trên | Giờ **21:35**, bộ chọn tiểu khoản **ACM**, chuông thông báo **99+**. Dải **DEBUG** ở góc là dấu bản dựng, không phải nút giao dịch. |
| ② | Thanh tab của mục Quản lý | **Sổ lệnh** (đang chọn, gạch xanh), **Vị thế mở**, **Chi tiết vị thế**, và tab thứ tư bị cắt còn **Vị thế đó…**. Nhãn đầy đủ của tab thứ tư trong ứng dụng là **Vị thế đóng**. |
| ③ | Dãy chip trạng thái | **Tất cả** (đang chọn), **Chờ khớp**, **Khớp 1 phần**, **Khớp hết**. Dãy này cuộn ngang; ảnh dừng ở chip Khớp hết. |
| ④ | Hàng thao tác | **Bộ lọc** bên trái, **Hủy tất cả** màu đỏ bên phải. |
| ⑤ | Danh sách lệnh | Mỗi lệnh là **một thẻ**, không phải một hàng của bảng nhiều cột. Ảnh có 3 thẻ, cùng mã **PL1NYF27**. |
| ⑥ | Thanh dưới | **Tài sản**, **Bảng giá**, **Giao dịch**, **Quản lý** (đang chọn), **Menu**. Nút tròn xanh là lối vào màn **Giao dịch**. |

Ba thẻ trên ảnh là **ba lệnh riêng**, đặt gần nhau lúc 17:42. Không đọc chúng như ba trạng thái liên tiếp của cùng một lệnh.

---

## 2. Khu vực lọc và nút Hủy tất cả

![Chip trạng thái, Bộ lọc và Hủy tất cả](images/so-lenh-chip.png)

### Chip đang hiện trên ảnh

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Tất cả**, **Chờ khớp**, **Khớp 1 phần**, **Khớp hết** |
| Ý nghĩa | Bấm một chip để chỉ xem lệnh thuộc trạng thái đó. **Tất cả** bỏ lọc theo trạng thái. |
| Cách đọc | Chip **Tất cả** nền xanh là chip đang bật. Vì vậy danh sách bên dưới gồm nhiều trạng thái, không chỉ lệnh đang chờ. |
| Ví dụ | Ảnh đang bật **Tất cả**, nên cùng lúc thấy thẻ **Từ chối** và hai thẻ **Khớp hết**. |
| Lưu ý | **Từ chối** có trên thẻ lệnh nhưng không nằm trong bốn chip đầu của ảnh. Chip là bộ lọc, nhãn trên thẻ là trạng thái của từng lệnh. |

### Chip nằm ngoài khung ảnh

Dãy chip cuộn tiếp. Ứng dụng còn có chip **Từ chối**, **Đã huỷ**, **Chờ hủy**, **Chờ gửi**, **Đã gửi**, **Chờ sửa**, **Đã sửa**. Trạng thái **Lệnh treo** có thể hiện trên thẻ, nhưng không có chip lọc riêng. *Có trên ứng dụng, không có trong ảnh.*

### Bộ lọc

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Bộ lọc** |
| Ý nghĩa | Mở màn lọc thêm (mã hợp đồng, chiều Mua/Bán, loại lệnh, khoảng ngày). |
| Cách đọc | Nút nằm bên trái hàng thao tác, cạnh biểu tượng phễu. |
| Ví dụ | Ảnh không mở màn này, nên không kết luận bộ lọc nào đang được áp ngoài chip **Tất cả**. |
| Lưu ý | `[CẦN XÁC MINH]` ảnh không cho thấy màn Bộ lọc đang mở. Không mô tả các ô bên trong từ ảnh này. |

### Hủy tất cả

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Hủy tất cả** |
| Ý nghĩa | Gửi yêu cầu hủy các lệnh còn phần chờ, trong phạm vi bộ lọc đang xem. |
| Cách đọc | Chữ đỏ bên phải, cùng hàng với **Bộ lọc**. |
| Ví dụ | Ba thẻ trong ảnh là **Từ chối** và **Khớp hết**. Những trạng thái này không còn phần chờ để hủy. Nếu danh sách đang tải không có lệnh **Chờ khớp** hoặc **Khớp 1 phần**, ứng dụng báo *Không có lệnh nào có thể hủy*. |
| Lưu ý | Hủy lệnh chỉ bỏ phần **chưa khớp**. Phần đã khớp vẫn là giao dịch đã xong. Ảnh không chụp hộp thoại xác nhận. Hộp thoại đó hỏi hủy các lệnh đang chờ và yêu cầu mã PIN. *Có trên ứng dụng, không có trong ảnh.* |

---

## 3. Một thẻ lệnh gồm những gì

Sổ lệnh **không có hàng cột** kiểu bảng tính. Mỗi lệnh là một thẻ. Thứ tự từ trên xuống, đúng như ảnh:

1. Mã hợp đồng.
2. Ba nhãn: **Loại/Chiều**, **Hiệu lực**, **Trạng thái**.
3. **KL** — số đã khớp / số đã đặt.
4. **Giá** — số bên trái là giá đã khớp, số bên phải là giá đã đặt (riêng lệnh Dừng chưa có giá khớp thì vế phải là chữ **Giá thị trường**).
5. **Giá dừng** — chỉ hiện khi lệnh có giá dừng lớn hơn 0.
6. **Thời gian đặt**.

Ba thẻ trong ảnh **không có** biểu tượng sửa hoặc hủy từng lệnh. Hai biểu tượng đó chỉ gắn lên thẻ đang **Chờ khớp** hoặc **Khớp 1 phần**. *Có trên ứng dụng, không có trong ảnh.*

Chạm vào thân thẻ mở hộp **Chi tiết lệnh**. Ảnh không mở hộp đó. *Có trên ứng dụng, không có trong ảnh.* `[CẦN XÁC MINH]` ảnh không cho thấy các dòng phí, thuế và từng lần khớp bên trong hộp chi tiết.

---

## 4. Đọc từng thành phần

### 4.1. Mã hợp đồng

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | Mã nằm đầu thẻ, ví dụ **PL1NYF27**. Ảnh không ghi chữ “Mã HĐ” trên thẻ. |
| Ý nghĩa | Hợp đồng mà lệnh này mua hoặc bán. |
| Cách đọc | Cả ba thẻ đều ghi **PL1NYF27**. Đó là cùng một mã, vẫn là ba lệnh khác nhau. |
| Ví dụ | **PL1NYF27** |
| Lưu ý | Mã trên Sổ lệnh là mã của **lệnh**. Mã trên Vị thế mở là mã của **vị thế đang giữ**. Trùng mã không có nghĩa một thẻ lệnh tạo ra cả vị thế. |

### 4.2. Nhãn loại lệnh và chiều

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | Ghép `Loại/Chiều`. Ảnh có **Dừng/Mua**, **Giới hạn/Mua**, **Giới hạn/Bán**. |
| Ý nghĩa | Loại là cách lệnh chờ giá. Chiều là hành động **Mua** hoặc **Bán**, chưa phải Long hay Short. |
| Cách đọc | **Mua** màu xanh dương. **Bán** màu đỏ. Màu này theo chiều lệnh, không theo lãi lỗ. |
| Ví dụ | **Giới hạn/Bán** = lệnh giới hạn, chiều bán. |
| Lưu ý | **Bán** khi tài khoản đang Flat thì mở Short. **Bán** khi đang Long thì có thể là đóng Long. Thẻ lệnh không ghi mục đích mở hay đóng. |

Bốn loại lệnh của MXPro và chữ trên nhãn:

| Loại | Chữ trên nhãn | Có trong ảnh này? |
|---|---|---|
| Thị trường (MARKET) | **Thị trường** | Không |
| Giới hạn (LIMIT) | **Giới hạn** | Có: một thẻ Mua, một thẻ Bán |
| Dừng (STOP) | **Dừng** | Có: một thẻ Mua |
| Dừng – Giới hạn (STOP-LIMIT) | **Dừng - Giới hạn** | Không |

### 4.3. Nhãn hiệu lực

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | Mã hiệu lực, không phải câu tiếng Việt. Ảnh có **GTC** và **DAY**. |
| Ý nghĩa | Lệnh còn sống đến khi nào nếu chưa khớp hết. |
| Cách đọc | **DAY** = hết hiệu lực khi hết phiên trong ngày. **GTC** = giữ đến khi khớp hết hoặc bị hủy. |
| Ví dụ | Thẻ **Giới hạn/Bán** ghi **DAY**. Hai thẻ kia ghi **GTC**. |
| Lưu ý | Ảnh không có **GTD**, **IOC**, **FOK**. Các mã đó có trong ứng dụng khi hợp đồng cho phép, và **GTD** hiện bằng ngày hết hạn thay vì chữ GTD. *Có trên ứng dụng, không có trong ảnh.* |

### 4.4. Nhãn trạng thái

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | Nhãn thứ ba trên thẻ. Ảnh có **Từ chối** (đỏ) và **Khớp hết** (xanh). |
| Ý nghĩa | Lệnh đang ở đâu trong vòng đời: còn chờ, đã khớp một phần, khớp hết, bị từ chối, đã hủy, hoặc đang chuyển trạng thái. |
| Cách đọc | Đọc nhãn này trước khi đọc KL. Cùng KL `1/1` nhưng nếu nhãn là **Khớp hết** thì lệnh đã xong; nhãn **Từ chối** với KL `0/1` thì chưa có hợp đồng nào khớp. |
| Ví dụ | Thẻ 1: **Từ chối**. Thẻ 2 và thẻ 3: **Khớp hết**. |
| Lưu ý | **Từ chối** là lệnh không được nhận. **Đã huỷ** là lệnh đã được nhận rồi phần chờ bị hủy hoặc hết hạn. Ảnh không có thẻ **Đã huỷ**. |

### 4.5. KL

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **KL** |
| Ý nghĩa | `đã khớp / khối lượng đặt`. |
| Cách đọc | Vế trái là số hợp đồng đã khớp. Vế phải là số hợp đồng ghi trên lệnh. |
| Ví dụ | **0/1** = đặt 1, chưa khớp hợp đồng nào. **1/1** = đặt 1, đã khớp đủ 1. |
| Lưu ý | KL trên thẻ là của **lệnh**, không phải khối lượng vị thế. Vị thế **B6** ở màn kia là 6 hợp đồng đang giữ, không phải cộng ba thẻ `0/1 + 1/1 + 1/1`. |

Một lệnh đặt nhiều hợp đồng có thể hiện **4/10** khi mới khớp 4. Nhãn lúc đó là **Khớp 1 phần**. Phần 4 đã là giao dịch xong; phần 6 vẫn chờ. Ảnh này không có thẻ **Khớp 1 phần**. Chip lọc chứng minh trạng thái đó có trên màn hình; diễn biến khớp từng phần không được chụp lại. `[CẦN XÁC MINH]` ảnh không cho thấy một lệnh đang dở dang.

### 4.6. Giá

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Giá** |
| Ý nghĩa | Hai vế, ngăn bởi dấu `/`. |
| Cách đọc | **Vế trái = giá đã khớp.** **Vế phải = giá đã đặt.** Nếu chưa có giá khớp, vế trái là dấu `-`. |
| Ví dụ | **1,342 / 1,342** = khớp tại 1,342 và giá đặt cũng là 1,342. **- / Giá thị trường** = chưa có giá khớp; lệnh Dừng khi kích hoạt sẽ khớp theo giá thị trường. |
| Lưu ý | Đừng đọc ngược thành “giá đặt / giá khớp”. Với lệnh Giới hạn chưa khớp, ứng dụng hiện `- / giá đặt`. Ảnh không có thẻ Giới hạn đang chờ nên không minh họa dạng đó. |

Riêng lệnh **Dừng** và **Dừng - Giới hạn** đã có giá khớp, vế trái vẫn là giá khớp và vế phải vẫn là giá đặt. *Có trên ứng dụng, không có trong ảnh.*

### 4.7. Giá dừng

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Giá dừng** |
| Ý nghĩa | Mức giá kích hoạt của lệnh Dừng hoặc Dừng – Giới hạn. |
| Cách đọc | Dòng này chỉ xuất hiện khi lệnh có giá dừng. Thẻ Giới hạn trên ảnh không có dòng này. |
| Ví dụ | Thẻ **Dừng/Mua** ghi **Giá dừng 1,343.5**. |
| Lưu ý | Giá dừng không phải giá đã khớp. Thẻ đó KL **0/1** và trạng thái **Từ chối**, nên 1,343.5 chưa tạo ra giao dịch. |

### 4.8. Thời gian đặt

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Thời gian đặt** |
| Ý nghĩa | Thời điểm lệnh được ghi nhận, dạng `ngày/tháng/năm - giờ:phút:giây`. |
| Cách đọc | So với đồng hồ trên điện thoại. Đồng hồ ảnh là **21:35**, trong khi lệnh đặt lúc **17:42**. |
| Ví dụ | **08/12/2026 - 17:42:43** và **08/12/2026 - 17:42:42**. |
| Lưu ý | Đây là giờ đặt, không phải giờ khớp. Ảnh không có dòng **Thời gian khớp**. Dòng đó nằm trong chi tiết lệnh. *Có trên ứng dụng, không có trong ảnh.* |

---

## 5. Đọc ba thẻ trên ảnh

### Thẻ 1 — Dừng/Mua, bị từ chối

![Thẻ Dừng/Mua trạng thái Từ chối](images/so-lenh-the-1.png)

| Dòng | Giá trị | Đọc thành câu |
|---|---|---|
| Mã | PL1NYF27 | Lệnh trên hợp đồng PL1NYF27. |
| Nhãn | Dừng/Mua · GTC · Từ chối | Lệnh dừng chiều mua, hiệu lực đến khi hủy, bị từ chối. |
| KL | 0/1 | Đặt 1 hợp đồng, khớp 0. |
| Giá | - / Giá thị trường | Chưa có giá khớp. Nếu được nhận, lệnh dừng mua sẽ khớp theo giá thị trường sau khi giá chạm mức dừng. |
| Giá dừng | 1,343.5 | Mức kích hoạt đã nhập. |
| Thời gian đặt | 08/12/2026 - 17:42:43 | |

Lệnh **Từ chối** không thêm và không bớt vị thế. Muốn biết lý do, mở chi tiết lệnh. Ảnh không hiện lý do. `[CẦN XÁC MINH]` nguyên nhân từ chối của đúng lệnh này.

### Thẻ 2 — Giới hạn/Mua, khớp hết

![Thẻ Giới hạn/Mua trạng thái Khớp hết](images/so-lenh-the-2.png)

| Dòng | Giá trị | Đọc thành câu |
|---|---|---|
| Mã | PL1NYF27 | Cùng hợp đồng, lệnh khác. |
| Nhãn | Giới hạn/Mua · GTC · Khớp hết | Lệnh giới hạn chiều mua, đã khớp đủ. |
| KL | 1/1 | Đặt 1, khớp 1. |
| Giá | 1,342 / 1,342 | Khớp tại 1,342, đúng giá đặt 1,342. |
| Thời gian đặt | 08/12/2026 - 17:42:43 | |

**Khớp hết** thì không sửa và không hủy được. Muốn thoát hợp đồng đã khớp, dùng đóng vị thế hoặc lệnh đối ứng, không dùng **Hủy tất cả**.

Nếu lúc đặt lệnh tài khoản đang Flat, lệnh Mua khớp sẽ mở Long. Ảnh không chụp vị thế ngay trước 17:42:43, nên không kết luận thẻ này đã mở Long hay đã đóng một phần Short. `[CẦN XÁC MINH]`

### Thẻ 3 — Giới hạn/Bán, khớp hết

![Thẻ Giới hạn/Bán trạng thái Khớp hết](images/so-lenh-the-3.png)

Nút **Giao dịch** màu xanh che một phần chữ giá ở góc dưới; giá đầy đủ của lệnh này là **1,343.6 / 1,343.6**.

| Dòng | Giá trị | Đọc thành câu |
|---|---|---|
| Mã | PL1NYF27 | Cùng hợp đồng, lệnh thứ ba. |
| Nhãn | Giới hạn/Bán · DAY · Khớp hết | Lệnh giới hạn chiều bán, hiệu lực trong ngày, đã khớp đủ. |
| KL | 1/1 | Đặt 1, khớp 1. |
| Giá | 1,343.6 / 1,343.6 | Khớp tại 1,343.6, đúng giá đặt. |
| Thời gian đặt | 08/12/2026 - 17:42:42 | Sớm hơn hai thẻ kia một giây. |

**Giới hạn/Bán** là chiều của lệnh. Không tự suy ra vị thế hiện tại là Short chỉ vì có một lệnh bán đã khớp. Vị thế hiện tại xem ở tab **Vị thế mở**.

---

## 6. Theo dõi lệnh đang chờ

Ảnh đang bật chip **Tất cả** và không có thẻ **Chờ khớp**. Cách theo dõi khi có lệnh chờ:

1. Bấm chip **Chờ khớp** để chỉ còn lệnh đã lên sàn mà chưa khớp hợp đồng nào. KL của lệnh đó có dạng **0/n**.
2. Bấm chip **Khớp 1 phần** để xem lệnh đã khớp một phần và vẫn còn phần chờ. KL có dạng **đã khớp/đã đặt**, với vế trái lớn hơn 0 và nhỏ hơn vế phải.
3. Lệnh chờ **Dừng** hiện thêm dòng **Giá dừng**. Dòng **Giá** khi chưa khớp là **- / Giá thị trường**.
4. Lệnh chờ **Giới hạn** không có dòng Giá dừng. Dòng **Giá** khi chưa khớp là **- / giá đặt**.

Khi lệnh còn **Chờ khớp** hoặc **Khớp 1 phần**, góc phải thẻ có biểu tượng sửa và biểu tượng hủy. *Có trên ứng dụng, không có trong ảnh.*

Trên tiểu khoản **ACM** (đúng tiểu khoản của ảnh):

- Lệnh **Khớp 1 phần** hủy được phần còn chờ, **không sửa** được.
- Một số lệnh **Dừng** và **Dừng - Giới hạn** trên ACM cũng bị khóa sửa.
- Lệnh con chốt lời / cắt lỗ chỉ sửa được giá; ô khối lượng bị khóa.

*Có trên ứng dụng, không có trong ảnh.* Ảnh không có lệnh chờ nên không minh họa được nút sửa.

Lệnh **Khớp hết**, **Từ chối**, **Đã huỷ** không còn nút sửa hoặc hủy. Ba thẻ trong ảnh thuộc hai trạng thái đầu.

---

## 7. Khớp một phần, khớp hết, từ chối, hủy

| Trạng thái trên MXPro | KL điển hình | Vị thế | Sửa / hủy từng lệnh | Có trong ảnh? |
|---|---|---|---|---|
| **Chờ gửi** | 0/n | Chưa đổi | Không | Không |
| **Đã gửi** | 0/n | Chưa đổi | Không | Không |
| **Chờ khớp** | 0/n | Chưa đổi | Có | Chip có; thẻ không có |
| **Khớp 1 phần** | k/n, với 0 < k < n | Đổi theo đúng phần đã khớp | Hủy phần chờ được. Sửa: ACM không sửa lệnh đã khớp một phần | Chip có; thẻ không có |
| **Khớp hết** | n/n | Đổi theo toàn bộ lệnh | Không | Có, hai thẻ |
| **Chờ hủy** | Phần chờ còn có thể kịp khớp | Phần đã khớp vẫn giữ | Không, chờ kết quả | Không |
| **Đã huỷ** | Phần đã khớp giữ nguyên, phần chờ về 0 | Chỉ còn phần đã khớp | Không | Không |
| **Từ chối** | 0/n | Không đổi | Không | Có, một thẻ |
| **Lệnh treo** | Tùy lệnh điều kiện | Chưa kích hoạt thì chưa khớp | Không hủy/sửa như lệnh đang nằm chờ trên sàn | Không |
| **Chờ sửa** | Giữ đến khi sàn trả kết quả | Chưa đổi vì việc sửa | Không | Không |
| **Đã sửa** | Theo thông số mới | Chưa đổi nếu vẫn chưa khớp | Theo trạng thái sau khi sửa | Không |

**Hủy lệnh đã khớp một phần** chỉ hủy phần chưa khớp. Ví dụ KL **4/10** rồi hủy: lệnh chuyển **Đã huỷ**, lịch sử vẫn là 4 hợp đồng đã khớp, vị thế của 4 hợp đồng đó không biến mất.

**Khớp hết** không hoàn tác bằng nút hủy. Thoát vị thế bằng đóng vị thế hoặc lệnh ngược chiều.

---

## 8. Bốn loại lệnh — cơ chế, lấy mốc giá 100

Phần này là cách lệnh hoạt động trên MXPro. Mốc **100** là ví dụ học, không phải giá trên ảnh. Giá thật trên ảnh là **1,342**, **1,343.5** và **1,343.6**.

### 8.1. Thị trường

Khớp ngay theo giá đang có trên sàn. Không nhập giá. Trên thẻ, dòng Giá có dạng `giá khớp / Giá thị trường`. Ưu tiên tốc độ. Giá khớp có thể khác giá nhìn thấy lúc bấm, khi thị trường chạy nhanh.

### 8.2. Giới hạn

Chỉ khớp ở giá đặt hoặc tốt hơn: mua không đắt hơn giá đặt, bán không rẻ hơn giá đặt. Hai thẻ **Giới hạn** trên ảnh đã khớp đúng giá đặt (**1,342** và **1,343.6**).

Nếu giá không chạm mức đặt, lệnh nằm **Chờ khớp** với KL **0/n**. Đó là rủi ro không được khớp.

Đặt mua giới hạn cao hơn giá thị trường, hoặc bán giới hạn thấp hơn giá thị trường, ứng dụng hiện cảnh báo trước khi gửi. *Có trên ứng dụng, không có trong ảnh.*

### 8.3. Dừng

Lệnh nằm chờ đến khi giá chạm **Giá dừng**, rồi được đưa đi khớp theo giá thị trường. Thẻ **Dừng/Mua** trên ảnh có Giá dừng **1,343.5**, nhưng trạng thái **Từ chối** và KL **0/1**, nên mức 1,343.5 không được kích hoạt.

Quy tắc gửi trên MXPro, gọi giá thị trường hiện tại là P:

- **Mua Dừng:** Giá dừng phải cao hơn P.
- **Bán Dừng:** Giá dừng phải thấp hơn P.

Giá khớp sau khi kích hoạt có thể trượt khỏi giá dừng. Ứng dụng có thể ẩn loại lệnh này theo cấu hình hợp đồng. `[CẦN XÁC MINH]` ảnh không cho thấy hợp đồng PL1NYF27 lúc đó có đang cho đặt lệnh Dừng mới hay không; chỉ thấy một lệnh Dừng đã bị từ chối.

### 8.4. Dừng – Giới hạn

Cần hai mức: **Giá dừng** để kích hoạt, và giá giới hạn cho lệnh giới hạn sinh ra sau đó.

- **Mua:** giá giới hạn ≥ giá dừng > giá thị trường.
- **Bán:** giá giới hạn ≤ giá dừng < giá thị trường.

Khi giá nhảy qua cả hai mức, lệnh có thể đã kích hoạt mà vẫn không khớp. Vị thế cần cắt lúc đó vẫn còn mở. Ảnh không có thẻ **Dừng - Giới hạn**.

---

## 9. Kiểm tra hiểu bài

> Ảnh Sổ lệnh đang bật chip **Tất cả**. Thẻ đầu ghi **Dừng/Mua**, **GTC**, **Từ chối**, KL **0/1**, Giá **- / Giá thị trường**, Giá dừng **1,343.5**. Thẻ này đã làm vị thế PL1NYF27 thay đổi chưa?
>
> **Đáp án:** Chưa. KL **0/1** nghĩa là chưa khớp hợp đồng nào, và **Từ chối** nghĩa là lệnh không được nhận. Giá dừng 1,343.5 chỉ là mức đã nhập, không phải giá khớp. Vị thế chỉ đổi khi có khớp lệnh. Vị thế đang giữ xem ở tab **Vị thế mở**, không cộng từ các thẻ Sổ lệnh.
