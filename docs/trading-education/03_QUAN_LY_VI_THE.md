# 03. HIỂU VỀ VỊ THẾ (POSITIONS)

> Đây là chương trọng tâm về quản lý vị thế, kế thừa toàn bộ nền tảng từ `quan-ly-vi-the.md` và đối chiếu với những gì người dùng thực sự nhìn thấy và thao tác trên ứng dụng MXPro.

---

## 1. Vị thế là gì? Long, Short và Flat

### 1. Hiểu đơn giản
**Vị thế (Position)** là trạng thái nắm giữ hợp đồng thực tế trên tài khoản của bạn sau khi các giao dịch đã được khớp. Với mỗi mã hợp đồng, tại bất kỳ thời điểm nào tài khoản của bạn cũng rơi vào 1 trong 3 trạng thái:
- **Long Position (Vị thế Mua):** Đang nắm giữ chiều mua — có lợi khi giá **tăng**, bất lợi khi giá **giảm** (xét đơn giản trước phí).
- **Short Position (Vị thế Bán):** Đang nắm giữ chiều bán — có lợi khi giá **giảm**, bất lợi khi giá **tăng** (xét đơn giản trước phí).
- **Flat (Không có vị thế):** Khối lượng vị thế ròng bằng **0**.

### 2. Trên MXPro
Trên màn hình **Vị thế mở**, MXPro giúp bạn nhận diện ngay hướng vị thế bằng ký hiệu và màu sắc:
- **Màu xanh lá có chữ `M`** (ví dụ `M3`): Đang giữ vị thế **Mua (Long) 3 hợp đồng**.
- **Màu đỏ có chữ `B`** (ví dụ `B2`): Đang giữ vị thế **Bán (Short) 2 hợp đồng**.
- Khi không còn dòng vị thế nào của hợp đồng đó, tài khoản đang **Flat** với hợp đồng đó.

### 3. Điều cần ghi nhớ
> **Flat không đồng nghĩa với hết lệnh chờ!** Bạn có thể đã đóng hết vị thế về 0, nhưng nếu vẫn còn một lệnh chờ trên Sổ lệnh thì khi lệnh đó khớp sau này, tài khoản sẽ bất ngờ mở lại vị thế mới.

---

## 2. Vòng đời của một Vị thế

*(Kiến thức nền — từ `quan-ly-vi-the.md`)*

Mỗi vị thế đi qua 6 giai đoạn từ lúc sinh ra đến lúc kết thúc hoàn toàn:

```mermaid
flowchart TD
    G1["1. Chưa có vị thế (FLAT)"] --> G2["2. Đặt lệnh mở (Mua hoặc Bán)"]
    G2 --> G3{"3. Lệnh được tiếp nhận?"}
    G3 -- "Không" --> R["Từ chối (Vẫn FLAT)"]
    G3 -- "Có" --> W["Chờ khớp trên Sổ lệnh"]
    W --> G4["4. Khớp 1 phần hoặc toàn bộ<br/>→ Vị thế hình thành (Long / Short)"]
    G4 --> G5["5. Theo dõi & Quản lý vị thế<br/>(Giá, Khối lượng, Lãi/Lỗ, Ký quỹ, TP/SL)"]
    G5 --> G6["6. Đóng vị thế (Đặt lệnh đối ứng / Đóng vị thế)"]
    G6 --> K{"Lệnh đóng đã khớp?"}
    K -- "Chưa khớp" --> G5
    K -- "Khớp 1 phần / toàn bộ" --> U{"Kiểm tra vị thế còn lại"}
    U -- "Còn khối lượng > 0" --> G5
    U -- "Bằng 0 (FLAT)" --> F["Xác nhận đã đóng sạch:<br/>Vị thế mở = 0 + Không còn lệnh chờ"]
```

---

## 3. Đọc hiểu 6 thông số cốt lõi trên màn hình Vị thế

Khi mở màn hình **Vị thế mở** trên MXPro, bạn cần hiểu rõ 6 con số sau:

### 3.1. Khối lượng vị thế và Khối lượng khả dụng để đóng
- **Tổng khối lượng vị thế:** Tổng số hợp đồng bạn đang nắm giữ (ví dụ đang Long 5 hợp đồng).
- **Khối lượng khả dụng để đóng:** Số hợp đồng **thực tế bạn có thể bấm đóng ngay lúc này**.
  - *Ví dụ thực tế:* Bạn đang giữ **Long 5**, nhưng trước đó bạn đã đặt sẵn một lệnh **Bán Giới hạn 2 hợp đồng** đang nằm chờ khớp. Khi đó, tổng vị thế vẫn là 5, nhưng 2 hợp đồng đã bị giữ cho lệnh chờ nên **khối lượng khả dụng để đóng** có thể chỉ còn **3**.
  - *Trên MXPro:* Nút đóng trên dòng vị thế **chỉ hiển thị** khi khối lượng khả dụng lớn hơn 0. Nếu khối lượng khả dụng bằng 0 (do toàn bộ đang bị khóa bởi lệnh chờ), bạn cần sang Sổ lệnh hủy lệnh chờ trước rồi mới đóng được.

