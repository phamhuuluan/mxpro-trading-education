window.MXPRO_GLOSSARY = {
  "terms": [
    {
      "en": "Order",
      "vi": "Lệnh giao dịch",
      "desc": "Yêu cầu mua hoặc bán gửi lên hệ thống; chưa tạo vị thế nếu chưa khớp."
    },
    {
      "en": "Fill / Execution",
      "vi": "Khớp lệnh",
      "desc": "Sự kiện giao dịch được thực hiện thực tế; một lệnh có thể có nhiều lần khớp."
    },
    {
      "en": "Position",
      "vi": "Vị thế",
      "desc": "Trạng thái hợp đồng thực tế đang nắm giữ sau các giao dịch đã khớp."
    },
    {
      "en": "Long",
      "vi": "Vị thế Mua",
      "desc": "Nắm giữ chiều mua; có lợi khi giá tăng, bất lợi khi giá giảm."
    },
    {
      "en": "Short",
      "vi": "Vị thế Bán",
      "desc": "Nắm giữ chiều bán; có lợi khi giá giảm, bất lợi khi giá tăng."
    },
    {
      "en": "Flat",
      "vi": "Không có vị thế",
      "desc": "Khối lượng vị thế ròng bằng 0 (nhưng vẫn cần kiểm tra xem có còn lệnh chờ không)."
    },
    {
      "en": "Partial Fill",
      "vi": "Khớp một phần",
      "desc": "Lệnh mới khớp một phần khối lượng đặt, phần dư tiếp tục chờ."
    },
    {
      "en": "Average Price",
      "vi": "Giá bình quân",
      "desc": "Giá vốn gia quyền của vị thế. Trên tab Vị thế mở, nhãn cột là Giá mua."
    },
    {
      "en": "Market Price",
      "vi": "Giá thị trường",
      "desc": "Cột Thị giá trên Vị thế mở. Màu cột này so với giá mở cửa."
    },
    {
      "en": "Unrealized P&L / OTE",
      "vi": "Lãi/Lỗ tạm tính (chưa thực hiện)",
      "desc": "Lãi/lỗ ước tính trên giấy của vị thế đang mở, nhảy liên tục theo giá."
    },
    {
      "en": "Realized P&L",
      "vi": "Lãi/Lỗ đã thực hiện",
      "desc": "Lãi/lỗ đã chốt sổ sau khi đóng một phần hoặc toàn bộ vị thế."
    },
    {
      "en": "Margin",
      "vi": "Ký quỹ",
      "desc": "Khoản tiền bảo đảm nghĩa vụ hợp đồng phái sinh (không phải mức lỗ tối đa)."
    },
    {
      "en": "Margin Call",
      "vi": "Gọi ký quỹ",
      "desc": "Yêu cầu nộp thêm tiền bảo đảm khi tài khoản xuống dưới ngưỡng an toàn."
    },
    {
      "en": "Leverage",
      "vi": "Đòn bẩy",
      "desc": "Dùng vốn ký quỹ nhỏ để giao dịch hợp đồng có giá trị lớn (khuếch đại cả lãi lẫn lỗ)."
    },
    {
      "en": "Slippage",
      "vi": "Trượt giá",
      "desc": "Chênh lệch giữa mức giá mong đợi lúc bấm lệnh và mức giá khớp thực tế."
    },
    {
      "en": "Tick Size",
      "vi": "Bước giá",
      "desc": "Mức thay đổi giá nhỏ nhất hợp lệ của một mã hợp đồng."
    },
    {
      "en": "Take Profit (TP)",
      "vi": "Chốt lời",
      "desc": "Mức giá mục tiêu tự động đóng vị thế để khóa lợi nhuận."
    },
    {
      "en": "Stop Loss (SL)",
      "vi": "Cắt lỗ",
      "desc": "Mức giá dừng để đóng vị thế nhằm giới hạn khoản lỗ."
    },
    {
      "en": "OCO",
      "vi": "One Cancels the Other",
      "desc": "Nhóm lệnh liên kết hủy lẫn nhau (chưa có loại lệnh OCO độc lập trên MXPro)."
    },
    {
      "en": "Bracket Order",
      "vi": "Lệnh khung / kẹp",
      "desc": "Lệnh mở kèm sẵn chốt lời và cắt lỗ (MXPro triển khai qua tùy chọn gắn TP/SL khi đặt lệnh mới)."
    },
    {
      "en": "Trailing Stop",
      "vi": "Dừng lỗ trượt",
      "desc": "Lệnh dừng tự động dịch chuyển theo chiều giá có lợi (không có trên MXPro)."
    },
    {
      "en": "DOM",
      "vi": "Sổ giá theo độ sâu thị trường",
      "desc": "Bảng liệt kê các mức giá đang chờ mua và chờ bán trên thị trường (hiển thị trên giao diện Futures)."
    }
  ],
  "statuses": [
    {
      "name": "Chờ gửi",
      "meaning": "Lệnh mới tạo trên hệ thống",
      "guide": "Ứng dụng đã nhận yêu cầu và đang chuẩn bị chuyển ra sàn. Lệnh này chưa đổi vị thế.",
      "next": "Chuyển sang Đã gửi → Chờ khớp, hoặc bị Từ chối.",
      "confuse": "Dễ nhầm với Chờ khớp (Chờ gửi chưa lên sàn nên chưa hủy/sửa được)."
    },
    {
      "name": "Đã gửi",
      "meaning": "Lệnh đã chuyển đi sang sàn",
      "guide": "Đang đợi sàn xác nhận tiếp nhận. Lệnh này chưa đổi vị thế.",
      "next": "Chuyển sang Chờ khớp, Khớp hết (nếu lệnh Thị trường), hoặc Từ chối.",
      "confuse": "Dễ nhầm với Chờ khớp."
    },
    {
      "name": "Chờ khớp",
      "meaning": "Đã lên sàn, đang chờ đối ứng",
      "guide": "Lệnh hợp lệ, KL dạng 0/n. Lệnh này chưa đổi vị thế. Có thể Sửa hoặc Hủy.",
      "next": "Khớp 1 phần, Khớp hết, Đã sửa, hoặc Đã huỷ (nếu bạn hủy / hết hạn).",
      "confuse": "Dễ nhầm rằng \"đặt xong là đã có vị thế\"."
    },
    {
      "name": "Khớp 1 phần",
      "meaning": "Đã khớp một phần khối lượng",
      "guide": "Vị thế đã hình thành / thay đổi theo phần đã khớp! Phần dư vẫn đang chờ. Có thể Hủy phần dư (Sửa tùy quy định, tiểu khoản ACM không sửa được).",
      "next": "Khớp tiếp đến Khớp hết, hoặc chuyển Đã huỷ nếu bạn hủy phần còn lại.",
      "confuse": "Dễ nhầm với Chờ khớp (nghĩ rằng chưa có vị thế)."
    },
    {
      "name": "Khớp hết",
      "meaning": "Đã khớp 100% khối lượng đặt",
      "guide": "Toàn bộ lệnh đã thực hiện xong và phản ánh vào vị thế. Không thể sửa hay hủy.",
      "next": "Kết thúc vòng đời lệnh. Người dùng theo dõi tiếp ở màn hình Vị thế mở.",
      "confuse": "Dễ nhầm rằng \"lệnh đóng Khớp hết = chắc chắn đã Flat\" (nếu chỉ đóng 1 phần thì vị thế vẫn còn!)."
    },
    {
      "name": "Chờ hủy",
      "meaning": "Đã gửi yêu cầu hủy, đang đợi sàn xác nhận",
      "guide": "Bạn đã bấm Hủy nhưng sàn chưa trả xác nhận hủy xong.",
      "next": "Chuyển sang Đã huỷ; hoặc nếu lệnh kịp khớp ngay trong tích tắc đó thì có thể quay lại Khớp 1 phần / Khớp hết.",
      "confuse": "Dễ nhầm với Đã huỷ (chủ quan tưởng hủy chắc rồi)."
    },
    {
      "name": "Đã huỷ",
      "meaning": "Phần chưa khớp đã bị hủy (hoặc hết hạn)",
      "guide": "Không còn phần khối lượng nào đang chờ nữa. Lưu ý: Nếu trước đó đã khớp 1 phần thì vị thế phần đã khớp vẫn còn nguyên!",
      "next": "Kết thúc vòng đời lệnh.",
      "confuse": "Dễ nhầm rằng Đã huỷ = mất luôn vị thế đã khớp."
    },
    {
      "name": "Từ chối",
      "meaning": "Lệnh không được hệ thống/sàn chấp nhận",
      "guide": "Lệnh thất bại (ví dụ thiếu ký quỹ, ngoài giờ giao dịch, sai bước giá...). Không ảnh hưởng vị thế.",
      "next": "Bấm vào chi tiết lệnh để xem lý do từ chối và điều chỉnh lại nếu cần.",
      "confuse": "Dễ nhầm với Đã huỷ (Đã huỷ là do bạn hủy/hết hạn sau khi nhận; Từ chối là bị chặn ngay)."
    },
    {
      "name": "Lệnh treo",
      "meaning": "Lệnh điều kiện đang chờ kích hoạt",
      "guide": "Thường là lệnh phụ/điều kiện (như TP/SL đi kèm) đang chờ điều kiện xảy ra để kích hoạt.",
      "next": "Kích hoạt sang Chờ khớp khi đủ điều kiện, hoặc bị hủy theo lệnh gốc.",
      "confuse": "Dễ nhầm với Chờ khớp (lệnh đang nằm trực tiếp trên sổ giá)."
    },
    {
      "name": "Chờ sửa",
      "meaning": "Đã gửi yêu cầu sửa, đang đợi xác nhận",
      "guide": "Hệ thống đang xử lý thay đổi giá/khối lượng bạn vừa gửi.",
      "next": "Chuyển sang Đã sửa / tiếp tục Chờ khớp theo thông số mới, hoặc giữ thông số cũ nếu sửa thất bại.",
      "confuse": "Dễ nhầm với Đã sửa."
    },
    {
      "name": "Đã sửa",
      "meaning": "Lệnh đã cập nhật thông số mới thành công",
      "guide": "Mức giá / khối lượng mới đã có hiệu lực.",
      "next": "Tiếp tục chờ khớp hoặc khớp theo mức giá mới.",
      "confuse": "Dễ nhầm rằng lệnh đã khớp."
    }
  ],
  "risks": [
    {
      "level": "1",
      "name": "An toàn",
      "meaning": "Số dư ký quỹ đang đáp ứng tốt các vị thế đang mở.",
      "note": "Tiếp tục theo dõi biến động giá bình thường."
    },
    {
      "level": "2",
      "name": "Cảnh báo",
      "meaning": "Tỷ lệ ký quỹ đang tiến gần ngưỡng rủi ro do thị trường đi ngược chiều.",
      "note": "Cần theo dõi sát, cân nhắc nộp thêm ký quỹ hoặc chủ động giảm bớt vị thế."
    },
    {
      "level": "3",
      "name": "Hủy lệnh",
      "meaning": "Tài khoản chạm ngưỡng cảnh báo cao liên quan đến việc hủy các lệnh chờ để giảm áp lực ký quỹ.",
      "note": "Kiểm tra ngay số tiền cần bổ sung và các vị thế đang mở."
    },
    {
      "level": "4",
      "name": "Thanh lý",
      "meaning": "Tài khoản chạm ngưỡng xử lý rủi ro cao nhất (ngưỡng thanh lý theo quy định).",
      "note": "Liên hệ bộ phận hỗ trợ / xử lý ký quỹ khẩn cấp theo quy định thành viên kinh doanh."
    }
  ],
  "tifs": [
    {
      "code": "DAY",
      "name": "Trong ngày",
      "desc": "Lệnh chỉ có hiệu lực đến hết phiên giao dịch trong ngày hôm đó; cuối phiên chưa khớp sẽ tự hết hạn."
    },
    {
      "code": "GTC",
      "name": "Đến khi hủy",
      "desc": "Giữ lệnh qua nhiều phiên cho đến khi khớp hết hoặc bạn chủ động bấm hủy."
    },
    {
      "code": "GTD",
      "name": "Đến ngày",
      "desc": "Giữ lệnh đến đúng ngày hết hạn do bạn chọn."
    },
    {
      "code": "IOC",
      "name": "Khớp ngay, hủy phần dư",
      "desc": "Khớp ngay lập tức được bao nhiêu hợp đồng thì khớp, phần chưa khớp hủy ngay tại chỗ."
    },
    {
      "code": "FOK",
      "name": "Khớp toàn bộ hoặc hủy",
      "desc": "Hoặc khớp đủ 100% khối lượng ngay lập tức, hoặc hủy toàn bộ lệnh (không chấp nhận khớp một phần)."
    }
  ]
};
