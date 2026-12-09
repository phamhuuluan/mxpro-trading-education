# 03. HIỂU VỀ VỊ THẾ (POSITIONS)

> Chương này lấy **ảnh chụp màn Vị thế mở thật** làm chuẩn giao diện. Ảnh chụp cùng thời điểm với Sổ lệnh: **21:35 ngày 08/12/2026**, tiểu khoản **ACM**, một dòng vị thế **PL1NYF27**.
>
> Con số trên ảnh dùng để tập đọc màn hình, không phải khuyến nghị giao dịch.
>
> Cột nào không có trên ảnh thì không được thêm vào. Phần đóng vị thế bên trong hộp thoại được ghi *Có trên ứng dụng, không có trong ảnh*.

---

## 1. Toàn cảnh màn hình Vị thế mở

![Màn Vị thế mở MXPro, tiểu khoản ACM, 21:35 ngày 08/12/2026](images/vi-the-mo.png)

| Số | Khu vực | Nhìn thấy gì |
|---|---|---|
| ① | Thanh trên | Giờ **21:35**, tiểu khoản **ACM**, chuông **99+**. |
| ② | Thanh tab | **Sổ lệnh**, **Vị thế mở** (đang chọn), **Chi tiết vị thế**, tab thứ tư bị cắt **Vị thế đó…** (nhãn đầy đủ: **Vị thế đóng**). |
| ③ | Thẻ tổng | **Tổng giá trị vốn** **78,180,000 VND**, bên dưới **1,129,180** và **1.44%** màu xanh. |
| ④ | Hàng thao tác | **Bộ lọc** bên trái, **Đóng tất cả** màu đỏ bên phải. |
| ⑤ | Bảng vị thế | Năm cột: **Mã HĐ**, **Giá mua**, **Thị giá**, **KL**, **Lãi/Lỗ**, rồi nút đóng ở cuối dòng. |
| ⑥ | Dòng dữ liệu | Một dòng **PL1NYF27**. Phần dưới ảnh trống: không có dòng thứ hai trong khung hình. |
| ⑦ | Thanh dưới | **Quản lý** đang được chọn. |

Màn này là **bảng**, khác với Sổ lệnh là **danh sách thẻ**.

---

## 2. Thẻ tổng vốn và bảng vị thế

![Tổng giá trị vốn và lãi/lỗ tạm tính](images/vi-the-tong-von.png)

![Bộ lọc, Đóng tất cả, tiêu đề cột và dòng PL1NYF27](images/vi-the-bang.png)

Ảnh chỉ có **một dòng**. Không suy ra rằng tiểu khoản chỉ có đúng một hợp đồng ngoài khung hình; phần danh sách phía dưới trong ảnh là nền đen.

---

## 3. Đọc từng thành phần trên ảnh

### 3.1. Tab Vị thế mở

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Vị thế mở** |
| Ý nghĩa | Danh sách hợp đồng đang nắm giữ sau khi lệnh đã khớp. Khối lượng ròng bằng 0 thì hợp đồng không còn dòng ở tab này (trạng thái Flat với mã đó). |
| Cách đọc | Tab có gạch xanh là tab đang mở. Ảnh đang đứng ở **Vị thế mở**, không phải Sổ lệnh. |
| Ví dụ | Dòng **PL1NYF27** đang còn vị thế. |
| Lưu ý | Hết dòng vị thế chưa có nghĩa là hết lệnh chờ. Lệnh chờ nằm ở tab **Sổ lệnh**. |

### 3.2. Tổng giá trị vốn

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Tổng giá trị vốn** |
| Ý nghĩa | Tổng **ký quỹ yêu cầu** của các vị thế đang mở trên tab này. Ứng dụng cộng trường ký quỹ yêu cầu của từng vị thế. |
| Cách đọc | Số lớn bên phải, kèm đơn vị **VND**. |
| Ví dụ | **78,180,000 VND** |
| Lưu ý | Đây không phải số dư tiền mặt ở tab **Tài sản**, và không phải giá trị danh nghĩa của cả hợp đồng. Ảnh không tách ký quỹ ban đầu và ký quỹ duy trì. `[CẦN XÁC MINH]` ảnh không cho thấy ký quỹ này chiếm bao nhiêu phần trăm sức mua. |

