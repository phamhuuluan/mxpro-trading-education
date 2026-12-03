# 02. HIỂU VỀ SỔ LỆNH (ORDERS)

> Chương này giúp bạn hiểu rõ Sổ lệnh là gì, một lệnh đi qua những bước nào từ lúc bạn bấm nút đến khi khớp, 4 loại lệnh MXPro hỗ trợ hoạt động ra sao (kèm ví dụ giá cụ thể), cách sửa/hủy lệnh và ý nghĩa thực tế của từng trạng thái lệnh trên MXPro.

---

## 1. Sổ lệnh là gì và một lệnh gồm những thông tin nào?

### 1. Hiểu đơn giản
**Sổ lệnh (Orders)** là nơi ghi chép toàn bộ các yêu cầu mua/bán bạn đã gửi đi — giống như mục "Đơn hàng của tôi" trên ứng dụng mua sắm. Nhìn vào Sổ lệnh, bạn biết ngay lệnh nào đang chờ khớp, lệnh nào đã khớp một phần, lệnh nào khớp hết, lệnh nào đã hủy hoặc bị từ chối.

### 2. Một lệnh gồm hai nhóm thông tin rõ rệt

| Nhóm thông tin | Người dùng tự chọn / nhập khi đặt | Hệ thống / Sàn trả về để theo dõi |
|---|---|---|
| Nội dung cụ thể | - Tiểu khoản giao dịch<br/>- Mã hợp đồng<br/>- Chiều **Mua (Buy)** hoặc **Bán (Sell)**<br/>- Loại lệnh (`MARKET`, `LIMIT`, `STOP`, `STOP-LIMIT`)<br/>- Khối lượng đặt<br/>- Mức giá đặt / Giá dừng (tùy loại lệnh)<br/>- Hiệu lực lệnh (Trong ngày, Đến khi hủy, Đến ngày...)<br/>- Tùy chọn gắn **Chốt lời / Cắt lỗ (TP/SL)** đi kèm<br/>- Mã PIN xác nhận | - Mã lệnh duy nhất để tra cứu<br/>- **Trạng thái lệnh** hiện tại<br/>- **Khối lượng đã khớp** và **Giá khớp bình quân**<br/>- Thời gian giao dịch<br/>- Lý do từ chối (nếu lệnh bị từ chối)<br/>- Lịch sử từng lần khớp chi tiết (khối lượng, giá, phí, thuế)<br/>- Danh sách lệnh con TP/SL gắn kèm (nếu có) |

---

## 2. Quy trình đặt lệnh từ lúc bấm nút đến khi khớp

```mermaid
flowchart TD
    B1["1. Chọn tiểu khoản & mã hợp đồng"] --> B2["2. Chọn chiều Mua/Bán, loại lệnh,<br/>nhập khối lượng, giá, hiệu lực & TP/SL (nếu muốn)"]
    B2 --> B3["3. Ứng dụng kiểm tra hợp lệ trước khi gửi<br/>(đủ trường, đúng bước giá, đúng chiều giá Stop & TP/SL)"]
    B3 -- "Chưa hợp lệ" --> L1["Báo lỗi ngay trên màn hình, chưa gửi lệnh"]
    B3 -- "Hợp lệ" --> B4["4. Cảnh báo nếu có lệnh TP/SL đang treo<br/>hoặc đặt giá Limit bất lợi so với thị trường"]
    B4 --> B5["5. Xác nhận thông tin & nhập mã PIN"]
    B5 --> B6["6. Hệ thống tiếp nhận hoặc từ chối"]
    B6 -- "Bị từ chối" --> L2["Trạng thái: Từ chối<br/>(Không tạo vị thế)"]
    B6 -- "Tiếp nhận" --> B7["7. Lệnh vào trạng thái Chờ khớp"]
    B7 --> B8["8. Thị trường có đối ứng → Khớp 1 phần hoặc Khớp hết<br/>→ Cập nhật Sổ lệnh & Vị thế mở"]
```

### Trên MXPro, hệ thống kiểm tra gì trước khi cho bạn gửi lệnh?
1. **Kiểm tra dữ liệu bắt buộc:** Khối lượng phải lớn hơn 0; lệnh Dừng phải có giá kích hoạt; lệnh Dừng – Giới hạn phải có cả giá kích hoạt lẫn giá giới hạn; nếu bật TP/SL thì phải nhập đủ cả hai mức Chốt lời và Cắt lỗ.
2. **Kiểm tra bước giá:** Mức giá bạn nhập phải chia hết cho bước giá quy định của hợp đồng đó.
3. **Kiểm tra hợp lý về giá:**
   - Nếu đặt **Lệnh Giới hạn (Limit)** mà đặt Mua *cao hơn* giá thị trường hoặc Bán *thấp hơn* giá thị trường, MXPro sẽ hiện hộp thoại cảnh báo để bạn kiểm tra lại (tránh bấm nhầm).
   - Với lệnh **Dừng (Stop)** và **Dừng – Giới hạn (Stop-Limit)**, MXPro bắt buộc đúng chiều so với giá thị trường hiện tại (xem chi tiết ở mục 3).
   - Nếu bật **TP/SL**, lệnh Mua bắt buộc `Chốt lời > Giá lệnh > Cắt lỗ`; lệnh Bán bắt buộc `Chốt lời < Giá lệnh < Cắt lỗ`.
