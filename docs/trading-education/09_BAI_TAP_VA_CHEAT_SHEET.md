# 09. ÔN TẬP KIẾN THỨC & CHEAT SHEET 1 TRANG

> Chương này giúp bạn tự kiểm tra độ hiểu bài qua **20 câu trắc nghiệm**, **10 câu tự luận** và **10 bài tập tình huống** (100% tập trung vào nghiệp vụ Trading và cách dùng MXPro thực tế), kèm **Cheat Sheet 1 trang** để ôn nhanh trước giờ thuyết trình.

---

## Phần 1: 20 Câu trắc nghiệm nghiệp vụ

### Câu 1. Tài khoản đang Flat. Bạn vừa đặt thành công lệnh Mua Giới hạn 5 hợp đồng (trạng thái Chờ khớp). Vị thế của bạn lúc này là gì?
- A. Long 5.
- B. Vẫn là Flat (0) cho đến khi lệnh khớp ít nhất một phần.
- C. Short 5.
- D. Đã ghi nhận Lãi/Lỗ thực hiện.

> **Đáp án: B.** *Giải thích:* Lệnh đang Chờ khớp mới chỉ là yêu cầu gửi đi, chưa có giao dịch khớp nên chưa hình thành vị thế.

### Câu 2. Bạn đang giữ Long 3 hợp đồng và thực hiện Bán 3 hợp đồng (khớp hết) để đóng vị thế. Giao dịch Bán này có ý nghĩa gì?
- A. Mở mới Short 3.
- B. Đóng vị thế Long 3 về Flat (0).
- C. Tăng lên Long 6.
- D. Hủy 3 lệnh chờ trước đó.

> **Đáp án: B.** *Giải thích:* Đóng vị thế Long thực hiện bằng giao dịch đối ứng Bán. Không phải cứ Bán là mở Short.

### Câu 3. Tài khoản đang Flat. Bạn đặt Mua Giới hạn 10 hợp đồng, khớp được 4 hợp đồng (Khớp 1 phần), sau đó bạn bấm Hủy lệnh. Kết quả cuối cùng là gì?
- A. Vị thế về Flat (0) vì lệnh đã bị hủy.
- B. Vị thế thành Long 10.
- C. Lệnh chuyển thành Đã huỷ (ghi nhận đã khớp 4), và vị thế vẫn là Long 4.
- D. Hệ thống không bao giờ cho hủy lệnh đang Khớp 1 phần.

> **Đáp án: C.** *Giải thích:* Hủy lệnh chỉ hủy 6 hợp đồng chưa khớp; 4 hợp đồng đã khớp vẫn nằm nguyên trong Vị thế mở.

### Câu 4. Ứng dụng MXPro hiện hỗ trợ chính xác những loại lệnh nào?
- A. Chỉ Thị trường và Giới hạn.
- B. Thị trường (MARKET), Giới hạn (LIMIT), Dừng (STOP) và Dừng – Giới hạn (STOP-LIMIT).
- C. Thị trường, Giới hạn, Dừng và Dừng lỗ trượt (Trailing Stop).
- D. Đầy đủ cả OCO độc lập, Bracket riêng và Trailing Stop.

> **Đáp án: B.** *Giải thích:* MXPro hỗ trợ đúng 4 loại lệnh cơ bản và tùy chọn gắn TP/SL khi tạo lệnh mới; chưa có Trailing Stop hay OCO độc lập.

### Câu 5. Ký quỹ (Margin) trong giao dịch phái sinh được hiểu đúng nhất là gì?
- A. Mức lỗ tối đa mà nhà đầu tư có thể chịu.
- B. Khoản phí trả cho sàn giao dịch.
- C. Khoản tiền bảo đảm nghĩa vụ hợp đồng; lỗ thực tế có thể làm mất hết hoặc vượt tiền ký quỹ do tác động của đòn bẩy.
- D. Khoản lãi tạm tính đang có.

