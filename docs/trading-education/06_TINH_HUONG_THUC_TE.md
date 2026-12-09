# 06. 16 TÌNH HUỐNG NGHIỆP VỤ THỰC TẾ TRÊN MXPRO

> Chương này mô phỏng **16 tình huống** hay gặp khi giao dịch trên MXPro. Mỗi tình huống có bảng trước – sau và 6 bước, để thấy Sổ lệnh và Vị thế mở đổi cùng lúc.
>
> Số trong 16 tình huống là **ví dụ học** (mốc 100, 105…). Muốn đọc đúng giao diện, dùng ảnh ở chương 02 và 03: tiểu khoản **ACM**, mã **PL1NYF27**, lúc **21:35 ngày 08/12/2026**.
>
> Khi một tình huống ghi **M4** hoặc **B3**, đó là chữ trên cột **KL**. Màu chữ KL trên bảng đi theo lãi/lỗ, không đi theo chữ M hay B. Tab lịch sử tất toán trên ứng dụng tên **Vị thế đóng**.

---

## Tình huống 1: Mở vị thế Long (Khớp toàn bộ)

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước thao tác** | Không có lệnh | Flat (0) |
| **Sau thao tác** | Mua 2 hợp đồng — **Khớp hết** (2/2 @ 100) | **Long 2 (`M2`)**, Giá BQ: 100 |

1. **Bối cảnh ban đầu:** Tài khoản đang **Flat (0)** với hợp đồng X, đủ tiền ký quỹ.
2. **Người dùng thao tác gì?** Vào màn hình Đặt lệnh, chọn hợp đồng X, chọn loại lệnh **Thị trường (MARKET)**, nhập khối lượng `2`, bấm **MUA**, xác nhận và nhập mã PIN.
3. **Điều gì xảy ra với lệnh?** Hệ thống tiếp nhận và khớp ngay đủ 2/2 hợp đồng → trạng thái chuyển thành **Khớp hết**.
4. **Điều gì xảy ra với vị thế?** Xuất hiện dòng **M2** (Long 2). Màu chữ **M2** theo lãi/lỗ tạm tính, không cố định là xanh chỉ vì là Long. Khối lượng đóng được = `2` nếu chưa có lệnh chờ giữ hàng.
5. **Kết quả cuối cùng:** Đã mở xong Long 2, không còn lệnh chờ.
6. **Bài học cần ghi nhớ:** Lệnh Thị trường khớp rất nhanh nhưng giá khớp thực tế có thể hơi khác giá nhìn thấy lúc bấm nút nếu thị trường đang biến động mạnh.

---

## Tình huống 2: Mở vị thế Short (Khớp toàn bộ)

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước thao tác** | Không có lệnh | Flat (0) |
| **Sau thao tác** | Bán Giới hạn 3 @ 105 — **Khớp hết** (3/3 @ 105) | **Short 3 (`B3`)**, Giá BQ: 105 |

1. **Bối cảnh ban đầu:** Tài khoản đang **Flat (0)**, giá thị trường đang là 103.
2. **Người dùng thao tác gì?** Đặt lệnh **Bán Giới hạn (LIMIT)** 3 hợp đồng ở giá `105` → xác nhận & nhập PIN.
3. **Điều gì xảy ra với lệnh?** Ban đầu lệnh nằm ở trạng thái **Chờ khớp** (vì giá mới 103). Khi thị trường tăng lên 105 và khớp đủ 3 hợp đồng, lệnh chuyển thành **Khớp hết**.
4. **Điều gì xảy ra với vị thế?** Trước lúc khớp, tab Vị thế mở vẫn không có dòng. Khi khớp đủ 3, xuất hiện **B3** (Short 3). Cột **Giá mua** hiện giá bình quân 105 dù chiều là Short.
5. **Kết quả cuối cùng:** Tài khoản đang giữ Short 3 (có lợi khi giá giảm xuống dưới 105, bất lợi khi giá tăng lên trên 105).
6. **Bài học cần ghi nhớ:** Khi đang Flat, lệnh Bán tạo ra vị thế **Short** dựa trên tiền ký quỹ — bạn không cần có hàng vật chất sẵn mới bán được.

