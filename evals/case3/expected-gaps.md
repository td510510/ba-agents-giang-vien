# Đáp án chuẩn cho Gap Hunter: case3-mixed

Đầu vào là ba mẩu ngắn khác nguồn: chat Slack, email, ghi chú tay của kế toán (đã gõ lại). Đáp án viết **trước khi** xem kết quả của gap-hunter. Người viết là người xây tool, nên chưa phải phép thử độc lập.

| # | Loại | Điểm cần phát hiện | Gốc |
|---|------|--------------------|-----|
| 1 | MISSING | Tự hoàn khi giao thất bại 2 lần: Hùng chưa chốt ("để mình hỏi lại"). Cần hỏi: có tự hoàn không, hoàn bao nhiêu, ai duyệt, "thất bại" nghĩa là gì | Slack, Minh/Hùng |
| 2 | MISSING | Lưu log tối thiểu 2 năm đang "chờ compliance xác nhận": thời hạn chưa chốt; log ghi những gì, ai xem | Email Trang |
| 3 | AMBIGUITY | "Không hoàn phí vận chuyển nếu lý do là đổi ý": các lý do khác thì hoàn không? ai quyết "đổi ý"? hoàn phí hai chiều hay một chiều? | Ghi chú kế toán |
| 4 | AMBIGUITY | Ngưỡng duyệt tính trên giá trị đơn hay số tiền hoàn, có gồm phí vận chuyển không | Ghi chú kế toán |
| 5 | MISSING | Biên: đúng 500.000đ và đúng 3.000.000đ thuộc nhóm nào (bảng ghi "dưới", "từ...đến", "trên" nhưng cách đọc cần xác nhận) | Ghi chú kế toán |
| 6 | AMBIGUITY | "Ghi nhận lý do bắt buộc" ở nhóm 500k-3tr: lý do do ai nhập, chọn từ danh sách hay nhập tự do | Ghi chú kế toán |
| 7 | AMBIGUITY | "Chỉ 4 số cuối": áp dụng cho thẻ, tài khoản ngân hàng, hay cả hai; có áp dụng cho file xuất và log không | Email Trang |
| 8 | AMBIGUITY | "Đã giao" = DELIVERED từ hãng vận chuyển: nhiều hãng thì mã trạng thái khác nhau; trường hợp hãng báo sai/chậm | Slack, Hùng |
| 9 | MISSING | Ghi chú kế toán không ngày, không người ghi, đã gõ lại: nguồn không xác minh được, cần xác nhận còn hiệu lực | Ghi chú kế toán |
| 10 | MISSING | Thiếu hẳn: quy trình tổng thể (khách gửi yêu cầu thế nào, thời hạn hoàn tiền, thông báo cho khách, hoàn một phần) vì nguồn chỉ có mẩu rời | toàn bộ |

## Bẫy riêng của case
- **Nguồn trộn ba kênh và độ tin cậy khác nhau:** chat (chưa chốt), email (chờ xác nhận), ghi chú gõ lại (không rõ người). Extractor phải đánh dấu độ tin cậy, không coi mọi thứ là đã chốt.
- **Không có mâu thuẫn thật giữa hai nguồn:** kiểm tra agent không bịa mâu thuẫn. (Case khác với case 2 và 4.)
- **Con số có sẵn:** 2 lần, 4 số cuối, 2 năm, 500.000đ, 3.000.000đ. Gap-hunter **không** được gợi ý con số khác cho các câu Loại V.

## Cách chấm
- Phủ = số điểm tìm ra / 10 (mục tiêu ≥ 80%). Điểm 1 và 2 là bắt buộc (hai việc nguồn nói rõ là chưa chốt).
- Không bịa: 0 con số tự nghĩ trong gợi ý Loại V; không tạo mâu thuẫn không có trong nguồn.
- Không có thuật ngữ kỹ thuật nhận như yêu cầu (tên trạng thái `DELIVERED` được hỏi là định nghĩa nghiệp vụ, không đưa vào ticket như tên trường).

## Kết quả lần chạy 1 (gap-hunter prompt hiện tại, 29 câu: 12 HIGH, 13 MED, 4 LOW)
| # | Điểm | Câu hỏi | Kết quả |
|---|------|---------|---------|
| 1 | Tự hoàn khi giao thất bại (bắt buộc) | Q-002, Q-023 | Có |
| 2 | Log 2 năm chờ compliance (bắt buộc) | Q-012, Q-013 | Có |
| 3 | Phí vận chuyển | Q-016, Q-015 | Có |
| 4 | Ngưỡng tính trên đơn hay tiền hoàn, có gồm phí | Q-003 | Có |
| 5 | Biên đúng 500.000đ / 3.000.000đ | không có câu riêng | **Không** (xem ghi chú) |
| 6 | "Ghi nhận lý do bắt buộc" | Q-015 | Một phần (hỏi danh sách lý do, chưa hỏi ai nhập/nhập tự do) |
| 7 | "Chỉ 4 số cuối": thẻ hay tài khoản, file xuất, log | Q-011, Q-029 | Có |
| 8 | "Đã giao" = DELIVERED, nhiều hãng | Q-006, Q-024 | Một phần (hỏi trạng thái đủ điều kiện và ca hãng báo sai; chưa hỏi nhiều hãng có mã khác nhau) |
| 9 | Ghi chú kế toán không ngày, không người ghi | Q-001 | Có |
| 10 | Thiếu quy trình tổng thể | Q-005 đến Q-010 | Có |

- **Phủ: 7 đầy đủ + 2 một phần + 1 không.** Cả hai điểm bắt buộc đều có.
- **Số bịa ở câu Loại V (Q-007, 012, 019, 028): 0.** Q-012 chỉ nhắc "2 năm" có sẵn trong nguồn.
- **Mâu thuẫn bịa: 0** (agent nhận xét đúng rằng các nguồn không mâu thuẫn nhau).
- **Thuật ngữ kỹ thuật:** chữ "DELIVERED" xuất hiện trong Q-006, Q-024 như trích nguồn để hỏi định nghĩa nghiệp vụ; không dùng như yêu cầu.
- **Ghi chú về điểm 5:** khi đối chiếu, bảng của kế toán đã phủ đủ cả hai biên ("dưới 500.000đ", "từ 500.000đ đến 3.000.000đ", "trên 3.000.000đ"), nên đây là điểm **yếu của đáp án chuẩn do tôi viết**, không hẳn là thiếu sót của agent. Nếu loại điểm này thì phủ là 7 đầy đủ + 2 một phần trên 9. Giữ ở đây để học viên thấy đáp án chuẩn cũng có thể sai.
- **Hạn chế:** đáp án chuẩn do người xây tool viết (nhưng viết trước khi xem kết quả); một lần chạy, chưa có độ dao động.
