# 07. BẢNG TRẠNG THÁI THỰC TẾ MXPRO & TỪ ĐIỂN THUẬT NGỮ

> Chương này là cẩm nang tra cứu nhanh: 11 trạng thái lệnh, cách đọc ký hiệu trên ảnh Sổ lệnh và Vị thế mở, 4 mức rủi ro tài khoản, 5 hiệu lực lệnh và từ điển Anh – Việt.

---

## 0. Ký hiệu đúng trên ảnh MXPro

| Nhìn trên màn hình | Đọc là |
|---|---|
| Thẻ Sổ lệnh, **KL 0/1** hoặc **1/1** | Đã khớp / đã đặt. |
| Dòng **Giá** `1,342 / 1,342` | Vế trái là giá đã khớp, vế phải là giá đã đặt. |
| Dòng **Giá** `- / Giá thị trường` kèm **Giá dừng** | Lệnh Dừng chưa có giá khớp. Giá dừng là mức kích hoạt, không phải giá khớp. |
| Nhãn **Dừng/Mua**, **Giới hạn/Bán** | Loại lệnh và chiều lệnh. Chiều Mua/Bán chưa phải Long/Short. |
| **GTC**, **DAY** | Mã hiệu lực hiện trên thẻ, không hiện câu tiếng Việt. |
| Cột **Giá mua** trên Vị thế mở | Giá bình quân vị thế, kể cả khi KL là **B** (Short). |
| **KL B6** | Short 6 hợp đồng. **KL M3** là Long 3. |
| **B6** màu xanh, **Lãi/Lỗ** màu xanh | Đang lãi. Màu cột KL đi theo lãi/lỗ. |
| **Thị giá** màu đỏ | Giá thị trường thấp hơn giá mở cửa. Không đồng nghĩa vị thế đang lỗ. |
| **Tổng giá trị vốn** | Cộng ký quỹ yêu cầu của các vị thế đang mở. |
| **Hủy tất cả** | Ở tab Sổ lệnh. Chỉ tác động phần lệnh còn chờ. |
| **Đóng tất cả** | Ở tab Vị thế mở. Đóng vị thế, không hủy lệnh chờ. |

---

## 1. Bảng 11 trạng thái lệnh thực tế trên MXPro

