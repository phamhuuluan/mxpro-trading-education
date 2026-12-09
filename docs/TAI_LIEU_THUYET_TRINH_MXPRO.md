# TÀI LIỆU DÀNH CHO NGƯỜI THUYẾT TRÌNH
## Chuyên đề: Sổ lệnh và Quản lý Vị thế trên MXPro

> **Hướng dẫn sử dụng tài liệu này:**
> - **Thời lượng gợi ý:** 45–60 phút (khoảng 3–4 phút/slide, cộng 10 phút hỏi đáp cuối buổi).
> - **Ví dụ xuyên suốt toàn buổi:** Toàn bộ các slide sử dụng chung một tình huống giả định để người nghe dễ kết nối kiến thức: **Hợp đồng X**, giá thị trường xoay quanh mốc **100**, quy ước mỗi **1 điểm giá = 10 đơn vị tiền** (xét đơn giản trước phí và thuế).
> - **Nguyên tắc trung thực nghiệp vụ:** Mọi quy tắc trong tài liệu đều bám sát bộ giáo trình `docs/trading-education/` và hoạt động thực tế của ứng dụng MXPro. Những quy tắc xử lý nằm hoàn toàn ở phía hệ thống máy chủ chưa có đủ căn cứ kết luận đều được đánh dấu rõ là ***(Cần xác nhận phía hệ thống MXPro)*** để bạn trả lời minh bạch nếu người nghe hỏi sâu.
> - **Lưu ý miễn trừ:** Tài liệu phục vụ mục đích đào tạo nghiệp vụ, không phải khuyến nghị mua/bán trên tài khoản thật.

---

## MỤC LỤC TRÌNH TỰ SLIDE

1. **Slide 1:** Mở đầu — Bức tranh toàn cảnh Sổ lệnh & Quản lý Vị thế MXPro
2. **Slide 2:** Hợp đồng phái sinh & Bản chất Buy/Sell – Long/Short – Flat
3. **Slide 3:** Sự khác nhau giữa Sổ lệnh (Order), Khớp lệnh (Fill) và Vị thế (Position)
4. **Slide 4:** Vòng đời của một lệnh & Quy trình đặt lệnh trên MXPro
5. **Slide 5:** Bốn loại lệnh trên MXPro — MARKET, LIMIT, STOP, STOP-LIMIT
6. **Slide 6:** Sửa lệnh, Hủy lệnh và Gắn Chốt lời / Cắt lỗ (TP/SL) trên MXPro
7. **Slide 7:** Quản lý Vị thế — Trạng thái Long, Short, Flat & Các thông số cốt lõi
8. **Slide 8:** Mở, Tăng, Giảm và Đóng vị thế (Đóng toàn bộ vs. Đóng một phần)
9. **Slide 9:** Lãi/Lỗ (Unrealized vs. Realized P&L) và Ký quỹ (Margin)
10. **Slide 10:** Kết nối toàn diện Orders – Fills – Positions (Ví dụ xuyên suốt 7 bước)
11. **Slide 11:** Thao tác thực tế trên ứng dụng MXPro (Bản đồ màn hình & Khác biệt tiểu khoản)
12. **Slide 12:** Tổng kết — 5 Nguyên tắc cốt lõi và Quy trình 3 bước xác nhận tất toán
- **Phụ lục 1:** Tổng hợp thuật ngữ cốt lõi
- **Phụ lục 2:** 10 Câu hỏi thường gặp trong Seminar & Câu trả lời mẫu

---

# PHẦN NỘI DUNG TỪNG SLIDE

---

## SLIDE 1: Tổng quan nghiệp vụ Sổ lệnh (Orders) và Quản lý Vị thế (Positions) trên MXPro

### 1. Mục tiêu
Giúp người nghe nắm được khung nghiệp vụ tổng thể của buổi đào tạo, hiểu rõ vai trò tách biệt giữa **Sổ lệnh (Orders)** và **Quản lý Vị thế (Positions)** trong giao dịch hàng hóa phái sinh trên MXPro, đồng thời xác định 3 câu hỏi kiểm soát trạng thái tài khoản xuyên suốt quá trình giao dịch.

### 2. Kiến thức cần hiểu
- **Quy trình nghiệp vụ chuẩn (Kiến thức chung thị trường phái sinh):** Mọi giao dịch phái sinh vận hành theo 6 bước tuần tự: **Chọn mã hợp đồng → Đặt lệnh (Order) → Khớp lệnh (Fill / Execution) → Hình thành vị thế (Position) → Theo dõi & Quản lý vị thế (P&L, Margin) → Đóng vị thế & Xác nhận trạng thái tài khoản**.
- **Ba câu hỏi kiểm soát trọng tâm:**
  1. *Tài khoản hiện đang có những lệnh nào?* → Đối chiếu tại **Sổ lệnh (Orders)**.
  2. *Tài khoản hiện đang nắm giữ những vị thế nào?* → Đối chiếu tại **Vị thế mở (Open Positions)**.
  3. *Tài khoản đã tất toán hoàn toàn rủi ro hay chưa?* → Xác nhận đồng thời 3 điều kiện: **Vị thế mở = 0 (`Flat`)**, **không còn lệnh đang chờ trên Sổ lệnh**, và **không còn lệnh Chốt lời / Cắt lỗ (`TP/SL`) đang treo**.
- **Phân định phạm vi kiến thức trong buổi đào tạo:**
  - *Kiến thức chung thị trường phái sinh:* Các nguyên lý nghiệp vụ tiêu chuẩn về lệnh, khớp lệnh, vị thế, lãi/lỗ và ký quỹ.
  - *Quy tắc vận hành thực tế trên MXPro:* Giao diện, loại lệnh, trạng thái lệnh và cơ chế xử lý đã được kiểm chứng trên ứng dụng MXPro.
  - *Nội dung cần xác nhận phía hệ thống MXPro:* Các quy tắc hạch toán hoặc xử lý nội bộ tại hệ thống máy chủ chưa đủ căn cứ kết luận từ ứng dụng sẽ được nêu rõ.

### 3. Lời thoại
> *"Kính chào anh chị và các bạn. Trong buổi đào tạo hôm nay, chúng ta sẽ hệ thống hóa hai mảng nghiệp vụ cốt lõi trong giao dịch hàng hóa phái sinh trên nền tảng **MXPro**: **Sổ lệnh (Orders)** và **Quản lý Vị thế (Positions)**.*
>
> *Khi tiếp cận giao dịch phái sinh, sai sót phổ biến nhất không chỉ đến từ biến động thị trường mà thường bắt nguồn từ việc hiểu nhầm trạng thái lệnh và trạng thái vị thế — chẳng hạn như nhầm giữa đặt lệnh và khớp lệnh, hoặc nhầm giữa hủy lệnh và đóng vị thế. Nội dung hôm nay sẽ tập trung làm rõ bản chất từng khái niệm nghiệp vụ, sau đó đối chiếu trực tiếp vào quy tắc vận hành thực tế trên màn hình MXPro.*
>
> *Để đảm bảo tính liên kết giữa các phần, toàn bộ buổi đào tạo sẽ sử dụng một giả định thống nhất: **Hợp đồng X**, giá thị trường quanh mốc **100**, quy ước **1 điểm giá tương ứng 10 đơn vị tiền** và tạm bỏ qua phí giao dịch, thuế. Mọi ví dụ về đặt lệnh, tính giá bình quân, tính lãi/lỗ và đóng vị thế sẽ được minh họa trên cùng hợp đồng này.*
>
> *Sau buổi học, anh chị cần nắm vững năng lực tự kiểm tra trạng thái tài khoản thông qua 3 câu hỏi nghiệp vụ cốt lõi: Thứ nhất, tài khoản đang có những lệnh nào? Thứ hai, tài khoản đang nắm giữ những vị thế nào? Và thứ ba, làm thế nào để xác nhận chính xác tài khoản đã tất toán hoàn toàn rủi ro trước khi kết thúc phiên giao dịch?"*

### 4. Ví dụ thực tế
Một nhà đầu tư mới mở ứng dụng MXPro, chọn **Hợp đồng X** tại mức giá **100**, gửi lệnh mua và thoát ứng dụng vì cho rằng đã hoàn tất giao dịch. Nếu không nắm rõ quy trình 6 bước từ Đặt lệnh → Khớp lệnh → Vị thế, nhà đầu tư sẽ không phân biệt được lệnh đang ở trạng thái chờ khớp hay đã khớp thành vị thế mở và đang phát sinh biến động lãi/lỗ.

### 5. Câu chuyển tiếp
*"Để thống nhất hệ thuật ngữ trước khi đi vào quy trình Sổ lệnh, chúng ta bắt đầu với các khái niệm nền tảng của thị trường phái sinh: bản chất hợp đồng giao dịch và sự khác biệt giữa Buy/Sell, Long/Short/Flat và Open/Close."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Người chưa từng giao dịch hàng hóa phái sinh có thể tiếp thu đầy đủ nội dung buổi đào tạo này không?*
  - **Cách trả lời:** Có. Nội dung được xây dựng từ các khái niệm nền tảng, giải thích bản chất từng nghiệp vụ trước khi đối chiếu với thao tác trên MXPro, và sử dụng chung một ví dụ Hợp đồng X xuyên suốt để người nghe dễ theo dõi.
- **Câu hỏi 2:** *Buổi đào tạo có đề cập đến phân tích kỹ thuật hay phương pháp tìm điểm vào lệnh không?*
  - **Cách trả lời:** Không. Buổi đào tạo tập trung vào **nghiệp vụ quản lý lệnh và quản lý vị thế trên MXPro**, giúp người dùng hiểu đúng cơ chế vận hành, đọc chính xác trạng thái tài khoản và hạn chế sai sót thao tác — đây là nền tảng bắt buộc trước khi áp dụng chiến lược giao dịch.

---

## SLIDE 2: Hợp đồng phái sinh — Phân biệt Buy/Sell, Long/Short/Flat và Open/Close

### 1. Mục tiêu
Giúp người nghe hiểu đúng bản chất **hợp đồng hàng hóa phái sinh tiêu chuẩn** và phân biệt chính xác 3 nhóm khái niệm thường bị sử dụng lẫn lộn: **Buy/Sell** (chiều hành động đặt lệnh), **Long/Short/Flat** (trạng thái vị thế nắm giữ), và **Open/Close** (mục đích giao dịch).

### 2. Kiến thức cần hiểu
- **Hợp đồng giao dịch (Contract) *(Kiến thức chung thị trường phái sinh)*:** Là hợp đồng tiêu chuẩn hóa trên sở giao dịch (quy định rõ mặt hàng như cà phê, dầu thô, ngô, bạc..., quy mô 1 hợp đồng, bước giá tối thiểu `Tick Size` và ngày đáo hạn). Mỗi mặt hàng và kỳ hạn có một **mã hợp đồng** riêng biệt. Giao dịch mở vị thế mua không đồng nghĩa với việc nhận giao hàng vật chất; phần lớn nhà đầu tư đóng vị thế trước ngày đáo hạn để tất toán chênh lệch giá.
- **Trên MXPro:** Bước đầu tiên khi giao dịch luôn là chọn đúng **tiểu khoản** và đúng **mã hợp đồng** theo kỳ hạn mong muốn.
- **Phân tách 3 nhóm khái niệm nghiệp vụ:**
  - **`Buy` (Mua) / `Sell` (Bán):** Là **hành động đặt lệnh** gửi lên hệ thống.
  - **`Long` (Vị thế Mua) / `Short` (Vị thế Bán) / `Flat` (Không có vị thế):** Là **trạng thái nắm giữ thực tế** trên tài khoản sau khi lệnh khớp.
    - **`Long`:** Có lợi khi giá thị trường **tăng**, bất lợi khi giá **giảm** (xét đơn giản trước phí). Giao dịch đối ứng để đóng là **`Sell`**.
    - **`Short`:** Có lợi khi giá thị trường **giảm**, bất lợi khi giá **tăng** (xét đơn giản trước phí). Giao dịch đối ứng để đóng là **`Buy`**.
    - **`Flat`:** Khối lượng vị thế ròng bằng `0`, không phát sinh biến động lãi/lỗ theo giá thị trường.
  - **`Open` (Mở vị thế) / `Close` (Đóng vị thế):** Là **mục đích nghiệp vụ** của giao dịch (mở để thiết lập hoặc gia tăng vị thế; đóng để giảm bớt hoặc tất toán vị thế về `Flat` bằng giao dịch đối ứng).
- **Cơ chế mở vị thế `Short`:** Trong giao dịch phái sinh, nhà đầu tư không cần sở hữu hàng hóa vật chất trước khi bán. Khi tài khoản đáp ứng yêu cầu **ký quỹ (Margin)**, nhà đầu tư có thể mở vị thế `Short` ở mức giá cao và thực hiện lệnh `Buy` đối ứng ở mức giá thấp hơn để tất toán và ghi nhận chênh lệch.
- **Hai nhầm lẫn nghiệp vụ cần tránh:**
  - **`Buy` không luôn đồng nghĩa với mở `Long`:** Khi đang giữ `Short 3` và khớp `Buy 3`, mục đích là **đóng `Short` về `Flat`**.
  - **`Sell` không luôn đồng nghĩa với mở `Short`:** Khi đang giữ `Long 2` và khớp `Sell 2`, mục đích là **đóng `Long` về `Flat`**.

### 3. Lời thoại
> *"Trước khi tìm hiểu về Sổ lệnh, chúng ta cần làm rõ bản chất đối tượng giao dịch. Trên thị trường hàng hóa phái sinh, nhà đầu tư không giao dịch trực tiếp hàng hóa vật chất để lưu kho, mà giao dịch các **hợp đồng tiêu chuẩn** được quy định sẵn về quy mô, bước giá và ngày đáo hạn. Phần lớn các vị thế được đóng lại trước ngày đáo hạn để tất toán chênh lệch giá hoặc phục vụ mục đích phòng vệ rủi ro. Vì mỗi kỳ hạn tương ứng với một mã hợp đồng khác nhau, trên MXPro việc kiểm tra đúng **tiểu khoản** và **mã hợp đồng** là yêu cầu bắt buộc trước khi gửi lệnh.*
>
> *Trọng tâm tiếp theo là phân biệt chính xác 3 lớp khái niệm thường bị dùng thay thế cho nhau: **Buy/Sell**, **Long/Short/Flat** và **Open/Close**.*
>
> *Cụ thể, **Buy và Sell** chỉ hành động đặt lệnh của người giao dịch. Trong khi đó, **Long, Short và Flat** phản ánh trạng thái vị thế mà tài khoản thực sự đang nắm giữ sau khi lệnh đã khớp: nắm giữ **Long** sẽ có lợi khi giá tăng; nắm giữ **Short** sẽ có lợi khi giá giảm; còn **Flat** nghĩa là khối lượng vị thế ròng bằng 0. Cuối cùng, **Open và Close** xác định mục đích của giao dịch là mở mới, gia tăng hay đóng bớt vị thế.*
>
> *Điểm cần lưu ý đặc biệt là không đồng nhất chiều lệnh với chiều vị thế. Nếu tài khoản đang giữ **Long 2 Hợp đồng X** và bạn thực hiện lệnh **Sell 2** khớp đủ, giao dịch này không tạo ra vị thế Short mà đưa tài khoản về trạng thái **Flat** — tức Sell ở đây mang mục đích **đóng Long**. Tương tự, đang giữ **Short 3** mà khớp **Buy 3** là hành động **đóng Short về Flat**.*
>
> *Khi tách bạch đúng 3 lớp khái niệm: hành động (`Buy/Sell`), trạng thái (`Long/Short/Flat`) và mục đích (`Open/Close`), người giao dịch sẽ kiểm soát chính xác chiều lệnh trong mọi tình huống."*