> **Đáp án: C.** *Giải thích:* Ký quỹ không phải mức lỗ tối đa.

### Câu 6. Bạn mở Long 4 hợp đồng ở giá 100, sau đó mua thêm 6 hợp đồng cùng mã ở giá 110 (cùng quy mô). Giá bình quân gia quyền là bao nhiêu?
- A. 105.0
- B. 106.0
- C. 104.0
- D. 110.0

> **Đáp án: B.** *Giải thích:* $\frac{(4 \times 100) + (6 \times 110)}{4 + 6} = \frac{400 + 660}{10} = 106.0$.

### Câu 7. Sự khác biệt lớn nhất giữa dùng nút Đóng trên màn hình Vị thế mở MXPro so với sang màn hình Đặt lệnh gửi lệnh ngược chiều là gì?
- A. Nút Đóng trên Vị thế mở tự động hủy hết mọi lệnh chờ khác.
- B. Nút Đóng trên Vị thế mở giúp hệ thống tự xác định đúng chiều đối ứng và khóa khối lượng tối đa bằng khối lượng khả dụng, giảm rủi ro bấm nhầm chiều hoặc đặt lố khối lượng.
- C. Nút Đóng trên Vị thế mở cho chọn giá Giới hạn tùy ý.
- D. Không có sự khác biệt nào.

> **Đáp án: B.** *Giải thích:* Chức năng Đóng vị thế dùng lệnh Thị trường, hệ thống tự chọn chiều đối ứng và chặn đặt vượt khối lượng khả dụng, nhưng không tự hủy các lệnh chờ độc lập.

### Câu 8. Trên màn hình Vị thế mở của MXPro, khi nào nút Đóng trên một dòng vị thế được hiển thị?
- A. Khi vị thế đang có lãi.
- B. Khi khối lượng khả dụng để đóng lớn hơn 0.
- C. Khi người dùng đang ở trạng thái Flat.
- D. Luôn hiển thị kể cả khi toàn bộ vị thế đang bị khóa bởi lệnh chờ.

> **Đáp án: B.** *Giải thích:* Nếu toàn bộ vị thế đang bị giữ cho lệnh chờ đối ứng (khối lượng khả dụng = 0), nút Đóng sẽ ẩn cho đến khi bạn hủy lệnh chờ.

### Câu 9. Trên tiểu khoản MXV hoặc ACM, nếu bạn đang giữ Long 5 (khả dụng 5) và muốn đóng một phần 2 hợp đồng ngay trên màn hình Vị thế mở, bạn thao tác thế nào?
- A. Bấm Đóng tất cả → trên hộp thoại đóng hàng loạt sửa số lượng từ 5 xuống 2 → Xác nhận & nhập PIN.
- B. Bấm Hủy lệnh trên Sổ lệnh.
- C. Chuyển sang tab Vị thế đóng để sửa số lượng.
- D. Không có cách nào đóng một phần trên MXPro.

> **Đáp án: A.** *Giải thích:* Trên MXV/ACM, đóng một phần qua chức năng Đóng vị thế được thực hiện bằng cách mở hộp thoại Đóng tất cả và chỉnh giảm số lượng muốn đóng (từ 1 đến khối lượng khả dụng).

### Câu 10. Lãi/Lỗ tạm tính (Unrealized P&L) khác Lãi/Lỗ đã thực hiện (Realized P&L) ở điểm nào?
- A. Không khác nhau, đều là tiền đã cộng vào tài khoản.
- B. Lãi/Lỗ tạm tính biến động liên tục theo giá thị trường của vị thế đang mở (chưa chốt); Lãi/Lỗ đã thực hiện là kết quả đã chốt sổ sau khi đóng một phần hoặc toàn bộ vị thế.
- C. Lãi/Lỗ tạm tính chỉ dùng cho Long, Lãi/Lỗ đã thực hiện chỉ dùng cho Short.
- D. Lãi/Lỗ tạm tính luôn nhỏ hơn Lãi/Lỗ đã thực hiện.

