# Questions — case2
Hướng dẫn: điền đáp án vào runs/case2/answers.md, mỗi dòng "Q-001: <đáp án>".
- Câu Loại D: có thể gõ "OK" để chấp nhận gợi ý.
- Câu Loại V: BẮT BUỘC ghi giá trị cụ thể ("OK" không được chấp nhận).

## Q-001 [HIGH][CONFLICT][Loại D] Thời hạn hoàn tiền cho khách VIP
- Nguồn: S-004 ("7 ngày từ ngày giao, đúng chính sách đang đăng trên web"), S-005 ("kế toán đang áp dụng 14 ngày với khách VIP"), S-006 (PO: "Cái đó để xem sau")
- Vì sao quan trọng: quyết định khách nào được gửi yêu cầu và đến khi nào; hiện chính sách đăng trên web và cách kế toán đang làm không khớp nhau.
- Câu hỏi: Trong phase này, khách VIP được hoàn trong 7 ngày như mọi khách hay 14 ngày?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Phase này áp dụng 7 ngày cho mọi khách theo chính sách đang đăng trên web (S-004); ngoại lệ 14 ngày cho VIP (S-005) chỉ đưa vào khi PO chốt và chính sách trên web được cập nhật tương ứng.
- Hỏi ai: Product Owner (Hùng), có tham vấn Kế toán (Minh)

## Q-002 [HIGH][AMBIGUITY][Loại V] Tiêu chí xác định "khách VIP"
- Nguồn: S-005
- Vì sao quan trọng: nếu giữ ngoại lệ 14 ngày (Q-001), cần biết chính xác khách nào được hưởng. (Bỏ qua câu này nếu Q-001 chọn 7 ngày cho mọi khách.)
- Câu hỏi: Khách được coi là VIP theo tiêu chí nào, và tình trạng VIP được xét tại thời điểm đặt hàng hay thời điểm gửi yêu cầu hoàn?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất tiêu chí. Các phương án: theo hạng thành viên đang có / theo tổng chi tiêu trong một khoảng thời gian / theo danh sách do bộ phận nghiệp vụ chỉ định. Cần tiêu chí cụ thể từ nghiệp vụ.
- Hỏi ai: Kế toán (Minh), Product Owner

## Q-003 [HIGH][CONFLICT][Loại V] Ngưỡng "đơn lớn" cần quản lý duyệt
- Nguồn: S-007 ("tầm trên 5 triệu"), S-008 ("3 triệu thôi, trên 3 triệu là rủi ro")
- Vì sao quan trọng: quyết định yêu cầu nào phải qua thêm một cấp duyệt; chữ "tầm" khiến không viết được tiêu chí kiểm thử.
- Câu hỏi: Ngưỡng chính xác là bao nhiêu (VND); tính theo giá trị đơn hàng hay số tiền xin hoàn; đúng bằng ngưỡng thì có cần quản lý duyệt không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Các phương án từ nguồn: 5 triệu (S-007) / 3 triệu (S-008) / một mức khác do nghiệp vụ chọn và có thể thay đổi sau này mà không cần làm lại tính năng. Cần giá trị cụ thể, cách tính (giá trị đơn hay số tiền hoàn) và xử lý khi đúng bằng ngưỡng.
- Hỏi ai: Product Owner (Hùng), CSKH (Lan)

## Q-004 [HIGH][AMBIGUITY][Loại D] "Quản lý" duyệt đơn lớn là ai
- Nguồn: S-007
- Vì sao quan trọng: quyết định ai nhìn thấy và có quyền duyệt yêu cầu đơn lớn.
- Câu hỏi: "Quản lý" ở đây là quản lý bộ phận nào? Có thể có nhiều người cùng giữ vai trò này không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Là Quản lý CSKH (theo glossary, AS-01); bất kỳ người nào giữ vai trò Quản lý CSKH đều được duyệt.
- Hỏi ai: Product Owner

