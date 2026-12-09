# 04. MỐI QUAN HỆ GIỮA ORDERS, FILLS VÀ POSITIONS

> Hai ảnh chụp cùng lúc **21:35 ngày 08/12/2026**, tiểu khoản **ACM**, cùng mã **PL1NYF27**. Chương này đọc hai ảnh cạnh nhau, rồi mới đến các tình huống. Chỗ nào hai ảnh không chứng minh được thì ghi `[CẦN XÁC MINH]`.

---

## 1. Chuỗi một chiều

Vị thế không sinh ra từ việc bấm đặt lệnh. Vị thế chỉ đổi khi có **khớp lệnh**.

```mermaid
flowchart LR
    O["Lệnh trên Sổ lệnh<br/>thẻ: loại/chiều, KL đã khớp/đã đặt"]
    F["Phần đã khớp<br/>vế trái của KL và vế trái của Giá"]
    P["Dòng trên Vị thế mở<br/>M hoặc B, Giá mua, Thị giá, Lãi/Lỗ"]

    O -->|"Chưa khớp: vế trái KL = 0"| Z["Vị thế không đổi"]
    O -->|"Đã khớp"| F
    F -->|"Cộng hoặc trừ vị thế ròng"| P
```

Sổ lệnh và Vị thế mở là hai tab. Ứng dụng không cộng các thẻ lệnh đang hiện để ra cột **KL** của vị thế. Mỗi tab nhận dữ liệu của chính nó.

---

## 2. Đặt hai ảnh cạnh nhau

| | Sổ lệnh | Vị thế mở |
|---|---|---|
| Tab đang chọn | **Sổ lệnh** | **Vị thế mở** |
| Mã | **PL1NYF27** trên cả ba thẻ | **PL1NYF27** |
| Khối lượng nhìn thấy | **0/1**, **1/1**, **1/1** | **B6** |
| Giá nhìn thấy | Giá dừng **1,343.5**; khớp mua **1,342**; khớp bán **1,343.6** | Giá mua **1,343.5**, thị giá **1,342.1** |
| Lãi/lỗ | Không có trên thẻ lệnh | **+1,129,180** (**1.44%** trên vốn 78,180,000) |

### Những gì hai ảnh cho phép kết luận

1. Lúc 21:35, tiểu khoản ACM **đang Short 6** hợp đồng PL1NYF27, giá bình quân **1,343.5**, thị giá **1,342.1**, đang lãi tạm tính.
2. Trong Sổ lệnh, với bộ lọc **Tất cả**, có ít nhất ba lệnh của mã này: một lệnh **Dừng/Mua** bị **Từ chối** (khớp 0), một lệnh **Giới hạn/Mua** **Khớp hết** 1 hợp đồng tại 1,342, một lệnh **Giới hạn/Bán** **Khớp hết** 1 hợp đồng tại 1,343.6.
3. Lệnh **Từ chối** có KL **0/1** nên không nằm trong con số **B6**.
4. **Giá dừng 1,343.5** trên thẻ lệnh bị từ chối và **Giá mua 1,343.5** trên vị thế là hai ô khác nhau. Trùng số không chứng minh chúng là cùng một giao dịch.
5. Ba lệnh khối lượng 1 **không đủ** để tạo vị thế 6 hợp đồng. Vị thế **B6** gồm các lần khớp khác. Ảnh Sổ lệnh không hiện hết lịch sử.

### Những gì không được suy ra

- `[CẦN XÁC MINH]` Lệnh **Giới hạn/Bán** khớp tại 1,343.6 là lệnh mở Short hay lệnh đóng một phần Long.
- `[CẦN XÁC MINH]` Lệnh **Giới hạn/Mua** khớp tại 1,342 là lệnh mở Long hay lệnh đóng bớt Short.
- `[CẦN XÁC MINH]` Giá bình quân **1,343.5** được tính từ những lần khớp nào. Ảnh không có danh sách từng lần khớp của vị thế.
- `[CẦN XÁC MINH]` Còn lệnh chờ phía dưới khung hình hay ở các trang sau của Sổ lệnh. Ảnh chỉ thấy ba thẻ.

---

## 3. Mỗi tình huống nhìn trên đúng giao diện MXPro

Các bảng dưới đây mô tả **cách màn hình đổi**. Số ở mục “dạng trên màn hình” dùng ký hiệu thật của MXPro (`0/n`, `M`, `B`, nhãn trạng thái). Tình huống không có trong hai ảnh được ghi rõ.