> **Đáp án: B.** *Giải thích:* Không được xem lãi tạm tính là tiền chắc chắn đã thu được.

### Câu 11. Vì sao tài khoản đang ở trạng thái Flat (vị thế = 0) vẫn có thể phát sinh rủi ro mở vị thế mới?
- A. Vì phí giao dịch tự động tạo vị thế mới.
- B. Vì trên Sổ lệnh có thể vẫn còn lệnh chờ (Chờ khớp hoặc Lệnh treo) chưa hủy; khi giá chạm tới sau này, lệnh sẽ khớp và mở vị thế mới.
- C. Vì Lãi/Lỗ đã thực hiện sẽ tự chuyển thành vị thế sau 1 giờ.
- D. Không bao giờ xảy ra rủi ro khi đã Flat.

> **Đáp án: B.** *Giải thích:* Flat chỉ có nghĩa vị thế ròng = 0, không đồng nghĩa với hết lệnh chờ.

### Câu 12. Giá thị trường đang là 100. Bạn muốn đặt lệnh Mua Dừng – Giới hạn (STOP-LIMIT) trên MXPro. Cặp giá nào sau đây là hợp lệ?
- A. Giá dừng = 95, Giá giới hạn = 94.
- B. Giá dừng = 103, Giá giới hạn = 104.
- C. Giá dừng = 103, Giá giới hạn = 101.
- D. Giá dừng = 98, Giá giới hạn = 102.

> **Đáp án: B.** *Giải thích:* Mua STOP-LIMIT trên MXPro yêu cầu `Giá giới hạn >= Giá dừng > Giá thị trường` (`104 >= 103 > 100`).

### Câu 13. Khi bạn đặt lệnh mới trên MXPro có bật Chốt lời / Cắt lỗ (TP/SL), sau đó bạn muốn sửa một trong hai lệnh con TP hoặc SL thì bạn sửa được gì?
- A. Sửa được cả giá lẫn khối lượng.
- B. Chỉ sửa được mức giá; ô khối lượng bị khóa cứng.
- C. Không sửa được bất cứ thông tin nào.
- D. Sửa được khối lượng nhưng không sửa được giá.

> **Đáp án: B.** *Giải thích:* MXPro khóa ô khối lượng đối với lệnh con TP/SL để giữ đồng bộ khối lượng với lệnh gốc.

### Câu 14. Trên tiểu khoản ACM của MXPro, điểm hạn chế đặc thù khi Sửa lệnh là gì?
- A. Không cho sửa mọi lệnh Giới hạn.
- B. Lệnh đang ở trạng thái Khớp 1 phần không được phép sửa (chỉ được hủy phần còn lại).
- C. Cho phép sửa cả lệnh đã Khớp hết.
- D. Không cho phép hủy lệnh.

> **Đáp án: B.** *Giải thích:* Quy tắc đặc thù đã xác minh trên tiểu khoản ACM của MXPro.

### Câu 15. Bạn đang giữ Long 2 ở giá 100 và đặt Bán STOP-LIMIT (Giá dừng 96, Giá giới hạn 95) để cắt lỗ. Thị trường nhảy gáp thẳng từ 97 xuống 92. Chuyện gì xảy ra?
- A. Lệnh chắc chắn khớp ở 95.
- B. Lệnh kích hoạt thành Bán Giới hạn 95 nhưng không khớp được do giá đang là 92 → vị thế Long 2 vẫn còn mở và tiếp tục lỗ!
- C. Sàn tự động bù tiền chênh lệch từ 92 lên 95.
- D. Vị thế tự động chuyển về Flat.

> **Đáp án: B.** *Giải thích:* STOP-LIMIT không đảm bảo chắc chắn thoát được vị thế khi giá nhảy gáp.