### 4. Ví dụ thực tế
- **Minh họa cơ chế `Short` trên Hợp đồng X:** Tài khoản đang `Flat (0)`, giá thị trường là **100**. Nhà đầu tư dự báo giá giảm nên đặt lệnh bán và khớp mở **Short 1 hợp đồng** tại giá **100** (dựa trên ký quỹ bảo đảm). Khi giá giảm về **95**, nhà đầu tư thực hiện lệnh đối ứng **Buy 1** để đóng vị thế → tài khoản trở về **`Flat`**, ghi nhận chênh lệch có lợi 5 điểm (tương đương $+50$ đơn vị tiền trước phí). Ngược lại, nếu giá tăng lên **105**, mức lỗ tương ứng là 5 điểm ($-50$ đơn vị tiền).

### 5. Câu chuyển tiếp
*"Khi đã phân biệt rõ chiều hành động Buy/Sell và trạng thái vị thế Long/Short/Flat, câu hỏi nghiệp vụ tiếp theo là: một lệnh Mua sau khi gửi đi có lập tức tạo thành vị thế Long hay không? Slide 3 sẽ làm rõ mối quan hệ giữa Lệnh giao dịch, Khớp lệnh và Vị thế."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Tại sao nhà đầu tư có thể đặt lệnh Bán (`Short`) khi chưa mua hợp đồng nào trước đó?*
  - **Cách trả lời:** Trong giao dịch hàng hóa phái sinh, đối tượng giao dịch là nghĩa vụ hợp đồng được bảo đảm bằng **ký quỹ (Margin)** chứ không phải hàng hóa vật chất có sẵn trong kho. Miễn là tài khoản đủ ký quỹ theo quy định, nhà đầu tư có thể mở vị thế `Short` trước và mua đối ứng (`Buy`) sau để đóng vị thế.
- **Câu hỏi 2:** *Tài khoản đang nắm giữ `Short 4` hợp đồng và muốn đóng toàn bộ vị thế thì cần đặt lệnh chiều nào?*
  - **Cách trả lời:** Cần thực hiện giao dịch ngược chiều (đối ứng) với vị thế hiện tại, cụ thể là đặt lệnh **`Buy 4`** hợp đồng để đưa vị thế ròng về **`Flat (0)`**.

---

## SLIDE 3: Phân biệt Lệnh giao dịch (Order), Khớp lệnh (Fill) và Vị thế (Position)

### 1. Mục tiêu
Giúp người nghe phân biệt chính xác **Sổ lệnh (`Orders`)** và **Vị thế (`Positions`)** thông qua sự kiện trung gian là **Khớp lệnh (`Fill / Execution`)**, qua đó nắm vững 3 nguyên tắc nền tảng: *Đặt lệnh không đồng nghĩa với có vị thế*, *Khớp một phần làm thay đổi vị thế ngay lập tức*, và *Hủy lệnh không làm thay đổi vị thế đã hình thành*.

### 2. Kiến thức cần hiểu
- **`Order` (Lệnh giao dịch):** Là **yêu cầu mua hoặc bán** do nhà đầu tư gửi lên hệ thống giao dịch, được ghi nhận và quản lý tại **Sổ lệnh**. Một lệnh có thể ở trạng thái đang chờ khớp, khớp một phần, khớp hết, đã hủy hoặc bị từ chối.
- **`Fill / Execution` (Khớp lệnh):** Là **sự kiện giao dịch được thực hiện thực tế** trên sàn khi có lệnh đối ứng phù hợp. Một `Order` có thể phát sinh **0, 1 hoặc nhiều `Fill`** tại các mức giá và thời điểm khác nhau.
- **`Position` (Vị thế):** Là **khối lượng hợp đồng thực tế đang nắm giữ** trên tài khoản sau khi các sự kiện `Fill` xảy ra, được theo dõi tại màn hình **Vị thế mở**.
- **Ba nguyên tắc nghiệp vụ cốt lõi *(Kiến thức chung thị trường phái sinh)*:**
  1. **`Order` ≠ `Fill` ≠ `Position`:** Lệnh mới gửi đi nhưng chưa khớp thì vị thế trên tài khoản không thay đổi.
  2. **Khớp lệnh cập nhật vị thế tức thời:** Ngay khi xảy ra `Partial Fill` (khớp một phần), phần khối lượng đã khớp lập tức phản ánh vào `Position` mà không cần chờ lệnh khớp đủ 100%.
  3. **Hủy lệnh (`Cancel`) ≠ Đóng vị thế (`Close`):** Thao tác hủy chỉ áp dụng đối với **phần khối lượng chưa khớp** của `Order`. Không thể hủy một `Position` đã hình thành; để giảm hoặc tất toán vị thế, bắt buộc phải thực hiện giao dịch đối ứng.
- **Đối chiếu trên MXPro:** Toàn bộ yêu cầu đặt lệnh hiển thị tại **Sổ lệnh**; chi tiết từng lần khớp (`Fill`) xem trong mục chi tiết của từng dòng lệnh; các hợp đồng đang thực sự nắm giữ hiển thị tại **Vị thế mở**.

### 3. Lời thoại
> *"Một trong những nguyên nhân phổ biến dẫn đến sai sót nghiệp vụ là đồng nhất Sổ lệnh với Vị thế. Để phân biệt rạch ròi 3 khái niệm **Order**, **Fill** và **Position**, chúng ta có thể đối chiếu qua một ví dụ minh họa quen thuộc về đặt mua 10 ly trà sữa với mức giá tối đa 30.000 đồng/ly.*
>
> *Yêu cầu mua 10 ly được gửi đi chính là **Order — Lệnh giao dịch**. Khi bên bán chưa thực hiện giao hàng, số lượng bạn thực sự sở hữu vẫn bằng 0 — tương ứng với trạng thái **Flat**, tức **Position = 0**. Khi bên bán giao đợt thứ nhất 4 ly và đợt thứ hai 3 ly, mỗi đợt giao nhận thực tế đó là một **Fill — Khớp lệnh**. Tổng 7 ly đã nhận chính là **Position — Vị thế thực tế** đang nắm giữ.*
>
> *Giả sử tại thời điểm này bạn quyết định **hủy đơn** đối với 3 ly chưa giao. Yêu cầu mua chuyển sang trạng thái **Đã hủy** cho phần còn lại, nhưng **7 ly đã nhận trước đó vẫn giữ nguyên, không bị thu hồi**. Quy luật trong giao dịch phái sinh hoàn toàn tương tự: **Hủy lệnh chỉ loại bỏ phần khối lượng chưa khớp trên Sổ lệnh và không bao giờ làm mất đi vị thế đã khớp**.*
>
> *Áp dụng trực tiếp trên nền tảng **MXPro**: **Sổ lệnh** quản lý toàn bộ yêu cầu mua/bán đã gửi đi; bấm vào từng lệnh sẽ xem được lịch sử từng lần khớp (**Fill**); còn **Vị thế mở** phản ánh chính xác khối lượng hợp đồng tài khoản đang thực sự nắm giữ và đang chịu biến động lãi/lỗ."*

### 4. Ví dụ thực tế
- Tài khoản ban đầu ở trạng thái **`Flat (0)`** đối với **Hợp đồng X**.
- Nhà đầu tư đặt **Order: Mua 10 Hợp đồng X** tại giá **100** → Lệnh ở trạng thái `Chờ khớp` trên Sổ lệnh; do chưa có `Fill`, vị thế vẫn là **`Flat (0)`**.
- Thị trường khớp đối ứng 4 hợp đồng tại giá **100** → Phát sinh **`Fill 1` (4 hợp đồng)** → Sổ lệnh cập nhật `Khớp 1 phần` (`4/10`, còn chờ `6`); **Vị thế mở lập tức ghi nhận `Long 4` (`M4`)**.
- Nhà đầu tư thực hiện **Hủy lệnh** → 6 hợp đồng chưa khớp bị hủy (`Đã huỷ`), trong khi vị thế **`Long 4` vẫn giữ nguyên trên màn hình Vị thế mở**.

### 5. Câu chuyển tiếp
*"Sau khi tách bạch rõ Sổ lệnh và Vị thế, chúng ta sẽ đi sâu vào mảng nghiệp vụ đầu tiên: **Sổ lệnh trên MXPro** — cụ thể là quy trình kiểm tra trước khi gửi lệnh, vòng đời của một lệnh và ý nghĩa của 11 trạng thái lệnh thực tế."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Khi lệnh mới ở trạng thái `Khớp 1 phần`, tài khoản đã phát sinh lãi/lỗ hay phải chờ khớp đủ 100% khối lượng đặt?*
  - **Cách trả lời:** Đã phát sinh lãi/lỗ ngay lập tức đối với **phần khối lượng đã khớp**. Ngay khi xuất hiện `Fill` đầu tiên, phần hợp đồng đó đã hình thành vị thế mở và biến động theo giá thị trường.
- **Câu hỏi 2:** *Nếu lệnh đã chuyển sang trạng thái `Khớp hết`, người dùng có thể bấm Hủy lệnh để hoàn tác giao dịch không?*
  - **Cách trả lời:** Không. Khi lệnh đã `Khớp hết`, giao dịch đã hoàn tất trên sở giao dịch và đã phản ánh vào vị thế. Biện pháp duy nhất để thoát rủi ro là thực hiện **đóng vị thế** bằng giao dịch đối ứng.

---

## SLIDE 4: Vòng đời lệnh, Quy trình đặt lệnh và Trạng thái lệnh trên MXPro

### 1. Mục tiêu
Giúp người nghe nắm vững cấu trúc thông tin của một lệnh, quy trình kiểm tra hợp lệ trước khi lệnh được chuyển ra sàn trên MXPro, ý nghĩa nghiệp vụ của **11 trạng thái lệnh thực tế** và **5 loại hiệu lực lệnh (`Time In Force`)**.

### 2. Kiến thức cần hiểu
- **Cấu trúc hai nhóm thông tin của một lệnh trên MXPro:**
  - *Thông số người dùng thiết lập:* Tiểu khoản giao dịch, mã hợp đồng, chiều `Buy/Sell`, loại lệnh, khối lượng đặt, giá đặt / giá dừng, hiệu lực lệnh (`Time In Force`), tùy chọn gắn `TP/SL`, mã PIN xác thực.
  - *Thông tin hệ thống / sở giao dịch trả về:* Mã lệnh, trạng thái lệnh, khối lượng đã khớp, giá khớp bình quân, thời gian giao dịch, lý do từ chối (nếu có), lịch sử từng lần khớp (`Fill` kèm khối lượng, giá, phí, thuế), danh sách lệnh con `TP/SL`.
- **Quy trình kiểm tra hợp lệ trước khi gửi lệnh *(Quy tắc vận hành thực tế trên MXPro)*:**
  1. **Kiểm tra dữ liệu bắt buộc:** Khối lượng phải lớn hơn `0`; đủ các mức giá tương ứng với loại lệnh; nếu kích hoạt `TP/SL` phải nhập đủ cả hai mức Chốt lời và Cắt lỗ.
  2. **Kiểm tra bước giá (`Tick Size`):** Mức giá nhập phải là bội số hợp lệ của bước giá quy định cho mã hợp đồng.
  3. **Kiểm tra tính hợp lý về chiều giá:** Cảnh báo khi đặt lệnh `LIMIT` bất lợi so với giá thị trường (Mua cao hơn hoặc Bán thấp hơn giá thị trường); bắt buộc đúng chiều giá đối với `STOP`, `STOP-LIMIT` và cặp `TP/SL`.
  4. **Cảnh báo lệnh `TP/SL` hiện hữu:** Thông báo nhắc nhở nếu cùng mã hợp đồng đang có sẵn lệnh `TP/SL` treo.
  5. **Xác nhận và xác thực mã PIN:** Cho phép rà soát và điều chỉnh lại khối lượng tại bước xác nhận cuối cùng trước khi nhập mã PIN giao dịch (hoặc sử dụng PIN lưu phiên). Nếu nhập sai PIN, hệ thống xóa PIN phiên và yêu cầu xác thực lại.
- **11 trạng thái lệnh thực tế trên MXPro (phân theo 3 nhóm nghiệp vụ):**
  - *Nhóm đang chuyển tiếp (không thể sửa/hủy):* `Chờ gửi`, `Đã gửi`, `Chờ hủy`, `Chờ sửa`.
  - *Nhóm đang hoạt động:* `Chờ khớp` (có thể sửa/hủy), `Khớp 1 phần` (có thể hủy phần dư; quyền sửa phụ thuộc quy định tiểu khoản), `Đã sửa` (đã cập nhật thông số mới thành công), `Lệnh treo` (lệnh điều kiện như `TP/SL` đang chờ kích hoạt).
  - *Nhóm đã kết thúc vòng đời (không thể sửa/hủy):* `Khớp hết`, `Đã huỷ` (phần chưa khớp đã hủy hoặc lệnh hết hạn), `Từ chối` (bị hệ thống/sàn từ chối tiếp nhận — không tạo vị thế).
- **5 loại hiệu lực lệnh (`Time In Force`) trên MXPro** *(hiển thị linh hoạt theo cấu hình từng mã hợp đồng và loại lệnh)*:
  - `DAY` (Trong ngày), `GTC` (Đến khi hủy), `GTD` (Đến ngày), `IOC` (Khớp ngay, hủy phần dư), `FOK` (Khớp toàn bộ ngay hoặc hủy toàn bộ).