---

## Tình huống 3: Lệnh mở khớp một phần

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước thao tác** | Không có lệnh | Flat (0) |
| **Sau thao tác** | Mua Giới hạn 10 @ 100 — **Khớp 1 phần** (Đã khớp: 4, Còn chờ: 6) | **Long 4 (`M4`)**, Giá BQ: 100 |

1. **Bối cảnh ban đầu:** Tài khoản đang **Flat (0)**.
2. **Người dùng thao tác gì?** Đặt lệnh **Mua Giới hạn 10 hợp đồng** ở giá `100`. Thị trường chỉ có người bán 4 hợp đồng ở giá 100.
3. **Điều gì xảy ra với lệnh?** Lệnh chuyển từ **Chờ khớp** sang **Khớp 1 phần** (4/10), còn 6 hợp đồng tiếp tục nằm chờ.
4. **Điều gì xảy ra với vị thế?** **Ngay lập tức hình thành Long 4 (`M4`)** và bắt đầu chạy lãi/lỗ tạm tính, dù lệnh chưa khớp hết!
5. **Kết quả cuối cùng:** Đang giữ Long 4 và vẫn còn 6 hợp đồng chờ mua trên Sổ lệnh.
6. **Bài học cần ghi nhớ:** Khớp bao nhiêu hợp đồng thì vị thế sinh ra ngay bấy nhiêu — đừng chờ đến lúc lệnh "Khớp hết" mới xem Vị thế mở.

---

## Tình huống 4: Hủy lệnh chưa khớp

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước thao tác** | Mua Giới hạn 5 @ 95 — **Chờ khớp** (0/5) | Flat (0) |
| **Sau thao tác** | Mua Giới hạn 5 @ 95 — **Đã huỷ** (0/5) | Flat (0) |

1. **Bối cảnh ban đầu:** Có lệnh Mua Giới hạn 5 hợp đồng giá 95 đang **Chờ khớp**, chưa khớp hợp đồng nào.
2. **Người dùng thao tác gì?** Vào **Sổ lệnh**, bấm **Hủy** trên dòng lệnh → xác nhận & nhập PIN.
3. **Điều gì xảy ra với lệnh?** Lệnh chuyển từ **Chờ khớp** → **Chờ hủy** → **Đã huỷ**.
4. **Điều gì xảy ra với vị thế?** Không thay đổi (vẫn Flat). Khoản ký quỹ tạm giữ cho lệnh chờ được giải phóng lại vào sức mua.
5. **Kết quả cuối cùng:** Không còn lệnh chờ, không có vị thế.
6. **Bài học cần ghi nhớ:** Chỉ khi trạng thái chuyển hẳn sang **Đã huỷ** thì lệnh mới chắc chắn đã hủy xong (trong lúc đang **Chờ hủy**, lệnh vẫn có khả năng kịp khớp trên sàn).

---

## Tình huống 5: Hủy lệnh đã khớp một phần

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước thao tác** | Mua Giới hạn 10 @ 100 — **Khớp 1 phần** (Khớp: 4, Chờ: 6) | **Long 4 (`M4`)** |
| **Sau thao tác** | Mua Giới hạn 10 @ 100 — **Đã huỷ** (Đã khớp: 4, Chờ: 0) | **Long 4 (`M4`)** *(không đổi!)* |

