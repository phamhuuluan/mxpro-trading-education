# 05. HIỂU CÁCH MXPRO VẬN HÀNH (DƯỚI GÓC NHÌN NGƯỜI SỬ DỤNG)

> Chương này giúp bạn nắm trọn cách ứng dụng **MXPro** tổ chức các màn hình, các thao tác bạn có thể làm, sự khác nhau giữa đặt lệnh mới và đóng vị thế, cũng như ranh giới rõ ràng giữa **tính năng MXPro có hỗ trợ** và **tính năng MXPro không hỗ trợ**.

---

## 1. Bản đồ 2 khu vực chính trên MXPro

Toàn bộ việc giao dịch và quản lý lệnh/vị thế trên MXPro xoay quanh 2 khu vực:

1. **Khu vực Đặt lệnh (Giao dịch):**
   - Nơi bạn xem giá thị trường, chọn tiểu khoản (MXV, ACM hoặc Futures), chọn mã hợp đồng và gửi lệnh mới.
   - Trên thanh tiêu đề của màn hình đặt lệnh cũng hiển thị nhanh vị thế ròng hiện tại và lãi/lỗ tạm tính của đúng mã hợp đồng bạn đang xem (chỉ để theo dõi nhanh, không có nút đóng trực tiếp tại đây).
   - Riêng tiểu khoản **Futures** có thêm giao diện biểu đồ và sổ giá theo độ sâu thị trường (DOM); bạn có thể chạm vào một mức giá trên sổ giá để điền nhanh vào ô giá đặt lệnh.

2. **Khu vực Quản lý (gồm 4 thẻ / mục chính):**
   - Bạn có thể chuyển đổi qua lại giữa các tiểu khoản ngay ở thanh trên cùng của màn hình Quản lý.

| Mục trên màn hình Quản lý | Dùng để làm gì? | Người dùng thao tác được gì? |
|---|---|---|
| **1. Sổ lệnh** | Theo dõi toàn bộ lệnh đã đặt (đang chờ, khớp 1 phần, khớp hết, đã hủy, từ chối, lệnh treo TP/SL). Lệnh con TP/SL được gom hiển thị ngay dưới lệnh gốc. | Lọc theo trạng thái/loại lệnh/chiều/mã hợp đồng/ngày; bấm xem chi tiết từng lần khớp; **Sửa lệnh**; **Hủy 1 lệnh**; **Hủy hàng loạt**. |
| **2. Vị thế mở** | Theo dõi các hợp đồng đang thực sự nắm giữ, giá bình quân, giá thị trường, lãi/lỗ tạm tính và tổng vốn ký quỹ yêu cầu. | Tìm kiếm theo mã hợp đồng; **Đóng 1 vị thế**; **Đóng một phần vị thế**; **Đóng tất cả vị thế**. |
| **3. Chi tiết vị thế** | Xem chi tiết các vị thế mở được tách theo từng ngày giao dịch (giúp phân biệt vị thế mở hôm nay và các ngày trước). | Lọc theo mã hợp đồng và khoảng ngày; bấm mở rộng từng dòng để xem ngày giao dịch. **Chỉ xem, không có nút đóng.** |
| **4. Vị thế đã đóng** | Tra cứu lịch sử các vị thế đã tất toán: giá mở, giá đóng, ngày mở/đóng và **Lãi/Lỗ đã thực hiện**. | Lọc theo mã hợp đồng, khoảng ngày mở và khoảng ngày đóng. **Chỉ xem.** |

---

## 2. Quy trình Đóng vị thế trên MXPro

MXPro thiết kế **chức năng Đóng vị thế riêng** ngay trên màn hình **Vị thế mở**, tách biệt hoàn toàn với màn hình Đặt lệnh thông thường.

### 2.1. Đóng một vị thế
- **Trên tiểu khoản MXV / ACM:**
  1. Bấm biểu tượng **Đóng** ngay trên dòng vị thế muốn đóng *(biểu tượng chỉ hiện khi khối lượng khả dụng > 0)*.
  2. Hộp thoại xác nhận hiện lên với loại lệnh **Thị trường (MARKET)** và đóng **toàn bộ khối lượng khả dụng** của vị thế đó.
  3. Xác nhận và nhập mã PIN (hoặc dùng PIN đã lưu trong phiên).
- **Trên tiểu khoản Futures:**
  - Chạm thao tác đóng trên dòng vị thế ở giao diện Futures → có thể đóng toàn bộ hoặc đóng theo khối lượng khả dụng hợp lệ → xác nhận và nhập PIN.

### 2.2. Đóng nhiều vị thế cùng lúc & Đóng một phần
- **Trên tiểu khoản MXV / ACM:**
  1. Bấm nút **Đóng tất cả** trên màn hình Vị thế mở.
  2. Hộp thoại đóng hàng loạt hiện ra, liệt kê tất cả các vị thế đang có khối lượng khả dụng > 0 (đóng bằng lệnh **Thị trường — Trong ngày**).
  3. **Nếu muốn đóng toàn bộ tất cả các mã:** Giữ nguyên khối lượng mặc định → Xác nhận & nhập PIN.
  4. **Nếu muốn đóng một phần:** Sửa số lượng nguyên trên từng dòng (tối thiểu là `1` và tối đa bằng **khối lượng khả dụng** của mã đó) → Xác nhận & nhập PIN.
- **Trên tiểu khoản Futures:**
  - Khi bấm **Đóng tất cả**, hệ thống luôn gửi yêu cầu **đóng toàn bộ** các vị thế được chọn. Nếu bạn muốn **đóng một phần** trên tiểu khoản Futures, hãy thực hiện thao tác đóng trực tiếp trên từng dòng vị thế thay vì dùng nút Đóng tất cả.