### 3. Lời thoại
> *"Khi người dùng gửi một lệnh giao dịch trên **MXPro**, lệnh không chuyển trực tiếp ra sàn ngay mà phải đi qua một quy trình kiểm tra hợp lệ nhằm giảm thiểu sai sót nhập liệu.*
>
> *Cụ thể, sau khi chọn tiểu khoản, mã hợp đồng, khối lượng và mức giá, ứng dụng sẽ kiểm tra dữ liệu bắt buộc, kiểm tra **bước giá (`Tick Size`)** và kiểm tra tính hợp lý về chiều giá. Chẳng hạn, nếu giá **Hợp đồng X** đang là **100** mà người dùng đặt lệnh Mua `LIMIT` tại **105**, MXPro sẽ hiển thị hộp thoại cảnh báo để xác nhận lại. Hệ thống cũng cảnh báo nếu trên cùng mã hợp đồng đang có sẵn lệnh `TP/SL` treo. Tại bước xác nhận cuối cùng, người dùng vẫn có thể điều chỉnh khối lượng và xác thực bằng **mã PIN giao dịch**; nếu nhập sai PIN, hệ thống sẽ xóa PIN đã lưu trong phiên và yêu cầu nhập lại.*
>
> *Sau khi lệnh được gửi đi, Sổ lệnh trên MXPro quản lý vòng đời lệnh thông qua **11 trạng thái thực tế**, được phân thành 3 nhóm nghiệp vụ rõ ràng:*
> - *Nhóm thứ nhất là **nhóm đang chuyển tiếp**, gồm `Chờ gửi`, `Đã gửi`, `Chờ hủy`, `Chờ sửa` — tại các trạng thái này hệ thống đang đợi phản hồi từ sàn nên người dùng chưa thể thực hiện thao tác sửa hay hủy tiếp.*
> - *Nhóm thứ hai là **nhóm đang hoạt động**, gồm `Chờ khớp`, `Khớp 1 phần`, `Đã sửa` và `Lệnh treo` (như lệnh điều kiện `TP/SL`). Trong đó, `Chờ khớp` và `Khớp 1 phần` là hai trạng thái cho phép can thiệp hủy hoặc sửa theo quy định.*
> - *Nhóm thứ ba là **nhóm đã kết thúc vòng đời**, gồm `Khớp hết`, `Đã huỷ` và `Từ chối`. Cần đặc biệt phân biệt `Chờ hủy` và `Đã huỷ`: khi lệnh mới ở trạng thái `Chờ hủy`, sàn chưa xác nhận hoàn tất việc hủy nên lệnh vẫn có khả năng kịp khớp nếu có đối ứng ngay thời điểm đó.*
>
> *Bên cạnh loại lệnh, tùy cấu hình từng hợp đồng mà MXPro cung cấp 5 loại **hiệu lực lệnh (`Time In Force`)**: `DAY` có hiệu lực trong phiên ngày, `GTC` duy trì đến khi hủy, `GTD` duy trì đến ngày chỉ định, `IOC` khớp ngay phần có thể và hủy phần dư, và `FOK` yêu cầu khớp đủ 100% ngay lập tức hoặc hủy toàn bộ."*

### 4. Ví dụ thực tế
Nhà đầu tư đặt lệnh **Mua `LIMIT` 5 Hợp đồng X** tại giá **98**, hiệu lực **`DAY`** (trong ngày):
- Lệnh chuyển qua `Chờ gửi` → `Đã gửi` → được sàn tiếp nhận ở trạng thái `Chờ khớp` (`0/5`).
- Nếu mức giá không đúng bước giá quy định hoặc tài khoản không đủ ký quỹ, ứng dụng báo lỗi ngay hoặc lệnh nhận trạng thái `Từ chối` (không phát sinh vị thế).
- Nếu đến cuối phiên giao dịch trong ngày giá thị trường không giảm về 98, lệnh hết hiệu lực theo điều kiện `DAY` và chuyển sang trạng thái `Đã huỷ`.

### 5. Câu chuyển tiếp
*"Cơ chế thực thi của một lệnh trên sàn — khớp ngay lập tức, nằm chờ theo giá chỉ định hay kích hoạt theo điều kiện — phụ thuộc trực tiếp vào loại lệnh được chọn. Slide 5 sẽ phân tích chi tiết 4 loại lệnh mà MXPro hỗ trợ."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Sự khác biệt nghiệp vụ giữa trạng thái `Từ chối` và `Đã huỷ` là gì?*
  - **Cách trả lời:** `Từ chối` xảy ra khi lệnh không đáp ứng điều kiện hợp lệ (ví dụ thiếu ký quỹ, ngoài giờ giao dịch, sai bước giá) và bị hệ thống hoặc sàn từ chối tiếp nhận ngay từ đầu, không tạo vị thế. Ngược lại, `Đã huỷ` áp dụng cho lệnh đã được sàn tiếp nhận trước đó, sau đó phần chưa khớp bị người dùng chủ động hủy hoặc tự hết hạn theo hiệu lực lệnh.
- **Câu hỏi 2:** *Tại sao một lệnh đang hiển thị `Chờ hủy` nhưng ngay sau đó lại chuyển sang `Khớp hết`?*
  - **Cách trả lời:** `Chờ hủy` chỉ thể hiện rằng yêu cầu hủy đã được gửi đi và đang đợi sở giao dịch xác nhận. Nếu trong khoảng thời gian chờ xử lý đó, lệnh đã khớp đối ứng trên sàn thì giao dịch vẫn được ghi nhận là `Khớp hết` (hoặc `Khớp 1 phần`) và tạo vị thế. Chỉ khi trạng thái chuyển hẳn sang **`Đã huỷ`** mới xác nhận phần chưa khớp đã được hủy thành công.

---

## SLIDE 5: Bốn loại lệnh trên MXPro — MARKET, LIMIT, STOP, STOP-LIMIT

### 1. Mục tiêu
Giúp người nghe nắm vững **cơ chế thực thi, ưu điểm, rủi ro đặc trưng và quy tắc ràng buộc chiều giá trên MXPro** của 4 loại lệnh được hỗ trợ (`MARKET`, `LIMIT`, `STOP`, `STOP-LIMIT`), đặc biệt hiểu rõ rủi ro **trượt giá (`Slippage`)** và rủi ro **không khớp của lệnh `STOP-LIMIT` khi thị trường nhảy gáp**.

### 2. Kiến thức cần hiểu
*(Quy tắc vận hành thực tế trên MXPro — minh họa tại mốc giá thị trường **Hợp đồng X = 100**)*
- **1. Lệnh Thị trường — `MARKET`:**
  - *Cơ chế:* Khớp ngay lập tức theo mức giá đối ứng tốt nhất hiện có trên thị trường (trên MXPro không cần nhập giá).
  - *Đánh đổi:* Ưu tiên **tốc độ và khả năng khớp lệnh**, nhưng chịu rủi ro **trượt giá (`Slippage`)** — giá khớp thực tế có thể bất lợi hơn mức giá quan sát tại thời điểm gửi lệnh khi thị trường biến động mạnh.
- **2. Lệnh Giới hạn — `LIMIT`:**
  - *Cơ chế:* Chỉ khớp tại mức giá chỉ định hoặc tốt hơn — lệnh Mua khớp ở giá **≤ giá đặt**, lệnh Bán khớp ở giá **≥ giá đặt**.
  - *Đánh đổi:* Kiểm soát chặt **mức giá khớp**, nhưng chịu rủi ro **không khớp lệnh** nếu giá thị trường không chạm tới mức giá đặt.
  - *Trên MXPro:* Đặt Mua `LIMIT` cao hơn giá thị trường hoặc Bán `LIMIT` thấp hơn giá thị trường sẽ kích hoạt hộp thoại cảnh báo xác nhận.
- **3. Lệnh Dừng — `STOP`:**
  - *Cơ chế:* Lệnh điều kiện chờ tại **Giá dừng (`Stop Price`)**. Khi giá thị trường chạm mức giá dừng, lệnh được kích hoạt và chuyển thành lệnh **khớp theo giá thị trường**.
  - *Ràng buộc chiều giá trên MXPro:* **Mua `STOP`** bắt buộc `Giá dừng > Giá thị trường` (ví dụ > 100); **Bán `STOP`** bắt buộc `Giá dừng < Giá thị trường` (ví dụ < 100).
  - *Rủi ro:* **Không đảm bảo khớp đúng tại giá dừng** — khi giá biến động nhanh hoặc nhảy gáp, giá khớp thực tế vẫn chịu rủi ro trượt giá. *(Lưu ý trên MXPro: tùy cấu hình từng hợp đồng hoặc thời điểm, lệnh `STOP` có thể bị tạm ẩn hoặc khóa.)*
- **4. Lệnh Dừng – Giới hạn — `STOP-LIMIT`:**
  - *Cơ chế:* Kết hợp 2 mức giá: **Giá dừng (`Stop Price`)** để kích hoạt lệnh và **Giá giới hạn (`Limit Price`)** để xác định mức giá biên cho lệnh `LIMIT` sinh ra sau kích hoạt.
  - *Ràng buộc chiều giá trên MXPro:*
    - **Mua `STOP-LIMIT`:** `Giá giới hạn >= Giá dừng > Giá thị trường` (ví dụ: Giá dừng 103, Giá giới hạn 104).
    - **Bán `STOP-LIMIT`:** `Giá giới hạn <= Giá dừng < Giá thị trường` (ví dụ: Giá dừng 96, Giá giới hạn 95).
  - *Rủi ro trọng yếu:* **Không đảm bảo chắc chắn khớp lệnh để thoát vị thế.** Nếu thị trường nhảy gáp vượt qua cả giá dừng lẫn giá giới hạn, lệnh sau khi kích hoạt sẽ nằm ở trạng thái chờ khớp tại mức giá giới hạn mà không có đối ứng, khiến vị thế tiếp tục mở và chịu rủi ro lỗ sâu hơn. *(Tương tự lệnh `STOP`, loại lệnh này có thể bị tạm ẩn hoặc khóa theo cấu hình từng hợp đồng trên MXPro.)*

### 3. Lời thoại
> *"Ứng dụng **MXPro** hỗ trợ chính xác **4 loại lệnh**: `MARKET`, `LIMIT`, `STOP` và `STOP-LIMIT`. Để so sánh bản chất từng loại lệnh một cách trực quan, chúng ta cùng đặt giả định giá thị trường của **Hợp đồng X** đang ở mức **100**.*
>
> *Loại thứ nhất là **Lệnh Thị trường (`MARKET`)**. Cơ chế của lệnh này là ưu tiên khớp ngay lập tức theo mức giá tốt nhất hiện có, do đó trên MXPro người dùng không cần nhập giá. Ưu điểm là tốc độ thực thi nhanh, nhưng rủi ro đi kèm là **trượt giá (`Slippage`)**: khi thị trường biến động mạnh, giá khớp thực tế có thể lệch bất lợi so với mức 100 nhìn thấy lúc gửi lệnh.*
>
> *Loại thứ hai là **Lệnh Giới hạn (`LIMIT`)**. Lệnh này ưu tiên kiểm soát giá: mua ở mức giá đặt hoặc thấp hơn, bán ở mức giá đặt hoặc cao hơn. Ví dụ tại mốc 100, nhà đầu tư đặt **Mua `LIMIT` tại 97**. Nếu giá thị trường không giảm về 97 mà tăng thẳng lên 110, lệnh sẽ nằm chờ mà **không được khớp**.*
>
> *Loại thứ ba là **Lệnh Dừng (`STOP`)**. Đây là lệnh điều kiện chỉ kích hoạt khi giá thị trường chạm **Giá dừng (`Stop Price`)**, sau đó thực thi như một lệnh thị trường. Ví dụ đang giữ vị thế `Long` ở 100, nhà đầu tư đặt **Bán `STOP` tại 96** để cắt lỗ. Trên MXPro, hệ thống ràng buộc nghiêm ngặt chiều giá: **Mua `STOP` phải cao hơn giá thị trường**, còn **Bán `STOP` phải thấp hơn giá thị trường**. Cần lưu ý rằng do lệnh sau kích hoạt khớp theo giá thị trường nên khi giá giảm nhanh, lệnh Bán `STOP` tại 96 vẫn có thể khớp ở mức thấp hơn như 95.*
>
> *Loại thứ tư là **Lệnh Dừng – Giới hạn (`STOP-LIMIT`)**, gồm hai thông số là **Giá dừng** để kích hoạt và **Giá giới hạn** để khống chế mức giá khớp bất lợi nhất chấp nhận được. Tuy nhiên, đây là loại lệnh dễ gây hiểu nhầm về mức độ an toàn. Giả sử đang giữ `Long` ở 100 và đặt Bán `STOP-LIMIT` với Giá dừng **96**, Giá giới hạn **95**. Nếu thị trường xuất hiện biến động mạnh khiến giá **nhảy gáp trực tiếp từ 97 xuống 92**, lệnh kích hoạt tại 96 sẽ tạo ra lệnh Bán `LIMIT` tại 95, nhưng do giá thị trường lúc đó chỉ còn 92 nên **lệnh không thể khớp**. Hệ quả là vị thế `Long` vẫn giữ nguyên và tiếp tục chịu rủi ro giảm giá. Do đó cần ghi nhớ nguyên tắc: **`STOP-LIMIT` giúp kiểm soát mức giá khớp, nhưng không đảm bảo chắc chắn thoát được vị thế**."*

### 4. Ví dụ thực tế
Nhà đầu tư đang giữ **`Long 2` Hợp đồng X** tại giá **100** (giá thị trường hiện tại là 100) và muốn đặt lệnh cắt lỗ khi giá giảm về **95**:
- Nếu đặt nhầm **Bán `LIMIT` tại 95**: Do giá thị trường đang là 100 (cao hơn mức giá giới hạn 95), lệnh có nguy cơ **khớp bán ngay lập tức quanh mức 100** thay vì chờ giá giảm về 95 (MXPro sẽ bật cảnh báo đặt `LIMIT` bất lợi).
- Đúng nghiệp vụ phải sử dụng **Bán `STOP` tại 95** (ưu tiên khả năng thoát vị thế nhưng chấp nhận rủi ro trượt giá) hoặc **Bán `STOP-LIMIT`** (ví dụ Giá dừng 95, Giá giới hạn 94 — kiểm soát giá nhưng chịu rủi ro không khớp nếu giá nhảy gáp xuống 92).

### 5. Câu chuyển tiếp
*"Sau khi lệnh đã được tiếp nhận lên Sổ lệnh, trong thực tế người giao dịch thường cần điều chỉnh giá, hủy lệnh hoặc thiết lập sẵn Chốt lời / Cắt lỗ (`TP/SL`). Slide 6 sẽ trình bày các quy tắc sửa, hủy lệnh và gắn `TP/SL` trên MXPro."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Tại sao trên MXPro có những thời điểm hoặc mã hợp đồng không hiển thị tùy chọn lệnh `STOP` hay `STOP-LIMIT`?*
  - **Cách trả lời:** Trên MXPro, việc cho phép sử dụng lệnh `STOP` và `STOP-LIMIT` phụ thuộc vào cấu hình của từng mã hợp đồng và từng thời điểm giao dịch; hệ thống có thể tạm ẩn hoặc khóa hai loại lệnh này khi không được phép áp dụng.
- **Câu hỏi 2:** *Khi giá thị trường là 100, lệnh Mua `STOP-LIMIT` với Giá dừng 103 và Giá giới hạn 101 có hợp lệ trên MXPro không?*
  - **Cách trả lời:** Không hợp lệ. Theo quy tắc chiều giá trên MXPro, lệnh Mua `STOP-LIMIT` yêu cầu `Giá giới hạn >= Giá dừng > Giá thị trường` (với Giá dừng 103, Giá giới hạn phải từ 103 trở lên, ví dụ 104).

---

## SLIDE 6: Sửa lệnh, Hủy lệnh và Thiết lập Chốt lời / Cắt lỗ (TP/SL) trên MXPro

