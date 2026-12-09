# 01. KIẾN THỨC TRADING TỪ CON SỐ 0

> Chương này giải thích tất cả các khái niệm nền tảng nhất của giao dịch hàng hóa phái sinh bằng ngôn ngữ đời thường và ví dụ số học đơn giản. Nếu bạn chưa từng giao dịch bao giờ, hãy đọc thật chậm chương này — hiểu chắc chương này thì mọi chương sau sẽ trở nên rất dễ dàng.

---

## 1. Trading và Hợp đồng giao dịch là gì?

### 1. Hiểu đơn giản
- **Trading (Giao dịch):** Là hoạt động **mua và bán** để hưởng chênh lệch giá (mua thấp bán cao, hoặc bán cao mua lại thấp), hoặc để phòng vệ rủi ro khi giá hàng hóa biến động.
- **Hợp đồng giao dịch (Contract):** Thay vì phải ra chợ mua 10 tấn cà phê rồi thuê kho cất giữ, trên sàn giao dịch hàng hóa phái sinh bạn giao dịch một **hợp đồng tiêu chuẩn**. Mỗi hợp đồng quy định sẵn mặt hàng (cà phê, dầu thô, ngô, bạc...), quy mô 1 hợp đồng là bao nhiêu, bước nhảy giá tối thiểu là bao nhiêu và ngày đáo hạn.
- **Mã hợp đồng:** Là tên định danh riêng cho từng mặt hàng và từng kỳ hạn (ví dụ: hợp đồng tháng 5 khác với hợp đồng tháng 7).

### 2. Trên MXPro
Khi vào màn hình đặt lệnh, việc đầu tiên bạn làm là chọn đúng **tiểu khoản** và **mã hợp đồng** muốn giao dịch.

### 3. Điều cần ghi nhớ
- *(Kiến thức nền)* Mở vị thế mua trên hợp đồng tương lai **không có nghĩa là hàng hóa thật sẽ được chở đến nhà bạn**. Phần lớn người giao dịch quản lý trạng thái hợp đồng và đóng vị thế trước ngày đáo hạn để chốt chênh lệch lãi/lỗ.
- Nhầm mã hợp đồng hoặc nhầm kỳ hạn là một trong những lỗi phổ biến nhất của người mới.

---

## 2. Buy & Sell — Long & Short — Open & Close

Đây là 3 cặp khái niệm người mới dễ nhầm lẫn nhất. Hãy tách chúng ra rõ ràng:

### 1. Hiểu đơn giản
- **Buy (Mua)** và **Sell (Bán)** là **HÀNH ĐỘNG** bạn bấm nút đặt lệnh.
- **Long (Vị thế Mua)** và **Short (Vị thế Bán)** là **TRẠNG THÁI ĐANG NẮM GIỮ** của tài khoản sau khi lệnh đã khớp:
  - **Long:** Bạn có lợi khi giá **tăng**, bị lỗ khi giá **giảm** (xét đơn giản trước phí).
  - **Short:** Bạn có lợi khi giá **giảm**, bị lỗ khi giá **tăng** (xét đơn giản trước phí).
  - **Flat (Không có vị thế):** Bạn đang giữ `0` hợp đồng, không chịu lãi/lỗ khi giá chạy.
- **Open (Mở vị thế)** và **Close (Đóng vị thế)** là **MỤC ĐÍCH** của giao dịch:
  - **Mở vị thế:** Bắt đầu nắm giữ hợp đồng (từ Flat sang Long/Short) hoặc mua/bán thêm cùng chiều.
  - **Đóng vị thế:** Thực hiện giao dịch **ngược chiều (đối ứng)** để giảm bớt hoặc đưa vị thế về 0 (Flat).

> **Nhiều người mới hỏi: "Tôi chưa có hàng thì làm sao bán (Short) được?"**
> Trong giao dịch phái sinh, bạn không cần có hàng sẵn trong kho. Bạn chỉ cần có tiền **ký quỹ** bảo đảm. Nếu dự đoán giá đang cao (ví dụ 100) và sắp giảm, bạn có thể mở vị thế **Bán (Short)** ở 100. Khi giá giảm xuống 95, bạn **Mua lại (Buy)** để đóng vị thế, thu về phần chênh lệch 5 điểm (trước phí). Ngược lại nếu giá tăng lên 105, bạn lỗ 5 điểm.

### 2. Bảng so sánh Long và Short

| Nội dung | Long (Vị thế Mua) | Short (Vị thế Bán) |
|---|---|---|
| Kỳ vọng giá (đơn giản) | Mong giá **tăng** | Mong giá **giảm** |
| Rủi ro khi giá đi ngược | Giá **giảm** | Giá **tăng** |
| Giao dịch đối ứng để đóng | **Sell** (Bán) | **Buy** (Mua) |