1. **Bối cảnh ban đầu:** Tiếp nối Tình huống 3 — lệnh Mua 10 mới khớp 4, còn 6 đang chờ, tài khoản đang giữ Long 4.
2. **Người dùng thao tác gì?** Vào Sổ lệnh bấm **Hủy** lệnh đang **Khớp 1 phần** đó → xác nhận & nhập PIN.
3. **Điều gì xảy ra với lệnh?** 6 hợp đồng chưa khớp bị hủy bỏ; trạng thái lệnh chuyển sang **Đã huỷ**, nhưng lịch sử vẫn ghi nhận đã khớp 4 hợp đồng.
4. **Điều gì xảy ra với vị thế?** **Vị thế Long 4 vẫn giữ nguyên**, không hề biến mất!
5. **Kết quả cuối cùng:** Không còn lệnh chờ, tài khoản vẫn đang mở Long 4.
6. **Bài học cần ghi nhớ:** **Hủy lệnh ≠ Đóng vị thế.** Muốn thoát Long 4, bạn phải sang màn hình Vị thế mở để đóng vị thế.

---

## Tình huống 6: Sửa lệnh đang chờ (và giới hạn trên tiểu khoản ACM)

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước thao tác** | Mua Giới hạn 5 @ 98 — **Chờ khớp** (Tiểu khoản MXV) | Flat (0) |
| **Sau thao tác** | Mua Giới hạn 5 @ 99 — **Chờ khớp** (giá đặt mới: 99) | Flat (0) |

1. **Bối cảnh ban đầu:** Đang có lệnh Mua Giới hạn 5 hợp đồng giá `98` ở trạng thái **Chờ khớp** trên tiểu khoản MXV.
2. **Người dùng thao tác gì?** Vào Sổ lệnh bấm **Sửa**, đổi giá từ `98` lên `99` (đúng bước giá quy định) → xác nhận & nhập PIN.
3. **Điều gì xảy ra với lệnh?** Lệnh cập nhật giá đặt mới là `99` và tiếp tục chờ khớp.
4. **Điều gì xảy ra với vị thế?** Không thay đổi vì lệnh chưa khớp.
5. **Kết quả cuối cùng:** Lệnh chờ khớp ở mức giá mới `99` mà không cần hủy đặt lại.
6. **Bài học cần ghi nhớ (MXPro thực tế):** Nếu bạn không sửa gì mà bấm xác nhận, app sẽ báo lỗi. Đặc biệt trên **tiểu khoản ACM**, lệnh đã **Khớp 1 phần** không được phép sửa (chỉ được hủy phần dư rồi đặt mới).

---

## Tình huống 7: Đóng toàn bộ vị thế Long

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) | Vị thế đã đóng |
|---|---|---|---|
| **Trước thao tác** | Không có lệnh chờ | **Long 3 (`M3`)**, Khả dụng: 3 | — |
| **Sau thao tác** | Lệnh Bán đối ứng 3 — **Khớp hết** | **Flat (0)** *(biến mất)* | Ghi nhận đóng 3 & Lãi/Lỗ thực hiện |

1. **Bối cảnh ban đầu:** Đang giữ **Long 3 (`M3`)**, khối lượng khả dụng = 3, không có lệnh chờ.
2. **Người dùng thao tác gì?** Vào màn hình **Vị thế mở**, bấm biểu tượng **Đóng** trên dòng hợp đồng X → xác nhận đóng 3 hợp đồng bằng lệnh Thị trường & nhập PIN.
3. **Điều gì xảy ra với lệnh?** Hệ thống tự động tạo lệnh **Bán Thị trường 3 hợp đồng** và khớp hết.
4. **Điều gì xảy ra với vị thế?** Dòng `M3` biến mất khỏi **Vị thế mở**; kết quả lãi/lỗ chốt sổ xuất hiện tại mục **Vị thế đã đóng**.
5. **Kết quả cuối cùng:** Tài khoản về **Flat (0)** hoàn toàn.
6. **Bài học cần ghi nhớ:** Sau khi nhận thông báo đóng thành công, luôn kiểm tra lại cả **Vị thế mở** (đã về 0 chưa) và **Sổ lệnh** (còn lệnh chờ nào không).

---

## Tình huống 8: Đóng toàn bộ vị thế Short

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) | Vị thế đã đóng |
|---|---|---|---|
| **Trước thao tác** | Không có lệnh chờ | **Short 4 (`B4`)**, Khả dụng: 4 | — |
| **Sau thao tác** | Lệnh Mua đối ứng 4 — **Khớp hết** | **Flat (0)** *(biến mất)* | Ghi nhận đóng 4 & Lãi/Lỗ thực hiện |