4. **Cảnh báo TP/SL đang treo:** Nếu trên cùng hợp đồng đã có sẵn lệnh TP/SL đang chờ, MXPro sẽ hiện thông báo nhắc trước khi xác nhận.
5. **Xác nhận & PIN:** Ở bước xác nhận cuối cùng bạn vẫn có thể chỉnh lại số lượng, sau đó xác thực bằng mã PIN giao dịch (hoặc dùng PIN đã lưu trong phiên). Nếu nhập sai PIN, hệ thống sẽ xóa PIN phiên và yêu cầu nhập lại.

---

## 3. Bốn loại lệnh MXPro hỗ trợ (kèm ví dụ giá cụ thể)

**(MXPro thực tế):** Ứng dụng MXPro hỗ trợ đúng **4 loại lệnh**: **MARKET**, **LIMIT**, **STOP** và **STOP-LIMIT**. *(Giả sử trong mọi ví dụ dưới đây, giá thị trường hiện tại của hợp đồng X đang là **100**.)*

### 3.1. Lệnh Thị trường — MARKET
- **Hiểu đơn giản:** "Tôi muốn mua/bán **ngay lập tức**, giá nào tốt nhất trên thị trường lúc này cũng khớp."
- **Ví dụ thực tế:** Giá đang ở 100. Bạn đặt **Mua MARKET 2 hợp đồng**. Hệ thống lập tức khớp với người đang chào bán thấp nhất (có thể là 100, hoặc 100.5 nếu giá vừa nhích lên).
- **Ưu điểm & Rủi ro:** Ưu tiên **tốc độ khớp ngay**, nhưng chịu **rủi ro trượt giá** (giá khớp thực tế có thể xấu hơn giá bạn nhìn thấy lúc bấm nút khi thị trường biến động mạnh).
- **Trên MXPro:** Bạn không cần nhập giá.

### 3.2. Lệnh Giới hạn — LIMIT
- **Hiểu đơn giản:** "Tôi chỉ chịu mua ở giá **tối đa bằng mức tôi chọn** (hoặc rẻ hơn), hoặc chỉ chịu bán ở giá **tối thiểu bằng mức tôi chọn** (hoặc đắt hơn)."
- **Ví dụ thực tế:** Giá đang ở 100. Bạn nghĩ giá sẽ giảm về 97 nên đặt **Mua LIMIT 2 hợp đồng ở giá 97**.
  - Lệnh nằm ở trạng thái **Chờ khớp**.
  - Nếu giá giảm chạm 97 và có người bán → lệnh khớp ở giá 97 (hoặc tốt hơn).
  - Nếu giá chỉ xuống 98 rồi tăng vọt lên 110 → lệnh nằm chờ mãi **không khớp**.
- **Ưu điểm & Rủi ro:** Kiểm soát được **mức giá khớp**, nhưng chịu **rủi ro không khớp được lệnh**.
- **Trên MXPro:** Nếu bạn lỡ đặt Mua Limit ở 105 (cao hơn giá thị trường 100) hoặc Bán Limit ở 95 (thấp hơn 100), MXPro sẽ bật cảnh báo xác nhận.

### 3.3. Lệnh Dừng — STOP
- **Hiểu đơn giản:** Lệnh "ngủ chờ" tại một mức **giá kích hoạt (giá dừng)**. Chỉ khi giá thị trường chạy chạm tới mức kích hoạt này, lệnh mới "thức dậy" và được gửi đi để khớp theo giá thị trường.
- **Quy tắc đặt giá trên MXPro:**
  - **Mua STOP:** Giá kích hoạt phải **cao hơn** giá thị trường (ví dụ giá đang 100 → đặt Mua STOP ở 103). Thường dùng để cắt lỗ cho vị thế Short hoặc mua đuổi khi giá vượt cản.
  - **Bán STOP:** Giá kích hoạt phải **thấp hơn** giá thị trường (ví dụ giá đang 100 → đặt Bán STOP ở 96). Thường dùng để cắt lỗ cho vị thế Long.