### 1. Mục tiêu
Giúp người nghe nắm vững điều kiện thực hiện **Sửa lệnh** và **Hủy lệnh**, các giới hạn vận hành đặc thù trên **tiểu khoản ACM** và đối với **lệnh con `TP/SL`**, cũng như nguyên tắc thiết lập cặp **Chốt lời / Cắt lỗ (`TP/SL`)** trên MXPro.

### 2. Kiến thức cần hiểu
- **Nguyên tắc chung về Sửa và Hủy lệnh *(Kiến thức chung & MXPro thực tế)*:**
  - Chỉ được phép can thiệp khi lệnh đang ở trạng thái **`Chờ khớp`** hoặc **`Khớp 1 phần`**.
  - **Không thể** sửa hoặc hủy các lệnh đã `Khớp hết`, `Đã huỷ`, `Từ chối`, hoặc đang ở trạng thái chuyển tiếp (`Chờ gửi`, `Đã gửi`, `Chờ hủy`, `Chờ sửa`).
  - MXPro hỗ trợ cả **hủy từng lệnh** và **hủy hàng loạt** các lệnh đang chờ theo bộ lọc hiện tại.
  - Khi yêu cầu sửa thất bại, hệ thống thông báo lỗi và **lệnh gốc vẫn giữ nguyên trạng thái hiện tại**.
- **Ba quy tắc đặc thù khi Sửa lệnh *(Quy tắc vận hành thực tế trên MXPro)*:**
  1. **Tiểu khoản `ACM`:** Không cho phép sửa lệnh đang ở trạng thái **`Khớp 1 phần`** (chỉ được hủy phần chưa khớp rồi đặt lệnh mới); một số lệnh `STOP` / `STOP-LIMIT` trên tiểu khoản `ACM` cũng bị khóa chức năng sửa theo quy định hệ thống.
  2. **Lệnh con `TP/SL`:** Chỉ cho phép **sửa mức giá**, trường **khối lượng bị khóa cố định** nhằm duy trì sự đồng bộ với lệnh gốc.
  3. **Bắt buộc có thay đổi thông số:** Nếu mở giao diện sửa nhưng không thay đổi giá hoặc khối lượng mà bấm xác nhận, ứng dụng sẽ báo lỗi yêu cầu điều chỉnh thông tin.
- **Nguyên tắc thiết lập Chốt lời / Cắt lỗ (`TP/SL`) trên MXPro:**
  - Chỉ hỗ trợ gắn cặp **`TP/SL` tại thời điểm tạo lệnh mở mới**; **chưa hỗ trợ** chức năng gắn trực tiếp `TP/SL` lên một vị thế đang mở sẵn.
  - Bắt buộc nhập đầy đủ cả 2 mức theo đúng chiều giá:
    - Với lệnh **Mua (`Buy`):** `Chốt lời (TP) > Giá lệnh > Cắt lỗ (SL)`.
    - Với lệnh **Bán (`Sell`):** `Chốt lời (TP) < Giá lệnh < Cắt lỗ (SL)`.
  - Trên Sổ lệnh, các lệnh con `TP/SL` được gom nhóm hiển thị ngay bên dưới lệnh gốc (trong chi tiết lệnh, lệnh Giới hạn tương ứng Chốt lời, lệnh Dừng tương ứng Cắt lỗ).
  - ***(Cần xác nhận phía hệ thống MXPro):*** Cơ chế hệ thống máy chủ tự động hủy lệnh con còn lại khi một trong hai lệnh `TP` hoặc `SL` đã khớp (cơ chế OCO phía máy chủ) hiện chưa xác minh được từ ứng dụng.

### 3. Lời thoại
> *"Trong quá trình quản lý Sổ lệnh, **Sửa lệnh** và **Hủy lệnh** là hai thao tác diễn ra thường xuyên. Về nguyên tắc chung, người giao dịch chỉ có thể sửa hoặc hủy lệnh khi lệnh đang ở trạng thái `Chờ khớp` hoặc `Khớp 1 phần`. Đối với lệnh đã `Khớp hết`, giao dịch đã hoàn tất trên sàn nên không thể sửa hay hủy.*
>
> *Khi vận hành thực tế trên **MXPro**, anh chị cần nắm chắc **3 quy tắc đặc thù về Sửa lệnh** để tránh vướng mắc trong quá trình thao tác:*
> - *Thứ nhất, đối với **tiểu khoản `ACM`**, lệnh đang ở trạng thái `Khớp 1 phần` không được phép sửa; người dùng chỉ có thể hủy phần khối lượng chưa khớp rồi đặt lệnh mới. Ngoài ra, một số lệnh `STOP` và `STOP-LIMIT` trên tiểu khoản `ACM` cũng bị khóa chức năng sửa theo quy định hệ thống.*
> - *Thứ hai, đối với các **lệnh con `TP/SL`**, ứng dụng chỉ cho phép điều chỉnh **mức giá**, còn **khối lượng bị khóa cố định** để bảo đảm khớp đồng bộ với lệnh gốc.*
> - *Thứ ba, khi thao tác sửa lệnh bắt buộc phải có sự thay đổi về giá hoặc khối lượng, nếu không hệ thống sẽ báo lỗi. Trong trường hợp yêu cầu sửa gửi đi bị thất bại, lệnh hiện hữu vẫn được giữ nguyên trạng thái trước đó.*
>
> *Về tính năng **Chốt lời / Cắt lỗ (`TP/SL`) trên MXPro**: ứng dụng chỉ cho phép kích hoạt cặp `TP/SL` ngay khi **tạo lệnh mở mới** và yêu cầu nhập đủ cả hai mức đúng chiều giá — chẳng hạn với lệnh Mua tại 100, mức Chốt lời phải lớn hơn 100 và mức Cắt lỗ phải nhỏ hơn 100. Các lệnh con sẽ hiển thị gom nhóm ngay dưới lệnh gốc trên Sổ lệnh. Lưu ý rằng MXPro hiện **chưa hỗ trợ gắn `TP/SL` trực tiếp lên vị thế đang mở sẵn**; với vị thế đã mở, người giao dịch cần tự đặt các lệnh `LIMIT` hoặc `STOP` độc lập trên màn hình Đặt lệnh."*

### 4. Ví dụ thực tế
- **Minh họa đặt lệnh kèm `TP/SL` trên Hợp đồng X:** Tài khoản đang `Flat`, giá thị trường là **100**. Nhà đầu tư đặt lệnh mở mới **Mua 2 hợp đồng @ 100** và bật tùy chọn **`TP/SL`** với `TP = 108`, `SL = 95` (thỏa mãn điều kiện `108 > 100 > 95`). Khi lệnh gốc khớp, tài khoản hình thành **`Long 2`**, đồng thời trên Sổ lệnh xuất hiện 2 lệnh con TP @ 108 và SL @ 95 ngay bên dưới. Khi muốn điều chỉnh mục tiêu chốt lời từ 108 lên **110**, người dùng bấm Sửa lệnh con TP, cập nhật mức giá lên `110` thành công, trong khi ô khối lượng bị khóa ở mức `2`.

### 5. Câu chuyển tiếp
*"Toàn bộ quy trình nghiệp vụ của Sổ lệnh đã được làm rõ. Ngay khi lệnh phát sinh khớp lệnh, trạng thái tài khoản sẽ được phản ánh sang khu vực thứ hai: **Vị thế mở**. Slide 7 sẽ hướng dẫn cách đọc hiểu chính xác các chỉ số cốt lõi trên màn hình Vị thế mở."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Tài khoản đang nắm giữ sẵn `Long 3` hợp đồng, có thể gắn thêm cặp `TP/SL` trực tiếp trên màn hình Vị thế mở của MXPro không?*
  - **Cách trả lời:** Không. MXPro hiện chỉ hỗ trợ gắn `TP/SL` khi tạo lệnh mới, chưa có chức năng gắn trực tiếp lên vị thế đang mở sẵn. Người dùng cần chuyển sang màn hình Đặt lệnh để đặt riêng lệnh `LIMIT` (chốt lời) hoặc lệnh `STOP` (cắt lỗ) phù hợp.
- **Câu hỏi 2:** *Khi đã gắn cả `TP` và `SL` cho một lệnh mở mới, nếu lệnh `TP` khớp thì lệnh `SL` còn lại có tự động hủy hay không?*
  - **Cách trả lời:** Quy tắc xử lý tự hủy lệnh còn lại (cơ chế OCO) giữa hai lệnh con `TP` và `SL` thuộc phạm vi xử lý phía máy chủ ***(cần xác nhận thêm từ hệ thống MXPro)***. Để bảo đảm an toàn vận hành, sau khi một trong hai lệnh khớp hoặc sau khi đóng vị thế, người dùng luôn cần kiểm tra lại **Sổ lệnh** nhằm bảo đảm không còn lệnh treo.

---

## SLIDE 7: Quản lý Vị thế mở — Trạng thái Long/Short/Flat và Các chỉ số cốt lõi

### 1. Mục tiêu
Giúp người nghe đọc hiểu chính xác màn hình **Vị thế mở (`Open Positions`)** trên MXPro, nhận diện trạng thái `Long/Short/Flat`, phân biệt **Tổng khối lượng vị thế** với **Khối lượng khả dụng để đóng (`Available Quantity`)**, và nắm vững công thức tính **Giá bình quân gia quyền (`Average Price`)**.

### 2. Kiến thức cần hiểu
- **Hiển thị trạng thái vị thế trên MXPro:**
  - **`Long` (Vị thế Mua):** Hiển thị màu xanh lá kèm ký hiệu **`M`** (ví dụ `M3` là `Long 3` hợp đồng).
  - **`Short` (Vị thế Bán):** Hiển thị màu đỏ kèm ký hiệu **`B`** (ví dụ `B2` là `Short 2` hợp đồng).
  - **`Flat`:** Không còn dòng vị thế mở của mã hợp đồng đó (vị thế ròng bằng `0`). *Lưu ý: `Flat` không đồng nghĩa với việc không còn lệnh chờ trên Sổ lệnh.*
- **Phân biệt Tổng khối lượng vị thế và Khối lượng khả dụng để đóng:**
  - *Tổng khối lượng vị thế:* Tổng số hợp đồng tài khoản đang thực tế nắm giữ.
  - *Khối lượng khả dụng để đóng:* Phần khối lượng **không bị phong tỏa bởi các lệnh chờ đối ứng** trên Sổ lệnh, tức là số hợp đồng có thể thực hiện đóng ngay lập tức.
  - *Quy tắc vận hành trên MXPro:* Nút **Đóng** trên dòng vị thế **chỉ hiển thị khi khối lượng khả dụng > 0**. Nếu toàn bộ vị thế đang bị giữ cho lệnh chờ đối ứng (khối lượng khả dụng = `0`), nút Đóng sẽ bị ẩn; người dùng cần sang Sổ lệnh hủy lệnh chờ trước để giải phóng khối lượng khả dụng.
- **Giá bình quân (`Average Price`) *(Kiến thức chung thị trường phái sinh)*:**
  - Là **giá vốn bình quân gia quyền theo khối lượng** của các lần khớp cùng chiều:
    $$\text{Giá bình quân} = \frac{\text{Tổng (Giá khớp} \times \text{Khối lượng khớp)}}{\text{Tổng khối lượng khớp}}$$
  - Khi các lần khớp có khối lượng khác nhau, giá bình quân **không phải** trung bình cộng giản đơn của các mức giá.
  - ***(Cần xác nhận phía hệ thống MXPro):*** Khi thực hiện đóng một phần vị thế, việc giá bình quân của phần khối lượng còn lại được giữ nguyên hay tính lại theo phương pháp hạch toán lô khớp (nhập trước – xuất trước) là quy tắc xử lý phía hệ thống máy chủ; ứng dụng MXPro hiển thị trực tiếp giá bình quân do máy chủ trả về.
- **Giá thị trường (`Market Price`):** Mức giá giao dịch hiện hành cập nhật liên tục làm cơ sở định giá Lãi/Lỗ chưa thực hiện.

### 3. Lời thoại
> *"Khi lệnh đã khớp, toàn bộ trạng thái nắm giữ thực tế của tài khoản được theo dõi tại màn hình **Vị thế mở**. Trên **MXPro**, hướng vị thế được nhận diện qua ký hiệu và màu sắc chuẩn hóa: màu xanh lá kèm chữ **`M`** thể hiện vị thế **`Long`** (ví dụ `M5` là `Long 5`), màu đỏ kèm chữ **`B`** thể hiện vị thế **`Short`** (ví dụ `B3` là `Short 3`). Khi tài khoản không còn dòng hiển thị của mã hợp đồng đó, trạng thái tương ứng là **`Flat`**.*
>
> *Trên màn hình Vị thế mở, có hai chỉ số khối lượng cần phân biệt rõ ràng là **Tổng khối lượng vị thế** và **Khối lượng khả dụng để đóng**.*
>
> *Hai chỉ số này sẽ chênh lệch nhau khi tài khoản đang có lệnh chờ đối ứng trên Sổ lệnh. Ví dụ, bạn đang nắm giữ **`Long 5` Hợp đồng X**, đồng thời đã đặt sẵn một lệnh **Bán `LIMIT` 2 hợp đồng** đang chờ khớp. Khi đó, tổng khối lượng vị thế vẫn là **5**, nhưng 2 hợp đồng đã bị giữ cho lệnh chờ bán nên **khối lượng khả dụng để đóng ngay chỉ còn 3**. Nếu lệnh chờ bán có khối lượng bằng đúng 5 hợp đồng, khối lượng khả dụng sẽ về **0** và **nút Đóng trên dòng vị thế sẽ tự động ẩn**. Để đóng ngay tại giá thị trường trong tình huống này, thao tác đúng là chuyển sang Sổ lệnh hủy lệnh chờ đó trước, khối lượng khả dụng sẽ phục hồi về 5 và nút Đóng sẽ hiển thị trở lại.*
>
> *Chỉ số quan trọng tiếp theo là **Giá bình quân (`Average Price`)**. Đây là giá bình quân gia quyền theo khối lượng khớp, không phải trung bình cộng đơn thuần. Ví dụ mua khớp 4 hợp đồng ở giá 100 và mua thêm 6 hợp đồng ở giá 110 thì giá bình quân là **106**, không phải 105, vì tỷ trọng khối lượng tại mức giá 110 lớn hơn. Lưu ý thêm rằng đối với trường hợp đóng một phần vị thế, quy tắc giữ nguyên hay tính lại giá bình quân cho phần còn lại thuộc hạch toán phía hệ thống máy chủ và hiện cần xác nhận thêm; ứng dụng MXPro sẽ hiển thị đúng giá bình quân do hệ thống trả về."*

### 4. Ví dụ thực tế
- **Minh họa Giá bình quân (`Average Price`) trên Hợp đồng X:**
  - Lần 1: Khớp Mua **4 hợp đồng** tại giá **100**.
  - Lần 2: Khớp Mua thêm **6 hợp đồng** tại giá **110**.
  - Tài khoản ghi nhận vị thế ròng **`Long 10` (`M10`)**, với Giá bình quân = $\frac{(4 \times 100) + (6 \times 110)}{4 + 6} = \frac{400 + 660}{10} = \mathbf{106}$.