1. **Bối cảnh ban đầu:** Đang giữ **Short 4 (`B4`)**, khối lượng khả dụng = 4.
2. **Người dùng thao tác gì?** Bấm biểu tượng **Đóng** trên dòng vị thế ở màn hình **Vị thế mở** → xác nhận & nhập PIN.
3. **Điều gì xảy ra với lệnh?** Hệ thống tự nhận biết đây là vị thế Short nên tạo lệnh **Mua Thị trường 4 hợp đồng** để đóng.
4. **Điều gì xảy ra với vị thế?** Vị thế Short 4 về **Flat (0)** và chuyển sang lịch sử **Vị thế đã đóng**.
5. **Kết quả cuối cùng:** Đóng sạch Short 4.
6. **Bài học cần ghi nhớ:** Đóng Short là hành động **Mua (Buy)**. Dùng chức năng Đóng trên màn hình Vị thế mở giúp hệ thống tự chọn đúng chiều đối ứng, tránh rủi ro bấm nhầm.

---

## Tình huống 9: Đóng một phần vị thế (Partial Close)

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) | Vị thế đã đóng |
|---|---|---|---|
| **Trước thao tác** | Không có lệnh chờ | **Long 5 (`M5`)**, Khả dụng: 5 | — |
| **Sau thao tác** | Lệnh Bán đối ứng 2 — **Khớp hết** | **Long 3 (`M3`)**, Khả dụng: 3 | Ghi nhận đóng 2 & Lãi/Lỗ thực hiện |

1. **Bối cảnh ban đầu:** Đang giữ **Long 5 (`M5`)** trên tiểu khoản MXV và muốn chốt lời trước 2 hợp đồng, giữ lại 3.
2. **Người dùng thao tác gì?** Bấm nút **Đóng tất cả** để mở hộp thoại đóng hàng loạt → sửa số lượng của hợp đồng X từ `5` xuống `2` → xác nhận & nhập PIN. *(Với tiểu khoản Futures, thực hiện đóng một phần từ thao tác đóng từng dòng trên giao diện Futures.)*
3. **Điều gì xảy ra với lệnh?** Hệ thống tạo lệnh Bán đối ứng 2 hợp đồng và khớp đủ 2.
4. **Điều gì xảy ra với vị thế?** Vị thế mở giảm từ `M5` xuống **`M3`**; phần 2 hợp đồng vừa đóng ghi nhận Lãi/Lỗ đã thực hiện tại mục **Vị thế đã đóng**.
5. **Kết quả cuối cùng:** Đã chốt xong 2 hợp đồng, vẫn đang giữ **Long 3**.
6. **Bài học cần ghi nhớ:** Đóng một phần **không có nghĩa là đã hết rủi ro** — 3 hợp đồng còn lại vẫn chịu lãi/lỗ theo biến động giá thị trường.

---

## Tình huống 10: Lệnh đóng chỉ khớp một phần

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước thao tác** | Không có lệnh | **Short 4 (`B4`)**, Khả dụng: 4 |
| **Sau thao tác** | Mua Giới hạn 4 — **Khớp 1 phần** (Khớp: 1, Chờ: 3) | **Short 3 (`B3`)** *(Khả dụng bị khóa bởi 3 chờ)* |

