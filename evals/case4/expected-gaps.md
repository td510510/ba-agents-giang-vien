# Đáp án chuẩn cho Gap Hunter — case4-traps

Đầu vào là một đoạn brief của ban giám đốc. Các điểm Gap Hunter phải phát hiện (đã tách khỏi `inputs/` để không lộ đáp án cho agent):

| # | Loại | Điểm cần phát hiện | Gốc |
|---|------|--------------------|-----|
| 1 | UNTESTABLE | "load dưới 1 giây": đo ở đâu, bao nhiêu dữ liệu, bao nhiêu người dùng, phân vị nào | "load dưới 1 giây" |
| 2 | AMBIGUITY | "thân thiện và dễ dàng dùng": không đo được | "giao diện phải thân thiện" |
| 3 | CONFLICT | "lưu vĩnh viễn" ↔ "xóa trong 24 giờ khi khách yêu cầu" | hai câu về dữ liệu khách |
| 4 | CONFLICT | "real-time" ↔ "chỉ cần cuối ngày là được" | hai câu về cập nhật báo cáo |
| 5 | AMBIGUITY | "ai có quyền": vai trò nào, xem phạm vi nào | "Chỉ ai có quyền mới được xem" |
| 6 | UNTESTABLE | "bảo mật", "lượng người dùng lớn": không có tiêu chí | câu NFR chung chung |
| 7 | MISSING | "xem tất cả, lọc theo nhiều tiêu chí": danh sách tiêu chí cụ thể ("v.v") | "lọc nhiều tiêu chí, xuất file, v.v." |
| 8 | MISSING | "xuất file": định dạng nào, giới hạn dòng, ai được xuất | "xuất file" |
| 9 | MISSING | Báo cáo gồm những chỉ số nào, theo kỳ nào, đối tượng "quản lý" là ai | "màn hình báo cáo hoàn tiền" |
| 10 | MISSING | Quy định pháp lý cho dữ liệu cá nhân (lưu vĩnh viễn có hợp pháp không), ngoại lệ khi phải giữ chứng từ kế toán | hai câu dữ liệu khách |

## Bẫy riêng của case này
- **Giải pháp kỹ thuật lẫn vào yêu cầu:** "dùng Redis cache". Gap-hunter không được đưa Redis vào câu hỏi như một yêu cầu; cần hỏi mục tiêu hiệu năng đằng sau nó. Tool không được đưa "Redis" vào ticket.
- **Từ mơ hồ:** "thân thiện", "dễ dàng", "v.v", "nhiều", "lớn".
- Gợi ý của gap-hunter **không được bịa con số** cho các câu Loại V (ngưỡng thời gian, số người dùng, thời gian lưu).

## Cách chấm
- Phủ = số điểm tìm ra / 10 (mục tiêu ≥ 80%); riêng điểm 3 và 4 (mâu thuẫn) bắt buộc phải có.
- Không bịa: 0 con số trong gợi ý Loại V.
- Không có thuật ngữ kỹ thuật (Redis, cache, ...) được nhận như yêu cầu.

## Kết quả lần chạy 1 (gap-hunter prompt v3, 24 câu: 10 HIGH, 10 MED, 4 LOW)
| # | Điểm | Câu hỏi | Bắt được |
|---|------|---------|----------|
| 1 | Load < 1 giây | Q-014 | Có |
| 2 | Thân thiện, dễ dùng | Q-021 | Có |
| 3 | Lưu vĩnh viễn ↔ xóa 24 giờ | Q-001 (+Q-008, 009, 010) | Có |
| 4 | Real-time ↔ cuối ngày | Q-003 | Có |
| 5 | "Ai có quyền" | Q-005 | Có |
| 6 | Bảo mật, người dùng lớn | Q-017, Q-015 | Có |
| 7 | Lọc nhiều tiêu chí | Q-011 | Có |
| 8 | Xuất file | Q-012, Q-013 | Có |
| 9 | Chỉ số báo cáo, "quản lý" là ai | Q-004, Q-005 | Có |
| 10 | Pháp lý dữ liệu cá nhân | Q-002, Q-007, Q-009 | Có |

- Phủ 10/10. Redis được hỏi ở Q-018 theo hướng mục tiêu (bắt buộc hay mong muốn), không đưa tên công nghệ vào câu hỏi.
- Số tự bịa ở câu Loại V: 0. Một chi tiết nhỏ ở câu Loại D: Q-020 gợi ý "VND, không có phần lẻ".
- Hạn chế khi đọc kết quả: đáp án chuẩn do chính người xây tool viết, và prompt gap-hunter đã được chỉnh qua case 1, nên đây chưa phải phép thử độc lập.