### Câu 16. Mục "Chi tiết vị thế" trên màn hình Quản lý của MXPro dùng để làm gì?
- A. Để đặt lệnh mới nhanh hơn.
- B. Để xem chi tiết các vị thế mở được phân tách theo từng ngày giao dịch (chỉ xem, không có nút đóng).
- C. Để sửa lệnh đang chờ.
- D. Để xem các vị thế đã tất toán xong.

> **Đáp án: B.** *Giải thích:* Vị thế mở gộp ròng theo hợp đồng; Chi tiết vị thế tách theo ngày giao dịch; tab **Vị thế đóng** hiển thị lịch sử đã tất toán.

### Câu 17. Hiệu lực lệnh FOK ("Khớp toàn bộ hoặc hủy") hoạt động như thế nào?
- A. Giữ lệnh đến hết phiên giao dịch trong ngày.
- B. Khớp ngay một phần, phần dư giữ lại chờ tiếp.
- C. Hoặc khớp đủ 100% khối lượng ngay lập tức, hoặc hủy toàn bộ lệnh (không chấp nhận khớp một phần).
- D. Giữ lệnh vô thời hạn cho đến khi bạn hủy.

> **Đáp án: C.** *Giải thích:* FOK = Fill Or Kill.

### Câu 18. Khi bạn vừa thấy Sổ lệnh báo lệnh đóng đã "Khớp hết", nhưng quay sang Vị thế mở vẫn thấy dòng vị thế cũ trong 1–2 giây lúc mạng yếu, bạn nên làm gì?
- A. Bấm nút Đóng thêm vài lần nữa cho chắc chắn.
- B. Kéo màn hình xuống để làm mới và kiểm chứng lại trước khi thao tác tiếp.
- C. Sang màn hình Đặt lệnh đặt thêm một lệnh ngược chiều nữa.
- D. Tắt ứng dụng và không kiểm tra lại.

> **Đáp án: B.** *Giải thích:* Tránh bấm đóng lặp lại gây trùng lệnh hoặc mở vị thế ngược chiều ngoài ý muốn.

### Câu 19. Trong mục Tài sản của MXPro, 4 mức trạng thái rủi ro tài khoản từ an toàn nhất đến nguy hiểm nhất là gì?
- A. Tốt → Khá → Trung bình → Yếu.
- B. An toàn → Cảnh báo → Hủy lệnh → Thanh lý.
- C. Chờ khớp → Khớp 1 phần → Khớp hết → Đã huỷ.
- D. Long → Short → Flat → Margin.

> **Đáp án: B.** *Giải thích:* 4 mức đánh giá sức khỏe ký quỹ thực tế trên MXPro.

### Câu 20. Bạn đang giữ Long 3 hợp đồng và muốn gắn thêm cặp TP/SL trực tiếp vào vị thế đang mở sẵn này trên MXPro. Bạn có làm được ngay trên màn hình Vị thế mở không?
- A. Có, bấm thẳng nút Gắn TP/SL trên dòng vị thế.
- B. Không, MXPro chỉ hỗ trợ gắn TP/SL khi tạo lệnh mới, chưa có chức năng gắn trực tiếp lên vị thế đang mở sẵn.
- C. Có, nhưng chỉ làm được trên tiểu khoản ACM.
- D. Hệ thống tự động gắn TP/SL cho mọi vị thế mà không cần cài đặt.

> **Đáp án: B.** *Giải thích:* Đã xác minh trên MXPro: chỉ gắn được TP/SL lúc tạo lệnh mới; với vị thế đang mở sẵn, người dùng phải tự đặt lệnh Giới hạn / Dừng riêng ở màn hình Đặt lệnh nếu cần.

---

## Phần 2: 10 Câu hỏi tự luận (kèm ý chính đáp án)

1. **Dùng ví dụ đời thường để giải thích sự khác biệt giữa Order (Lệnh), Fill (Khớp lệnh) và Position (Vị thế).**
   - *Ý chính:* Order = đơn đặt mua 10 ly trà sữa; Fill = từng đợt quán giao (4 ly, 3 ly); Position = 7 ly thực tế đang nằm trên bàn.