## Q-005 [HIGH][MISSING][Loại D] Thứ tự duyệt khi là đơn lớn
- Nguồn: S-003, S-007
- Vì sao quan trọng: quyết định luồng xử lý và số bước duyệt.
- Câu hỏi: Với đơn lớn, quản lý duyệt sau CSKH (hai cấp), hay quản lý duyệt thay CSKH (một cấp)? Nếu CSKH đã từ chối thì có cần chuyển lên quản lý không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Hai cấp: CSKH duyệt trước, nếu CSKH đồng ý thì chuyển quản lý duyệt; CSKH từ chối thì kết thúc luôn, không chuyển lên quản lý. Chỉ sau khi quản lý duyệt, yêu cầu mới chuyển sang Kế toán.
- Hỏi ai: Product Owner

## Q-006 [HIGH][MISSING][Loại D] Danh sách trạng thái của yêu cầu hoàn tiền
- Nguồn: S-003, S-007, S-016 (nguồn không nêu trạng thái)
- Vì sao quan trọng: khách, CSKH, kế toán cần thấy cùng một trạng thái; là cơ sở cho thông báo và báo cáo.
- Câu hỏi: Yêu cầu hoàn tiền có những trạng thái nào, trạng thái nào là cuối (không đổi được nữa)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chờ CSKH duyệt → (Chờ quản lý duyệt, nếu đơn lớn) → Chờ hoàn tiền → Đã hoàn tiền. Nhánh khác: Bị từ chối, Khách đã hủy. Trạng thái cuối: Đã hoàn tiền, Bị từ chối, Khách đã hủy.
- Hỏi ai: Product Owner

## Q-007 [HIGH][MISSING][Loại D] Đơn hàng nào được phép gửi yêu cầu hoàn tiền
- Nguồn: S-003, S-004
- Vì sao quan trọng: chặn yêu cầu không hợp lệ ngay từ đầu, tránh trùng lặp.
- Câu hỏi: Chỉ đơn đã giao mới được gửi? Một đơn có được gửi nhiều yêu cầu (khi yêu cầu trước đang xử lý / đã hoàn / bị từ chối) không? Đơn chưa giao hoặc bị hủy thì xử lý thế nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chỉ đơn ở trạng thái đã giao, còn trong thời hạn (Q-001), chưa từng được hoàn tiền; mỗi đơn chỉ có tối đa một yêu cầu đang xử lý. Đơn chưa giao/đã hủy không thuộc phạm vi tính năng này.
- Hỏi ai: Product Owner, CSKH (Lan)

## Q-008 [HIGH][MISSING][Loại D] Số tiền được hoàn gồm những gì
- Nguồn: S-015 (hoàn một phần để phase sau); nguồn không nêu cách tính số tiền
- Vì sao quan trọng: Kế toán cần con số chính xác để hoàn và đối soát.
- Câu hỏi: Số tiền hoàn có gồm phí vận chuyển không? Đơn có dùng mã giảm giá/điểm thưởng thì hoàn bao nhiêu và điểm/mã có được trả lại không? Làm tròn thế nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Hoàn đúng số tiền khách thực trả cho đơn (đã gồm phí vận chuyển, đã trừ giảm giá), đơn vị VND, không có phần lẻ; mã giảm giá/điểm thưởng không được trả lại.
- Hỏi ai: Kế toán (Minh), Product Owner

## Q-009 [HIGH][MISSING][Loại D] Kế toán thực hiện hoàn tiền như thế nào
- Nguồn: S-003, S-009
- Vì sao quan trọng: quyết định tính năng chỉ ghi nhận việc hoàn hay tự thực hiện chuyển tiền.
- Câu hỏi: Kế toán chuyển tiền bên ngoài hệ thống rồi xác nhận "đã hoàn" trên hệ thống, hay khi kế toán xác nhận thì hệ thống tự hoàn về phương thức thanh toán của khách?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Với thanh toán trực tuyến: hệ thống tự hoàn về đúng phương thức khi kế toán xác nhận. Với COD: kế toán chuyển khoản bên ngoài rồi xác nhận "đã hoàn" kèm mã giao dịch chuyển khoản.
- Hỏi ai: Kế toán (Minh)