### 3.1. Đặt lệnh nhưng chưa khớp

| | Diễn biến |
|---|---|
| Sổ lệnh | Thẻ mới, nhãn **Chờ khớp**. **KL 0/n**. Lệnh Giới hạn: **Giá** dạng `- / giá đặt`. Lệnh Dừng: **Giá** dạng `- / Giá thị trường` và có dòng **Giá dừng**. Có biểu tượng sửa và hủy. |
| Khối lượng đã khớp | 0. |
| Vị thế mở | Không thêm dòng, không đổi **KL**, không đổi **Giá mua**, không đổi **Lãi/Lỗ**. |
| Lãi/lỗ | Không phát sinh từ lệnh này. |
| Trong ảnh | Không có thẻ **Chờ khớp**. Chip lọc có tên này. |

### 3.2. Khớp một phần

| | Diễn biến |
|---|---|
| Sổ lệnh | Nhãn chuyển **Khớp 1 phần**. **KL** thành `k/n` với k nhỏ hơn n. Vế trái của **Giá** thành giá khớp bình quân của phần đã khớp. |
| Khối lượng đã khớp | Đúng bằng k. Phần `n - k` vẫn chờ. |
| Vị thế mở | Đổi ngay theo k hợp đồng đã khớp: mở mới, tăng, giảm, hoặc về Flat tùy vị thế trước đó. |
| Lãi/lỗ | Phần đã vào vị thế bắt đầu tạm tính. Phần chưa khớp chưa có lãi/lỗ vị thế. |
| Trong ảnh | Không có. Chip **Khớp 1 phần** có trên Sổ lệnh. |

Ví dụ đọc màn hình, không lấy từ ảnh: đặt **Giới hạn/Mua** 10 hợp đồng, khớp 4. Thẻ hiện **Khớp 1 phần**, KL **4/10**. Nếu trước đó đang Flat, Vị thế mở có dòng **M4**.

### 3.3. Khớp toàn bộ

| | Diễn biến |
|---|---|
| Sổ lệnh | Nhãn **Khớp hết**. **KL n/n**. Hết biểu tượng sửa và hủy. |
| Khối lượng đã khớp | Bằng khối lượng đặt. |
| Vị thế mở | Phản ánh toàn bộ n hợp đồng, theo chiều và theo vị thế đang có trước đó. |
| Lãi/lỗ | Nếu lệnh làm tăng vị thế, phần mới vào giá bình quân và bắt đầu tạm tính. Nếu lệnh làm giảm vị thế, phần giảm ra lãi/lỗ đã thực hiện. |
| Trong ảnh | Có hai thẻ: **Giới hạn/Mua 1/1** tại **1,342 / 1,342** và **Giới hạn/Bán 1/1** tại **1,343.6 / 1,343.6**. Không kết luận mỗi thẻ đã cộng hay trừ vào **B6**. |

### 3.4. Hủy trước khi khớp

| | Diễn biến |
|---|---|
| Sổ lệnh | Từ **Chờ khớp** sang **Chờ hủy**, rồi **Đã huỷ**. **KL** vẫn **0/n**. Hết nút sửa và hủy. |
| Khối lượng đã khớp | Vẫn 0. |
| Vị thế mở | Không đổi. |
| Lãi/lỗ | Không phát sinh. |
| Trong ảnh | Không có thẻ **Đã huỷ**. Nút **Hủy tất cả** có trên ảnh. Ba thẻ đang hiện không thuộc diện hủy. |

Trong lúc nhãn còn **Chờ hủy**, phần chờ vẫn có thể kịp khớp. Chỉ khi nhãn là **Đã huỷ** thì phần chờ mới hết.

### 3.5. Lệnh bị từ chối

| | Diễn biến |
|---|---|
| Sổ lệnh | Nhãn **Từ chối**, **KL 0/n**, không sửa, không hủy. |
| Khối lượng đã khớp | 0. |
| Vị thế mở | Không đổi. |
| Lãi/lỗ | Không phát sinh. |
| Trong ảnh | Thẻ **Dừng/Mua**, **GTC**, **Từ chối**, KL **0/1**, Giá dừng **1,343.5**. |

### 3.6. Lệnh Mua mở Long

Điều kiện: trước lệnh, mã đang Flat hoặc đang Long và lệnh mua khớp thêm.