- **Ví dụ thực tế:** Bạn đang Long ở 100, đặt **Bán STOP tại 96** để cắt lỗ. Khi giá giảm chạm 96, lệnh kích hoạt và khớp theo giá thị trường lúc đó (có thể là 96, hoặc 95 nếu giá đang rơi nhanh).
- **Rủi ro:** **Không đảm bảo khớp đúng giá dừng** — khi thị trường biến động mạnh hoặc nhảy gáp, giá khớp thực tế có thể trượt xa mức 96.
- **Lưu ý đặc thù MXPro:** Tùy cấu hình từng thời điểm hoặc hợp đồng, hệ thống có thể tạm ẩn hoặc khóa lệnh STOP nếu không được phép sử dụng.

### 3.4. Lệnh Dừng – Giới hạn — STOP-LIMIT
- **Hiểu đơn giản:** Là phiên bản "cẩn thận hơn về giá" của lệnh STOP. Bạn phải nhập **2 mức giá**:
  1. **Giá dừng (Stop Price):** Mức giá để *kích hoạt* lệnh.
  2. **Giá giới hạn (Limit Price):** Mức giá giới hạn cho lệnh Limit sinh ra sau khi đã kích hoạt.
- **Quy tắc đặt giá trên MXPro:**
  - **Mua STOP-LIMIT:** `Giá giới hạn >= Giá dừng > Giá thị trường` (ví dụ giá đang 100 → Giá dừng 103, Giá giới hạn 104).
  - **Bán STOP-LIMIT:** `Giá giới hạn <= Giá dừng < Giá thị trường` (ví dụ giá đang 100 → Giá dừng 96, Giá giới hạn 95).
- **Ví dụ thực tế (Cảnh báo cực kỳ quan trọng):** Bạn đang Long ở 100, đặt Bán STOP-LIMIT với Giá dừng = 96, Giá giới hạn = 95.
  - Nếu giá rơi từ từ 97 → 96 → 95.5: Lệnh kích hoạt ở 96 và khớp được ở 95.5 (nằm trong mức ≥ 95).
  - **Trường hợp nguy hiểm:** Thị trường ra tin xấu, giá nhảy gáp thẳng từ 97 xuống **92**! Lệnh kích hoạt ở 96 thành lệnh Bán Limit ở 95, nhưng lúc này ngoài thị trường chỉ có người mua ở 92 → **lệnh không khớp được**, vị thế Long của bạn **vẫn còn mở và tiếp tục lỗ sâu hơn!**
- **Điều cần ghi nhớ:** **Lệnh STOP-LIMIT KHÔNG đảm bảo chắc chắn sẽ thoát được vị thế.** Tương tự lệnh STOP, loại lệnh này có thể bị hệ thống tạm ẩn/khóa theo cấu hình từng hợp đồng.

### 3.5. Hiệu lực lệnh (Time In Force) trên MXPro
Ngoài loại lệnh, bạn chọn thời gian lệnh có hiệu lực (danh sách lựa chọn được hệ thống cấp theo từng hợp đồng và loại lệnh):
- **Trong ngày (DAY):** Hết phiên giao dịch trong ngày mà chưa khớp thì tự hết hạn.
- **Đến khi hủy (GTC):** Giữ lệnh liên tục cho đến khi khớp hết hoặc bạn tự hủy.
- **Đến ngày (GTD):** Có hiệu lực đến ngày hết hạn do bạn chọn.
- **Khớp ngay, hủy phần dư (IOC):** Khớp ngay được bao nhiêu thì khớp, phần còn lại hủy lập tức.
- **Khớp toàn bộ hoặc hủy (FOK):** Hoặc khớp đủ 100% ngay lập tức, hoặc hủy toàn bộ (không chấp nhận khớp một phần).

---

## 4. Tiếp nhận lệnh, Khớp một phần và Khớp toàn bộ

- **Lệnh được tiếp nhận (`Chờ khớp`):** Hệ thống và sở giao dịch xác nhận lệnh hợp lệ và đưa lên hàng đợi. **Vị thế lúc này chưa hề thay đổi.**
- **Khớp một phần (`Khớp 1 phần`):** Bạn đặt Mua 10 hợp đồng, mới khớp được 4, còn 6 đang chờ. **Ngay lập tức bạn đã có vị thế Long 4**, còn 6 hợp đồng tiếp tục nằm chờ trên Sổ lệnh.
- **Khớp toàn bộ (`Khớp hết`):** Cả 10/10 hợp đồng đã khớp xong. Lệnh kết thúc vòng đời, không còn phần chờ nào nữa.

---

## 5. Sửa lệnh và Hủy lệnh trên MXPro

