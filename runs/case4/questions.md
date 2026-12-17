# Questions — case4
Hướng dẫn: điền đáp án vào runs/case4/answers.md, mỗi dòng "Q-001: <đáp án>".
- Câu Loại D: có thể gõ "OK" để chấp nhận gợi ý.
- Câu Loại V: BẮT BUỘC ghi giá trị cụ thể ("OK" không được chấp nhận).

Ghi chú chung: toàn bộ yêu cầu đến từ một email ngắn của Ban giám đốc (S-001..S-015), không có tài liệu nghiệp vụ chi tiết. Phần lớn câu hỏi dưới đây chặn việc viết ticket.

## Q-001 [HIGH][CONFLICT][Loại D] Lưu dữ liệu khách "vĩnh viễn" nhưng phải xóa trong 24 giờ khi khách yêu cầu
- Nguồn: S-012 ("Dữ liệu khách hàng thì lưu vĩnh viễn để tiện phân tích"), S-013 ("Khi khách yêu cầu xóa dữ liệu thì xóa ngay trong vòng 24 giờ")
- Vì sao quan trọng: hai yêu cầu loại trừ nhau; không chốt thì không thể viết quy tắc lưu trữ, quy trình xóa và kiểm thử báo cáo sau khi xóa.
- Câu hỏi: Khi khách yêu cầu xóa, quy tắc nào thắng? Phần dữ liệu nào bị xóa hẳn, phần nào được giữ lại để phân tích (và giữ dưới dạng nào)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Yêu cầu xóa của khách được ưu tiên: thông tin nhận diện khách (tên, liên hệ, tài khoản nhận tiền...) bị xóa hoặc thay bằng dữ liệu không thể nhận diện; số liệu hoàn tiền (số tiền, ngày, lý do, trạng thái) được giữ lại ở dạng ẩn danh để phân tích. "Lưu vĩnh viễn" (S-012) chỉ áp dụng cho dữ liệu đã ẩn danh hoặc của khách không yêu cầu xóa.
- Hỏi ai: Ban giám đốc + Pháp chế

## Q-002 [HIGH][MISSING][Loại V] Thời hạn lưu dữ liệu cá nhân của khách
- Nguồn: S-012 ("vĩnh viễn"), S-013
- Vì sao quan trọng: lưu dữ liệu cá nhân không thời hạn thường mâu thuẫn với quy định bảo vệ dữ liệu cá nhân; cần mốc rõ để kiểm thử.
- Câu hỏi: Ngoài trường hợp khách yêu cầu xóa, dữ liệu cá nhân của khách được giữ bao lâu? Dữ liệu hoàn tiền phục vụ kế toán/đối soát có thời hạn giữ bắt buộc riêng không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: giữ vĩnh viễn đúng như S-012 (cần Pháp chế xác nhận hợp lệ) / giữ trong một số năm cố định rồi ẩn danh / giữ theo thời hạn mà quy định kế toán, thuế yêu cầu. Cần giá trị cụ thể.
- Hỏi ai: Pháp chế + Kế toán

## Q-003 [HIGH][CONFLICT][Loại V] Độ trễ dữ liệu trên báo cáo: "real-time" hay "cuối ngày"
- Nguồn: S-015 ("Báo cáo cập nhật real-time, nhưng chỉ cần cuối ngày là được"), liên quan S-003, S-004
- Vì sao quan trọng: quyết định cách tổng hợp số liệu và cách tester kiểm tra số liệu mới có xuất hiện hay chưa.
- Câu hỏi: Một yêu cầu hoàn tiền vừa phát sinh phải xuất hiện trên báo cáo chậm nhất sau bao lâu? Nếu cập nhật theo ngày thì chốt vào mấy giờ, theo múi giờ nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để chọn giá trị. Các phương án: gần như tức thời / cập nhật định kỳ theo số phút hoặc giờ cố định / cập nhật một lần mỗi ngày vào một giờ chốt. Nên kèm hiển thị "thời điểm cập nhật gần nhất" trên báo cáo. Cần giá trị cụ thể.
- Hỏi ai: Ban giám đốc