### 3.3. Số lãi/lỗ và phần trăm trên thẻ tổng

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | Không có nhãn chữ. Nằm ngay dưới tổng vốn: một số tiền và một số phần trăm. |
| Ý nghĩa | Tổng **lãi/lỗ tạm tính** của các vị thế đang mở, và tỷ lệ số đó so với **Tổng giá trị vốn**. |
| Cách đọc | Xanh khi tổng lãi/lỗ ≥ 0. Đỏ khi tổng lỗ. Phần trăm = tổng lãi/lỗ ÷ tổng giá trị vốn × 100. |
| Ví dụ | **1,129,180** và **1.44%**. Kiểm tra: 1,129,180 ÷ 78,180,000 ≈ **1.44%**. |
| Lưu ý | Vì ảnh chỉ có một dòng, số trên thẻ tổng trùng số cột **Lãi/Lỗ** của dòng đó. Khi có nhiều dòng, thẻ tổng là cộng của các dòng, không phải của một mã. |

### 3.4. Bộ lọc

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Bộ lọc** |
| Ý nghĩa | Lọc danh sách vị thế. Ảnh không mở màn lọc. |
| Cách đọc | Bên trái, dưới thẻ tổng. |
| Ví dụ | Dòng **PL1NYF27** đang hiện, nên mã này không bị lọc khỏi danh sách. |
| Lưu ý | `[CẦN XÁC MINH]` các ô trong màn Bộ lọc không có trên ảnh. |

### 3.5. Đóng tất cả

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Đóng tất cả** |
| Ý nghĩa | Mở hộp thoại đóng các vị thế còn khối lượng đóng được. |
| Cách đọc | Chữ đỏ, bên phải **Bộ lọc**. Khác với chữ **Hủy tất cả** ở tab Sổ lệnh. |
| Ví dụ | Ảnh có một vị thế **B6** và có nút đóng trên dòng, nên còn khối lượng để đóng. |
| Lưu ý | **Đóng tất cả** đóng vị thế. **Hủy tất cả** hủy phần lệnh chưa khớp. Hai nút không thay thế nhau. Hộp thoại không có trong ảnh. |

### 3.6. Mã HĐ

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Mã HĐ** |
| Ý nghĩa | Mã hợp đồng của vị thế ròng. Nhiều lệnh khớp cùng mã được gộp thành một dòng. |
| Cách đọc | Cột đầu tiên. |
| Ví dụ | **PL1NYF27** |
| Lưu ý | Ba thẻ lệnh cùng mã ở Sổ lệnh không đồng nghĩa vị thế chỉ hình thành từ ba lệnh đó. Dòng này là **B6** (6 hợp đồng). Ba thẻ lệnh chỉ có khối lượng đặt 1. Phần lớn khối lượng đến từ các lần khớp khác, không nằm hết trong khung ảnh Sổ lệnh. |

### 3.7. Giá mua

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Giá mua** |
| Ý nghĩa | **Giá bình quân** của vị thế đang mở. Ứng dụng lấy giá bình quân hệ thống trả về và đặt dưới nhãn **Giá mua**, kể cả khi vị thế là Short. |
| Cách đọc | So với cột **Thị giá** để biết giá đang ở trên hay dưới giá bình quân. |
| Ví dụ | **1,343.5** |
| Lưu ý | Nhãn là **Giá mua** nhưng dòng này là vị thế **Bán (B6)**. Không đọc 1,343.5 thành “đã mua ở 1,343.5”. Đó là giá vốn bình quân của vị thế Short. Khi mở thêm cùng chiều ở nhiều mức giá, giá bình quân là bình quân gia quyền, không phải trung bình cộng của hai mức giá. `[CẦN XÁC MINH]` sau khi đóng một phần, giá bình quân phần còn lại do máy chủ trả về; ảnh không chụp trước và sau một lần đóng. |