### 5.1. Khi nào được Sửa lệnh?
- **Điều kiện cơ bản:** Lệnh phải đang ở trạng thái **Chờ khớp** hoặc **Khớp 1 phần** và được hệ thống cho phép sửa.
- **Ba quy tắc đặc thù thực tế trên MXPro:**
  1. **Trên tiểu khoản ACM:** Lệnh đang **Khớp 1 phần** không được phép sửa; một số lệnh **STOP / STOP-LIMIT** trên ACM cũng bị khóa sửa theo quy định hệ thống.
  2. **Với lệnh con Chốt lời / Cắt lỗ (TP/SL):** Khi bấm sửa, bạn **chỉ được sửa mức giá**, ô khối lượng bị khóa cứng để đảm bảo đồng bộ với lệnh gốc.
  3. **Bắt buộc có thay đổi:** Nếu bạn mở màn hình sửa nhưng không đổi giá hay khối lượng mà bấm xác nhận, ứng dụng sẽ báo lỗi yêu cầu thay đổi thông tin.
- **Khi sửa thất bại:** Ứng dụng thông báo lỗi, lệnh cũ vẫn giữ nguyên trạng thái hiện tại trên hệ thống.

### 5.2. Khi nào được Hủy lệnh?
- **Được phép hủy:** Khi lệnh đang **Chờ khớp** hoặc **Khớp 1 phần**. MXPro hỗ trợ cả **hủy từng lệnh** và **hủy hàng loạt** các lệnh đang chờ theo bộ lọc bạn đang xem.
- **Không được phép sửa hoặc hủy:** Khi lệnh đã **Khớp hết**, **Đã hủy**, **Từ chối**, hoặc đang trong quá trình chuyển trạng thái (**Chờ gửi**, **Đã gửi**, **Chờ hủy**, **Chờ sửa**).

### 5.3. Hai câu hỏi sống còn
1. **Hủy lệnh đã khớp một phần thì sao?** → Chỉ hủy **phần chưa khớp**. Phần đã khớp vẫn nằm nguyên trong **Vị thế mở**.
2. **Lệnh đã khớp hết có hủy để "hoàn tác" được không?** → **Không bao giờ.** Muốn thoát hợp đồng đã khớp, bạn phải thực hiện **đóng vị thế**.

---

## 6. Bảng 11 trạng thái lệnh thực tế trên MXPro

| Trạng thái hiển thị trên MXPro | Người dùng nên hiểu thế nào? | Có sửa/hủy được không? |
|---|---|---|
| **Chờ gửi** | Lệnh vừa tạo, đang chuẩn bị đẩy ra hệ thống giao dịch. | Chưa |
| **Đã gửi** | Lệnh đã chuyển đi, đang đợi sàn xác nhận tiếp nhận. | Chưa |
| **Chờ khớp** | Lệnh đã lên sàn và đang chờ đối ứng (chưa khớp hợp đồng nào). | **Có** (Sửa & Hủy) |
| **Khớp 1 phần** | Đã khớp được một phần (đã tạo/đổi vị thế), phần dư vẫn đang chờ. | **Hủy phần dư được**; Sửa tùy quy định *(ACM không sửa được)* |
| **Khớp hết** | Đã khớp đủ 100% khối lượng đặt. Lệnh đã xong. | **Không** |
| **Chờ hủy** | Yêu cầu hủy đã gửi đi, đang đợi sàn xác nhận hủy xong. | Không (chờ kết quả) |
| **Đã huỷ** | Phần chưa khớp đã bị hủy (hoặc lệnh đã hết hạn). | Không |
| **Từ chối** | Lệnh bị hệ thống/sàn từ chối (ví dụ thiếu ký quỹ, sai quy định). Không tạo vị thế. | Không |
| **Lệnh treo** | Lệnh điều kiện (ví dụ lệnh TP/SL đi kèm) đang chờ điều kiện kích hoạt. | Không (chờ kích hoạt) |
| **Chờ sửa** | Yêu cầu sửa lệnh đang chờ sàn xác nhận. | Không (chờ kết quả) |
| **Đã sửa** | Lệnh đã được cập nhật thông số mới thành công. | Theo trạng thái hoạt động tiếp theo |

---

## 7. Kiểm tra hiểu bài
> *Câu hỏi:* Giá thị trường đang là 100. Bạn đang giữ vị thế Long 2 hợp đồng và muốn đặt lệnh cắt lỗ khi giá giảm xuống 95. Bạn nên chọn lệnh Bán **LIMIT** ở 95 hay Bán **STOP** ở 95? Vì sao?
> *Đáp án:* Phải chọn Bán **STOP** ở 95. Nếu bạn đặt Bán **LIMIT** ở 95 trong khi thị trường đang là 100, lệnh sẽ có nguy cơ khớp bán ngay lập tức ở giá 100 (thay vì chờ giá giảm xuống 95 mới cắt lỗ)!
