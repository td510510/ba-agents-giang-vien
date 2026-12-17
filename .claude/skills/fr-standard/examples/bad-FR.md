# Ví dụ XẤU (kèm chú thích lỗi — chỉ để học, không dùng làm mẫu)

```
FR-001: Hoàn tiền
Khách hàng có thể yêu cầu hoàn tiền nhanh chóng và dễ dàng.            ← [Mơ hồ] "nhanh chóng", "dễ dàng" không đo được
Hệ thống kiểm tra đơn hàng phù hợp rồi gọi API /refund để tạo bản ghi    ← [Sai tầng] lộ giải pháp kỹ thuật; "phù hợp" là gì?
trong bảng refund_requests.
Nếu quá hạn thì từ chối.                                                ← [Thiếu] hạn bao nhiêu ngày? tính từ khi nào?
Hệ thống gửi email xác nhận trong 5 phút.                               ← [Bịa] không có trong nguồn, không gắn [ASSUMPTION]
Scenario: hoàn tiền thành công                                          ← [AC yếu] thiếu Given/When, "Then xử lý thành công" không kiểm chứng được
  Then hệ thống xử lý thành công
```

Các lỗi: mơ hồ, lẫn giải pháp, thiếu ngưỡng, bịa chi tiết, thiếu ngoại lệ (đơn đã hoàn, sai quyền, mất kết nối), AC không kiểm chứng được, không truy vết.