Công thức giá bình quân khi vào thêm cùng chiều:

$$\text{Giá bình quân} = \frac{\sum (\text{giá khớp} \times \text{khối lượng khớp})}{\sum \text{khối lượng khớp}}$$

Ví dụ học, không lấy từ ảnh: khớp mua 4 hợp đồng tại 100 rồi khớp thêm 6 hợp đồng tại 110 thì giá bình quân là $(4 \times 100 + 6 \times 110) / 10 = 106$, không phải $(100 + 110) / 2 = 105$.

### 3.8. Thị giá

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Thị giá** |
| Ý nghĩa | Giá thị trường hiện tại của hợp đồng, dùng để tính lãi/lỗ tạm tính. |
| Cách đọc | Màu của **cột Thị giá** so với **giá mở cửa** của phiên: cao hơn thì xanh, thấp hơn thì đỏ, bằng thì vàng. Giá mở cửa không có cột riêng trên bảng. |
| Ví dụ | **1,342.1** màu đỏ. Thị giá đang thấp hơn giá mở cửa. Ảnh không hiện giá mở cửa là bao nhiêu. |
| Lưu ý | Màu đỏ của **Thị giá** không có nghĩa là vị thế đang lỗ. Trên ảnh, Thị giá đỏ trong khi **Lãi/Lỗ** vẫn xanh. Hai màu trả lời hai câu hỏi khác nhau. |

### 3.9. KL

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **KL** |
| Ý nghĩa | Khối lượng vị thế ròng và chiều vị thế. |
| Cách đọc | Chữ **M** = vị thế Mua (Long), khối lượng dương. Chữ **B** = vị thế Bán (Short), khối lượng dương được viết sau chữ B. Số là phần trị tuyệt đối, có dấu phẩy ngăn nghìn khi đủ lớn. |
| Ví dụ | **B6** = đang Short **6** hợp đồng. |
| Lưu ý | **Màu chữ KL trên bảng theo lãi/lỗ**, cùng màu với cột **Lãi/Lỗ**. Xanh khi đang lãi, đỏ khi đang lỗ, vàng khi hòa. **B6 màu xanh trên ảnh vì vị thế đang lãi**, không phải vì Short được tô xanh. Nếu Short này chuyển thành lỗ, chữ **B6** chuyển đỏ dù vẫn là Short. |

| Ký hiệu | Chiều | Lãi khi giá | Lỗ khi giá |
|---|---|---|---|
| **M** + số | Long | Thị giá lên trên giá bình quân | Thị giá xuống dưới giá bình quân |
| **B** + số | Short | Thị giá xuống dưới giá bình quân | Thị giá lên trên giá bình quân |
| Không còn dòng | Flat với mã đó | Không còn lãi/lỗ tạm tính của mã đó | |

Bảng **không hiện** khối lượng đang bị lệnh chờ giữ lại. Khối lượng đó chỉ lộ ra khi bấm đóng: nút đóng trên dòng chỉ hiện khi còn khối lượng đóng được lớn hơn 0. Ảnh có nút đóng, nên còn đóng được. Ảnh không cho biết số đóng được có đúng bằng 6 hay nhỏ hơn 6. `[CẦN XÁC MINH]`

### 3.10. Lãi/Lỗ

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | **Lãi/Lỗ** |
| Ý nghĩa | Với vị thế **đang mở**, đây là lãi/lỗ **tạm tính** (chưa đóng). Số nhảy khi **Thị giá** đổi. |
| Cách đọc | Xanh khi dương, đỏ khi âm, vàng khi bằng 0. Cùng màu với chữ KL. |
| Ví dụ | **1,129,180** màu xanh, trùng số trên thẻ tổng vì chỉ có một dòng. |
| Lưu ý | Đây chưa phải tiền đã chốt. Lãi/lỗ đã chốt nằm ở tab **Vị thế đóng**, và ảnh không mở tab đó. |