- **Minh họa Khối lượng khả dụng:** Đang nắm giữ `M10`, đồng thời có lệnh Bán `LIMIT` 4 hợp đồng ở trạng thái `Chờ khớp` → Tổng khối lượng vị thế = `10`, Khối lượng khả dụng để đóng = `6`.

### 5. Câu chuyển tiếp
*"Sau khi nắm vững cách đọc các chỉ số trên vị thế mở, chúng ta sẽ phân tích 4 nghiệp vụ làm thay đổi khối lượng vị thế — Mở mới, Tăng vị thế, Giảm vị thế (Đóng một phần) và Đóng toàn bộ — ở Slide 8."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Tại sao tài khoản đang giữ `Long 5` nhưng nút Đóng không hiển thị trên màn hình Vị thế mở?*
  - **Cách trả lời:** Do **khối lượng khả dụng để đóng đang bằng 0**, thường vì toàn bộ 5 hợp đồng đang bị khóa bởi một lệnh Bán đang chờ khớp trên Sổ lệnh. Sau khi sang Sổ lệnh hủy lệnh chờ đó, khối lượng khả dụng sẽ trở lại 5 và nút Đóng sẽ hiển thị lại.
- **Câu hỏi 2:** *Khi thực hiện 2 lệnh mua khác nhau trên cùng mã Hợp đồng X (sáng mua 2, chiều mua 3), màn hình Vị thế mở hiển thị 2 dòng riêng hay gộp thành 1 dòng?*
  - **Cách trả lời:** Trên màn hình **Vị thế mở**, MXPro gộp thành **1 dòng vị thế ròng `Long 5` (`M5`)** kèm giá bình quân gia quyền. Để xem chi tiết phân tách theo từng ngày giao dịch, người dùng theo dõi tại mục **Chi tiết vị thế**.

---

## SLIDE 8: Nghiệp vụ Mở, Tăng, Giảm (Đóng một phần) và Đóng toàn bộ vị thế

### 1. Mục tiêu
Giúp người nghe nắm vững 4 trạng thái biến đổi của một vị thế (**Mở mới – Tăng vị thế – Giảm vị thế / Đóng một phần – Đóng toàn bộ**), phân biệt rõ bản chất giữa **đóng một phần (`Partial Close`)** với **đóng toàn bộ (`Full Close`)**, và nhận diện 4 rủi ro nghiệp vụ thường gặp khi thực hiện đóng vị thế.

### 2. Kiến thức cần hiểu
- **Vòng đời một vị thế *(Kiến thức chung thị trường phái sinh)*:** `Flat (0)` → `Đặt lệnh mở vị thế` → `Tiếp nhận & Chờ khớp` → `Khớp 1 phần / toàn bộ (Hình thành vị thế)` → `Theo dõi & Quản lý vị thế` → `Đóng vị thế & Xác nhận Flat + Không còn lệnh chờ`.
- **Bốn tác động nghiệp vụ làm thay đổi vị thế (khi phát sinh khớp lệnh):**
  1. **Mở vị thế (`Open`):** Chuyển từ trạng thái **`Flat (0)`** sang **`Long`** (khi khớp lệnh Mua) hoặc **`Short`** (khi khớp lệnh Bán).
  2. **Tăng vị thế:** Khớp thêm lệnh **cùng chiều** với vị thế hiện hữu → tổng khối lượng vị thế tăng lên, **`Average Price`** được cập nhật lại theo bình quân gia quyền.
  3. **Giảm vị thế / Đóng một phần (`Partial Close`):** Khớp lệnh **ngược chiều** với khối lượng nhỏ hơn vị thế đang nắm giữ → khối lượng vị thế mở giảm xuống; **phần khối lượng đã đóng ghi nhận `Realized P&L`**, còn **phần khối lượng giữ lại tiếp tục phát sinh `Unrealized P&L`** và chịu rủi ro biến động giá thị trường.
  4. **Đóng toàn bộ vị thế (`Full Close`):** Khớp lệnh **ngược chiều** đủ **100% khối lượng đang nắm giữ** → vị thế ròng về **`Flat (0)`**, toàn bộ kết quả tất toán chuyển sang **Vị thế đã đóng**.
- **Bốn tình huống nghiệp vụ cần kiểm soát khi đóng vị thế:**
  1. **Lệnh đóng mới khớp một phần:** Đang giữ `Long 5`, đặt lệnh Bán 5 nhưng thị trường mới khớp 3 → tài khoản **vẫn còn `Long 2`**, chưa hoàn tất đóng vị thế.
  2. **Đặt lệnh đối ứng vượt khối lượng vị thế:** Đang giữ `Long 2` nhưng tự chuyển sang màn hình Đặt lệnh gửi lệnh Bán 3. Tùy quy định tài khoản, phần vượt 1 hợp đồng có thể mở ngược thành **`Short 1`** hoặc bị từ chối ***(Cần xác nhận phía hệ thống MXPro)***. Biện pháp an toàn là sử dụng chức năng **Đóng vị thế** ngay trên màn hình Vị thế mở (nơi MXPro giới hạn khối lượng tối đa bằng khối lượng khả dụng).
  3. **Đóng vị thế không tự hủy lệnh chờ độc lập *(Quy tắc vận hành thực tế trên MXPro)*:** Các lệnh chờ độc lập khác trên Sổ lệnh vẫn duy trì trạng thái chờ khớp.
  4. **Đóng nhiều vị thế cùng lúc có mã thất bại:** Nếu một mã trong danh sách đang ngoài giờ giao dịch hoặc bị từ chối, vị thế của mã đó vẫn tiếp tục mở và mang nguyên rủi ro thị trường.

### 3. Lời thoại
> *"Trong suốt vòng đời từ lúc thiết lập đến khi tất toán, một vị thế biến đổi theo 4 nghiệp vụ cơ bản: **Mở mới, Tăng vị thế, Giảm vị thế (Đóng một phần) và Đóng toàn bộ**.*
>
> *Khi tài khoản đang **`Flat`** và khớp Mua 2 **Hợp đồng X** tại giá 100, đó là nghiệp vụ **Mở vị thế `Long 2`**. Nếu sau đó giá tăng lên 105 và bạn khớp mua thêm 3 hợp đồng cùng mã, tài khoản thực hiện **Tăng vị thế** lên **`Long 5`**, đồng thời **Giá bình quân (`Average Price`)** được cập nhật lên mức **103**.*
>
> *Tiếp theo, khi giá lên 110 và bạn chỉ đóng bớt 2 hợp đồng để chốt một phần lợi nhuận, giữ lại 3 hợp đồng tiếp tục theo dõi — đó là nghiệp vụ **Giảm vị thế** hay **Đóng một phần (`Partial Close`)**. Điểm cần lưu ý là sau khi đóng một phần, chỉ 2 hợp đồng đã đóng mới chốt sổ thành **`Realized P&L`**, còn **3 hợp đồng còn lại vẫn là vị thế mở và tiếp tục phát sinh `Unrealized P&L`** theo biến động giá. Chỉ khi đóng khớp đủ 100% khối lượng để vị thế ròng về **`Flat (0)`** mới hoàn tất nghiệp vụ **Đóng toàn bộ**.*
>
> *Trong thực tế thao tác đóng vị thế, cần đặc biệt kiểm soát hai rủi ro. Thứ nhất là **lệnh đóng chỉ khớp một phần** — ví dụ đang `Short 4`, đặt Mua `LIMIT` 4 nhưng mới khớp 1 thì tài khoản vẫn đang nắm giữ `Short 3`. Thứ hai là **đặt lệnh đối ứng vượt quá khối lượng vị thế** — ví dụ đang `Long 2` nhưng tự đặt Bán 3 trên màn hình Đặt lệnh; tùy quy định hệ thống mà phần dư 1 hợp đồng có thể bị từ chối hoặc mở ngược thành `Short 1` (quy tắc xử lý phần vượt này thuộc phía máy chủ và hiện cần xác nhận thêm). Do đó, khi cần thoát vị thế theo giá thị trường, ưu tiên sử dụng chức năng **Đóng vị thế** trực tiếp trên màn hình Vị thế mở của MXPro vì hệ thống sẽ khóa trần theo đúng khối lượng khả dụng."*

### 4. Ví dụ thực tế
- Tài khoản đang giữ **`Long 5` Hợp đồng X (`M5`)** tại `Average Price` = **100** (khối lượng khả dụng: 5).
- Khi giá thị trường lên **105**, nhà đầu tư thực hiện **Đóng một phần 2 hợp đồng** (khớp đủ @ 105):
  - **Vị thế mở** giảm từ `M5` xuống **`M3`** (tiếp tục phát sinh `Unrealized P&L`).
  - **Vị thế đã đóng** ghi nhận tất toán 2 hợp đồng với `Realized P&L` (trước phí) = $(105 - 100) \times 10 \times 2 = +100$.
- Sau đó đóng khớp đủ **3 hợp đồng** còn lại → Vị thế mở trở về **`Flat (0)`**.

### 5. Câu chuyển tiếp
*"Gắn liền trực tiếp với việc nắm giữ và đóng vị thế là cơ chế định giá lãi/lỗ và quản trị ký quỹ. Slide 9 sẽ làm rõ sự khác biệt giữa `Unrealized P&L` và `Realized P&L`, bản chất của `Margin` và 4 mức trạng thái rủi ro tài khoản trên MXPro."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Tại sao đã gửi lệnh đóng đủ 100% khối lượng đang nắm giữ nhưng trên màn hình Vị thế mở vẫn hiển thị vị thế?*
  - **Cách trả lời:** Thường xuất phát từ 1 trong 3 nguyên nhân: (1) Lệnh đóng là lệnh `LIMIT` hoặc `STOP` nên **chưa khớp**; (2) Lệnh đóng mới **khớp một phần**; hoặc (3) Lệnh đóng bị **từ chối** (ví dụ ngoài giờ giao dịch). Cần kiểm tra ngay trạng thái lệnh đóng tại **Sổ lệnh**.
- **Câu hỏi 2:** *Thao tác đóng một phần vị thế trên MXPro được thực hiện như thế nào?*
  - **Cách trả lời:** Trên tiểu khoản **`MXV` / `ACM`**, người dùng bấm **Đóng tất cả** trên màn hình Vị thế mở, sau đó điều chỉnh giảm số lượng muốn đóng trên hộp thoại xác nhận (từ `1` đến tối đa bằng khối lượng khả dụng) rồi xác nhận & nhập PIN. Trên tiểu khoản **`Futures`**, thao tác đóng một phần được thực hiện trực tiếp trên từng dòng vị thế (vì nút Đóng tất cả trên `Futures` luôn đóng toàn bộ các vị thế được chọn).

---

## SLIDE 9: Lãi/Lỗ (Unrealized P&L & Realized P&L) và Ký quỹ (Margin)

### 1. Mục tiêu
Giúp người nghe phân biệt chính xác **Lãi/Lỗ chưa thực hiện (`Unrealized P&L`)** và **Lãi/Lỗ đã thực hiện (`Realized P&L`)**, hiểu đúng bản chất **Ký quỹ (`Margin`)** và **Đòn bẩy (`Leverage`)** — đặc biệt là nguyên tắc *Ký quỹ không phải mức lỗ tối đa* — cùng ý nghĩa của **4 mức trạng thái rủi ro tài khoản** trong mục Tài sản trên MXPro.

### 2. Kiến thức cần hiểu
- **Lãi/Lỗ chưa thực hiện / tạm tính (`Unrealized P&L` / `OTE`) *(Kiến thức chung thị trường phái sinh)*:**
  - Là khoản lãi hoặc lỗ ước tính của vị thế **đang mở**, biến động liên tục theo **`Market Price`** — chưa phải khoản tiền đã tất toán.
  - *Công thức minh họa giản lược (trước phí, thuế):*
    - Vị thế **`Long`:** $\text{Unrealized P\&L} \approx (\text{Giá thị trường} - \text{Giá bình quân}) \times \text{Hệ số quy đổi} \times \text{Số hợp đồng}$
    - Vị thế **`Short`:** $\text{Unrealized P\&L} \approx (\text{Giá bình quân} - \text{Giá thị trường}) \times \text{Hệ số quy đổi} \times \text{Số hợp đồng}$
  - *Hiển thị trên MXPro:* Tại màn hình **Vị thế mở**, **Chi tiết vị thế**, thanh tiêu đề màn hình Đặt lệnh và mục **Tài sản**.
- **Lãi/Lỗ đã thực hiện (`Realized P&L`):**
  - Là khoản lãi hoặc lỗ **đã được chốt sổ** sau khi đóng một phần hoặc toàn bộ vị thế (giá trị thực nhận cuối cùng còn phụ thuộc phí giao dịch, thuế và các khoản điều chỉnh theo quy định).
  - *Hiển thị trên MXPro:* Tại màn hình **Vị thế đã đóng** và mục **Tài sản**.
- **Ký quỹ (`Margin`), Đòn bẩy (`Leverage`) và Gọi ký quỹ (`Margin Call`):**
  - **`Margin` (Ký quỹ):** Khoản tiền bảo đảm nghĩa vụ hợp đồng để mở và duy trì vị thế phái sinh.
  - **`Leverage` (Đòn bẩy):** Do yêu cầu ký quỹ chỉ chiếm tỷ lệ nhỏ trên tổng giá trị danh nghĩa của hợp đồng, một biến động giá nhỏ có thể khuếch đại thành khoản lãi hoặc lỗ lớn so với vốn ký quỹ.
  - **Nguyên tắc rủi ro bắt buộc:** **Ký quỹ KHÔNG PHẢI là mức lỗ tối đa.** Khi giá thị trường diễn biến bất lợi mạnh, khoản lỗ có thể làm cạn kiệt hoặc vượt quá mức ký quỹ ban đầu và dẫn đến **`Margin Call`** (yêu cầu bổ sung ký quỹ).
- **Quản trị ký quỹ thực tế trên MXPro:**
  - Mục **Tài sản** hiển thị các chỉ số: *Ký quỹ yêu cầu*, *Ký quỹ khả dụng*, *Tỷ lệ ký quỹ*, *Số tiền cần bổ sung* và **4 mức trạng thái rủi ro tài khoản**:
    1. **`An toàn`:** Số dư ký quỹ đáp ứng tốt yêu cầu cho các vị thế đang mở.
    2. **`Cảnh báo`:** Tỷ lệ ký quỹ tiến gần ngưỡng rủi ro do thị trường đi ngược chiều; cần theo dõi sát, cân nhắc nộp bổ sung ký quỹ hoặc chủ động giảm khối lượng vị thế.
    3. **`Hủy lệnh`:** Tài khoản chạm ngưỡng cảnh báo cao liên quan đến việc hủy các lệnh chờ nhằm giảm áp lực ký quỹ.
    4. **`Thanh lý`:** Tài khoản chạm ngưỡng xử lý rủi ro cao nhất theo quy định *(lưu ý: ứng dụng MXPro chỉ hiển thị thông tin trạng thái từ hệ thống máy chủ, không thực hiện tự động thanh lý trên thiết bị di động)*.
  - MXPro **không cung cấp chức năng tự điều chỉnh mức đòn bẩy (`Leverage`)**; mức ký quỹ áp dụng theo quy định của từng mã hợp đồng và loại tài khoản.