## Q-004 [HIGH][MISSING][Loại D] Báo cáo hoàn tiền gồm những thông tin gì
- Nguồn: S-002, S-009 ("v.v.")
- Vì sao quan trọng: không có danh sách cột/chỉ số thì không thể thiết kế hay kiểm thử báo cáo.
- Câu hỏi: Báo cáo hiển thị danh sách từng yêu cầu hoàn tiền, số liệu tổng hợp, hay cả hai? Gồm những cột/chỉ số nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Cả hai. Danh sách: mã yêu cầu, mã đơn, khách hàng, số tiền xin hoàn, số tiền đã hoàn, lý do, trạng thái, ngày tạo, ngày xử lý, người duyệt. Tổng hợp: số yêu cầu và tổng tiền hoàn theo trạng thái và theo kỳ được lọc.
- Hỏi ai: Ban giám đốc + Trưởng CSKH

## Q-005 [HIGH][AMBIGUITY][Loại D] "Quản lý" là ai và ai khác được xem báo cáo
- Nguồn: S-002, S-006, S-014 ("Chỉ ai có quyền mới được xem")
- Vì sao quan trọng: quyết định phân quyền; không rõ thì không viết được kịch bản "người không có quyền bị từ chối".
- Câu hỏi: "Quản lý" có phải là Quản lý CSKH không? Những vai trò nào được xem báo cáo, vai trò nào được xuất file, và ai là người cấp/thu hồi quyền?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Quản lý CSKH và Ban giám đốc được xem và xuất file; nhân viên CSKH và các vai trò khác không được xem. Việc cấp/thu hồi quyền do Trưởng CSKH đề nghị và được ghi nhận lại.
- Hỏi ai: Ban giám đốc

## Q-006 [HIGH][AMBIGUITY][Loại D] Phạm vi của "xem tất cả"
- Nguồn: S-006 ("Quản lý có thể xem tất cả")
- Vì sao quan trọng: quyết định dữ liệu nào hiển thị cho từng người; ảnh hưởng phân quyền và bảo vệ dữ liệu cá nhân.
- Câu hỏi: "Tất cả" là tất cả yêu cầu hoàn tiền ở mọi trạng thái (kể cả bị từ chối, đã hủy), mọi kênh bán, mọi khoảng thời gian, hay chỉ trong phạm vi bộ phận/khu vực mà quản lý phụ trách?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Mọi yêu cầu hoàn tiền ở mọi trạng thái và mọi kênh, không giới hạn theo bộ phận; khách đã yêu cầu xóa dữ liệu thì hiển thị ở dạng ẩn danh (theo Q-001).
- Hỏi ai: Ban giám đốc

## Q-007 [HIGH][MISSING][Loại D] Hiển thị và che dữ liệu cá nhân trên báo cáo và file xuất
- Nguồn: S-010 ("Hệ thống phải bảo mật"), S-012, S-014
- Vì sao quan trọng: báo cáo hoàn tiền chứa thông tin liên hệ và có thể cả tài khoản nhận tiền của khách; file xuất dễ bị chia sẻ ra ngoài.
- Câu hỏi: Báo cáo có hiển thị thông tin cá nhân của khách (tên, số điện thoại, email, thông tin tài khoản/thẻ nhận hoàn tiền) không? Nếu có, ai thấy đầy đủ, ai chỉ thấy một phần? File xuất có áp dụng cùng quy tắc không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Báo cáo chỉ hiển thị tên và mã khách; số điện thoại, email bị che một phần; không hiển thị thông tin tài khoản/thẻ nhận tiền. File xuất áp dụng đúng quy tắc che như trên màn hình.
- Hỏi ai: Ban giám đốc + Pháp chế

## Q-008 [HIGH][MISSING][Loại D] Phạm vi tính năng xóa dữ liệu khách
- Nguồn: S-002, S-013
- Vì sao quan trọng: email gộp yêu cầu báo cáo và yêu cầu xóa dữ liệu; cần biết có làm quy trình xóa trong đợt này không để tách ticket.
- Câu hỏi: Việc tiếp nhận và xử lý yêu cầu xóa dữ liệu của khách có thuộc phạm vi đợt này không, hay chỉ cần báo cáo hoàn tiền tôn trọng kết quả xóa đã có ở nơi khác?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Tách thành một nhóm yêu cầu riêng; đợt này báo cáo chỉ cần không còn hiển thị thông tin nhận diện của khách đã được xóa. Quy trình tiếp nhận yêu cầu xóa làm ở một đợt riêng.
- Hỏi ai: Ban giám đốc / Product Owner