| Tên trạng thái trên MXPro | Ý nghĩa dễ hiểu | Người dùng nên hiểu thế nào? | Có thể xảy ra điều gì tiếp theo? | Dễ nhầm với trạng thái nào? |
|---|---|---|---|---|
| **Chờ gửi** | Lệnh mới tạo trên hệ thống | Ứng dụng đã nhận yêu cầu và đang chuẩn bị chuyển ra sàn. Lệnh này chưa đổi vị thế. | Chuyển sang **Đã gửi** → **Chờ khớp**, hoặc bị **Từ chối**. | Dễ nhầm với **Chờ khớp** (Chờ gửi chưa lên sàn nên chưa hủy/sửa được). |
| **Đã gửi** | Lệnh đã chuyển đi sang sàn | Đang đợi sàn xác nhận tiếp nhận. Lệnh này chưa đổi vị thế. | Chuyển sang **Chờ khớp**, **Khớp hết** (nếu lệnh Thị trường), hoặc **Từ chối**. | Dễ nhầm với **Chờ khớp**. |
| **Chờ khớp** | Đã lên sàn, đang chờ đối ứng | Lệnh hợp lệ, KL dạng **0/n**. Lệnh này chưa đổi vị thế. **Có thể Sửa hoặc Hủy.** | Khớp 1 phần, Khớp hết, Đã sửa, hoặc Đã huỷ (nếu bạn hủy / hết hạn). | Dễ nhầm rằng "đặt xong là đã có vị thế". |
| **Khớp 1 phần** | Đã khớp một phần khối lượng | **Vị thế đã hình thành / thay đổi theo phần đã khớp!** Phần dư vẫn đang chờ. Có thể Hủy phần dư *(Sửa tùy quy định, tiểu khoản ACM không sửa được)*. | Khớp tiếp đến **Khớp hết**, hoặc chuyển **Đã huỷ** nếu bạn hủy phần còn lại. | Dễ nhầm với **Chờ khớp** (nghĩ rằng chưa có vị thế). |
| **Khớp hết** | Đã khớp 100% khối lượng đặt | Toàn bộ lệnh đã thực hiện xong và phản ánh vào vị thế. **Không thể sửa hay hủy.** | Kết thúc vòng đời lệnh. Người dùng theo dõi tiếp ở màn hình **Vị thế mở**. | Dễ nhầm rằng "lệnh đóng Khớp hết = chắc chắn đã Flat" (nếu chỉ đóng 1 phần thì vị thế vẫn còn!). |
| **Chờ hủy** | Đã gửi yêu cầu hủy, đang đợi sàn xác nhận | Bạn đã bấm Hủy nhưng sàn chưa trả xác nhận hủy xong. | Chuyển sang **Đã huỷ**; hoặc nếu lệnh kịp khớp ngay trong tích tắc đó thì có thể quay lại **Khớp 1 phần** / **Khớp hết**. | Dễ nhầm với **Đã huỷ** (chủ quan tưởng hủy chắc rồi). |
| **Đã huỷ** | Phần chưa khớp đã bị hủy (hoặc hết hạn) | Không còn phần khối lượng nào đang chờ nữa. **Lưu ý:** Nếu trước đó đã khớp 1 phần thì vị thế phần đã khớp vẫn còn nguyên! | Kết thúc vòng đời lệnh. | Dễ nhầm rằng **Đã huỷ = mất luôn vị thế đã khớp**. |
| **Từ chối** | Lệnh không được hệ thống/sàn chấp nhận | Lệnh thất bại (ví dụ thiếu ký quỹ, ngoài giờ giao dịch, sai bước giá...). Không ảnh hưởng vị thế. | Bấm vào chi tiết lệnh để xem lý do từ chối và điều chỉnh lại nếu cần. | Dễ nhầm với **Đã huỷ** (Đã huỷ là do bạn hủy/hết hạn sau khi nhận; Từ chối là bị chặn ngay). |
| **Lệnh treo** | Lệnh điều kiện đang chờ kích hoạt | Thường là lệnh phụ/điều kiện (như TP/SL đi kèm) đang chờ điều kiện xảy ra để kích hoạt. | Kích hoạt sang **Chờ khớp** khi đủ điều kiện, hoặc bị hủy theo lệnh gốc. | Dễ nhầm với **Chờ khớp** (lệnh đang nằm trực tiếp trên sổ giá). |
| **Chờ sửa** | Đã gửi yêu cầu sửa, đang đợi xác nhận | Hệ thống đang xử lý thay đổi giá/khối lượng bạn vừa gửi. | Chuyển sang **Đã sửa** / tiếp tục **Chờ khớp** theo thông số mới, hoặc giữ thông số cũ nếu sửa thất bại. | Dễ nhầm với **Đã sửa**. |
| **Đã sửa** | Lệnh đã cập nhật thông số mới thành công | Mức giá / khối lượng mới đã có hiệu lực. | Tiếp tục chờ khớp hoặc khớp theo mức giá mới. | Dễ nhầm rằng lệnh đã khớp. |

---

## 2. Bảng 4 trạng thái rủi ro tài khoản trên MXPro

Trong mục **Tài sản**, hệ thống đánh giá sức khỏe ký quỹ của tiểu khoản theo 4 mức độ từ an toàn đến nguy hiểm:

| Mức độ | Tên trạng thái | Người dùng nên hiểu thế nào? | Cần lưu ý gì? |
|---:|---|---|---|
| 1 | **An toàn** | Số dư ký quỹ đang đáp ứng tốt các vị thế đang mở. | Tiếp tục theo dõi biến động giá bình thường. |
| 2 | **Cảnh báo** | Tỷ lệ ký quỹ đang tiến gần ngưỡng rủi ro do thị trường đi ngược chiều. | Cần theo dõi sát, cân nhắc nộp thêm ký quỹ hoặc chủ động giảm bớt vị thế. |
| 3 | **Hủy lệnh** | Tài khoản chạm ngưỡng cảnh báo cao liên quan đến việc hủy các lệnh chờ để giảm áp lực ký quỹ. | Kiểm tra ngay số tiền cần bổ sung và các vị thế đang mở. |
| 4 | **Thanh lý** | Tài khoản chạm ngưỡng xử lý rủi ro cao nhất (ngưỡng thanh lý theo quy định). | Liên hệ bộ phận hỗ trợ / xử lý ký quỹ khẩn cấp theo quy định thành viên kinh doanh. |

---

## 3. Bảng 5 loại hiệu lực lệnh (Time In Force) trên MXPro

*(Danh sách lựa chọn thực tế hiển thị linh hoạt theo từng mã hợp đồng và loại lệnh do hệ thống quy định.)*