- **Khi đóng nhiều vị thế có mã thành công, mã thất bại:** MXPro hiển thị một bảng tổng hợp kết quả ghi rõ danh sách mã đã đóng thành công và danh sách mã thất bại kèm lý do tiếng Việt/tiếng Anh để bạn xử lý tiếp các mã chưa đóng được.

---

## 3. Khác biệt giữa "Đóng vị thế" và "Đặt lệnh đối ứng ở màn hình Đặt lệnh"

| Tiêu chí | Dùng nút Đóng trên màn hình Vị thế mở | Tự sang màn hình Đặt lệnh gửi lệnh ngược chiều |
|---|---|---|
| **Chọn chiều Mua / Bán** | **Hệ thống tự động xác định** đúng chiều đối ứng (đang Long tự bán, đang Short tự mua). Không sợ bấm nhầm chiều! | Bạn phải tự chọn đúng chiều ngược lại. |
| **Loại lệnh thực hiện** | Thực hiện bằng lệnh **Thị trường (MARKET)** để thoát nhanh. | Bạn tự chọn được cả `MARKET`, `LIMIT`, `STOP`, `STOP-LIMIT` (ví dụ muốn chờ giá đẹp hơn bằng lệnh Limit). |
| **Rủi ro đặt vượt khối lượng** | **Được bảo vệ:** Không cho nhập vượt quá khối lượng khả dụng để đóng. | **Có rủi ro:** Bạn có thể vô tình nhập khối lượng lớn hơn vị thế đang giữ. |
| **Tự động hủy lệnh chờ khác?** | **Không.** Các lệnh chờ độc lập trên Sổ lệnh vẫn giữ nguyên. | **Không.** |

---

## 4. Đồng bộ dữ liệu trên MXPro: Điều người dùng cần biết

- Khi một lệnh khớp trên sàn, **Sổ lệnh** cập nhật gần như tức thì, sau đó **Vị thế mở** tự động đồng bộ lại theo dữ liệu mới nhất từ hệ thống (đồng thời khi bạn đang mở màn hình Vị thế mở, hệ thống cũng định kỳ tự làm mới lại sau mỗi khoảng thời gian ngắn).
- **Lời khuyên thực tế:** Nếu mạng điện thoại yếu, có thể xuất hiện khoảnh khắc 1–2 giây Sổ lệnh đã báo **Khớp hết** nhưng Vị thế mở chưa kịp thay đổi. Lúc đó, **hãy kéo màn hình xuống để làm mới** và chờ xác nhận, tuyệt đối không bấm nút đóng lặp lại nhiều lần gây đặt trùng lệnh!

---

## 5. Tổng kết: MXPro hỗ trợ gì và KHÔNG hỗ trợ gì?

Bảng dưới đây đã được đối chiếu chặt chẽ với hoạt động thực tế của ứng dụng MXPro:

### Những chức năng MXPro CÓ hỗ trợ
1. **4 loại lệnh:** `MARKET` (Thị trường), `LIMIT` (Giới hạn), `STOP` (Dừng), `STOP-LIMIT` (Dừng – Giới hạn), kèm các hiệu lực lệnh (`DAY`, `GTC`, `GTD`, `IOC`, `FOK`) theo cấu hình từng hợp đồng.
2. **Gắn Chốt lời / Cắt lỗ (TP/SL) khi tạo lệnh mới:** Bạn có thể bật TP/SL ngay lúc đặt lệnh mở mới; hệ thống sinh ra các lệnh con gắn dưới lệnh gốc và có cảnh báo nếu hợp đồng đó đang có lệnh TP/SL treo sẵn.
3. **Sửa lệnh, Hủy 1 lệnh và Hủy hàng loạt** cho các lệnh đang Chờ khớp / Khớp 1 phần (tuân theo quy định riêng của từng tiểu khoản như ACM và khóa khối lượng lệnh con TP/SL).
4. **Chức năng Đóng vị thế riêng:** Đóng 1 vị thế, đóng một phần (theo khối lượng khả dụng), và đóng toàn bộ nhiều vị thế cùng lúc.
5. **Theo dõi tài sản & trạng thái rủi ro tài khoản:** Xem ký quỹ yêu cầu, ký quỹ khả dụng, tỷ lệ ký quỹ, tiền cần bổ sung và 4 mức trạng thái rủi ro (**An toàn**, **Cảnh báo**, **Hủy lệnh**, **Thanh lý**).

### Những chức năng MXPro KHÔNG hỗ trợ (trong phạm vi đã khảo sát)
1. **Không có loại lệnh OCO độc lập:** Không có màn hình tự ghép 2 lệnh bất kỳ thành nhóm tự hủy lẫn nhau. *(Cách hệ thống máy chủ xử lý tự hủy giữa 2 lệnh con TP và SL sau khi tạo từ tùy chọn TP/SL: Chưa xác minh được từ hệ thống MXPro.)*
2. **Không có lệnh Trailing Stop / Trailing Limit** (lệnh dừng tự động trượt theo giá có lợi).
3. **Không có nút gắn/thêm TP/SL trực tiếp lên một vị thế đang mở sẵn** (chỉ gắn được lúc đặt lệnh mới).
4. **Không có nút Đảo chiều nhanh (Reverse Position)** (vừa đóng Long vừa mở ngay Short trong 1 thao tác).
5. **Không có nút tự chọn Đòn bẩy (Leverage)** (ký quỹ áp dụng theo quy định hợp đồng).
6. **Không tự động hủy các lệnh chờ độc lập** khi bạn bấm Đóng vị thế.
7. **Không xử lý tự động thanh lý trên điện thoại:** Mức trạng thái **Thanh lý** chỉ là thông tin hiển thị từ hệ thống máy chủ.