## Q-009 [HIGH][MISSING][Loại D] Quy trình tiếp nhận và xử lý yêu cầu xóa dữ liệu
- Nguồn: S-013
- Vì sao quan trọng: nguồn chỉ nêu hạn 24 giờ, không nêu ai làm, qua kênh nào, xác minh ra sao; thiếu luồng ngoại lệ.
- Câu hỏi: Khách gửi yêu cầu xóa qua kênh nào (web, app, hotline, email)? Có xác minh danh tính không? Ai thực hiện xóa? Khách có nhận thông báo kết quả không? Có trường hợp được từ chối/hoãn xóa không (ví dụ đang có yêu cầu hoàn tiền chưa xong)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Nhận qua web, app và hotline; xác minh bằng tài khoản đã đăng nhập hoặc thông tin liên hệ đã đăng ký; CSKH tiếp nhận, hệ thống thực hiện xóa; khách nhận thông báo khi hoàn tất. Nếu khách còn yêu cầu hoàn tiền đang xử lý thì báo cho khách và xóa ngay sau khi hoàn tất.
- Hỏi ai: Trưởng CSKH + Pháp chế

## Q-010 [HIGH][AMBIGUITY][Loại D] "Xóa ngay trong vòng 24 giờ" tính từ lúc nào
- Nguồn: S-013
- Vì sao quan trọng: "ngay" và "24 giờ" là hai mức khác nhau; tester cần mốc bắt đầu đo.
- Câu hỏi: 24 giờ tính từ lúc khách gửi yêu cầu hay từ lúc xác minh xong? Có tính cả ngày nghỉ, lễ không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] 24 giờ (S-013) tính theo giờ liên tục, kể cả ngày nghỉ, từ thời điểm hệ thống ghi nhận yêu cầu hợp lệ của khách; "ngay" hiểu là "không muộn hơn 24 giờ".
- Hỏi ai: Pháp chế

## Q-011 [MED][AMBIGUITY][Loại D] Các tiêu chí lọc báo cáo
- Nguồn: S-007 ("lọc theo nhiều tiêu chí")
- Vì sao quan trọng: không liệt kê được thì không viết được kịch bản kiểm thử.
- Câu hỏi: Cần lọc theo những tiêu chí nào? Các tiêu chí kết hợp đồng thời ("và") hay chọn một trong các tiêu chí?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Khoảng ngày (ngày tạo yêu cầu), trạng thái, lý do hoàn tiền, khoảng số tiền, kênh bán, người duyệt; các tiêu chí kết hợp đồng thời. Mặc định hiển thị tháng hiện tại.
- Hỏi ai: Trưởng CSKH

## Q-012 [MED][AMBIGUITY][Loại D] Xuất file: định dạng và nội dung
- Nguồn: S-008 ("xuất file")
- Vì sao quan trọng: quyết định kết quả quan sát được khi kiểm thử chức năng xuất.
- Câu hỏi: Xuất ra định dạng nào? File chứa đúng dữ liệu đang lọc trên màn hình hay toàn bộ? Gồm danh sách chi tiết, số tổng hợp, hay cả hai?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Xuất Excel; nội dung đúng theo bộ lọc đang áp dụng; gồm danh sách chi tiết và một phần tổng hợp; tên file có thời điểm xuất; áp dụng quy tắc che dữ liệu theo Q-007.
- Hỏi ai: Trưởng CSKH

## Q-013 [MED][MISSING][Loại V] Giới hạn khi xuất file
- Nguồn: S-008, S-011
- Vì sao quan trọng: cần biết hành vi khi người dùng xuất khối lượng lớn (chặn, cảnh báo, hay gửi sau).
- Câu hỏi: Mỗi lần xuất được tối đa bao nhiêu dòng hoặc khoảng thời gian dài nhất bao nhiêu? Vượt giới hạn thì xử lý thế nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: không giới hạn / giới hạn theo số dòng / giới hạn theo độ dài khoảng thời gian; khi vượt thì báo lỗi yêu cầu thu hẹp bộ lọc hoặc gửi file sau qua email. Cần giá trị cụ thể.
- Hỏi ai: Trưởng CSKH