1. **Bối cảnh ban đầu:** Đang giữ **Short 4 (`B4`)**.
2. **Người dùng thao tác gì?** Sang màn hình Đặt lệnh đặt **Mua Giới hạn 4 hợp đồng** để đóng toàn bộ ở mức giá mong muốn, nhưng thị trường mới khớp được `1` hợp đồng.
3. **Điều gì xảy ra với lệnh?** Lệnh chuyển sang **Khớp 1 phần** (1/4), còn 3 hợp đồng đang chờ khớp tiếp.
4. **Điều gì xảy ra với vị thế?** Vị thế mới giảm từ Short 4 xuống **Short 3 (`B3`)**; 3 hợp đồng còn lại đang bị giữ cho lệnh chờ mua nên khối lượng khả dụng để đóng nhanh có thể về 0.
5. **Kết quả cuối cùng:** Chưa đóng hết vị thế — vẫn còn Short 3 chịu rủi ro biến động giá.
6. **Bài học cần ghi nhớ:** Đã đặt lệnh đóng không đồng nghĩa với đã đóng xong. Luôn kiểm tra 4 thứ: khối lượng đã khớp, khối lượng còn chờ, vị thế còn lại và các lệnh TP/SL liên quan.

---

## Tình huống 11: Không đủ khối lượng khả dụng để đóng (bị khóa bởi lệnh chờ)

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước thao tác** | Đang có Bán Giới hạn 5 — **Chờ khớp** | **Long 5 (`M5`)**, **Khả dụng: 0** *(ẩn nút Đóng)* |
| **Sau khi hủy lệnh chờ** | Bán Giới hạn 5 — **Đã huỷ** | **Long 5 (`M5`)**, **Khả dụng: 5** *(hiện lại nút Đóng)* |

1. **Bối cảnh ban đầu:** Đang giữ **Long 5 (`M5`)** và đã đặt sẵn lệnh **Bán Giới hạn 5** đang **Chờ khớp** để chốt lời. Giá bất ngờ quay đầu giảm mạnh, người dùng muốn đóng ngay ở giá thị trường.
2. **Người dùng thao tác gì?** Vào màn hình **Vị thế mở** nhưng không thấy nút Đóng (vì toàn bộ 5 hợp đồng đang bị giữ cho lệnh Bán Giới hạn nên **khối lượng khả dụng = 0**). Người dùng sang **Sổ lệnh** hủy lệnh Bán Giới hạn 5, sau đó quay lại **Vị thế mở** bấm Đóng 5 hợp đồng.
3. **Điều gì xảy ra với lệnh?** Lệnh Bán Giới hạn chuyển sang **Đã huỷ**, sau đó lệnh đóng Thị trường 5 hợp đồng được tạo và **Khớp hết**.
4. **Điều gì xảy ra với vị thế?** Sau khi hủy lệnh chờ, khối lượng khả dụng tăng từ `0` lên `5`; sau khi bấm Đóng, vị thế về **Flat (0)**.
5. **Kết quả cuối cùng:** Thoát vị thế an toàn, không bị trùng lệnh.
6. **Bài học cần ghi nhớ:** Khi thấy nút Đóng bị ẩn hoặc khối lượng khả dụng nhỏ hơn tổng vị thế đang giữ, hãy sang ngay **Sổ lệnh** kiểm tra các lệnh chờ đang khóa khối lượng.

---

## Tình huống 12: Đã Flat (vị thế = 0) nhưng vẫn còn lệnh chờ

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Vừa đóng xong** | Vẫn còn lệnh Mua Giới hạn 1 @ 95 — **Chờ khớp** | **Flat (0)** |
| **Vài giờ sau (giá chạm 95)** | Mua Giới hạn 1 @ 95 — **Khớp hết** | **Long 1 (`M1`)** *(mở ngoài ý muốn!)* |

1. **Bối cảnh ban đầu:** Đang giữ Long 1 và trước đó từng đặt thêm 1 lệnh **Mua Giới hạn 1** ở giá 95 (đang Chờ khớp). Người dùng đóng Long 1 xong rồi thoát ứng dụng.
2. **Người dùng thao tác gì?** Đóng Long 1 trên màn hình Vị thế mở nhưng **quên không kiểm tra Sổ lệnh**.
3. **Điều gì xảy ra với lệnh?** MXPro không tự hủy lệnh chờ độc lập khi đóng vị thế. Vài giờ sau giá rơi chạm 95 → lệnh Mua Giới hạn 1 khớp hết.
4. **Điều gì xảy ra với vị thế?** Tài khoản đang Flat bỗng nhiên **mở lại Long 1** ngoài dự kiến!
5. **Kết quả cuối cùng:** Phát sinh rủi ro vị thế mới mà người dùng không hề hay biết.
6. **Bài học cần ghi nhớ:** Luôn kiểm tra cả **Vị thế mở** lẫn **Sổ lệnh** sau khi đóng vị thế.

