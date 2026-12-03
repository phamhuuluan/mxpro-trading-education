# 04. MỐI QUAN HỆ GIỮA ORDERS, FILLS VÀ POSITIONS

> Đây là chương quan trọng nhất của toàn bộ giáo trình. Nếu bạn hiểu thật thấu đáo sơ đồ và ví dụ 7 bước trong chương này, bạn sẽ giải thích được hầu hết mọi hiện tượng xảy ra trên màn hình giao dịch MXPro.

---

## 1. Bức tranh trực quan: Orders → Fills → Positions

Hãy nhớ nguyên lý dòng chảy một chiều: **Vị thế (Position) KHÔNG tự sinh ra từ Lệnh (Order) — nó chỉ sinh ra và thay đổi từ các Giao dịch đã khớp (Fills).**

```mermaid
flowchart LR
    O["LỆNH (ORDER)<br/>Đặt Mua 10 hợp đồng"]
    F1["KHỚP LẦN 1 (FILL 1)<br/>Khớp 4 @ giá 100"]
    F2["KHỚP LẦN 2 (FILL 2)<br/>Khớp 3 @ giá 102"]
    W["PHẦN CHƯA KHỚP: 3<br/>(Chờ khớp hoặc bị Hủy)"]
    P["VỊ THẾ (POSITION)<br/>Long 7 @ Giá BQ 100.86"]

    O -->|"Sàn khớp đợt 1"| F1
    O -->|"Sàn khớp đợt 2"| F2
    O -.->|"Chưa khớp → Không vào Vị thế"| W
    F1 -->|"Cộng vào vị thế"| P
    F2 -->|"Cộng vào vị thế"| P
```

---

## 2. Giải đáp 9 câu hỏi bản chất (Ai học trading cũng phải rõ)

| # | Câu hỏi | Câu trả lời rõ ràng |
|---|---|---|
| 1 | **Một lệnh có thể khớp nhiều lần không?** | **Có.** Một lệnh Mua 10 hợp đồng có thể khớp làm 2, 3 hoặc nhiều lần khác nhau (ví dụ lần 1 khớp 4, lần 2 khớp 3, lần 3 khớp 3) ở các mức giá khác nhau. Trên MXPro, bạn bấm vào từng dòng lệnh ở Sổ lệnh sẽ thấy toàn bộ lịch sử từng lần khớp này. |
| 2 | **Khi lệnh chưa khớp (`Chờ khớp`), vị thế thay đổi chưa?** | **Chưa.** Lệnh mới chỉ nằm chờ trên sàn, chưa có Fill nên Vị thế không đổi. |
| 3 | **Khi lệnh khớp một phần (`Khớp 1 phần`) thì chuyện gì xảy ra?** | Phần đã khớp **lập tức đi vào Vị thế** (tăng hoặc giảm vị thế ngay). Phần chưa khớp vẫn tiếp tục nằm chờ trên Sổ lệnh. |
| 4 | **Khi lệnh khớp toàn bộ (`Khớp hết`) thì chuyện gì xảy ra?** | Toàn bộ khối lượng của lệnh đã đi qua Fill và phản ánh vào Vị thế. Tuy nhiên, vị thế sau đó là mở mới, tăng thêm, giảm bớt hay về 0 còn phụ thuộc trạng thái vị thế *trước đó*. |
| 5 | **Một vị thế có thể hình thành từ nhiều lệnh không?** | **Có.** Ví dụ sáng bạn đặt Lệnh #1 Mua 2 hợp đồng (khớp đủ), chiều đặt thêm Lệnh #2 Mua 3 hợp đồng cùng mã (khớp đủ) → trên màn hình Vị thế mở gộp thành **1 dòng vị thế ròng Long 5**. |
| 6 | **Một lệnh đóng có thể chỉ đóng được một phần vị thế không?** | **Có**, trong 2 trường hợp: (a) Bạn chủ động chọn khối lượng đóng nhỏ hơn vị thế đang giữ, hoặc (b) Bạn đặt đóng toàn bộ nhưng thị trường mới khớp được một phần. |
| 7 | **Tại sao Sổ lệnh và Vị thế mở có thể hiển thị trạng thái khác nhau?** | Có 3 lý do: (1) Lệnh đang `Chờ khớp` thì Sổ lệnh đã hiện nhưng Vị thế chưa có; (2) Lệnh đã `Khớp hết` hoặc `Đã huỷ` nhưng Vị thế vẫn đang mở; (3) Trên MXPro, Sổ lệnh và Vị thế mở cập nhật theo hai nhịp độc lập nhau nên khi mạng chập chờn có thể lệch nhau vài giây — chỉ cần kéo làm mới màn hình là đồng bộ lại. |
| 8 | **Tại sao hủy lệnh không làm mất vị thế đã hình thành?** | Vì hủy lệnh chỉ có tác dụng với **phần chưa khớp** đang nằm chờ trên sàn. Những hợp đồng đã khớp trước đó là giao dịch đã hoàn tất, không thể "rút lại", chỉ có thể đóng bằng giao dịch đối ứng. |
| 9 | **Tại sao tài khoản đã Flat (vị thế = 0) nhưng vẫn có thể còn lệnh chờ?** | Vì Sổ lệnh và Vị thế là hai sổ quản lý độc lập. Việc bạn đóng hết vị thế không mặc định xóa các lệnh chờ khác trên Sổ lệnh. Nếu quên hủy lệnh chờ đó, khi giá chạm tới sau này nó sẽ khớp và mở lại vị thế mới! |