2. **Tại sao không được nói "cứ Buy là Long, cứ Sell là Short"?**
   - *Ý chính:* Buy/Sell là hành động; Long/Short là trạng thái đang giữ. Đang Short 2 mà Buy 2 là đóng Short về Flat; đang Long 2 mà Sell 2 là đóng Long về Flat.
3. **Phân biệt Lãi/Lỗ tạm tính (Unrealized P&L) và Lãi/Lỗ đã thực hiện (Realized P&L).**
   - *Ý chính:* Tạm tính nhảy theo giá từng giây của vị thế đang mở (chưa chốt); Đã thực hiện là kết quả đã chốt sổ sau khi đóng một phần hoặc toàn bộ vị thế.
4. **Giải thích vì sao "Ký quỹ không phải là mức lỗ tối đa".**
   - *Ý chính:* Do đòn bẩy, tiền ký quỹ chỉ bằng phần nhỏ giá trị hợp đồng; biến động giá mạnh có thể làm lỗ ăn hết tiền ký quỹ và phát sinh yêu cầu nộp bổ sung.
5. **So sánh nhanh 4 loại lệnh MXPro hỗ trợ: MARKET, LIMIT, STOP, STOP-LIMIT.**
   - *Ý chính:* Market (khớp ngay, chịu trượt giá); Limit (chọn giá, chịu rủi ro không khớp); Stop (chạm giá dừng thì kích hoạt khớp thị trường, vẫn trượt giá); Stop-Limit (chạm giá dừng thành Limit, có nguy cơ không khớp khi nhảy gáp).
6. **Giải thích vì sao Hủy lệnh đang Khớp 1 phần không làm mất vị thế.**
   - *Ý chính:* Hủy lệnh chỉ hủy phần chưa khớp; phần đã khớp đã hoàn tất và nằm trong Vị thế mở.
7. **Khối lượng vị thế và Khối lượng khả dụng để đóng khác nhau thế nào? Khi nào hai số này lệch nhau?**
   - *Ý chính:* Tổng vị thế là toàn bộ số hợp đồng đang giữ; Khả dụng để đóng là phần không bị khóa bởi lệnh chờ đối ứng. Khi có lệnh chờ đối ứng đang mở trên Sổ lệnh, khả dụng sẽ nhỏ hơn tổng vị thế.
8. **Nêu 3 điểm khác biệt chính giữa tiểu khoản MXV/ACM và tiểu khoản Futures trên MXPro.**
   - *Ý chính:* Giao diện hiển thị Vị thế mở khác nhau; cách tính/hiển thị lãi/lỗ tạm tính khác nhau (MXV/ACM theo VND trực tiếp, Futures theo giao diện Futures/USD); và cách thao tác đóng một phần khác nhau (MXV/ACM chỉnh trong hộp thoại Đóng tất cả, Futures đóng theo từng dòng vị thế).
9. **Trình bày quy trình 3 bước kiểm tra để chắc chắn 100% tài khoản đã đóng hết rủi ro.**
   - *Ý chính:* (1) Vị thế mở = 0; (2) Sổ lệnh không còn lệnh Chờ khớp / Khớp 1 phần / Lệnh treo nào; (3) Vị thế đã đóng đã ghi nhận đủ khối lượng tất toán.
10. **Liệt kê các công cụ nâng cao có trong lý thuyết trading nhưng hiện KHÔNG được hỗ trợ độc lập trên MXPro.**
    - *Ý chính:* Trailing Stop / Trailing Limit, OCO độc lập, nút gắn TP/SL lên vị thế đang mở sẵn, Đảo chiều nhanh (Reverse), tự chọn Đòn bẩy (Leverage).

---

## Phần 3: 10 Bài tập tình huống thực hành (kèm đáp án)