Trên tiểu khoản **ACM** (tiểu khoản của ảnh), ứng dụng tính:

$$(\text{Thị giá} - \text{Giá mua}) \times \text{hệ số nhân VND} - \text{phí}$$

Hệ số nhân do hệ thống trả về theo từng vị thế, nên chiều Short vẫn lãi khi thị giá thấp hơn giá bình quân. Ảnh khớp hướng đó:

- Chiều **B** (Short).
- Giá mua **1,343.5**, thị giá **1,342.1** (thấp hơn 1.4 điểm).
- Lãi/Lỗ **+1,129,180**.

Ảnh không hiện hệ số nhân và phí. Không tính ngược hai số đó từ 1,129,180 rồi xem như thông số đã công bố. `[CẦN XÁC MINH]`

Trên tiểu khoản **Futures**, ứng dụng lấy sẵn số lãi/lỗ từ hệ thống thay vì dùng công thức VND ở trên. Ảnh này là **ACM**, không phải Futures. *Khác biệt tiểu khoản có trên ứng dụng; ảnh không chụp màn Futures.*

### 3.11. Nút đóng trên dòng

| Thành phần | Nội dung |
|---|---|
| Tên hiển thị | Biểu tượng đóng ở cuối dòng. Ảnh không có chữ trên biểu tượng. |
| Ý nghĩa | Đóng **một** vị thế này, theo khối lượng còn đóng được. |
| Cách đọc | Nằm sau cột **Lãi/Lỗ**. Chỉ hiện khi khối lượng đóng được lớn hơn 0. |
| Ví dụ | Dòng **PL1NYF27** có biểu tượng này. |
| Lưu ý | Bấm nút này không phải hủy lệnh trên Sổ lệnh. Hộp thoại xác nhận không có trong ảnh. |

---

## 4. Long, Short và Flat trên đúng bảng này

- **Long:** cột KL bắt đầu bằng **M**. Có lợi khi **Thị giá** cao hơn **Giá mua**, trước phí.
- **Short:** cột KL bắt đầu bằng **B**. Có lợi khi **Thị giá** thấp hơn **Giá mua**, trước phí. Dòng trên ảnh là trường hợp này: **B6**, thị giá thấp hơn giá mua, lãi/lỗ dương.
- **Flat:** mã đó không còn dòng trên **Vị thế mở**.

Flat không xóa lệnh chờ. Sau khi dòng biến mất, vẫn mở tab **Sổ lệnh** và xem còn chip **Chờ khớp**, **Khớp 1 phần** hoặc thẻ **Lệnh treo** hay không.

---

## 5. Khi thị giá đổi thì số nào đổi

Giữ nguyên vị thế **B6** và giá mua **1,343.5**. Chỉ **Thị giá** chạy:

| Thị giá mới so với 1,343.5 | Cột Lãi/Lỗ của Short B6 | Màu KL và màu Lãi/Lỗ | Cột Giá mua | Cột KL |
|---|---|---|---|---|
| Thấp hơn, như **1,342.1** trên ảnh | Dương, đang lãi | Xanh | Giữ **1,343.5** | Vẫn **B6** |
| Bằng 1,343.5 | Gần 0, còn trừ phí | Vàng nếu kết quả bằng 0 | Giữ nguyên | Vẫn **B6** |
| Cao hơn 1,343.5 | Âm, đang lỗ | Đỏ | Giữ nguyên | Vẫn **B6** |

**Tổng giá trị vốn** là ký quỹ yêu cầu. Ảnh không cho thấy ký quỹ có tăng theo ngay từng nhịp giá hay chỉ đổi khi hệ thống tính lại. `[CẦN XÁC MINH]`

Màu **Thị giá** vẫn so với giá mở cửa, nên có thể đỏ trong lúc Short đang lãi, đúng như ảnh.

---

## 6. Lãi/lỗ tạm tính và lãi/lỗ đã thực hiện

