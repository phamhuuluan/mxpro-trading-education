# 00. TỔNG QUAN GIÁO TRÌNH ORDERS & POSITIONS – MXPRO

> **Lưu ý quan trọng:** Đây là giáo trình tự học và đào tạo nghiệp vụ về **Sổ lệnh (Orders)** và **Quản lý vị thế (Positions)** trên ứng dụng MXPro. Tài liệu chỉ phục vụ mục đích học tập, **không phải** khuyến nghị mua/bán hay hướng dẫn đặt lệnh trên tài khoản thật.
>
> **Chuẩn giao diện:** Chương 02, 03 và 04 lấy ảnh chụp thật lúc **21:35 ngày 08/12/2026**, tiểu khoản **ACM**, mã **PL1NYF27**. Con số trên các ảnh đó là số đang hiện trên màn hình để tập đọc. Các ví dụ có mốc giá 100, 105, 106 là ví dụ học, không nằm trên ảnh. Chỗ ảnh không chứng minh được ghi `[CẦN XÁC MINH]`.

---

## 1. Học bộ giáo trình này để làm gì?

Nếu bạn mới tiếp cận lĩnh vực giao dịch hàng hóa phái sinh (Trading) và cảm thấy bối rối trước những từ như *Long, Short, Flat, Khớp một phần, Giá bình quân, Ký quỹ, Vị thế mở...*, bộ giáo trình này được viết riêng cho bạn.

Sau khi đọc xong 10 chương, bạn sẽ:
- **Hiểu tận gốc bản chất nghiệp vụ** bằng ngôn ngữ đời thường, không cần nền tảng tài chính hay kỹ thuật trước đó.
- **Đọc hiểu mọi thông tin trên màn hình MXPro**: biết lệnh mình đang ở trạng thái nào, vị thế đang lãi hay lỗ, còn rủi ro nào đang tiềm ẩn không.
- **Tránh được những sai lầm đắt giá của người mới**: không nhầm hủy lệnh với đóng vị thế, không nhầm trạng thái hết vị thế (Flat) với việc đã hết lệnh chờ.
- **Tự tin trình bày buổi seminar 45–60 phút** và trả lời mạch lạc các câu hỏi thực tế từ người nghe.

---

## 2. Cách phân biệt 3 loại thông tin trong giáo trình

Để bạn không bao giờ nhầm lẫn giữa **lý thuyết chung** và **cách MXPro đang vận hành thực tế**, toàn bộ giáo trình luôn tách bạch 3 nhãn sau:

- **Kiến thức nền:** Nguyên lý phổ biến trong giao dịch hàng hóa phái sinh (kế thừa từ tài liệu nền `quan-ly-vi-the.md`).
- **MXPro thực tế:** Những màn hình, loại lệnh, trạng thái và quy tắc đã được kiểm chứng là có thật trên ứng dụng MXPro.
- **Chưa xác minh:** Những quy tắc xử lý nằm hoàn toàn phía hệ thống máy chủ / sở giao dịch mà chưa có đủ căn cứ kết luận từ ứng dụng — sẽ luôn được ghi rõ là *Chưa xác minh được từ hệ thống MXPro*.

---

## 3. Sơ đồ tổng quan: Trading, Orders và Positions liên quan với nhau ra sao?

Mọi hoạt động giao dịch phái sinh đều xoay quanh một chuỗi nhân quả duy nhất gồm 6 bước:

```mermaid
flowchart LR
    A["1. Chọn Hợp đồng"] --> B["2. Đặt Lệnh<br/>(Order)"]
    B --> C["3. Khớp Lệnh<br/>(Fill / Execution)"]
    C --> D["4. Hình thành Vị thế<br/>(Position)"]
    D --> E["5. Quản lý Vị thế<br/>(Theo dõi P&L, Ký quỹ)"]
    E --> F["6. Đóng Vị thế<br/>(Xác nhận Flat & Hết lệnh chờ)"]
```

### Bốn chân lý cốt lõi cần nhớ ngay từ đầu