1. **Tình huống 1:** Đang Flat. Đặt Mua Giới hạn 8 @ 200. Lần 1 khớp 3 @ 200, lần 2 khớp 5 @ 200. Hỏi trạng thái lệnh và vị thế?
   - *Đáp án:* Lệnh **Khớp hết** (8/8), vị thế **Long 8 (`M8`)**, giá bình quân = 200.
2. **Tình huống 2:** Đang Long 2 @ 100. Mua thêm 3 @ 105 (khớp hết). Tính vị thế và giá bình quân mới.
   - *Đáp án:* **Long 5 (`M5`)**, Giá bình quân = $\frac{2 \times 100 + 3 \times 105}{5} = \mathbf{103.0}$.
3. **Tình huống 3:** Đang Flat. Đặt Bán Giới hạn 6 @ 500. Khớp 2, còn chờ 4. Người dùng bấm Hủy lệnh. Kết quả Sổ lệnh và Vị thế?
   - *Đáp án:* Sổ lệnh: **Đã huỷ** (đã khớp 2, còn chờ 0). Vị thế: vẫn là **Short 2 (`B2`)**.
4. **Tình huống 4:** Đang Short 5 (`B5`, khả dụng 5) trên tiểu khoản MXV. Người dùng bấm Đóng tất cả, sửa số lượng thành 2 rồi xác nhận (khớp hết). Kết quả?
   - *Đáp án:* Vị thế mở giảm còn **Short 3 (`B3`)**; 2 hợp đồng đã đóng ghi nhận lãi/lỗ đã thực hiện tại tab **Vị thế đóng**.
5. **Tình huống 5:** Đang Long 4 (`M4`), có sẵn lệnh Bán Giới hạn 2 đang Chờ khớp. Vì sao bạn chỉ đóng nhanh được 2 hợp đồng trên màn hình Vị thế mở? Muốn đóng sạch cả 4 thì làm gì?
   - *Đáp án:* Vì 2 hợp đồng đang bị giữ cho lệnh Bán Giới hạn. Phải sang Sổ lệnh hủy lệnh Bán Giới hạn 2 để giải phóng khối lượng khả dụng lên 4, rồi đóng toàn bộ.
6. **Tình huống 6:** Đang Long 3 @ 100 (hệ số 10, bỏ qua phí). Giá tăng lên 104 rồi giảm về 97. Tính Lãi/Lỗ tạm tính ở 2 mốc giá.
   - *Đáp án:* Tại 104: $(104 - 100) \times 10 \times 3 = \mathbf{+120}$. Tại 97: $(97 - 100) \times 10 \times 3 = \mathbf{-90}$.
7. **Tình huống 7:** Đang Short 2 @ 50 (hệ số 10, bỏ qua phí). Giá giảm xuống 46 và bạn đóng toàn bộ ở 46. Tính Lãi/Lỗ đã thực hiện.
   - *Đáp án:* Short lãi khi giá giảm: $(50 - 46) \times 10 \times 2 = \mathbf{+80}$.
8. **Tình huống 8:** Giá thị trường đang là 100. Bạn muốn đặt lệnh **Mua STOP** với giá dừng 98 trên MXPro. Hệ thống có cho gửi không?
   - *Đáp án:* **Không.** Mua STOP bắt buộc Giá dừng > Giá thị trường (phải lớn hơn 100).
9. **Tình huống 9:** Bạn bấm Đóng tất cả 2 vị thế X và Y, nhưng Y đang ngoài giờ giao dịch. Bạn sẽ thấy gì và cần làm gì?
   - *Đáp án:* MXPro hiện bảng tổng hợp kết quả báo X thành công, Y thất bại kèm lý do. Vị thế Y vẫn đang mở nên bạn phải tiếp tục theo dõi và xử lý khi vào phiên.