---

## 3. Ví dụ xuyên suốt 7 bước: Từ Flat đến lúc đóng sạch về Flat

*(Ví dụ học tập với số liệu giả định, theo nguyên tắc bù trừ ròng chuẩn. Đối chiếu với MXPro được ghi rõ ngay bên dưới bảng.)*

**Câu chuyện giao dịch hợp đồng X:**
- **Bước 1:** Ban đầu tài khoản **Flat** (chưa có vị thế, chưa có lệnh).
- **Bước 2:** Bạn đặt **Lệnh #1: Mua 10 hợp đồng** (lệnh Giới hạn). Hệ thống tiếp nhận thành công.
- **Bước 3:** Lệnh #1 **khớp 4 hợp đồng** ở giá **100**.
- **Bước 4:** Lệnh #1 **khớp tiếp 3 hợp đồng** ở giá **102**.
- **Bước 5:** Thấy giá chạy nhanh, bạn bấm **Hủy 3 hợp đồng còn lại** chưa khớp của Lệnh #1.
- **Bước 6:** Giá tăng lên 105, bạn đặt **Lệnh #2: Bán 5 hợp đồng** để đóng bớt vị thế, nhưng thị trường mới **khớp 2 hợp đồng** ở giá **105**, còn 3 đang chờ.
- **Bước 7:** Bạn muốn đóng sạch toàn bộ để nghỉ giao dịch. Bạn **hủy 3 hợp đồng đang chờ** của Lệnh #2, sau đó thực hiện **đóng tiếp 5 hợp đồng còn lại** và khớp đủ cả 5 ở giá **104** (Lệnh #3).

### Bảng diễn biến từng bước

| Bước | Hành động của bạn | Tình trạng trên Sổ lệnh (Orders) | Đã khớp (của lệnh) | Còn chờ (của lệnh) | Vị thế mở (Position) | Giá bình quân vị thế |
|---|---|---|---:|---:|---:|---:|
| **1** | Ban đầu | Chưa có lệnh nào | 0 | 0 | **Flat (0)** | — |
| **2** | Đặt Lệnh #1: Mua 10 | Lệnh #1: **Chờ khớp** | 0 | 10 | **Flat (0)** | — |
| **3** | Lệnh #1 khớp 4 @ 100 | Lệnh #1: **Khớp 1 phần** | 4 | 6 | **Long 4** | **100.00** |
| **4** | Lệnh #1 khớp tiếp 3 @ 102 | Lệnh #1: **Khớp 1 phần** | 7 | 3 | **Long 7** | **100.86** |
| **5** | Hủy 3 còn lại của Lệnh #1 | Lệnh #1: **Đã huỷ** *(đã khớp 7/10)* | 7 | 0 | **Long 7** | **100.86** |
| **6** | Đặt Lệnh #2: Bán 5 → khớp 2 @ 105 | Lệnh #1: Đã huỷ<br/>Lệnh #2: **Khớp 1 phần** | #2: 2 | #2: 3 | **Long 5** | **100.86** |
| **7** | Hủy 3 dư của #2, đóng tiếp 5 → khớp đủ 5 @ 104 | Lệnh #2: **Đã huỷ** *(khớp 2/5)*<br/>Lệnh #3: **Khớp hết** *(5/5)* | #3: 5 | 0 | **Flat (0)** | — |