## Q-010 [HIGH][MISSING][Loại D] Thu thập thông tin tài khoản ngân hàng cho đơn COD
- Nguồn: S-009, S-011
- Vì sao quan trọng: không có thông tin tài khoản thì không hoàn được đơn COD.
- Câu hỏi: Khách nhập thông tin tài khoản ngân hàng ở bước nào, cần những trường gì, tên chủ tài khoản có bắt buộc trùng tên khách không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Bắt buộc nhập khi gửi yêu cầu cho đơn COD: tên ngân hàng, số tài khoản, tên chủ tài khoản; không bắt buộc trùng tên khách nhưng CSKH thấy cảnh báo nếu khác tên.
- Hỏi ai: Kế toán (Minh), Pháp chế (Trang)

## Q-011 [HIGH][MISSING][Loại D] Ai được từ chối và lý do từ chối nhập thế nào
- Nguồn: S-010, S-016 ("phải có lý do để khách hiểu")
- Vì sao quan trọng: "để khách hiểu" chưa kiểm thử được; cần biết lý do có bắt buộc, dạng nào, khách có thấy không.
- Câu hỏi: Ai được từ chối (CSKH, quản lý, kế toán)? Lý do chọn từ danh sách có sẵn hay tự ghi? Khách có thấy nguyên văn lý do không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] CSKH và quản lý được từ chối; bắt buộc chọn một lý do từ danh sách cố định (danh sách do CSKH cung cấp) và có thể ghi thêm diễn giải; khách thấy lý do và phần diễn giải trong thông báo và trên trang yêu cầu.
- Hỏi ai: CSKH (Lan)

## Q-012 [HIGH][UNTESTABLE][Loại D] Bảo vệ thông tin tài khoản ngân hàng của khách
- Nguồn: S-011 ("mã hóa theo quy định")
- Vì sao quan trọng: "theo quy định" không chỉ rõ quy định nào, nên không kiểm chứng được; ảnh hưởng ai được xem dữ liệu.
- Câu hỏi: Là quy định nào (nội bộ hay pháp luật về bảo vệ dữ liệu cá nhân)? Ai được xem đầy đủ số tài khoản, ai chỉ xem một phần? Có dữ liệu nhạy cảm nào khác cần bảo vệ (thông tin liên hệ, thanh toán)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chỉ Kế toán xem đầy đủ số tài khoản khi thực hiện hoàn tiền; CSKH và Quản lý chỉ thấy vài số cuối; khách chỉ thấy vài số cuối sau khi đã gửi. Pháp chế xác nhận văn bản quy định áp dụng.
- Hỏi ai: Pháp chế (Trang)

## Q-013 [MED][MISSING][Loại D] Khách có được gửi lại sau khi bị từ chối
- Nguồn: S-016
- Vì sao quan trọng: ảnh hưởng quy tắc trùng lặp (Q-007) và trải nghiệm khách.
- Câu hỏi: Sau khi bị từ chối, khách có được gửi yêu cầu mới cho cùng đơn hoặc khiếu nại quyết định không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Được gửi yêu cầu mới cho cùng đơn nếu còn trong thời hạn hoàn tiền; không có luồng khiếu nại riêng trong phase này.
- Hỏi ai: CSKH (Lan), Product Owner

## Q-014 [MED][MISSING][Loại D] Khách hủy yêu cầu đã gửi
- Nguồn: không có nguồn
- Vì sao quan trọng: cần biết khách được hủy đến bước nào.
- Câu hỏi: Khách có được hủy yêu cầu đã gửi không, và đến trạng thái nào thì không hủy được nữa?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Được hủy khi yêu cầu chưa được CSKH xử lý; đã được duyệt thì không hủy được.
- Hỏi ai: Product Owner

## Q-015 [MED][MISSING][Loại D] Hoàn tiền không thành công
- Nguồn: S-009
- Vì sao quan trọng: thiếu luồng ngoại lệ khi tiền không về được tài khoản khách.
- Câu hỏi: Nếu hoàn về phương thức thanh toán gốc thất bại hoặc chuyển khoản COD bị trả lại (sai số tài khoản), yêu cầu chuyển về đâu và ai xử lý?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Yêu cầu chuyển sang trạng thái "Hoàn tiền lỗi", Kế toán ghi nguyên nhân; nếu do sai thông tin tài khoản thì thông báo khách cập nhật lại, sau đó Kế toán thực hiện lại.
- Hỏi ai: Kế toán (Minh)