## Q-014 [MED][UNTESTABLE][Loại V] "Load dưới 1 giây" đo cho trường hợp nào
- Nguồn: S-004 ("load dưới 1 giây"), S-003
- Vì sao quan trọng: con số 1 giây có trong nguồn nhưng chưa rõ đo khi nào nên không kiểm thử được.
- Câu hỏi: 1 giây áp dụng cho thao tác nào (mở báo cáo, áp bộ lọc, xuất file)? Với khối lượng dữ liệu khoảng bao nhiêu yêu cầu hoàn tiền, và bao nhiêu phần trăm số lần phải đạt?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Giữ 1 giây (S-004) cho mở báo cáo và áp bộ lọc; xuất file không áp dụng mức này. Khối lượng dữ liệu và tỷ lệ số lần đạt chưa có cơ sở: phương án là theo khối lượng hiện tại / theo khối lượng dự kiến vài năm tới; đạt ở mọi lần / đạt ở phần lớn số lần. Cần giá trị cụ thể.
- Hỏi ai: Ban giám đốc

## Q-015 [MED][UNTESTABLE][Loại V] "Lượng người dùng lớn" là bao nhiêu
- Nguồn: S-011
- Vì sao quan trọng: báo cáo dành cho quản lý nên số người dùng thường nhỏ; cần số cụ thể để kiểm thử tải.
- Câu hỏi: Có bao nhiêu người dùng báo cáo, và tối đa bao nhiêu người dùng cùng lúc mà vẫn phải đạt mức 1 giây ở Q-014?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: theo số quản lý hiện có / theo số dự kiến khi mở rộng / một mức tối đa cố định. Cần giá trị cụ thể.
- Hỏi ai: Ban giám đốc

## Q-016 [MED][MISSING][Loại V] Ghi nhận lịch sử truy cập và xóa dữ liệu
- Nguồn: S-010, S-013, S-014 (không nêu)
- Vì sao quan trọng: báo cáo chứa dữ liệu khách; việc xóa theo yêu cầu cần có bằng chứng đã thực hiện đúng hạn.
- Câu hỏi: Có cần ghi lại ai xem báo cáo, ai xuất file (với bộ lọc gì), ai được cấp/thu hồi quyền, và việc xóa dữ liệu của khách (ai, lúc nào) không? Ai được xem lịch sử này và giữ bao lâu?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Ghi lại các hành động trên, Ban giám đốc và Pháp chế được xem. Thời gian giữ chưa có cơ sở: phương án là theo thời hạn lưu dữ liệu ở Q-002 / một số năm cố định / theo yêu cầu của Pháp chế. Cần giá trị cụ thể.
- Hỏi ai: Pháp chế

## Q-017 [MED][UNTESTABLE][Loại D] "Hệ thống phải bảo mật" cụ thể là gì
- Nguồn: S-010
- Vì sao quan trọng: câu chung chung không thể kiểm thử.
- Câu hỏi: Ngoài phân quyền (Q-005), che dữ liệu (Q-007) và ghi lịch sử (Q-016), còn yêu cầu bảo mật nào khác? Có quy định bảo vệ dữ liệu cá nhân hay tiêu chuẩn nội bộ nào bắt buộc áp dụng?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Bảo mật được hiểu là đủ ba nhóm Q-005, Q-007, Q-016, cộng với việc chỉ người đăng nhập bằng tài khoản công ty mới truy cập được; Pháp chế xác nhận quy định bảo vệ dữ liệu cá nhân áp dụng.
- Hỏi ai: Pháp chế + Ban giám đốc

## Q-018 [MED][AMBIGUITY][Loại D] Yêu cầu dùng một công nghệ cụ thể là bắt buộc hay chỉ là mong muốn
- Nguồn: S-003 ("Cần dùng Redis cache cho nhanh"), S-004, S-015
- Vì sao quan trọng: yêu cầu chỉ định cách làm thay vì kết quả; nếu là bắt buộc thì phải tuân theo, nếu không thì nhóm kỹ thuật tự chọn cách đạt Q-014 và Q-003.
- Câu hỏi: Việc chỉ định công nghệ này là ràng buộc bắt buộc của công ty, hay mục tiêu thật chỉ là "báo cáo mở nhanh" (S-004)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Coi là mong muốn về tốc độ, không phải ràng buộc; yêu cầu chỉ ghi kết quả cần đạt (Q-014) và độ trễ dữ liệu (Q-003), nhóm kỹ thuật tự chọn cách làm.
- Hỏi ai: Ban giám đốc + Trưởng nhóm kỹ thuật