### Giải thích từng phép tính và điểm mấu chốt

1. **Bước 2:** Đã bấm đặt Mua 10 nhưng **Vị thế vẫn là 0 (Flat)** vì chưa có lần khớp nào.
2. **Bước 3:** Khớp 4/10 → Đã khớp = 4, Còn chờ = 6 → Ngay lập tức hình thành **Long 4** ở giá bình quân **100.00**.
3. **Bước 4:** Khớp thêm 3 @ 102 → Tổng đã khớp của Lệnh #1 = $4 + 3 = 7$, còn chờ = $10 - 7 = 3$.
   - Tính giá bình quân gia quyền:
     $$\text{Giá bình quân} = \frac{(4 \times 100) + (3 \times 102)}{4 + 3} = \frac{400 + 306}{7} = \frac{706}{7} \approx \mathbf{100.86}$$
4. **Bước 5 (Điểm dễ nhầm nhất):** Bạn bấm Hủy Lệnh #1 → 3 hợp đồng còn chờ biến mất (`Còn chờ = 0`), lệnh chuyển thành **Đã huỷ**, nhưng **vị thế Long 7 vẫn còn nguyên vẹn!**
5. **Bước 6:** Bán 5 nhưng chỉ khớp 2 → Vị thế giảm từ Long 7 xuống **Long 5** ($7 - 2 = 5$). Phần 2 hợp đồng đã đóng chốt lãi thực hiện (trước phí) mỗi đơn vị là $105 - 100.86 = +4.14$.
   - *Cảnh báo quan trọng:* Lúc này Lệnh #2 vẫn còn **3 hợp đồng đang chờ bán** trên Sổ lệnh!
6. **Bước 7 (Tại sao phải hủy 3 đang chờ trước khi đóng 5?):**
   - Nếu bạn quên hủy 3 hợp đồng đang chờ của Lệnh #2 mà lại đặt thêm một lệnh Bán 5 nữa, tổng khối lượng bán của bạn sẽ thành $3 + 5 = 8$ (lớn hơn vị thế Long 5 đang giữ!), có nguy cơ gây mở ngược sang Short 3 ngoài ý muốn.
   - Sau khi hủy 3 chờ và đóng khớp đủ 5 @ 104, vị thế giảm $5 - 5 = 0$ → **Flat**.

### Checklist 3 bước xác nhận bạn đã thực sự Flat sau Bước 7
- [ ] **Vị thế mở:** Hợp đồng X không còn dòng vị thế nào (khối lượng = 0).
- [ ] **Sổ lệnh:** Không còn lệnh nào của hợp đồng X ở trạng thái **Chờ khớp**, **Khớp 1 phần**, **Chờ gửi**, **Đã gửi**, hay **Lệnh treo** (kể cả lệnh Chốt lời / Cắt lỗ).
- [ ] **Vị thế đã đóng:** Đã ghi nhận đủ tổng 7 hợp đồng được tất toán (2 hợp đồng ở Bước 6 + 5 hợp đồng ở Bước 7) cùng khoản Lãi/Lỗ đã thực hiện.

### Đối chiếu với thực tế trên MXPro
- **Điểm khớp với MXPro:** Trên MXPro, khi một lệnh khớp nhiều lần (Bước 3 & 4), Sổ lệnh cộng dồn khối lượng khớp và tính giá khớp bình quân gia quyền đúng theo công thức trên; đồng thời ở Bước 6, 3 hợp đồng đang chờ bán của Lệnh #2 sẽ làm giảm **khối lượng khả dụng để đóng** trên màn hình Vị thế mở, buộc bạn phải xử lý lệnh chờ trước khi đóng sạch 5 hợp đồng.
- **Điểm chưa xác minh phía hệ thống máy chủ:** Tại Bước 6, sau khi đóng một phần 2 hợp đồng, giá bình quân của 5 hợp đồng còn lại được hệ thống máy chủ MXPro giữ nguyên ở 100.86 hay tính lại theo lô khớp cụ thể (nhập trước – xuất trước): *Chưa xác minh được từ hệ thống MXPro* (ứng dụng hiển thị trực tiếp giá bình quân hệ thống trả về).