| | Cột **Lãi/Lỗ** trên Vị thế mở | Lãi/lỗ sau khi đóng |
|---|---|---|
| Tên trên màn liên quan | **Lãi/Lỗ** | Tab **Vị thế đóng**, cột cũng tên **Lãi/Lỗ**, kèm **Giá mở**, **Giá đóng** |
| Bản chất | Tạm tính, đổi theo thị giá | Đã chốt theo phần đã đóng |
| Ảnh này | Có: **1,129,180** | Không mở tab **Vị thế đóng** |

Đóng một phần thì phần vừa khớp chuyển thành lãi/lỗ đã thực hiện. Phần còn mở tiếp tục tạm tính. Đóng hết, mã về Flat, không còn dòng tạm tính của mã đó.

Phí và thuế làm số chốt khác số tạm tính nhìn thấy ngay trước lúc đóng. Ảnh không hiện phí. `[CẦN XÁC MINH]` mức phí của đúng vị thế PL1NYF27.

---

## 7. Đóng vị thế — những gì ảnh cho thấy và những gì nằm trong hộp thoại

### 7.1. Nút đóng trên dòng — đóng khối lượng còn đóng được

*Hộp thoại không có trong ảnh. Luồng dưới đây là luồng của ứng dụng khi bấm biểu tượng trên dòng.*

1. Ứng dụng mở hộp **Xác nhận đóng vị thế**.
2. Chiều được đảo so với vị thế: dòng **B6** (Short) thì chiều đóng là **Mua**. Dòng **M** (Long) thì chiều đóng là **Bán**.
3. Loại lệnh trên hộp thoại là **Thị trường**. Hiệu lực hiện **Trong ngày**.
4. Khối lượng trên hộp thoại là khối lượng còn đóng được, **không gõ sửa** ở nút đóng từng dòng.
5. Xác nhận rồi nhập PIN, hoặc dùng PIN đã lưu trong phiên.
6. Ứng dụng gửi đóng đúng vị thế đó.

Sau khi khớp đủ, dòng biến mất khỏi **Vị thế mở** nếu đóng hết khối lượng đang giữ. Nếu chỉ đóng được một phần vì lệnh đóng chưa khớp hết, dòng còn lại với KL nhỏ hơn. Lệnh đóng dạng thị trường ưu tiên khớp nhanh; giá khớp có thể trượt. `[CẦN XÁC MINH]` ảnh không chụp sổ lệnh ngay sau khi bấm nút này, nên không dán nhãn thẻ lệnh sinh ra.

Nút này **không hủy** các lệnh chờ khác trên Sổ lệnh.

### 7.2. Đóng tất cả — chỗ để đóng một phần trên ACM

*Hộp thoại không có trong ảnh.*

1. Bấm **Đóng tất cả**.
2. Hộp thoại liệt kê các vị thế còn khối lượng đóng được. Mỗi dòng mặc định đóng hết khối lượng đó, bằng lệnh thị trường.
3. Muốn đóng hết mọi dòng: giữ số lượng, xác nhận, nhập PIN.
4. Muốn **đóng một phần**: sửa số lượng thành số nguyên từ **1** đến đúng khối lượng đóng được của dòng đó, rồi xác nhận và nhập PIN.
5. Nếu có dòng bị sửa số lượng, ứng dụng gửi đúng số đã sửa. Nếu không sửa số nào, ứng dụng gửi đóng toàn bộ các vị thế trong hộp thoại.
6. Khi đóng nhiều mã, có mã thành công và mã thất bại. Ứng dụng hiện bảng kết quả. Mã thất bại vẫn còn trên **Vị thế mở**.

Với vị thế **B6** trên ảnh, đóng một phần 2 hợp đồng và khớp đủ thì KL còn **B4**. Phần 2 hợp đồng đã đóng ra lãi/lỗ đã thực hiện. Phần **B4** tiếp tục tạm tính. Đây là hệ quả của khối lượng, không phải một nút riêng tên “Đóng một phần” trên ảnh. Ảnh không có nút mang tên đó.

