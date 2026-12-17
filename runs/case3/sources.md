# Sources — case3

Nguồn: inputs/case3-mixed/notes.txt (3 khối: chat Slack #refund ngày 2026-01-14; email Trang → Hùng ngày 2026-01-15; ghi chú tay bảng quy tắc từ kế toán, không ghi ngày).

| ID | Loại | Người nói | Ngày | File:vị trí | Nội dung nguyên văn |
|----|------|-----------|------|-------------|---------------------|
| S-001 | [REQUIREMENT] | Hùng (Slack #refund) | 2026-01-14 | notes.txt:2 | "bên mình chốt "đã giao" = trạng thái DELIVERED từ hãng vận chuyển nhé" |
| S-002 | [QUESTION] | Minh (Slack #refund) | 2026-01-14 | notes.txt:3 | "đồng ý, nhưng đơn giao thất bại 2 lần thì tự hoàn luôn không cần khách yêu cầu?" |
| S-003 | [CONTEXT] | Hùng (Slack #refund) | 2026-01-14 | notes.txt:4 | "để mình hỏi lại" |
| S-004 | [CONSTRAINT] | Trang (email gửi Hùng) | 2026-01-15 | notes.txt:7 | "Dữ liệu thẻ/tài khoản ngân hàng không được hiển thị đầy đủ trên giao diện CSKH, chỉ 4 số cuối." |
| S-005 | [CONSTRAINT] | Trang (email gửi Hùng) | 2026-01-15 | notes.txt:7 | "Log truy cập dữ liệu này phải lưu tối thiểu 2 năm theo quy định nội bộ (chờ compliance xác nhận lại)." |
| S-006 | [CONSTRAINT] | Kế toán (ghi chú tay, không rõ tên) | — | notes.txt:10 | "Đơn dưới 500.000đ: CSKH duyệt luôn" |
| S-007 | [CONSTRAINT] | Kế toán (ghi chú tay, không rõ tên) | — | notes.txt:11 | "Từ 500.000đ đến 3.000.000đ: CSKH duyệt, ghi nhận lý do bắt buộc" |
| S-008 | [CONSTRAINT] | Kế toán (ghi chú tay, không rõ tên) | — | notes.txt:12 | "Trên 3.000.000đ: quản lý CSKH duyệt" |
| S-009 | [CONSTRAINT] | Kế toán (ghi chú tay, không rõ tên) | — | notes.txt:13 | "Phí vận chuyển: không hoàn nếu lý do là "đổi ý"" |

## Thống kê
- Tổng: 9 đoạn nguồn
- [REQUIREMENT]: 1 (S-001)
- [CONSTRAINT]: 6 (S-004 đến S-009)
- [QUESTION]: 1 (S-002)
- [CONTEXT]: 1 (S-003)
- [OPINION]: 0
- [NOISE]: 0

## Ghi chú nguồn
- notes.txt:1, 6, 9 là tiêu đề/metadata của từng khối, không tạo đoạn nguồn.
- Khối ghi chú tay (dòng 9-13) không có ngày và không ghi tên người gõ lại; ngày để trống "—".
- S-005: câu có ghi "chờ compliance xác nhận lại" giữ nguyên trong nguyên văn; cần xác nhận khi làm Gap Hunter.