| Ký hiệu | Tên tiếng Việt | Ý nghĩa dễ hiểu |
|---|---|---|
| **DAY** | Trong ngày | Lệnh chỉ có hiệu lực đến hết phiên giao dịch trong ngày hôm đó; cuối phiên chưa khớp sẽ tự hết hạn. |
| **GTC** | Đến khi hủy | Giữ lệnh qua nhiều phiên cho đến khi khớp hết hoặc bạn chủ động bấm hủy. |
| **GTD** | Đến ngày | Giữ lệnh đến đúng ngày hết hạn do bạn chọn. |
| **IOC** | Khớp ngay, hủy phần dư | Khớp ngay lập tức được bao nhiêu hợp đồng thì khớp, phần chưa khớp hủy ngay tại chỗ. |
| **FOK** | Khớp toàn bộ hoặc hủy | Hoặc khớp đủ 100% khối lượng ngay lập tức, hoặc hủy toàn bộ lệnh (không chấp nhận khớp một phần). |

---

## 4. Từ điển thuật ngữ Trading Anh – Việt cho người mới

| Thuật ngữ tiếng Anh | Nghĩa tiếng Việt | Giải thích ngắn gọn 1 câu |
|---|---|---|
| **Order** | Lệnh giao dịch | Yêu cầu mua hoặc bán gửi lên hệ thống; chưa tạo vị thế nếu chưa khớp. |
| **Fill / Execution** | Khớp lệnh | Sự kiện giao dịch được thực hiện thực tế; một lệnh có thể có nhiều lần khớp. |
| **Position** | Vị thế | Trạng thái hợp đồng thực tế đang nắm giữ sau các giao dịch đã khớp. |
| **Long** | Vị thế Mua | Nắm giữ chiều mua; có lợi khi giá tăng, bất lợi khi giá giảm. |
| **Short** | Vị thế Bán | Nắm giữ chiều bán; có lợi khi giá giảm, bất lợi khi giá tăng. |
| **Flat** | Không có vị thế | Khối lượng vị thế ròng bằng 0 (nhưng vẫn cần kiểm tra xem có còn lệnh chờ không). |
| **Partial Fill** | Khớp một phần | Lệnh mới khớp một phần khối lượng đặt, phần dư tiếp tục chờ. |
| **Average Price** | Giá bình quân | Giá vốn gia quyền của vị thế. Trên tab Vị thế mở, nhãn cột là **Giá mua**. |
| **Market Price** | Giá thị trường | Cột **Thị giá** trên Vị thế mở. Màu cột này so với giá mở cửa. |
| **Unrealized P&L / OTE** | Lãi/Lỗ tạm tính (chưa thực hiện) | Lãi/lỗ ước tính trên giấy của vị thế đang mở, nhảy liên tục theo giá. |
| **Realized P&L** | Lãi/Lỗ đã thực hiện | Lãi/lỗ đã chốt sổ sau khi đóng một phần hoặc toàn bộ vị thế. |
| **Margin** | Ký quỹ | Khoản tiền bảo đảm nghĩa vụ hợp đồng phái sinh (không phải mức lỗ tối đa). |
| **Margin Call** | Gọi ký quỹ | Yêu cầu nộp thêm tiền bảo đảm khi tài khoản xuống dưới ngưỡng an toàn. |
| **Leverage** | Đòn bẩy | Dùng vốn ký quỹ nhỏ để giao dịch hợp đồng có giá trị lớn (khuếch đại cả lãi lẫn lỗ). |
| **Slippage** | Trượt giá | Chênh lệch giữa mức giá mong đợi lúc bấm lệnh và mức giá khớp thực tế. |
| **Tick Size** | Bước giá | Mức thay đổi giá nhỏ nhất hợp lệ của một mã hợp đồng. |
| **Take Profit (TP)** | Chốt lời | Mức giá mục tiêu tự động đóng vị thế để khóa lợi nhuận. |
| **Stop Loss (SL)** | Cắt lỗ | Mức giá dừng để đóng vị thế nhằm giới hạn khoản lỗ. |
| **OCO** | One Cancels the Other | Nhóm lệnh liên kết hủy lẫn nhau *(chưa có loại lệnh OCO độc lập trên MXPro)*. |
| **Bracket Order** | Lệnh khung / kẹp | Lệnh mở kèm sẵn chốt lời và cắt lỗ *(MXPro triển khai qua tùy chọn gắn TP/SL khi đặt lệnh mới)*. |
| **Trailing Stop** | Dừng lỗ trượt | Lệnh dừng tự động dịch chuyển theo chiều giá có lợi *(không có trên MXPro)*. |
| **DOM** | Sổ giá theo độ sâu thị trường | Bảng liệt kê các mức giá đang chờ mua và chờ bán trên thị trường (hiển thị trên giao diện Futures). |