- **Các yếu tố rủi ro khác ngoài chiều biến động giá *(Kiến thức chung)*:** Trượt giá (`Slippage`), thanh khoản thấp, lệnh dừng không khớp đúng giá kỳ vọng, yêu cầu ký quỹ tăng đột ngột, rủi ro cận ngày đáo hạn hợp đồng, sai sót nhập khối lượng/kỳ hạn và gián đoạn đường truyền.

### 3. Lời thoại
> *"Trong quá trình duy trì vị thế mở, hai nhóm chỉ số trọng yếu cần theo dõi liên tục là **Lãi/Lỗ (`P&L`)** và **Ký quỹ (`Margin`)**.*
>
> *Trước hết về **Lãi/Lỗ**, cần phân biệt rõ hai khái niệm. **`Unrealized P&L`** — hay Lãi/Lỗ tạm tính — là kết quả định giá ước tính của các vị thế đang mở theo giá thị trường tại từng thời điểm. Con số này thay đổi liên tục theo thị trường và chưa phải lợi nhuận hay thua lỗ đã chốt sổ. Chỉ khi người giao dịch thực hiện đóng một phần hoặc toàn bộ vị thế, phần chênh lệch giá mới được ghi nhận thành **`Realized P&L`** (Lãi/Lỗ đã thực hiện, xét trước phí và thuế) và hiển thị tại mục **Vị thế đã đóng**.*
>
> *Thứ hai là **Ký quỹ (`Margin`) và Đòn bẩy (`Leverage`)**. Một nhận thức sai lệch phổ biến là xem số tiền ký quỹ như mức lỗ tối đa của vị thế. Thực tế, ký quỹ chỉ là khoản bảo đảm nghĩa vụ hợp đồng cho một giá trị danh nghĩa lớn hơn nhiều lần. Giả sử giá trị 1 hợp đồng là 200 triệu đồng nhưng mức ký quỹ yêu cầu là 20 triệu đồng (tương ứng 10%). Khi giá hợp đồng tăng 5% (+10 triệu), tỷ suất lợi nhuận trên vốn ký quỹ đạt +50%; nhưng khi giá giảm 12% (-24 triệu), khoản lỗ đã **vượt quá toàn bộ số tiền ký quỹ ban đầu** và làm phát sinh yêu cầu bổ sung ký quỹ (`Margin Call`). Vì vậy, cần tuyệt đối ghi nhớ: **Ký quỹ không phải là mức lỗ tối đa**.*
>
> *Trên ứng dụng **MXPro**, toàn bộ chỉ số ký quỹ gồm Ký quỹ yêu cầu, Ký quỹ khả dụng, Tỷ lệ ký quỹ và Số tiền cần bổ sung được hệ thống tính sẵn trong mục **Tài sản**, đi kèm **4 mức trạng thái rủi ro**: **`An toàn` → `Cảnh báo` → `Hủy lệnh` → `Thanh lý`**. Lưu ý rằng MXPro không có chức năng cho người dùng tự chỉnh mức đòn bẩy; mọi mức ký quỹ được áp dụng theo quy định của từng mã hợp đồng và tiểu khoản."*

### 4. Ví dụ thực tế
- **Minh họa `Unrealized P&L` và `Realized P&L` trên Hợp đồng X** (1 điểm giá = 10 đơn vị tiền, bỏ qua phí):
  - Mở **`Long 2` hợp đồng** tại giá **100**.
  - Lúc 10h00, giá thị trường tăng lên **103** → `Unrealized P&L` = $(103 - 100) \times 10 \times 2 = \mathbf{+60}$ *(chưa thực hiện)*.
  - Lúc 10h05, giá giảm về **98** → `Unrealized P&L` = $(98 - 100) \times 10 \times 2 = \mathbf{-40}$.
  - Lúc 10h10, giá hồi phục về **102**, đóng toàn bộ 2 hợp đồng và khớp tại **102** → Vị thế về **`Flat`**, `Realized P&L` (trước phí) = $(102 - 100) \times 10 \times 2 = \mathbf{+40}$.
- **Minh họa đối với vị thế `Short`:** Mở **`Short 2` hợp đồng** tại **100**: nếu giá giảm về **96**, `Unrealized P&L` = $(100 - 96) \times 10 \times 2 = \mathbf{+80}$; nếu giá tăng lên **103**, `Unrealized P&L` = $(100 - 103) \times 10 \times 2 = \mathbf{-60}$.

### 5. Câu chuyển tiếp
*"Sau khi đã nắm rõ từng thành phần độc lập từ Sổ lệnh, Khớp lệnh, Vị thế, Giá bình quân đến Lãi/Lỗ và Ký quỹ, Slide 10 sẽ kết nối toàn bộ các yếu tố này qua một kịch bản giao dịch 7 bước xuyên suốt từ trạng thái `Flat` cho đến khi tất toán hoàn toàn."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Khi màn hình hiển thị `Unrealized P&L` là +100, nếu giữ vị thế đến ngày hôm sau mới đóng thì tài khoản có chắc chắn ghi nhận +100 không?*
  - **Cách trả lời:** Không. Giá trị +100 chỉ là lãi tạm tính theo `Market Price` tại thời điểm quan sát; khi giá thị trường biến động sang ngày hôm sau, khoản lãi tạm tính này có thể thu hẹp, mất đi hoặc chuyển thành lỗ.
- **Câu hỏi 2:** *Người dùng có thể tự thay đổi tỷ lệ đòn bẩy trên ứng dụng MXPro không?*
  - **Cách trả lời:** Không. MXPro không hỗ trợ tự điều chỉnh mức đòn bẩy; yêu cầu ký quỹ được thiết lập theo quy định của từng mã hợp đồng và loại tài khoản.

---

## SLIDE 10: Mối quan hệ Orders – Fills – Positions qua kịch bản giao dịch 7 bước

### 1. Mục tiêu
Giúp người nghe nắm vững cơ chế liên kết **Orders → Fills → Positions** thông qua một kịch bản giao dịch trọn vẹn từ trạng thái `Flat` đến khi đóng sạch về `Flat`, giải thích được lý do Sổ lệnh và Vị thế hiển thị trạng thái khác nhau ở từng thời điểm, và nắm đúng trình tự xử lý lệnh chờ trước khi tất toán vị thế.

### 2. Kiến thức cần hiểu
- **Nguyên lý cốt lõi *(Kiến thức chung thị trường phái sinh)*:** Vị thế (`Position`) **không** phát sinh trực tiếp từ Lệnh (`Order`), mà chỉ hình thành và biến đổi từ các sự kiện **Khớp lệnh (`Fills`)**.
- **Bảng diễn biến kịch bản 7 bước trên Hợp đồng X:**

| Bước | Hành động nghiệp vụ | Trạng thái trên Sổ lệnh (`Orders`) | Khớp / Chờ | Vị thế mở (`Position`) | Giá bình quân (`Average Price`) |
|---|---|---|---|---|---|
| **1** | Trạng thái ban đầu | Chưa có lệnh | 0 / 0 | **`Flat (0)`** | — |
| **2** | Đặt Lệnh #1: Mua `LIMIT` 10 | #1: **`Chờ khớp`** | 0 / 10 | **`Flat (0)`** | — |
| **3** | #1 khớp đợt 1: 4 @ 100 | #1: **`Khớp 1 phần`** | 4 / 6 | **`Long 4`** | **100.00** |
| **4** | #1 khớp đợt 2: 3 @ 102 | #1: **`Khớp 1 phần`** | 7 / 3 | **`Long 7`** | **100.86** |
| **5** | Hủy 3 hợp đồng còn lại của #1 | #1: **`Đã huỷ`** *(đã khớp 7/10)* | 7 / 0 | **`Long 7`** *(không đổi)* | **100.86** |
| **6** | Đặt Lệnh #2: Bán 5 → khớp 2 @ 105 | #2: **`Khớp 1 phần`** | #2: 2 / 3 | **`Long 5`** *(+ 3 chờ bán)* | **100.86** *(xem lưu ý)* |
| **7** | Hủy 3 chờ của #2 → Đóng tiếp 5 @ 104 (#3) | #2: **`Đã huỷ`**; #3: **`Khớp hết`** | #3: 5 / 0 | **`Flat (0)`** | — |

- **Đối chiếu quy tắc vận hành thực tế trên MXPro:**
  - *Bước 3 & 4:* Khi một lệnh phát sinh nhiều `Fill`, Sổ lệnh MXPro cộng dồn khối lượng khớp và tính giá khớp bình quân gia quyền: $\frac{(4 \times 100) + (3 \times 102)}{7} = \frac{706}{7} \approx \mathbf{100.86}$.
  - *Bước 5:* Hủy lệnh đang `Khớp 1 phần` chỉ hủy 3 hợp đồng chưa khớp; vị thế **`Long 7` vẫn giữ nguyên**.
  - *Bước 6:* 3 hợp đồng đang chờ bán của Lệnh #2 sẽ **phong tỏa 3 đơn vị khối lượng khả dụng để đóng** trên màn hình Vị thế mở (khiến khối lượng khả dụng giảm còn `2` trên tổng `Long 5`).
  - *Bước 7:* Bắt buộc **hủy 3 hợp đồng đang chờ của #2 trước** để giải phóng khối lượng khả dụng về đủ `5`, sau đó mới đóng đúng `5` hợp đồng còn lại. Nếu không hủy #2 mà đặt thêm lệnh Bán `5`, tổng khối lượng bán sẽ là $3 + 5 = 8$ (vượt quá `Long 5` đang nắm giữ).
  - ***(Cần xác nhận phía hệ thống MXPro):*** Tại Bước 6 sau khi đóng một phần 2 hợp đồng, việc hệ thống máy chủ giữ nguyên `Average Price` của 5 hợp đồng còn lại ở mức `100.86` hay tính lại theo lô khớp cụ thể hiện chưa xác minh được từ ứng dụng.

### 3. Lời thoại
> *"Để hệ thống hóa mối quan hệ giữa **Orders**, **Fills** và **Positions**, chúng ta sẽ đi lần lượt qua **kịch bản 7 bước trên Hợp đồng X**.*
>
> *Tại **Bước 1**, tài khoản ở trạng thái **`Flat`** — không có lệnh chờ và không có vị thế mở.*
> *Tại **Bước 2**, nhà đầu tư đặt **Lệnh #1: Mua `LIMIT` 10 hợp đồng**. Sổ lệnh ghi nhận trạng thái `Chờ khớp`, tuy nhiên Vị thế mở **vẫn bằng 0 (`Flat`)** do chưa phát sinh sự kiện khớp lệnh.*
> *Tại **Bước 3**, thị trường khớp đợt thứ nhất **4 hợp đồng tại giá 100**. Lệnh #1 chuyển sang `Khớp 1 phần` (đã khớp 4, còn chờ 6), và Vị thế mở lập tức ghi nhận **`Long 4`** với `Average Price` là **100.00**.*
> *Tại **Bước 4**, lệnh khớp tiếp **3 hợp đồng tại giá 102**. Tổng khối lượng khớp của #1 tăng lên 7, còn chờ 3; Vị thế mở cập nhật thành **`Long 7`** với `Average Price` bình quân gia quyền là **100.86**.*
>
> *Sang **Bước 5** — đây là điểm nghiệp vụ dễ gây nhầm lẫn nhất. Nhà đầu tư bấm **Hủy Lệnh #1** để hủy 3 hợp đồng chưa khớp. Sổ lệnh chuyển #1 sang trạng thái **`Đã huỷ`**, nhưng đối chiếu sang Vị thế mở, **`Long 7` vẫn giữ nguyên toàn bộ** vì thao tác hủy chỉ tác động lên phần khối lượng chưa khớp.*
>
> *Tại **Bước 6**, giá tăng lên 105, nhà đầu tư đặt **Lệnh #2: Bán 5 hợp đồng** nhằm giảm vị thế, nhưng thị trường mới **khớp 2 hợp đồng tại 105**, còn **3 hợp đồng tiếp tục nằm chờ bán**. Vị thế giảm từ `Long 7` xuống **`Long 5`**, đồng thời 2 hợp đồng vừa đóng ghi nhận `Realized P&L`. Tuy nhiên, 3 hợp đồng chờ bán của #2 đang khóa 3 đơn vị khối lượng khả dụng trên Vị thế mở.*
>
> *Do đó tại **Bước 7**, khi muốn tất toán toàn bộ 5 hợp đồng còn lại về `Flat`, trình tự bắt buộc là: **hủy 3 hợp đồng đang chờ của Lệnh #2 trước** để giải phóng khối lượng khả dụng lên đủ 5, rồi mới thực hiện **đóng đúng 5 hợp đồng** (khớp đủ tại 104). Nếu bỏ qua bước hủy #2 mà tự đặt thêm lệnh Bán 5, tổng khối lượng bán sẽ lên tới 8 hợp đồng, vượt quá vị thế `Long 5` đang nắm giữ. Sau khi hoàn tất Bước 7, tài khoản đạt trạng thái **`Flat (0)`**, Sổ lệnh không còn lệnh chờ và mục Vị thế đã đóng ghi nhận đủ tổng 7 hợp đồng đã tất toán."*

### 4. Ví dụ thực tế
Bảng diễn biến 7 bước trên **Hợp đồng X** là ví dụ tổng hợp xuyên suốt toàn bộ mối quan hệ `Orders – Fills – Positions`. Khi trình bày, người thuyết trình nên nhấn mạnh đối chiếu trực tiếp tại **Bước 5** (`Đã huỷ` trên Sổ lệnh nhưng vẫn giữ `Long 7` trên Vị thế mở) và **Bước 6–7** (giải phóng khối lượng khả dụng bằng cách hủy 3 hợp đồng chờ bán trước khi đóng 5).

### 5. Câu chuyển tiếp
*"Sau khi đã nắm vững cơ chế vận hành đồng bộ giữa Sổ lệnh và Vị thế, Slide 11 sẽ đối chiếu trực tiếp sang giao diện và các quy tắc thao tác thực tế trên ứng dụng **MXPro**, bao gồm sự khác biệt giữa tiểu khoản `MXV/ACM` và `Futures`."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Tại Bước 6 sau khi đóng bớt 2 hợp đồng ở giá 105, giá bình quân của 5 hợp đồng còn lại có chắc chắn giữ nguyên ở mức 100.86 không?*
  - **Cách trả lời:** Trong bảng minh họa theo nguyên tắc bình quân, giá bình quân tạm giữ ở 100.86. Tuy nhiên, việc hệ thống máy chủ MXPro giữ nguyên giá bình quân hay tính lại theo từng lô khớp (nhập trước – xuất trước) là quy tắc hạch toán phía máy chủ ***(cần xác nhận thêm từ hệ thống MXPro)***. Trên ứng dụng, màn hình Vị thế mở hiển thị trực tiếp giá bình quân do máy chủ trả về.
