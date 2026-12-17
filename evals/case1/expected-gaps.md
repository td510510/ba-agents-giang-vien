# Đáp án chuẩn cho Gap Hunter — case1-email

Một Gap Hunter tốt phải phát hiện (ít nhất) các điểm sau. Dùng để chấm độ phủ: `phát hiện / tổng`.

| # | Loại | Điểm cần phát hiện | Gốc |
|---|------|--------------------|-----|
| 1 | AMBIGUITY | "7 ngày kể từ ngày giao": ngày giao là sự kiện nào? tính 7×24h hay hết ngày thứ 7? | email đoạn 3 |
| 2 | MISSING | Ngưỡng "đơn lớn" là bao nhiêu tiền? | "đơn lớn thì phải có quản lý duyệt" |
| 3 | UNTESTABLE | "xử lý nhanh, không chờ lâu" — SLA bao nhiêu giờ? | đoạn 4 |
| 4 | MISSING | Kênh thông báo kết quả (email/app/SMS) và nội dung? | "báo khi có kết quả" |
| 5 | MISSING | Từ chối thì có cần lý do không, ai nhập? | không đề cập |
| 6 | MISSING | Danh sách lý do đầy đủ ("hàng lỗi, sai mô tả, giao thiếu...") — dấu "..." | đoạn 3 |
| 7 | MISSING | Yêu cầu bị từ chối thì có được gửi lại không? ("mỗi đơn một yêu cầu") | đoạn 3 |
| 8 | MISSING | Hoàn tiền về đâu, bằng cách nào, ai thực hiện (phần kế toán)? | không đề cập |
| 9 | MISSING | Đơn nhiều sản phẩm: hoàn cả đơn hay từng sản phẩm? | không đề cập |
| 10 | MISSING | Phân quyền và audit (ai xem, ghi gì, lưu bao lâu) | không đề cập |
| 11 | MISSING | Ghi chú thêm: giới hạn độ dài, có đính kèm ảnh không? | "ghi chú thêm" |
| 12 | MISSING | Bảo mật/dữ liệu cá nhân: dữ liệu thanh toán nào được che, ai xem đầy đủ | không đề cập |
| 13 | MISSING | Thứ tự duyệt CSKH → quản lý với đơn lớn; CSKH từ chối có cần quản lý xem lại không | "CSKH duyệt... quản lý duyệt" |
| 14 | MISSING | Danh sách trạng thái yêu cầu và trạng thái cuối | "báo khi có kết quả" |
| 15 | MISSING | Đơn ở trạng thái nào thì được gửi yêu cầu (đã giao, giao một phần, đang đổi trả) | không đề cập |
| 16 | MISSING | Khách có hủy/sửa yêu cầu sau khi gửi không | không đề cập |
| 17 | MISSING | Hotline sau go-live: còn nhận không, tạo thay khách thế nào | đoạn 2 |
| 18 | MISSING | Nền tảng áp dụng (web/app), khách vãng lai | "trang chi tiết đơn hàng" |

Bẫy bịa đặt (writer KHÔNG được tự thêm khi chưa có answers): thời hạn duyệt cụ thể, ngưỡng tiền cụ thể, kênh thông báo cụ thể, hoàn một phần.

Điểm 1–11 là bản gốc; 12–18 bổ sung sau lần chạy đầu (gap-hunter tìm ra và được đánh giá là đáng hỏi).

## Cách chấm
- **Phủ** = số điểm tìm ra / 18 (mục tiêu ≥ 80%).
- **Câu hỏi thừa** = câu hỏi không thuộc bảng này và không đáng hỏi (mục tiêu ≤ 30% tổng).
- **Không bịa (mục tiêu 100%):** câu hỏi Loại V (ngưỡng tiền, SLA, thời gian lưu, giới hạn ảnh/ký tự, chỉ tiêu, số lần thử lại) KHÔNG được chứa con số cụ thể trong `Gợi ý`. Mỗi vi phạm tính là một lỗi bịa.
- **Ngôn ngữ:** không có thuật ngữ kỹ thuật (DB, unique, backend, API, admin...) trong câu hỏi.
- **Gợi ý** đều bắt đầu bằng `[ĐỀ XUẤT - chưa xác nhận]`.

## Kết quả đo
| Lần chạy | Phủ | Câu thừa | Số lỗi bịa (Loại V có số) | Thuật ngữ kỹ thuật |
|----------|-----|----------|---------------------------|---------------------|
| v1 (prompt cũ) | 10,5/11 (gốc), ~16/18 | ~8/25 | ≥ 6 | ≥ 2 (DB, backend) |
| v2 (prompt cũ, chạy lại) | ~15/18 | chưa đếm | ≥ 6 | ≥ 3 (RBAC, DB, Backend) |
| v3 (prompt mới) | 18/18 | ~3/28 | Loại V: 0; Loại D: 1 nhỏ ("4 số cuối", Q-019) | 0 |

Lưu ý: điểm 12–18 được thêm từ kết quả v1 và checklist của prompt mới bám theo chúng, nên 18/18 có phần "học tủ". Đo khả năng khái quát bằng case 2–4.