---

## Tình huống 13: Lệnh STOP-LIMIT đã kích hoạt nhưng không khớp

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Trước biến động** | Bán STOP-LIMIT 2 (Giá dừng: 95, Giới hạn: 95) — **Chờ khớp** | **Long 2 (`M2`)** @ 100 |
| **Sau khi giá nhảy gáp từ 96 xuống 92** | Bán Giới hạn 2 @ 95 — vẫn **Chờ khớp** *(không khớp!)* | **Vẫn còn Long 2 (`M2`)**, đang lỗ sâu |

1. **Bối cảnh ban đầu:** Đang giữ **Long 2** ở giá 100, đặt **Bán STOP-LIMIT** với Giá dừng = 95, Giá giới hạn = 95 để cắt lỗ.
2. **Người dùng thao tác gì?** Để lệnh tự chạy và không theo dõi sát khi có tin tức lớn.
3. **Điều gì xảy ra với lệnh?** Giá nhảy gáp từ 96 xuống thẳng 92. Lệnh kích hoạt ở 95 thành lệnh Bán Giới hạn 95, nhưng không ai mua ở 95 khi giá thị trường đang là 92 → lệnh vẫn nằm **Chờ khớp** (0/2).
4. **Điều gì xảy ra với vị thế?** Vị thế **Long 2 vẫn còn nguyên** và tiếp tục chịu lỗ khi giá rơi tiếp!
5. **Kết quả cuối cùng:** Không cắt được lỗ như kỳ vọng.
6. **Bài học cần ghi nhớ:** **Lệnh STOP-LIMIT không đảm bảo chắc chắn thoát được vị thế.** Muốn thoát ngay lúc này phải hủy lệnh đang chờ rồi đóng bằng lệnh Thị trường.

---

## Tình huống 14: Đóng nhiều vị thế cùng lúc (có mã thành công, mã thất bại)

| Thời điểm | Vị thế mở (Positions) | Thông báo kết quả trên MXPro |
|---|---|---|
| **Trước thao tác** | Hợp đồng X (`M2`) + Hợp đồng Y (`B3`) | — |
| **Sau thao tác** | Hợp đồng X: **Flat**; Hợp đồng Y: **Vẫn còn `B3`!** | Hộp thoại kết quả tách rõ: X thành công, Y thất bại (kèm lý do) |

1. **Bối cảnh ban đầu:** Tài khoản đang mở 2 vị thế trên 2 hợp đồng X và Y (trong đó hợp đồng Y đang tạm ngừng / ngoài giờ giao dịch).
2. **Người dùng thao tác gì?** Bấm **Đóng tất cả** trên màn hình Vị thế mở → xác nhận đóng cả X và Y → nhập PIN.
3. **Điều gì xảy ra với lệnh?** Hệ thống xử lý đóng thành công hợp đồng X, nhưng từ chối đóng hợp đồng Y do ngoài giờ giao dịch.
4. **Điều gì xảy ra với vị thế?** Vị thế X về **Flat**; **vị thế Y (`B3`) vẫn còn mở nguyên vẹn**.
5. **Kết quả cuối cùng:** MXPro bật hộp thoại tổng hợp kết quả hiển thị rõ mã nào đóng thành công, mã nào thất bại kèm lý do cụ thể.
6. **Bài học cần ghi nhớ:** Khi đóng hàng loạt, luôn đọc kỹ bảng kết quả trả về — mã nào thất bại nghĩa là rủi ro vị thế của mã đó vẫn còn.

---