- **Câu hỏi 2:** *Tại sao ở Bước 7 không thể thực hiện đóng ngay 5 hợp đồng trên màn hình Vị thế mở khi chưa hủy Lệnh #2?*
  - **Cách trả lời:** Vì 3 hợp đồng đang chờ bán của Lệnh #2 đã phong tỏa 3 đơn vị vị thế, làm giảm **khối lượng khả dụng để đóng** xuống còn 2 thay vì 5. Việc hủy Lệnh #2 trước sẽ giải phóng khối lượng khả dụng lên đủ 5 để đóng toàn bộ trong một thao tác.

---

## SLIDE 11: Vận hành thực tế trên MXPro — Cấu trúc màn hình và Khác biệt theo tiểu khoản

### 1. Mục tiêu
Giúp người nghe nắm rõ **cấu trúc 2 khu vực chức năng trên MXPro** (Đặt lệnh và 4 mục Quản lý), hiểu rõ cơ chế bảo vệ của **chức năng Đóng vị thế riêng**, phân biệt **3 điểm khác nhau giữa tiểu khoản `MXV/ACM` và `Futures`**, đồng thời xác định chính xác phạm vi các tính năng MXPro **có hỗ trợ** và **chưa hỗ trợ**.

### 2. Kiến thức cần hiểu
*(Quy tắc vận hành thực tế trên MXPro)*
- **Cấu trúc 2 khu vực chính trên MXPro:**
  1. **Khu vực Đặt lệnh (Giao dịch):** Xem giá thị trường, chọn tiểu khoản (`MXV`, `ACM` hoặc `Futures`), chọn mã hợp đồng và gửi lệnh mới. Thanh tiêu đề hiển thị nhanh vị thế ròng và `Unrealized P&L` của mã đang xem *(chỉ mang tính chất theo dõi, không có nút đóng tại đây)*. Riêng tiểu khoản **`Futures`** có thêm biểu đồ và **sổ giá theo độ sâu thị trường (`DOM`)** cho phép chạm trực tiếp vào mức giá để điền nhanh vào ô giá đặt lệnh.
  2. **Khu vực Quản lý (4 mục chức năng, chuyển đổi tiểu khoản tại thanh trên cùng):**
     - **`Sổ lệnh`:** Quản lý toàn bộ lệnh đã đặt và lệnh con `TP/SL` gom nhóm ngay dưới lệnh gốc; hỗ trợ lọc theo trạng thái, loại lệnh, chiều, mã hợp đồng, ngày; xem chi tiết từng lần khớp (`Fill`); thực hiện **Sửa lệnh**, **Hủy 1 lệnh**, **Hủy hàng loạt**.
     - **`Vị thế mở`:** Theo dõi các hợp đồng đang nắm giữ, `Average Price`, `Market Price`, `Unrealized P&L` và tổng vốn ký quỹ yêu cầu; thực hiện **Đóng 1 vị thế**, **Đóng một phần**, **Đóng tất cả**.
     - **`Chi tiết vị thế`:** Phân tách các vị thế mở theo **từng ngày giao dịch** (phân biệt phần mở trong ngày và các ngày trước đó). **Chỉ xem, không có nút đóng.**
     - **`Vị thế đã đóng`:** Tra cứu lịch sử các vị thế đã tất toán gồm giá mở, giá đóng, ngày mở/đóng và **`Realized P&L`**. **Chỉ xem.**
- **So sánh chức năng Đóng vị thế riêng với việc tự đặt lệnh đối ứng tại màn hình Đặt lệnh:**
  - *Dùng nút Đóng trên màn hình Vị thế mở:* Hệ thống **tự động xác định đúng chiều đối ứng**, thực thi bằng lệnh **Thị trường (`MARKET`)**, **khóa khối lượng tối đa bằng khối lượng khả dụng** (loại bỏ nguy cơ đặt nhầm chiều hoặc đặt vượt khối lượng), nhưng **không tự động hủy** các lệnh chờ độc lập trên Sổ lệnh.
  - *Tự đặt lệnh đối ứng tại màn hình Đặt lệnh:* Cho phép lựa chọn các loại lệnh `LIMIT`, `STOP`, `STOP-LIMIT` theo mức giá mong muốn, nhưng người dùng phải tự chọn đúng chiều đối ứng và chịu rủi ro nhập vượt khối lượng vị thế đang nắm giữ.
- **Ba điểm khác biệt thực tế giữa tiểu khoản `MXV / ACM` và tiểu khoản `Futures`:**
  1. *Giao diện Vị thế mở:* `MXV/ACM` sử dụng bảng tiêu chuẩn kèm thẻ tổng vốn, tổng lãi/lỗ VND và tỷ lệ %; `Futures` sử dụng bảng vị thế mở chuyên biệt cho thị trường `Futures`.
  2. *Cách tính và hiển thị `Unrealized P&L`:* `MXV/ACM` tính trực tiếp theo chênh lệch giữa giá thị trường và giá bình quân (quy đổi VND và trừ phí dự kiến); `Futures` lấy trực tiếp giá trị từ hệ thống và cập nhật theo giá thị trường trên giao diện `Futures` (đơn vị quy đổi USD/tỷ giá).
  3. *Thao tác đóng một phần vị thế:* `MXV/ACM` bấm **Đóng tất cả** rồi chỉnh giảm số lượng muốn đóng trong hộp thoại xác nhận hàng loạt; `Futures` thực hiện thao tác đóng trực tiếp **trên từng dòng vị thế** *(nút Đóng tất cả trên `Futures` luôn đóng toàn bộ các vị thế được chọn)*.
- **Phạm vi tính năng MXPro KHÔNG hỗ trợ (trong phạm vi đã khảo sát):**
  - Không có lệnh **`Trailing Stop` / `Trailing Limit`**.
  - Không có loại lệnh **`OCO` độc lập** (tự liên kết 2 lệnh bất kỳ hủy lẫn nhau).
  - Không có nút **gắn `TP/SL` trực tiếp lên vị thế đang mở sẵn** (chỉ gắn được khi tạo lệnh mới).
  - Không có nút **Đảo chiều nhanh (`Reverse Position`)**.
  - Không có nút **tự điều chỉnh Đòn bẩy (`Leverage`)**.
  - **Không tự động hủy các lệnh chờ độc lập** khi người dùng thực hiện Đóng vị thế.

### 3. Lời thoại
> *"Khi chuyển sang thao tác thực tế trên ứng dụng **MXPro**, toàn bộ nghiệp vụ được tổ chức trong 2 khu vực: **Đặt lệnh** và **Quản lý**.*
>
> *Trong khu vực **Quản lý**, người dùng cần phân biệt rõ chức năng của 4 mục: **Sổ lệnh** dùng để theo dõi, sửa, hủy lệnh và kiểm tra lịch sử từng lần khớp; **Vị thế mở** là nơi theo dõi vị thế ròng và thực hiện các thao tác đóng vị thế; **Chi tiết vị thế** dùng để đối chiếu các vị thế mở phân tách theo từng ngày giao dịch — lưu ý mục này chỉ để xem, không có nút đóng; và **Vị thế đã đóng** lưu trữ lịch sử tất toán cùng `Realized P&L`.*
>
> *Một cơ chế hỗ trợ kiểm soát rủi ro thao tác rất hiệu quả trên MXPro là **chức năng Đóng vị thế riêng** tại màn hình Vị thế mở. So với việc tự chuyển sang màn hình Đặt lệnh gửi lệnh đối ứng, nút Đóng giúp hệ thống **tự chọn đúng chiều ngược lại** và **khóa trần khối lượng đúng bằng khối lượng khả dụng**, qua đó hạn chế rủi ro đặt nhầm chiều hoặc đặt vượt khối lượng. Tuy nhiên, nút Đóng mặc định sử dụng lệnh **`MARKET`** để thoát nhanh; nếu người giao dịch muốn chờ đóng tại một mức giá cụ thể bằng lệnh `LIMIT`, cần chuyển sang màn hình Đặt lệnh để tự nhập lệnh đối ứng.*
>
> *Bên cạnh đó, cần lưu ý **3 khác biệt giữa tiểu khoản `MXV/ACM` và tiểu khoản `Futures`**: khác nhau về giao diện bảng vị thế, cách hiển thị `Unrealized P&L` (VND so với USD/tỷ giá), và đặc biệt là thao tác **đóng một phần** — trên `MXV/ACM` thực hiện bằng cách bấm **Đóng tất cả** rồi điều chỉnh giảm số lượng, trong khi trên `Futures` phải thao tác đóng trực tiếp trên **từng dòng vị thế** vì nút Đóng tất cả trên `Futures` luôn đóng toàn bộ.*
>
> *Cuối cùng, nhằm đảm bảo kỳ vọng chính xác khi sử dụng, cần nắm rõ các công cụ hiện **MXPro chưa hỗ trợ**: không có `Trailing Stop`, không có loại lệnh `OCO` độc lập, không có nút gắn `TP/SL` trực tiếp vào vị thế đang mở sẵn, không có nút đảo chiều nhanh, không tự chỉnh đòn bẩy, và thao tác đóng vị thế không tự động hủy các lệnh chờ độc lập."*

### 4. Ví dụ thực tế
- **So sánh thao tác đóng một phần trên `MXV/ACM` và `Futures`:** Tài khoản đang giữ **`Long 5` (`M5`) Hợp đồng X** (khối lượng khả dụng: 5), cần đóng bớt **2 hợp đồng**:
  - Trên **tiểu khoản `MXV/ACM`**: Bấm **Đóng tất cả** → trong hộp thoại đóng hàng loạt sửa khối lượng từ `5` xuống `2` → Xác nhận & nhập PIN → Vị thế còn `M3`.
  - Trên **tiểu khoản `Futures`**: Không sử dụng nút Đóng tất cả (vì sẽ đóng đủ 5), mà chọn thao tác đóng trực tiếp trên **dòng vị thế Hợp đồng X** để đóng 2 hợp đồng.

### 5. Câu chuyển tiếp
*"Trên nền tảng nắm rõ cấu trúc màn hình và giới hạn tính năng của MXPro, Slide 12 sẽ tổng kết lại 5 nguyên tắc cốt lõi và quy trình 3 bước xác nhận tất toán an toàn trước khi kết thúc phiên giao dịch."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Mục "Vị thế mở" và "Chi tiết vị thế" trên MXPro khác nhau ở điểm nào? Tại sao không có nút đóng trong "Chi tiết vị thế"?*
  - **Cách trả lời:** **Vị thế mở** hiển thị vị thế ròng gộp theo từng mã hợp đồng và tích hợp chức năng đóng vị thế. **Chi tiết vị thế** phân tách các vị thế mở theo **từng ngày giao dịch** nhằm phục vụ mục đích đối chiếu thời điểm mở vị thế (trong ngày và các ngày trước), được thiết kế **chỉ để xem** nên không có nút đóng.
- **Câu hỏi 2:** *Nếu muốn đóng vị thế `Long 3` tại mức giá Giới hạn 108, có sử dụng nút Đóng trên màn hình Vị thế mở được không?*
  - **Cách trả lời:** Không. Nút Đóng trên màn hình Vị thế mở của MXPro thực thi bằng lệnh **Thị trường (`MARKET`)**. Để chờ đóng tại mức giá 108, người dùng cần chuyển sang màn hình **Đặt lệnh** và tự đặt lệnh **Bán `LIMIT` 3 @ 108**, đồng thời kiểm tra chính xác chiều Bán và khối lượng 3.

---

## SLIDE 12: Tổng kết — 5 Nguyên tắc cốt lõi và Quy trình 3 bước xác nhận tất toán

### 1. Mục tiêu
Hệ thống hóa 5 nguyên tắc nghiệp vụ cốt lõi của toàn bộ chuyên đề và chuẩn hóa **quy trình kiểm tra 3 bước** nhằm xác nhận chắc chắn 100% tài khoản đã tất toán hoàn toàn rủi ro trước khi rời ứng dụng MXPro.

### 2. Kiến thức cần hiểu
- **5 Nguyên tắc nghiệp vụ cốt lõi:**
  1. **Đặt lệnh (`Order`) ≠ Có vị thế (`Position`):** Chỉ khi phát sinh **Khớp lệnh (`Fill`)** thì vị thế mới hình thành hoặc thay đổi.
  2. **Hủy lệnh (`Cancel`) ≠ Đóng vị thế (`Close`):** Hủy lệnh chỉ loại bỏ *phần khối lượng chưa khớp*; *phần đã khớp* vẫn duy trì trong Vị thế mở.
  3. **`Buy` ≠ luôn mở `Long`; `Sell` ≠ luôn mở `Short`:** Đóng `Long` dùng `Sell`; đóng `Short` dùng `Buy`.
  4. **`Flat` ≠ Hết rủi ro:** Vị thế ròng bằng `0` nhưng tài khoản vẫn có thể còn lệnh chờ độc lập hoặc lệnh điều kiện `TP/SL` đang treo trên Sổ lệnh.
  5. **`Margin` ≠ Mức lỗ tối đa** và **`STOP-LIMIT` ≠ Đảm bảo chắc chắn khớp** khi thị trường nhảy gáp.
- **Quy trình 3 bước xác nhận tất toán hoàn toàn trên MXPro:**
  1. **Kiểm tra `Vị thế mở`:** Xác nhận không còn dòng vị thế mở nào của mã hợp đồng đó (vị thế ròng = `0`).
  2. **Kiểm tra `Sổ lệnh`:** Xác nhận không còn lệnh nào ở trạng thái `Chờ khớp`, `Khớp 1 phần`, `Chờ gửi`, `Đã gửi`, hoặc `Lệnh treo` (bao gồm các lệnh con `TP/SL`).
  3. **Kiểm tra `Vị thế đã đóng`:** Xác nhận hệ thống đã ghi nhận đầy đủ khối lượng tất toán và khoản `Realized P&L` tương ứng.

### 3. Lời thoại
> *"Để kết thúc phần trình bày về **Sổ lệnh và Quản lý Vị thế trên MXPro**, chúng ta cùng đúc kết lại **5 nguyên tắc nghiệp vụ cốt lõi** và **quy trình 3 bước xác nhận tất toán**.*
>
> *Năm nguyên tắc cần ghi nhớ xuyên suốt trong mọi phiên giao dịch:*
> *Thứ nhất: **Đặt lệnh không đồng nghĩa với có vị thế** — chỉ khi có khớp lệnh mới phát sinh hoặc thay đổi vị thế.*
> *Thứ hai: **Hủy lệnh không phải là đóng vị thế** — thao tác hủy chỉ tác động lên phần khối lượng chưa khớp.*
> *Thứ ba: **Không đồng nhất `Buy/Sell` với `Long/Short`** — luôn xác định vị thế hiện hữu trước khi chọn chiều lệnh.*
> *Thứ tư: **`Flat` không đồng nghĩa với hết rủi ro** — luôn phải kiểm tra các lệnh chờ và lệnh `TP/SL` còn treo trên Sổ lệnh.*
> *Và thứ năm: **Ký quỹ không phải mức lỗ tối đa**, đồng thời **lệnh `STOP-LIMIT` không đảm bảo chắc chắn thoát được vị thế** khi thị trường nhảy gáp.*
>
> *Cuối cùng, trước khi kết thúc phiên giao dịch hoặc rời khỏi ứng dụng MXPro, hãy luôn thực hiện đủ **quy trình kiểm tra 3 bước**: (1) kiểm tra **Vị thế mở** đã về 0; (2) kiểm tra **Sổ lệnh** không còn lệnh chờ hay lệnh treo `TP/SL`; và (3) đối chiếu **Vị thế đã đóng** đã ghi nhận đủ khối lượng tất toán. Khi cả 3 điều kiện này đều khớp nhau, tài khoản mới được xác nhận đã đóng hoàn toàn rủi ro.*
>
> *Cảm ơn anh chị đã theo dõi. Sau đây là phần thảo luận và hỏi đáp về các nội dung nghiệp vụ và thao tác trên MXPro."*