| | Diễn biến |
|---|---|
| Sổ lệnh | Thẻ chiều **Mua**, rồi **Khớp 1 phần** hoặc **Khớp hết**. |
| Vị thế mở | Xuất hiện hoặc tăng số sau chữ **M**. **Giá mua** là bình quân gia quyền các lần mua. |
| Lãi/lỗ | Tạm tính. Long lãi khi **Thị giá** cao hơn **Giá mua**. Màu KL cùng màu lãi/lỗ. |
| Trong ảnh | Có lệnh Mua đã khớp 1 hợp đồng tại 1,342. Vị thế lúc 21:35 lại là **B6**, không phải **M**. `[CẦN XÁC MINH]` lệnh mua này đã mở Long rồi bị các lệnh sau đóng hết, hay đã mua để giảm một Short lớn hơn. |

### 3.7. Lệnh Bán mở Short

Điều kiện: trước lệnh, mã đang Flat hoặc đang Short và lệnh bán khớp thêm.

| | Diễn biến |
|---|---|
| Sổ lệnh | Thẻ chiều **Bán**, trạng thái khớp. |
| Vị thế mở | Dòng **B** + số hợp đồng. **Giá mua** vẫn là nhãn của giá bình quân, kể cả với Short. |
| Lãi/lỗ | Short lãi khi **Thị giá** thấp hơn **Giá mua**. |
| Trong ảnh | Vị thế hiện tại đúng dạng Short đang lãi: **B6**, giá mua **1,343.5**, thị giá **1,342.1**, lãi **1,129,180**. Lệnh **Giới hạn/Bán** khớp 1 tại 1,343.6 **không đủ** để giải thích cả **B6**. |

### 3.8. Lệnh đóng làm giảm vị thế đang có

Đóng Long bằng lệnh **Bán**. Đóng Short bằng lệnh **Mua**.

| | Diễn biến |
|---|---|
| Sổ lệnh | Thêm thẻ lệnh đối ứng. KL tăng dần theo phần khớp. |
| Vị thế mở | Số sau **M** hoặc **B** giảm đúng bằng phần đã khớp. Hết số thì mất dòng. |
| Lãi/lỗ | Phần đã đóng thành lãi/lỗ đã thực hiện, xem ở **Vị thế đóng**. Phần còn lại vẫn tạm tính trên **Vị thế mở**. **Giá mua** của phần còn lại do hệ thống trả về. `[CẦN XÁC MINH]` quy tắc giữ nguyên hay tính lại giá bình quân. |
| Trong ảnh | Chưa chụp một lệnh đóng đang làm **B6** giảm. |

Trên ảnh, nút đóng cuối dòng **B6** mở lệnh đóng chiều **Mua**, loại **Thị trường**. *Hộp thoại không có trong ảnh.*

### 3.9. Đóng một phần

Trên tiểu khoản **ACM**, đóng một phần bằng nút **Đóng tất cả**, rồi giảm số lượng trong hộp thoại xuống số nhỏ hơn khối lượng đang giữ, tối thiểu 1.

| | Nếu đang B6 và đóng khớp đủ 2 |
|---|---|
| Sổ lệnh | Có lệnh đóng đã khớp 2. Dạng thẻ phụ thuộc loại lệnh đóng. Nút đóng trên Vị thế mở dùng lệnh thị trường. |
| Vị thế mở | Còn **B4**. |
| Lãi/lỗ | 2 hợp đồng đã chốt. **B4** còn tạm tính. Thẻ tổng đổi theo dòng còn lại. |

*Hộp thoại không có trong ảnh. Ảnh không thực hiện thao tác này.*

### 3.10. Đóng toàn bộ

| | Nếu đóng hết B6 và khớp đủ |
|---|---|
| Sổ lệnh | Lệnh đóng **Khớp hết** với đủ 6 hợp đồng, nếu đóng bằng một lệnh. |
| Vị thế mở | Hết dòng **PL1NYF27**. **Tổng giá trị vốn** và số lãi/lỗ trên thẻ tổng bỏ phần của mã này. |
| Lãi/lỗ tạm tính | Hết lãi/lỗ tạm tính của mã này. Kết quả đã chốt nằm ở **Vị thế đóng**. |
| Việc còn lại | Mở **Sổ lệnh**. Lệnh chờ khác của mã này, nếu có, vẫn còn. |

Nút đóng trên dòng và **Đóng tất cả** đều không tự hủy lệnh chờ độc lập.

---

## 4. Vì sao hai tab có thể không giống nhau