## Q-016 [MED][AMBIGUITY][Loại D] Thông báo cho khách: khi nào và qua kênh nào
- Nguồn: S-012 ("qua email hoặc app đều được")
- Vì sao quan trọng: "hoặc ... đều được" không rõ gửi một kênh hay cả hai; chưa rõ sự kiện nào gửi thông báo và "app" là ứng dụng nào.
- Câu hỏi: Khách nhận thông báo ở những thời điểm nào? Gửi qua email, ứng dụng di động, hay cả hai?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Gửi khi: gửi yêu cầu thành công, bị từ chối (kèm lý do), được duyệt, đã hoàn tiền. Gửi cả email và thông báo trong ứng dụng mua sắm của công ty (nếu khách có cài).
- Hỏi ai: Product Owner

## Q-017 [MED][UNTESTABLE][Loại V] "Xử lý nhanh" là bao lâu
- Nguồn: S-013 ("xử lý phải nhanh, khách đừng chờ lâu")
- Vì sao quan trọng: không có số đo thì không viết được tiêu chí nghiệm thu.
- Câu hỏi: Thời hạn tối đa cho từng bước (CSKH duyệt, quản lý duyệt, kế toán hoàn) là bao lâu; tính theo giờ/ngày làm việc hay ngày lịch; quá hạn thì nhắc ai?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: một thời hạn tổng từ lúc gửi đến lúc hoàn / thời hạn riêng cho từng bước / thời hạn khác nhau cho đơn thường và đơn lớn. Cần giá trị cụ thể từ nghiệp vụ.
- Hỏi ai: CSKH (Lan), Kế toán (Minh)

## Q-018 [MED][MISSING][Loại D] Nội dung lưu vết và ai được xem
- Nguồn: S-010 ("mọi thao tác duyệt/từ chối phải lưu vết")
- Vì sao quan trọng: cần biết phải ghi gì để đáp ứng yêu cầu pháp chế.
- Câu hỏi: Lưu vết gồm những thông tin gì, chỉ thao tác duyệt/từ chối hay cả gửi, hủy, hoàn tiền? Ai được xem?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Ghi cho mọi lần đổi trạng thái (gửi, duyệt, từ chối, hủy, hoàn tiền): người thực hiện, vai trò, thời điểm, trạng thái trước/sau, lý do (nếu có); không ai sửa/xóa được; Quản lý, Kế toán và Pháp chế được xem.
- Hỏi ai: Pháp chế (Trang)

## Q-019 [MED][MISSING][Loại V] Thời gian lưu giữ lưu vết
- Nguồn: S-017 (Pháp chế sẽ kiểm tra với compliance)
- Vì sao quan trọng: yêu cầu tuân thủ; đang chờ kết quả từ compliance.
- Câu hỏi: Lưu vết duyệt/từ chối phải được giữ bao lâu?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: theo thời hạn lưu chứng từ kế toán / theo thời hạn quy định của compliance / vĩnh viễn. Cần giá trị cụ thể từ Pháp chế.
- Hỏi ai: Pháp chế (Trang)

## Q-020 [MED][MISSING][Loại D] Cách tính thời hạn 7 ngày
- Nguồn: S-004
- Vì sao quan trọng: quyết định ca biên (gửi đúng ngày thứ 7, cuối ngày).
- Câu hỏi: "7 ngày từ ngày giao" tính theo ngày lịch hay ngày làm việc; ngày giao là ngày thứ 0 hay thứ 1; hết hạn vào thời điểm nào, theo giờ Việt Nam?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] 7 ngày lịch, ngày giao là ngày 0, hết hạn lúc 23:59 ngày thứ 7 theo giờ Việt Nam; ngày giao lấy theo xác nhận giao hàng thành công.
- Hỏi ai: CSKH (Lan)