### 3.2. Giá bình quân (Average Price)
- **Hiểu đơn giản:** Là mức **giá vốn trung bình** của toàn bộ số hợp đồng bạn đang giữ, tính theo bình quân gia quyền khi bạn khớp nhiều lần ở các mức giá khác nhau:
  $$\text{Giá bình quân} = \frac{\text{Tổng (Giá khớp} \times \text{Khối lượng khớp)}}{\text{Tổng khối lượng khớp}}$$
- **Ví dụ thực tế:**
  - Lần 1: Mua khớp **4 hợp đồng** ở giá **100**.
  - Lần 2: Mua khớp thêm **6 hợp đồng** ở giá **110**.
  - Giá bình quân = $\frac{(4 \times 100) + (6 \times 110)}{4 + 6} = \frac{400 + 660}{10} = \mathbf{106}$.
  - *(Chú ý: Không phải trung bình cộng $(100+110)/2 = 105$, vì khối lượng ở giá 110 lớn hơn!)*
- **Lưu ý chưa xác minh:** Khi bạn đóng một phần vị thế, giá bình quân của phần còn lại giữ nguyên hay thay đổi theo lô khớp cũ/mới (như nguyên tắc nhập trước – xuất trước) là quy tắc hạch toán phía hệ thống máy chủ — *Chưa xác minh được từ hệ thống MXPro* (ứng dụng hiển thị trực tiếp mức giá bình quân do hệ thống trả về).

### 3.3. Giá thị trường (Market Price)
- Là mức giá giao dịch hiện tại của hợp đồng, cập nhật liên tục để tính xem vị thế của bạn đang lãi hay lỗ tạm tính bao nhiêu.

### 3.4. Lãi/Lỗ tạm tính (Unrealized P&L)
- **Hiểu đơn giản:** Lãi/lỗ ước tính trên giấy nếu bạn đóng vị thế ngay ở mức giá thị trường hiện tại.
- **Công thức minh họa giản lược (trước phí):**
  - Với vị thế **Long:** $\text{Lãi/Lỗ} \approx (\text{Giá thị trường} - \text{Giá bình quân}) \times \text{Hệ số quy đổi hợp đồng} \times \text{Số hợp đồng}$
  - Với vị thế **Short:** $\text{Lãi/Lỗ} \approx (\text{Giá bình quân} - \text{Giá thị trường}) \times \text{Hệ số quy đổi hợp đồng} \times \text{Số hợp đồng}$
- **Ví dụ thực tế:** Hệ số quy đổi 1 hợp đồng là 10 đơn vị tiền.
  - Bạn **Short 2 hợp đồng** ở giá **100**.
  - Nếu giá giảm xuống **96**: Lãi tạm tính = $(100 - 96) \times 10 \times 2 = \mathbf{+80}$.
  - Nếu giá tăng lên **103**: Lỗ tạm tính = $(100 - 103) \times 10 \times 2 = \mathbf{-60}$.

### 3.5. Lãi/Lỗ đã thực hiện (Realized P&L)
- Là khoản lãi/lỗ **đã chốt sổ** sau khi bạn đóng một phần hoặc toàn bộ vị thế (được theo dõi tại khu vực **Vị thế đã đóng** và tổng hợp trong mục **Tài sản**).

### 3.6. Ký quỹ và Quản trị rủi ro
- Trên màn hình **Vị thế mở**, MXPro cộng dồn khoản ký quỹ yêu cầu của các vị thế đang giữ thành **Tổng vốn**, kèm **Tổng lãi/lỗ tạm tính** và **Phần trăm lãi/lỗ** so với tổng vốn đó.
- **Rủi ro không chỉ nằm ở chiều giá (từ `quan-ly-vi-the.md`):** Khi giữ vị thế, bạn còn phải lưu ý các rủi ro khác như: trượt giá, thanh khoản thấp khó thoát hàng, lệnh dừng không khớp ở giá mong muốn, yêu cầu ký quỹ tăng đột ngột, gần ngày đáo hạn hợp đồng, đặt nhầm khối lượng/kỳ hạn, hoặc lỗi đường truyền làm màn hình cập nhật chậm.