### 3. Hai bẫy tư duy cần tránh
- **Buy KHÔNG đồng nghĩa với Long trong mọi tình huống:** Nếu bạn đang **Short 3** và bạn **Buy 3** (khớp đủ), tài khoản của bạn trở về **Flat (0)** — lúc này Buy là để **đóng Short**, không phải để mở Long.
- **Sell KHÔNG đồng nghĩa với Short trong mọi tình huống:** Nếu bạn đang **Long 2** và bạn **Sell 2** (khớp đủ), tài khoản trở về **Flat (0)** — lúc này Sell là để **đóng Long**, không phải để mở Short.

### 4. Kiểm tra hiểu bài
> *Câu hỏi:* Bạn đang nắm giữ **Short 4** hợp đồng. Giá giảm đúng như dự đoán và bạn muốn đóng toàn bộ vị thế. Bạn cần thực hiện giao dịch chiều nào (Buy hay Sell) và bao nhiêu hợp đồng?
> *Đáp án:* **Buy 4** hợp đồng để đóng Short 4 về Flat.

---

## 3. Order — Fill / Execution — Position

### 1. Hiểu đơn giản (Ví dụ đặt trà sữa)
Hãy tưởng tượng bạn dùng điện thoại đặt mua **10 ly trà sữa** với giá tối đa 30.000đ/ly:
- **Order (Lệnh):** Chính là **đơn đặt hàng "Mua 10 ly giá 30k"** bạn vừa bấm gửi đi. Đơn này có thể đang chờ quán nhận, đang giao dở, đã giao hết, bị hủy hoặc bị quán từ chối.
- **Fill / Execution (Khớp lệnh):** Là **từng đợt giao hàng thực tế**. Ví dụ đợt 1 quán giao 4 ly, đợt 2 giao tiếp 3 ly. Một Order có thể có **0, 1 hoặc nhiều Fill**.
- **Position (Vị thế):** Là **số ly trà sữa thực sự đang nằm trên bàn của bạn** ngay lúc này (7 ly).

### 2. Ví dụ thực tế trong giao dịch
- Ban đầu tài khoản **Flat (0)**.
- Bạn đặt **Order: Buy 10 hợp đồng** giá 100 → Đơn vừa gửi, chưa ai bán ở giá 100 → **Position vẫn là 0 (Flat)**.
- Thị trường có người bán 4 hợp đồng giá 100 → Xảy ra **Fill 1 (4 hợp đồng)** → **Position lập tức thành Long 4**, còn 6 hợp đồng trên lệnh vẫn đang chờ.
- Bạn đổi ý, bấm **Hủy lệnh** → 6 hợp đồng chưa khớp bị hủy bỏ → **Position vẫn là Long 4** (không hề biến mất!).

### 3. Trên MXPro
- Mọi yêu cầu bạn đặt (đang chờ, khớp một phần, khớp hết, đã hủy, bị từ chối) nằm ở màn hình **Sổ lệnh**.
- Khi bấm vào một dòng lệnh trong Sổ lệnh, bạn xem được chi tiết từng lần khớp (**Fill**).
- Các hợp đồng đang nắm giữ nằm ở tab **Vị thế mở**. Cột **KL** ghi **M** + số nếu là Long, **B** + số nếu là Short. Màu chữ **KL** trên bảng đi theo lãi/lỗ: xanh khi đang lãi, đỏ khi đang lỗ. Ảnh thực tế có **B6** màu xanh vì Short 6 hợp đồng đang lãi.

### 4. Điều cần ghi nhớ
- **Đặt lệnh ≠ Khớp lệnh.**
- **Khớp lệnh ≠ Đóng hết vị thế** (có thể chỉ mới đóng một phần hoặc khớp một phần).
- **Hủy lệnh ≠ Đóng vị thế.**

---

## 4. Margin (Ký quỹ) và Đòn bẩy

### 1. Hiểu đơn giản
- **Margin (Ký quỹ):** Là khoản **tiền đặt cọc bảo đảm** bạn phải có trong tài khoản để mở và duy trì hợp đồng phái sinh.
- **Leverage (Đòn bẩy):** Vì tiền ký quỹ chỉ bằng một phần nhỏ so với giá trị thực của cả hợp đồng hàng hóa, nên một biến động giá nhỏ cũng có thể tạo ra khoản lãi hoặc lỗ rất lớn so với số tiền bạn bỏ ra ký quỹ.
- **Margin Call (Gọi ký quỹ):** Là thông báo yêu cầu bạn nộp thêm tiền bảo đảm khi tài khoản bị lỗ làm giảm vốn xuống dưới ngưỡng an toàn quy định.