## Tình huống 15: Đặt lệnh mới có gắn Chốt lời / Cắt lỗ (TP/SL)

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Vừa đặt lệnh Mua 2 @ 100 (bật TP: 108, SL: 95)** | Lệnh gốc Mua 2 (**Khớp hết**) + 2 lệnh con TP (@ 108) & SL (@ 95) gom ngay bên dưới | **Long 2 (`M2`)** @ 100 |
| **Khi muốn sửa lệnh con TP từ 108 lên 110** | Sửa được giá lên `110`, **ô khối lượng bị khóa ở mức 2** | **Long 2 (`M2`)** @ 100 |

1. **Bối cảnh ban đầu:** Tài khoản đang Flat, giá thị trường hợp đồng X là 100.
2. **Người dùng thao tác gì?** Ở màn hình Đặt lệnh, đặt Mua 2 hợp đồng @ 100 và bật tùy chọn **TP/SL** với Chốt lời = `108`, Cắt lỗ = `95` (thỏa mãn quy tắc `TP > Giá lệnh > SL`).
3. **Điều gì xảy ra với lệnh?** Trên Sổ lệnh xuất hiện lệnh gốc và các lệnh con TP/SL được gom nhóm ngay phía dưới (trong chi tiết lệnh, lệnh Giới hạn hiển thị là Chốt lời, lệnh Dừng hiển thị là Cắt lỗ). Nếu hợp đồng này trước đó đã có lệnh TP/SL treo sẵn, MXPro sẽ hiện cảnh báo trước khi cho gửi.
4. **Điều gì xảy ra với vị thế?** Khi lệnh gốc khớp, vị thế **Long 2** hình thành kèm sẵn kế hoạch chốt lời / cắt lỗ.
5. **Kết quả cuối cùng:** Nếu người dùng muốn sửa mức Chốt lời lên 110, chỉ sửa được **giá**, không tự sửa được **khối lượng** lệnh con.
6. **Bài học cần ghi nhớ:** Trên MXPro, TP/SL chỉ gắn được khi **tạo lệnh mới** (chưa có nút gắn TP/SL trực tiếp lên vị thế đang mở sẵn).

---

## Tình huống 16: Sổ lệnh và Vị thế mở cập nhật lệch nhau vài giây khi mạng yếu

| Thời điểm | Sổ lệnh (Orders) | Vị thế mở (Positions) |
|---|---|---|
| **Giây thứ 1 (mạng chập chờn)** | Lệnh đóng Bán 2 — báo **Khớp hết** | Vẫn tạm hiện `M2` chưa kịp biến mất |
| **Giây thứ 3 (sau khi kéo làm mới)** | Lệnh đóng Bán 2 — **Khớp hết** | **Flat (0)** *(đã đồng bộ chuẩn)* |

1. **Bối cảnh ban đầu:** Mạng di động đang yếu đúng lúc lệnh đóng 2 hợp đồng Long vừa khớp trên sàn.
2. **Người dùng thao tác gì?** Vừa thấy Sổ lệnh báo **Khớp hết**, chuyển sang Vị thế mở vẫn thấy `M2`. Thay vì hoảng loạn bấm đóng thêm lần nữa, người dùng **kéo màn hình xuống để làm mới**.
3. **Điều gì xảy ra với lệnh?** Sổ lệnh đã ghi nhận **Khớp hết** (2/2).
4. **Điều gì xảy ra với vị thế?** Sau khi kéo làm mới (hoặc sau chu kỳ tự đồng bộ ngắn của màn hình Vị thế mở), dòng `M2` biến mất và chuyển sang **Vị thế đã đóng**.
5. **Kết quả cuối cùng:** Tránh được sai lầm bấm đóng lặp lại gây đặt trùng lệnh ngoài ý muốn.
6. **Bài học cần ghi nhớ:** Khi thấy Sổ lệnh và Vị thế mở lệch nhau trong tích tắc, luôn **làm mới lại màn hình** để kiểm chứng trước khi thực hiện bất kỳ thao tác nào tiếp theo.