Trên tiểu khoản **Futures**, **Đóng tất cả** đóng toàn bộ các vị thế được chọn. Đóng một phần trên Futures làm từ thao tác đóng từng dòng của giao diện Futures. *Có trên ứng dụng, không có trong ảnh ACM này.*

### 7.3. Bốn tình huống khi đóng

1. **Lệnh đóng mới khớp một phần.** Đang **B6**, lệnh đóng mua 6 chỉ khớp 2: còn **B4**, và Sổ lệnh còn phần chờ của lệnh đóng nếu đó không phải lệnh đã khớp hết.
2. **Tự sang màn Giao dịch đặt lệnh ngược chiều với khối lượng lớn hơn vị thế.** Nút đóng trên Vị thế mở chặn ở khối lượng còn đóng được. Màn đặt lệnh tự do không dùng trần đó. Phần vượt có thể mở ngược chiều hoặc bị từ chối. `[CẦN XÁC MINH]` cách máy chủ xử lý phần vượt trên tiểu khoản ACM, vì ảnh không thực hiện thao tác này.
3. **Đóng vị thế không xóa lệnh chờ độc lập.** Lệnh giới hạn đang chờ trên Sổ lệnh vẫn còn sau khi bấm đóng.
4. **Khối lượng trên cột KL khác khối lượng đóng được.** Cột KL là vị thế ròng. Phần đã nằm trong lệnh chờ đối ứng không đóng thêm được cho đến khi hủy lệnh chờ. Khi khối lượng đóng được bằng 0, biểu tượng đóng trên dòng biến mất.

---

## 8. Vòng đời vị thế, gắn với chữ trên màn hình

```mermaid
flowchart TD
    G1["Flat: không có dòng ở Vị thế mở"] --> G2["Đặt lệnh Mua hoặc Bán trên màn Giao dịch"]
    G2 --> G3{"Sổ lệnh nhận lệnh?"}
    G3 -- "Từ chối, KL 0/n" --> G1
    G3 -- "Chờ khớp, KL 0/n" --> W["Vị thế mở chưa đổi"]
    W --> G4["Khớp 1 phần hoặc Khớp hết"]
    G4 --> G5["Có dòng M hoặc B trên Vị thế mở"]
    G5 --> G6["Thị giá đổi: Lãi/Lỗ và màu KL đổi, chữ M/B giữ nguyên"]
    G6 --> G7["Đóng bằng nút trên dòng hoặc Đóng tất cả"]
    G7 --> U{"Phần khớp của lệnh đóng"}
    U -- "Còn khối lượng" --> G5
    U -- "Về 0" --> F["Hết dòng vị thế. Kiểm tra tiếp Sổ lệnh còn lệnh chờ không"]
```

---

## 9. Những cột không có trên ảnh này

Bảng **Vị thế mở** trong ảnh không có cột riêng cho: giá khớp từng lần, phí, ký quỹ của từng dòng, giá mở cửa, khối lượng khả dụng, lãi/lỗ đã thực hiện, mã lệnh.

Tab **Chi tiết vị thế** và tab **Vị thế đóng** không được mở trong ảnh. Tên tab nhìn thấy một phần. Cột bên trong hai tab đó không lấy từ ảnh này.

---

## 10. Kiểm tra hiểu bài

> Dòng vị thế ghi **Giá mua 1,343.5**, **Thị giá 1,342.1** màu đỏ, **KL B6** màu xanh, **Lãi/Lỗ 1,129,180** màu xanh. Người xem nói: “B màu xanh nghĩa là đang Long, và thị giá màu đỏ nghĩa là đang lỗ.” Câu đó đúng ở đâu?
>
> **Đáp án:** Cả hai vế đều đọc sai ảnh. **B6** là Short 6 hợp đồng. Màu xanh của **B6** và của **Lãi/Lỗ** nghĩa là đang lãi. **Thị giá** màu đỏ vì giá thị trường đang thấp hơn giá mở cửa, không phải vì vị thế đang lỗ. Short lãi khi thị giá **1,342.1** thấp hơn giá bình quân **1,343.5**.