### 2. Ví dụ thực tế
Giả sử giá trị 1 hợp đồng hàng hóa là 200 triệu đồng, nhưng mức ký quỹ ban đầu chỉ yêu cầu 20 triệu đồng (tức 10%).
- Nếu giá hợp đồng chỉ tăng 5% (+10 triệu đồng), bạn lãi 10 triệu trên 20 triệu vốn ký quỹ (tức +50%).
- Ngược lại, nếu giá giảm 10% (-20 triệu đồng), bạn mất sạch 20 triệu ký quỹ; nếu giá giảm tiếp 12% (-24 triệu đồng), khoản lỗ đã **vượt cả số tiền ký quỹ ban đầu**.

### 3. Trên MXPro
- Trong mục **Tài sản**, MXPro hiển thị các chỉ số ký quỹ do hệ thống tính sẵn: Ký quỹ yêu cầu, Ký quỹ khả dụng, Tỷ lệ ký quỹ, Số tiền cần bổ sung và 4 mức trạng thái rủi ro tài khoản (**An toàn**, **Cảnh báo**, **Hủy lệnh**, **Thanh lý**).
- **Lưu ý thực tế:** MXPro **không có** nút cho người dùng tự chỉnh mức đòn bẩy; mức ký quỹ áp dụng theo quy định của từng hợp đồng và tài khoản.

### 4. Điều cần ghi nhớ
> **Cảnh báo quan trọng (từ `quan-ly-vi-the.md`):** **Ký quỹ KHÔNG PHẢI là mức lỗ tối đa!** Đừng bao giờ dùng toàn bộ tiền trong tài khoản chỉ để vừa đủ mức ký quỹ tối thiểu.

---

## 5. Unrealized P&L và Realized P&L (Lãi/Lỗ tạm tính và Đã thực hiện)

**P&L** là viết tắt của *Profit and Loss* (Lãi và Lỗ).

### 1. Hiểu đơn giản
- **Unrealized P&L (Lãi/Lỗ chưa thực hiện / Tạm tính):** Là khoản lãi hoặc lỗ *ước tính trên giấy* của vị thế **đang mở**, tính theo giá thị trường tại từng giây. Giá tăng thì số này tăng, giá giảm thì số này giảm — **chưa phải tiền đã bỏ túi**.
- **Realized P&L (Lãi/Lỗ đã thực hiện):** Là khoản lãi hoặc lỗ **đã chốt sổ** sau khi bạn đóng một phần hoặc toàn bộ vị thế. (Số tiền thực nhận cuối cùng còn phụ thuộc phí, thuế và các điều chỉnh theo quy định.)

### 2. Ví dụ thực tế
Giả sử mỗi 1 điểm giá của 1 hợp đồng X tương ứng với **10 đơn vị tiền** (bỏ qua phí):
- Bạn mở **Long 2 hợp đồng** tại giá **100**.
- Lúc 10h00, giá thị trường tăng lên **103**:
  - Lãi tạm tính (**Unrealized P&L**) = $(103 - 100) \times 10 \times 2 = +60$.
- Lúc 10h05, giá tụt về **98**:
  - Lỗ tạm tính (**Unrealized P&L**) = $(98 - 100) \times 10 \times 2 = -40$.
- Lúc 10h10, giá hồi lên **102**, bạn bán đóng cả 2 hợp đồng và khớp tại **102**:
  - Vị thế về **Flat (0)**.
  - Lãi đã thực hiện (**Realized P&L**, trước phí) = $(102 - 100) \times 10 \times 2 = +40$.

### 3. Trên MXPro
- **Lãi/lỗ tạm tính** của vị thế đang mở nằm ở cột **Lãi/Lỗ** trên tab **Vị thế mở** và tab **Chi tiết vị thế**. Ảnh Vị thế mở ghi cột này là **1,129,180** màu xanh.
- **Lãi/lỗ đã thực hiện** nằm ở tab **Vị thế đóng** (trên ảnh, tab này bị cắt còn “Vị thế đó…”) và ở mục **Tài sản**. Ảnh không mở tab Vị thế đóng.

### 4. Kiểm tra hiểu bài
> *Câu hỏi:* Tài khoản đang Long 1 hợp đồng giá 100, giá thị trường hiện tại là 110 nên màn hình báo đang lãi tạm tính +100. Bạn có chắc chắn sẽ thu được đúng +100 nếu ngày mai mới đóng vị thế không?
> *Đáp án:* **Không.** Đó mới chỉ là lãi tạm tính (Unrealized P&L); đến ngày mai giá có thể giảm sâu khiến khoản lãi biến mất hoặc chuyển thành lỗ.