---

## 4. Sự khác nhau giữa tiểu khoản MXV / ACM và tiểu khoản Futures trên MXPro

**(MXPro thực tế):** Tùy loại tiểu khoản bạn đang chọn, màn hình **Vị thế mở** có 3 điểm khác biệt rõ rệt đã được xác minh:

| Tiêu chí | Tiểu khoản MXV và ACM | Tiểu khoản Futures |
|---|---|---|
| **Giao diện hiển thị** | Bảng vị thế mở tiêu chuẩn ngay trong ứng dụng, có thẻ tổng vốn, tổng lãi/lỗ VND và tỷ lệ %. | Giao diện bảng vị thế mở chuyên biệt dành riêng cho thị trường Futures. |
| **Cách tính và cập nhật Lãi/Lỗ tạm tính** | Tính theo chênh lệch giữa giá thị trường trực tiếp và giá bình quân (quy đổi ra VND và trừ phí dự kiến). | Lấy trực tiếp giá trị lãi/lỗ từ hệ thống và cập nhật trực tiếp theo giá thị trường trên giao diện Futures (đơn vị quy đổi USD/tỷ giá). |
| **Cách thực hiện đóng một phần vị thế** | Bấm **Đóng tất cả**, sau đó chỉnh giảm số lượng muốn đóng trên hộp thoại xác nhận hàng loạt. | Thực hiện thao tác đóng trực tiếp trên từng dòng vị thế ở giao diện Futures *(nút Đóng tất cả trên Futures luôn đóng toàn bộ các vị thế được chọn)*. |

---

## 5. Đóng vị thế: Đóng toàn bộ vs. Đóng một phần

### 1. Hiểu đơn giản
- **Đóng toàn bộ:** Thực hiện giao dịch đối ứng bằng đúng **100% khối lượng đang giữ** để đưa vị thế về **Flat (0)**.
  - *Ví dụ:* Đang Long 3 → Đóng 3 → Khớp đủ → Vị thế về **0 (Flat)**.
- **Đóng một phần:** Chỉ đóng bớt một phần khối lượng, **giữ lại phần còn lại** để tiếp tục theo dõi.
  - *Ví dụ:* Đang Long 5 → Đóng 2 → Khớp đủ → Vị thế còn **Long 3**. Phần 2 hợp đồng đã đóng chốt Lãi/Lỗ thực hiện; phần 3 hợp đồng còn lại tiếp tục chạy Lãi/Lỗ tạm tính.

### 2. Bốn tình huống dễ nhầm khi đóng vị thế
1. **Khớp một phần khi đóng:** Đang Long 5, đặt bán 5 để đóng, nhưng thị trường mới khớp 3 → Vị thế **vẫn còn Long 2** (chưa đóng hết!).
2. **Đóng vượt khối lượng:** Đang Long 2 mà sang màn hình đặt lệnh tự đặt Bán 3. Tùy quy định tài khoản, phần vượt 1 hợp đồng có thể vô tình mở ngược thành **Short 1** hoặc bị từ chối (*Chưa xác minh được từ hệ thống MXPro*). Cách an toàn nhất là dùng chức năng **Đóng vị thế** ngay trên màn hình Vị thế mở (nơi MXPro khóa trần bằng đúng khối lượng khả dụng).
3. **Đóng vị thế khi còn lệnh chờ:** Việc đóng vị thế trên MXPro **không tự động hủy** các lệnh chờ độc lập đang nằm trên Sổ lệnh.
4. **Đóng vị thế bị từ chối / thất bại một phần:** Khi bấm đóng nhiều vị thế cùng lúc, có thể một số mã đóng thành công còn một số mã thất bại (ví dụ do ngoài giờ giao dịch) — những mã thất bại vẫn còn nguyên rủi ro vị thế mở!

---

## 6. Kiểm tra hiểu bài
> *Câu hỏi:* Bạn đang giữ **Long 6** hợp đồng ở giá bình quân **100**. Bạn đóng một phần **2 hợp đồng** ở giá **105** (khớp đủ). Hỏi sau giao dịch này bạn còn bao nhiêu hợp đồng, và 2 hợp đồng vừa đóng tạo ra Unrealized P&L hay Realized P&L?
> *Đáp án:* Bạn còn **Long 4** hợp đồng (vẫn tiếp tục chạy Unrealized P&L). Phần **2 hợp đồng vừa đóng** đã tạo ra **Realized P&L** (lãi đã thực hiện).