## Q-021 [MED][MISSING][Loại D] Kênh gửi yêu cầu và khách không có tài khoản
- Nguồn: S-003 ("khách tự gửi")
- Vì sao quan trọng: quyết định phạm vi kênh và cách xác minh người gửi.
- Câu hỏi: Khách gửi qua web, ứng dụng di động, hay cả hai? Khách mua không đăng nhập có gửi được không? CSKH có được gửi thay khách (qua hotline) không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Gửi qua web và ứng dụng, chỉ khách đã đăng nhập và là chủ đơn; CSKH không gửi thay trong phase này.
- Hỏi ai: Product Owner

## Q-022 [MED][MISSING][Loại D] Đối soát với sổ cuối ngày
- Nguồn: S-014
- Vì sao quan trọng: chưa rõ "sổ cuối ngày" là gì và cần thông tin gì để đối soát, nên không kiểm thử được.
- Câu hỏi: Sổ cuối ngày là sổ nào; mỗi khoản hoàn cần cung cấp những thông tin gì; "ngày" chốt theo thời điểm nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Cuối mỗi ngày Kế toán xem được danh sách các khoản đã hoàn trong ngày (mã yêu cầu, mã đơn, số tiền, phương thức hoàn, mã giao dịch, thời điểm hoàn, người thực hiện), chốt ngày theo 00:00–23:59 giờ Việt Nam.
- Hỏi ai: Kế toán (Minh)

## Q-023 [MED][MISSING][Loại D] Kế toán phát hiện sai sau khi đã duyệt
- Nguồn: S-003, AS-04
- Vì sao quan trọng: thiếu luồng khi Kế toán không đồng ý thực hiện hoàn.
- Câu hỏi: Kế toán có được từ chối hoặc trả yêu cầu đã duyệt về CSKH không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Kế toán được trả về CSKH kèm lý do (không từ chối trực tiếp với khách); thao tác này cũng được lưu vết.
- Hỏi ai: Kế toán (Minh), CSKH (Lan)

## Q-024 [MED][MISSING][Loại D] Xác nhận phạm vi phase này chỉ hoàn toàn phần
- Nguồn: S-015 ("hoàn một phần ... phase sau"), AS-02
- Vì sao quan trọng: quyết định khách có được chọn sản phẩm/số tiền khi gửi yêu cầu không.
- Câu hỏi: Phase này chỉ cho hoàn toàn bộ đơn, khách không chọn được từng sản phẩm hay số tiền?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Đúng, chỉ hoàn toàn bộ đơn; hoàn một phần ghi nhận cho phase sau.
- Hỏi ai: Product Owner (Hùng)

## Câu hỏi LOW (rút gọn, trả lời nếu có thời gian)
- L-01: Hai nhân viên CSKH cùng mở một yêu cầu thì sao (người sau thấy đã có người xử lý)?
- L-02: Khách có phải đính kèm ảnh/bằng chứng khi gửi yêu cầu không?
- L-03: Có giới hạn số yêu cầu hoàn một khách được gửi trong một khoảng thời gian không (Loại V)?
- L-04: Bổ sung "COD", "Hoàn một phần", "Sổ cuối ngày" vào glossary.
- L-05: Thông báo gửi bằng ngôn ngữ nào (chỉ tiếng Việt hay theo ngôn ngữ khách chọn)?

## Tóm tắt

| Loại lỗi | HIGH | MED | LOW | Tổng |
|----------|------|-----|-----|------|
| CONFLICT | 2 | 0 | 0 | 2 |
| AMBIGUITY | 2 | 1 | 0 | 3 |
| MISSING | 7 | 10 | 5 | 22 |
| UNTESTABLE | 1 | 1 | 0 | 2 |
| **Tổng** | **12** | **12** | **5** | **29** |

| Loại câu hỏi | Số lượng (Q-001..Q-024) |
|--------------|-------------------------|
| Loại V (bắt buộc giá trị cụ thể) | 4 (Q-002, Q-003, Q-017, Q-019) |
| Loại D (có thể trả lời "OK") | 20 |