10. **Tình huống 10:** Đang Long 1, đóng xong thấy Vị thế mở trống nên tắt app. Nhưng bạn quên hủy một lệnh Mua Giới hạn 1 ở giá 90 đang Chờ khớp. Tối đó giá chạm 90. Điều gì xảy ra?
    - *Đáp án:* Lệnh Mua Giới hạn 1 khớp hết → tài khoản tự động mở lại vị thế **Long 1** ngoài ý muốn!

---

## Phần 4: CHEAT SHEET 1 TRANG — ÔN NHANH 3 PHÚT TRƯỚC SEMINAR

### 1. Chuỗi logic xương sống
`Hợp đồng` → `Đặt Lệnh (Order)` → `Khớp Lệnh (Fill)` → `Vị thế (Position)` → `Theo dõi (P&L, Ký quỹ)` → `Đóng Vị thế` → `Kiểm tra Flat + Hết lệnh chờ`

### 2. Năm quy tắc vàng không được nhầm
1. **Đặt lệnh ≠ Có vị thế:** Chỉ khi **Khớp lệnh (Fill)** mới sinh hoặc đổi vị thế.
2. **Hủy lệnh ≠ Đóng vị thế:** Hủy lệnh chỉ bỏ phần *chưa khớp*; phần *đã khớp* vẫn là Vị thế mở.
3. **Buy ≠ luôn Long; Sell ≠ luôn Short:** Đóng Long dùng Sell; Đóng Short dùng Buy.
4. **Flat ≠ Hết rủi ro:** Đóng xong luôn kiểm tra đủ 3 chỗ: **Vị thế mở = 0**, **Sổ lệnh không còn lệnh chờ**, **không còn TP/SL treo**.
5. **Ký quỹ ≠ Lỗ tối đa** và **STOP-LIMIT ≠ Đảm bảo chắc chắn khớp**.

### 3. Tóm tắt nhanh thực tế trên MXPro
- **4 loại lệnh:** `MARKET`, `LIMIT`, `STOP`, `STOP-LIMIT` (hiệu lực `DAY`, `GTC`, `GTD`, `IOC`, `FOK` tùy hợp đồng).
- **4 tab Quản lý:** **Sổ lệnh** (thẻ lệnh, **Hủy tất cả**), **Vị thế mở** (bảng **Giá mua / Thị giá / KL / Lãi/Lỗ**, nút đóng dòng và **Đóng tất cả**), **Chi tiết vị thế** (chỉ xem), **Vị thế đóng** (lãi/lỗ đã chốt, chỉ xem).
- **Đọc KL vị thế:** **M** = Long, **B** = Short. Màu chữ KL cùng màu cột **Lãi/Lỗ** (xanh = đang lãi). **B6** xanh trên ảnh là Short đang lãi.
- **Đọc dòng Giá trên thẻ lệnh:** vế trái = giá đã khớp, vế phải = giá đã đặt. **KL** trên thẻ = đã khớp/đã đặt.
- **Đóng một phần trên ACM:** trong **Đóng tất cả**, sửa số lượng. Nút đóng từng dòng không sửa số lượng.
- **Sửa & Hủy lệnh:** Hủy được `Chờ khớp` & `Khớp 1 phần`. Riêng tiểu khoản **ACM** không sửa được lệnh `Khớp 1 phần`; **lệnh con TP/SL** chỉ sửa được giá (khóa khối lượng).
- **Đóng vị thế riêng:** Hệ thống tự chọn chiều đối ứng, dùng lệnh Thị trường, khóa trần theo **khối lượng khả dụng**, và **không tự hủy** lệnh chờ độc lập.
- **Khác biệt MXV/ACM vs. Futures:** Giao diện Vị thế mở, cách tính P&L tạm tính và thao tác đóng một phần khác nhau.
- **Chưa hỗ trợ trên MXPro:** Không có Trailing Stop, không có OCO độc lập, không có nút gắn TP/SL lên vị thế đang mở sẵn, không có đảo chiều nhanh, không tự chỉnh đòn bẩy.