## Q-019 [MED][AMBIGUITY][Loại D] "v.v." còn những chức năng nào
- Nguồn: S-009
- Vì sao quan trọng: phạm vi mở khiến không thể chốt đủ yêu cầu.
- Câu hỏi: Ngoài xem, lọc, xuất file, còn chức năng nào bắt buộc (biểu đồ, so sánh giữa các kỳ, sắp xếp, xem chi tiết từng yêu cầu)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Đợt này chỉ gồm xem, lọc, sắp xếp, xem chi tiết từng yêu cầu và xuất file; các chức năng khác đưa sang đợt sau.
- Hỏi ai: Ban giám đốc

## Q-020 [MED][MISSING][Loại D] Quy tắc ngày, múi giờ, tiền tệ trên báo cáo
- Nguồn: S-002, S-015 (không nêu)
- Vì sao quan trọng: ảnh hưởng số liệu tổng hợp theo ngày/kỳ và cách đối chiếu.
- Câu hỏi: Báo cáo xếp một yêu cầu vào ngày nào (ngày tạo, ngày duyệt hay ngày tiền được hoàn)? Theo múi giờ nào? Số tiền hiển thị theo đơn vị tiền nào và làm tròn thế nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Theo ngày tạo yêu cầu, giờ Việt Nam; số tiền theo VND, không có phần lẻ.
- Hỏi ai: Kế toán + Trưởng CSKH

## Q-021 [LOW][UNTESTABLE][Loại D] "Thân thiện và dễ dùng" được đánh giá thế nào
- Nguồn: S-005
- Vì sao quan trọng: không đo được nên không có tiêu chí nghiệm thu.
- Câu hỏi: Chấp nhận yêu cầu này bằng cách nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Nghiệm thu bằng buổi dùng thử với quản lý thực tế: họ tự hoàn thành các thao tác chính (lọc, xem chi tiết, xuất file) mà không cần hướng dẫn; không đặt chỉ số riêng.
- Hỏi ai: Product Owner

Các câu LOW rút gọn:
- Q-022 [LOW][MISSING][Loại D] Nền tảng sử dụng: chỉ trên máy tính hay cả điện thoại? Gợi ý: [ĐỀ XUẤT - chưa xác nhận] chỉ trên trình duyệt máy tính. Hỏi ai: Ban giám đốc.
- Q-023 [LOW][MISSING][Loại D] Khi không có dữ liệu phù hợp bộ lọc hoặc không tải được dữ liệu thì hiển thị gì? Gợi ý: [ĐỀ XUẤT - chưa xác nhận] báo "Không có dữ liệu phù hợp" / báo lỗi kèm thời điểm cập nhật gần nhất, không hiển thị số liệu cũ mà không ghi chú. Hỏi ai: Product Owner.
- Q-024 [LOW][MISSING][Loại D] File đã xuất trước khi khách yêu cầu xóa dữ liệu có cần thu hồi/xử lý không? Gợi ý: [ĐỀ XUẤT - chưa xác nhận] không thu hồi được file đã tải, nhưng nhắc người xuất trong quy định nội bộ và ghi rõ trong lịch sử xuất (Q-016). Hỏi ai: Pháp chế.

## Tóm tắt

| Loại lỗi | HIGH | MED | LOW | Tổng |
|----------|------|-----|-----|------|
| CONFLICT | 2 | 0 | 0 | 2 |
| AMBIGUITY | 3 | 4 | 0 | 7 |
| MISSING | 5 | 3 | 3 | 11 |
| UNTESTABLE | 0 | 3 | 1 | 4 |
| **Tổng** | **10** | **10** | **4** | **24** |

| Loại câu | Số lượng |
|----------|----------|
| Loại V (bắt buộc ghi giá trị) | 6 (Q-002, Q-003, Q-013, Q-014, Q-015, Q-016) |
| Loại D (có thể "OK") | 18 |