1. **Đặt lệnh (Order) chưa tạo ra Vị thế (Position):** Lệnh mới chỉ là *yêu cầu* gửi đi. Chỉ khi lệnh **khớp (Fill)**, vị thế mới được sinh ra hoặc thay đổi.
2. **Hủy lệnh (Cancel) không làm mất Vị thế:** Hủy lệnh chỉ xóa bỏ phần *chưa khớp*. Phần đã khớp trước đó vẫn đang là vị thế mở trên tài khoản của bạn.
3. **Không có vị thế (Flat) không đồng nghĩa với hết lệnh chờ:** Vị thế đã về 0 nhưng vẫn có thể còn lệnh chờ đang treo trên Sổ lệnh; nếu lệnh đó khớp sau này, nó sẽ mở lại vị thế mới ngoài ý muốn.
4. **Ba câu hỏi luôn phải tự kiểm tra:**
   - *Tôi đang có lệnh nào?* → Xem **Sổ lệnh**.
   - *Tôi đang nắm giữ vị thế nào?* → Xem **Vị thế mở**.
   - *Tôi đã thực sự đóng hết chưa?* → Kiểm tra **Vị thế mở = 0**, **không còn lệnh chờ**, và **không còn lệnh Chốt lời / Cắt lỗ nào đang treo**.

---

## 4. Cấu trúc 10 chương & Lộ trình tự học cấp tốc cho buổi Seminar

| Chương | Tên tài liệu | Thời gian học gợi ý | Bạn sẽ nắm được gì? |
|---|---|---:|---|
| 00 | `00_TONG_QUAN.md` *(đang đọc)* | 10 phút | Bức tranh toàn cảnh và 4 chân lý cốt lõi. |
| 01 | `01_KIEN_THUC_TRADING.md` | 25 phút | Trading từ con số 0: Buy/Sell, Long/Short/Flat, Order/Fill/Position, Margin, P&L. |
| 02 | `02_SO_LENH_ORDERS.md` | 30 phút | Sổ lệnh dạng thẻ trên ảnh thật: KL đã khớp/đã đặt, cách đọc dòng Giá, Giá dừng, trạng thái và nút Hủy tất cả. |
| 03 | `03_QUAN_LY_VI_THE.md` | 30 phút | Bảng Vị thế mở trên ảnh thật: Giá mua, Thị giá, chữ M/B, màu theo lãi/lỗ, Tổng giá trị vốn và đóng vị thế. |
| 04 | `04_MOI_QUAN_HE_ORDERS_POSITIONS.md` | 25 phút | **Trọng tâm:** Đọc hai ảnh cạnh nhau, rồi chuỗi Orders → Fills → Positions. |
| 05 | `05_MXPRO_THUC_TE.md` | 20 phút | Bản đồ toàn bộ màn hình, thao tác, điểm khác biệt giữa MXV/ACM và Futures, tính năng có và không có trên MXPro. |
| 06 | `06_TINH_HUONG_THUC_TE.md` | 30 phút | 16 tình huống nghiệp vụ thực tế có bảng trước – sau thao tác. |
| 07 | `07_TRANG_THAI_VA_THUAT_NGU.md` | 15 phút | Bảng giải thích 11 trạng thái lệnh, 4 mức rủi ro tài khoản và từ điển Anh – Việt. |
| 08 | `08_SEMINAR.md` | 30 phút | Kịch bản nói tự nhiên 45–60 phút và bộ 12 câu hỏi thường gặp kèm đáp án mẫu. |
| 09 | `09_BAI_TAP_VA_CHEAT_SHEET.md` | 20 phút | 20 câu trắc nghiệm, 10 câu tự luận, 10 bài tập tình huống và tờ Cheat Sheet 1 trang ôn nhanh. |

> **Mẹo học nhanh trong 1 buổi tối:** Đọc kỹ các chương `01 → 02 → 03 → 04 → 05`, lướt nhanh 16 bảng trước–sau ở chương `06`, sau đó đọc to kịch bản chương `08` một lượt và làm thử 20 câu trắc nghiệm ở chương `09` để kiểm tra độ chắc kiến thức.