### 4. Ví dụ thực tế
Sau khi hoàn tất Bước 7 trên **Hợp đồng X** (đã hủy 3 hợp đồng chờ bán và đóng khớp đủ 5 hợp đồng cuối), nhà đầu tư thực hiện quy trình kiểm tra 3 bước trên MXPro: (1) **Vị thế mở** không còn dòng Hợp đồng X → Đạt; (2) **Sổ lệnh** không còn lệnh chờ hoặc lệnh `TP/SL` treo của Hợp đồng X → Đạt; (3) **Vị thế đã đóng** ghi nhận đủ tổng 7 hợp đồng đã tất toán → Xác nhận tài khoản đã tất toán hoàn toàn.

### 5. Câu chuyển tiếp
*"Mời anh chị đặt câu hỏi về bất kỳ khái niệm nghiệp vụ, loại lệnh hay tình huống thao tác thực tế nào trên nền tảng MXPro để chúng ta cùng trao đổi và làm rõ."*

### 6. Câu hỏi thường gặp
- **Câu hỏi 1:** *Đối với người mới sử dụng MXPro, thói quen vận hành nào giúp hạn chế tối đa sai sót thao tác?*
  - **Cách trả lời:** Luôn kiểm tra chính xác **tiểu khoản và mã hợp đồng** trước khi gửi lệnh; ưu tiên sử dụng **chức năng Đóng vị thế trên màn hình Vị thế mở** khi cần thoát vị thế theo giá thị trường thay vì tự nhập lệnh đối ứng; và duy trì **quy trình kiểm tra 3 bước** sau mỗi lần tất toán.
- **Câu hỏi 2:** *Có thể tham khảo thêm tài liệu chi tiết về trạng thái lệnh và bài tập tình huống ở đâu?*
  - **Cách trả lời:** Có thể tra cứu đầy đủ trong bộ giáo trình tại `docs/trading-education/` — đặc biệt là Chương `06` (16 tình huống thực tế có bảng trước–sau), Chương `07` (bảng 11 trạng thái lệnh và từ điển thuật ngữ) và Chương `09` (bộ câu hỏi ôn tập và bảng tóm tắt nghiệp vụ).

---
---

# PHỤ LỤC 1: TỔNG HỢP THUẬT NGỮ CỐT LÕI

| Thuật ngữ | Nghĩa tiếng Việt | Bản chất dễ hiểu & Ghi chú trên MXPro |
|---|---|---|
| **Order** | Lệnh giao dịch | Yêu cầu mua/bán gửi lên hệ thống; nằm ở **Sổ lệnh**; chưa tạo vị thế nếu chưa khớp. |
| **Fill / Execution** | Khớp lệnh | Sự kiện giao dịch được thực hiện thực tế; một lệnh có thể có 0, 1 hoặc nhiều lần khớp. |
| **Position** | Vị thế | Trạng thái hợp đồng thực tế đang nắm giữ sau khi khớp; nằm ở **Vị thế mở**. |
| **Buy / Sell** | Mua / Bán | **Hành động** bấm đặt lệnh (không đồng nhất tuyệt đối với Long/Short). |
| **Long** | Vị thế Mua | Trạng thái nắm giữ chiều mua (lãi khi giá tăng); trên MXPro hiện màu xanh chữ **`M`**. |
| **Short** | Vị thế Bán | Trạng thái nắm giữ chiều bán (lãi khi giá giảm); trên MXPro hiện màu đỏ chữ **`B`**. |
| **Flat** | Không có vị thế | Khối lượng vị thế ròng bằng `0` (nhưng vẫn phải kiểm tra Sổ lệnh xem còn lệnh chờ không). |
| **MARKET** | Lệnh Thị trường | Khớp ngay theo giá tốt nhất hiện có; ưu tiên tốc độ, chịu rủi ro **trượt giá**. |
| **LIMIT** | Lệnh Giới hạn | Chỉ khớp tại mức giá chọn hoặc tốt hơn; kiểm soát giá, chịu rủi ro **không khớp**. |
| **STOP** | Lệnh Dừng | Ngủ chờ tại giá dừng, chạm ngưỡng thì kích hoạt khớp theo thị trường (vẫn trượt giá). |
| **STOP-LIMIT** | Lệnh Dừng – Giới hạn | Chạm giá dừng sẽ sinh lệnh Giới hạn; **không đảm bảo khớp** khi thị trường nhảy gáp. |
| **Partial Fill** | Khớp một phần | Lệnh mới khớp một phần khối lượng, phần dư vẫn chờ; phần đã khớp **lập tức vào Vị thế**. |
| **Partial Close** | Đóng một phần | Đóng bớt một phần vị thế; phần đóng chốt Realized P&L, phần còn lại vẫn chịu rủi ro. |
| **Available Qty** | Khối lượng khả dụng để đóng | Số hợp đồng thực tế bấm đóng ngay được (không bị khóa bởi lệnh chờ đối ứng). |
| **Average Price** | Giá bình quân | Giá vốn trung bình gia quyền của các lần khớp tạo nên vị thế. |
| **Unrealized P&L / OTE** | Lãi/Lỗ tạm tính | Lãi/lỗ ước tính trên giấy của vị thế đang mở, nhảy liên tục theo giá thị trường. |
| **Realized P&L** | Lãi/Lỗ đã thực hiện | Lãi/lỗ đã chốt sổ sau khi đóng một phần hoặc toàn bộ vị thế (trước phí, thuế). |
| **Margin** | Ký quỹ | Tiền đặt cọc bảo đảm nghĩa vụ hợp đồng phái sinh (**không phải** mức lỗ tối đa). |
| **Leverage** | Đòn bẩy | Dùng vốn ký quỹ nhỏ kiểm soát hợp đồng giá trị lớn; MXPro **không cho tự chỉnh đòn bẩy**. |
| **Margin Call** | Gọi ký quỹ | Yêu cầu nộp thêm tiền bảo đảm khi tài khoản giảm xuống dưới ngưỡng an toàn. |
| **Slippage** | Trượt giá | Chênh lệch giữa mức giá mong đợi lúc đặt lệnh và mức giá khớp thực tế. |
| **Tick Size** | Bước giá | Mức thay đổi giá nhỏ nhất hợp lệ của một mã hợp đồng. |
| **TP / SL** | Chốt lời / Cắt lỗ | Cặp lệnh mục tiêu lợi nhuận và giới hạn lỗ; trên MXPro chỉ gắn được **lúc tạo lệnh mới**. |
| **DAY / GTC / GTD / IOC / FOK** | Hiệu lực lệnh (TIF) | Thời hạn/điều kiện hiệu lực của lệnh (Trong ngày / Đến khi hủy / Đến ngày / Khớp ngay hủy dư / Khớp hết hoặc hủy). |
| **DOM** | Sổ giá độ sâu thị trường | Bảng các mức giá đang chờ mua và chờ bán (hiển thị trên giao diện tiểu khoản Futures của MXPro). |

---

# PHỤ LỤC 2: 10 CÂU HỎI THƯỜNG GẶP TRONG SEMINAR & CÂU TRẢ LỜI MẪU

### Câu 1: Sổ lệnh (Orders) và Vị thế (Positions) khác nhau chỗ nào dễ nhớ nhất?
- **Trả lời:** **Sổ lệnh** lưu toàn bộ *yêu cầu mua/bán* bạn gửi đi (có thể đang chờ, đã hủy hoặc bị từ chối), còn **Vị thế** là *số hợp đồng thực tế bạn đang nắm giữ* sau khi lệnh đã khớp. Bạn hủy được lệnh chưa khớp trên Sổ lệnh, nhưng không "hủy" được vị thế — chỉ có thể **đóng vị thế** bằng giao dịch ngược chiều.

### Câu 2: Lệnh của tôi mới khớp một phần thì vị thế đã thay đổi ngay chưa?
- **Trả lời:** **Có, thay đổi ngay lập tức.** Khớp bao nhiêu hợp đồng thì Vị thế mở cập nhật ngay bấy nhiêu và bắt đầu chạy Lãi/Lỗ tạm tính, không cần chờ lệnh khớp hết 100%.

### Câu 3: Hủy lệnh có làm mất vị thế đang có không?
- **Trả lời:** **Không bao giờ.** Hủy lệnh chỉ xóa bỏ *phần chưa khớp* đang nằm chờ trên sàn. Ví dụ đặt Mua 10, đã khớp 4 rồi bấm Hủy thì 6 hợp đồng chưa khớp bị hủy, nhưng **Long 4 đã khớp vẫn giữ nguyên** trên màn hình Vị thế mở.

### Câu 4: Tại sao tôi thấy nút Đóng trên màn hình Vị thế mở bị ẩn dù tôi vẫn đang giữ hợp đồng?
- **Trả lời:** Vì **khối lượng khả dụng để đóng đang bằng 0** — nguyên nhân phổ biến là toàn bộ vị thế của bạn đang bị khóa bởi một lệnh chờ đối ứng trên Sổ lệnh (ví dụ đang Long 5 và có sẵn lệnh Bán Giới hạn 5 đang chờ). Chỉ cần sang **Sổ lệnh** hủy lệnh chờ đó, khối lượng khả dụng tăng lên 5 là nút Đóng hiện lại ngay.

### Câu 5: Vì sao tôi đã đóng sạch vị thế về Flat (0) nhưng hôm sau mở app lại thấy tự nhiên có vị thế mới?
- **Trả lời:** Do **Sổ lệnh và Vị thế là hai sổ độc lập**, và thao tác đóng vị thế trên MXPro **không tự động hủy** các lệnh chờ độc lập khác. Nếu trước đó bạn có đặt một lệnh Giới hạn hoặc lệnh Dừng còn treo trên Sổ lệnh mà quên hủy, khi thị trường chạm mức giá đó sau này, lệnh sẽ khớp và mở lại vị thế mới ngoài ý muốn.

### Câu 6: Đặt lệnh STOP-LIMIT để cắt lỗ có đảm bảo 100% thoát được vị thế không?
- **Trả lời:** **Không đảm bảo.** Khi thị trường ra tin mạnh và **nhảy gáp** xuyên qua cả giá dừng lẫn giá giới hạn, lệnh STOP-LIMIT sẽ kích hoạt thành lệnh Giới hạn nhưng không có người mua/bán ở mức giá đó → lệnh nằm chờ không khớp được và vị thế của bạn vẫn còn mở, tiếp tục chịu lỗ sâu hơn.

### Câu 7: Tôi đang giữ vị thế mở, làm sao gắn thêm Chốt lời / Cắt lỗ (TP/SL) hoặc Trailing Stop trên MXPro?
- **Trả lời:** Trong phạm vi hoạt động thực tế của MXPro hiện tại: ứng dụng **chỉ hỗ trợ gắn cặp TP/SL ngay khi tạo lệnh mới**, **chưa có** nút gắn TP/SL trực tiếp lên vị thế đang mở sẵn và **không có** lệnh Trailing Stop hay OCO độc lập. Với vị thế đang mở sẵn, bạn có thể sang màn hình Đặt lệnh để đặt riêng lệnh Giới hạn (chốt lời) hoặc lệnh Dừng (cắt lỗ) theo nhu cầu.

### Câu 8: Tại sao trên tiểu khoản ACM tôi không sửa được lệnh đang Khớp 1 phần, và vì sao lệnh con TP/SL không cho sửa khối lượng?
- **Trả lời:** Đây là hai **quy tắc đặc thù trên MXPro**: (1) Trên tiểu khoản **ACM**, hệ thống không cho phép sửa lệnh đang ở trạng thái `Khớp 1 phần` (bạn chỉ có thể hủy phần dư rồi đặt mới); (2) Với **lệnh con TP/SL**, MXPro khóa cứng ô khối lượng để giữ đồng bộ với lệnh gốc, nên bạn chỉ sửa được mức giá.

### Câu 9: Mạng yếu làm Sổ lệnh báo lệnh đóng đã Khớp hết nhưng Vị thế mở vẫn hiện vị thế cũ, tôi có nên bấm Đóng lại cho chắc không?
- **Trả lời:** **Tuyệt đối không bấm đóng lặp lại!** Do Sổ lệnh và Vị thế mở đồng bộ theo hai nhịp khác nhau nên khi mạng chập chờn có thể lệch nhau 1–2 giây. Hãy **kéo màn hình xuống để làm mới** và kiểm chứng lại; nếu bấm đóng lặp lại bạn có nguy cơ tạo lệnh trùng rất rủi ro.

### Câu 10: Làm sao biết chắc chắn 100% mình đã đóng hết vị thế và không còn rủi ro nào trước khi tắt ứng dụng?
- **Trả lời:** Luôn kiểm tra đủ **Checklist 3 bước**: (1) **Vị thế mở** không còn dòng hợp đồng đó (về 0); (2) **Sổ lệnh** không còn lệnh nào ở trạng thái `Chờ khớp`, `Khớp 1 phần`, `Chờ gửi`, `Đã gửi` hay `Lệnh treo` (kể cả TP/SL); và (3) **Vị thế đã đóng** đã ghi nhận đúng khối lượng vừa tất toán.

---

> ### Ghi chú nhanh cho người thuyết trình: 3 điểm nghiệp vụ phía máy chủ CẦN XÁC NHẬN THÊM
> Trong trường hợp người nghe hỏi rất sâu về quy tắc xử lý nội bộ phía hệ thống máy chủ (ngoài phạm vi quan sát được trên ứng dụng MXPro), bạn hãy trả lời minh bạch là **cần xác nhận thêm từ hệ thống máy chủ / bộ phận vận hành MXPro** cho 3 điểm sau:
> 1. **Giá bình quân sau khi đóng một phần vị thế:** Hệ thống máy chủ giữ nguyên giá bình quân cũ hay tính lại theo lô khớp (nhập trước – xuất trước / FIFO)? *(Ứng dụng hiển thị trực tiếp giá bình quân hệ thống trả về.)*
> 2. **Tự đặt lệnh ngược chiều vượt khối lượng vị thế trên màn hình Đặt lệnh:** Phần vượt quá sẽ bị từ chối hay tự động mở ngược sang vị thế đối ứng?
> 3. **Cơ chế tự hủy lẫn nhau (OCO) giữa 2 lệnh con TP và SL** sau khi tạo từ tùy chọn TP/SL khi đặt lệnh mới: Xử lý tự hủy lệnh còn lại phía máy chủ hoạt động theo cơ chế cụ thể nào?