| Hiện tượng | Cách hiểu |
|---|---|
| Sổ lệnh có thẻ, Vị thế mở không đổi | Lệnh còn **Chờ khớp**, **Từ chối**, hoặc **Đã huỷ** khi chưa kịp khớp hợp đồng nào. Ảnh có đúng một thẻ **Từ chối** KL **0/1**. |
| Sổ lệnh đã **Khớp hết**, Vị thế mở vẫn còn dòng | Lệnh khớp đã biến thành vị thế và vị thế chưa được đóng. Hai thẻ **Khớp hết** trên ảnh là việc đã xong của lệnh; dòng **B6** là việc còn mở của vị thế. |
| **B6** lớn hơn tổng khối lượng các thẻ đang hiện | Danh sách lệnh trên ảnh không phải toàn bộ lịch sử khớp. |
| Hai tab lệch vài giây | Mỗi tab tự cập nhật. Khi mạng chậm, kéo để làm mới tab đang xem trước khi bấm đóng thêm lần nữa. |

---

## 5. Ví dụ học 7 bước

Ví dụ này **không phải** số liệu trên hai ảnh. Dùng để tập đi hết một vòng Flat → mở → khớp dở → hủy phần chờ → đóng. Ký hiệu KL và chữ **M** theo đúng cách MXPro ghi trên màn hình.

Giả sử bắt đầu Flat với hợp đồng X.

| Bước | Việc xảy ra | Thẻ trên Sổ lệnh | Vị thế mở |
|---|---|---|---|
| 1 | Chưa làm gì | Không có thẻ | Không có dòng |
| 2 | Đặt **Giới hạn/Mua** 10 hợp đồng, được nhận, chưa khớp | **Chờ khớp**, KL **0/10** | Vẫn không có dòng |
| 3 | Khớp 4 tại 100 | **Khớp 1 phần**, KL **4/10** | **M4**, Giá mua **100** |
| 4 | Khớp thêm 3 tại 102 | **Khớp 1 phần**, KL **7/10** | **M7**, Giá mua $(4 \times 100 + 3 \times 102) / 7 \approx 100.86$ |
| 5 | Hủy 3 hợp đồng còn chờ | **Đã huỷ**, phần đã khớp vẫn 7 | **M7** giữ nguyên |
| 6 | Đặt bán 5 để giảm vị thế, mới khớp 2 tại 105 | Thẻ bán **Khớp 1 phần**, KL **2/5** | **M5**. Phần 2 hợp đồng đã chốt lãi. 3 hợp đồng bán vẫn chờ |
| 7 | Hủy 3 hợp đồng bán còn chờ, rồi đóng khớp đủ 5 hợp đồng còn lại tại 104 | Thẻ bán chuyển **Đã huỷ** (đã khớp 2). Thẻ đóng **Khớp hết** 5/5 | Hết dòng. Flat |

Điểm dễ sai ở bước 5: nhãn **Đã huỷ** chỉ xóa 3 hợp đồng chưa khớp. **M7** vẫn còn, lãi/lỗ tạm tính của 7 hợp đồng vẫn chạy.

Điểm dễ sai ở bước 6: còn **3** hợp đồng bán đang chờ. Nếu đặt thêm một lệnh bán 5 trong khi 3 hợp đồng kia chưa hủy, tổng bán chờ vượt **M5**.

`[CẦN XÁC MINH]` Ở bước 6, **Giá mua** của **M5** còn lại có giữ 100.86 hay được máy chủ tính lại. Ứng dụng hiển thị đúng số máy chủ trả về, dưới nhãn **Giá mua**.

Sau bước 7, kiểm tra đủ ba chỗ:

- **Vị thế mở:** hết dòng hợp đồng X.
- **Sổ lệnh:** không còn thẻ **Chờ khớp**, **Khớp 1 phần**, **Chờ gửi**, **Đã gửi**, **Lệnh treo** của mã X.
- **Vị thế đóng:** ghi nhận phần đã tất toán. Ảnh thực tế không mở tab này.

---

## 6. Kiểm tra hiểu bài

> Cùng một lúc, Sổ lệnh có thẻ **Dừng/Mua** **Từ chối** KL **0/1**, và Vị thế mở có **B6** đang lãi. Hủy thẻ **Từ chối** hoặc xem thẻ đó là “lệnh đang giữ Short” có đúng không?
>
> **Đáp án:** Không. Thẻ **Từ chối** khớp 0 hợp đồng, không có nút hủy, và không tạo ra **B6**. **B6** là vị thế Short đang mở, đọc ở tab **Vị thế mở**. Muốn đóng Short thì dùng nút đóng trên dòng vị thế hoặc **Đóng tất cả**, không dùng **Hủy tất cả** ở Sổ lệnh.
