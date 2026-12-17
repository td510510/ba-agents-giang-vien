# Questions — case3
Hướng dẫn: điền đáp án vào runs/case3/answers.md, mỗi dòng "Q-001: <đáp án>".
- Câu Loại D: có thể gõ "OK" để chấp nhận gợi ý.
- Câu Loại V: BẮT BUỘC ghi giá trị cụ thể ("OK" không được chấp nhận).

## Q-001 [HIGH][AMBIGUITY][Loại D] Hiệu lực của bảng quy tắc ghi tay từ kế toán
- Nguồn: S-006, S-007, S-008, S-009 (ghi chú tay, không ngày, không rõ người viết)
- Vì sao quan trọng: toàn bộ luồng phân cấp duyệt và quy tắc phí vận chuyển dựa vào ghi chú này; nếu không còn hiệu lực thì phải làm lại phần duyệt.
- Câu hỏi: Bảng quy tắc ghi tay (ngưỡng 500.000đ / 3.000.000đ và quy tắc phí vận chuyển khi "đổi ý") có phải là quy định hiện hành đã được phê duyệt không, và ai là người chịu trách nhiệm về nó?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Coi là quy định hiện hành, nhưng cần Kế toán trưởng xác nhận bằng văn bản và ghi tên người chịu trách nhiệm.
- Hỏi ai: Kế toán trưởng

## Q-002 [HIGH][MISSING][Loại D] Tự động hoàn tiền khi giao thất bại 2 lần
- Nguồn: S-002 (câu hỏi của Minh), S-003 ("để mình hỏi lại", chưa chốt)
- Vì sao quan trọng: nếu có, đây là một luồng riêng không cần khách yêu cầu, ảnh hưởng phạm vi và cách áp ngưỡng duyệt.
- Câu hỏi: Đơn giao thất bại 2 lần có được tự động hoàn tiền mà không cần khách yêu cầu không? Nếu có, khoản hoàn này có còn phải qua CSKH/Quản lý CSKH duyệt theo ngưỡng không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa đưa vào phạm vi đợt này; mọi hoàn tiền vẫn đi qua yêu cầu và duyệt theo ngưỡng. Nếu đưa vào, hệ thống tự tạo yêu cầu hoàn tiền và vẫn áp ngưỡng duyệt như S-006 đến S-008.
- Hỏi ai: Hùng / Product Owner

## Q-003 [HIGH][AMBIGUITY][Loại D] "Giá trị đơn" dùng để chia ngưỡng duyệt là gì
- Nguồn: S-006, S-007, S-008 (chỉ ghi "Đơn dưới/từ/trên ...")
- Vì sao quan trọng: cùng một yêu cầu có thể rơi vào cấp duyệt khác nhau tùy cách tính.
- Câu hỏi: Ngưỡng 500.000đ / 3.000.000đ tính theo tổng giá trị đơn hàng hay theo số tiền xin hoàn? Có tính phí vận chuyển vào không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Tính theo số tiền thực tế đề nghị hoàn cho khách (bao gồm phí vận chuyển nếu khoản đó được hoàn).
- Hỏi ai: Kế toán trưởng

## Q-004 [HIGH][AMBIGUITY][Loại D] Ý nghĩa của "CSKH duyệt luôn"
- Nguồn: S-006
- Vì sao quan trọng: quyết định đơn dưới 500.000đ có cần người thao tác duyệt hay hệ thống tự chấp nhận.
- Câu hỏi: "Duyệt luôn" nghĩa là yêu cầu được tự động chấp nhận, hay vẫn phải có một nhân viên CSKH bấm duyệt (chỉ là không cần ghi lý do)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Vẫn do một nhân viên CSKH duyệt, không bắt buộc ghi lý do (khác với S-007).
- Hỏi ai: Trưởng CSKH

## Q-005 [HIGH][MISSING][Loại D] Ai tạo yêu cầu hoàn tiền và qua kênh nào
- Nguồn: không có (S-002 chỉ ngầm nhắc "khách yêu cầu")
- Vì sao quan trọng: quyết định người khởi tạo, điểm bắt đầu quy trình và phạm vi kênh cần hỗ trợ.
- Câu hỏi: Khách tự gửi yêu cầu hoàn tiền (trên web/app) hay chỉ liên hệ CSKH (hotline/chat) để CSKH tạo thay? Khách mua không đăng nhập (vãng lai) có gửi được không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Khách đăng nhập gửi trên web và app; CSKH được tạo thay khi khách gọi hotline; khách vãng lai liên hệ CSKH để tạo thay.
- Hỏi ai: Product Owner

## Q-006 [HIGH][MISSING][Loại D] Đơn ở trạng thái nào thì được yêu cầu hoàn tiền
- Nguồn: S-001 (chỉ định nghĩa "đã giao" = DELIVERED)
- Vì sao quan trọng: điều kiện đủ để mở yêu cầu; thiếu thì không viết được tiêu chí chấp nhận.
- Câu hỏi: Chỉ đơn ở trạng thái "Đã giao" (DELIVERED) mới được yêu cầu hoàn tiền, hay cả đơn đã thanh toán nhưng chưa giao/giao thất bại/đã hủy? Đơn thanh toán khi nhận hàng (COD) có thuộc phạm vi không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chỉ đơn đã thanh toán và ở trạng thái "Đã giao"; đơn COD đã thanh toán khi nhận cũng được áp dụng.
- Hỏi ai: Product Owner

## Q-007 [HIGH][MISSING][Loại V] Thời hạn được gửi yêu cầu hoàn tiền
- Nguồn: không có
- Vì sao quan trọng: điều kiện chặn/cho phép gửi yêu cầu; là ranh giới phải kiểm thử.
- Câu hỏi: Khách được gửi yêu cầu trong bao nhiêu ngày, tính từ mốc nào (ngày chuyển sang "Đã giao" theo S-001 hay ngày thanh toán)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: một số ngày cố định kể từ ngày giao / khác nhau theo lý do hoàn (đổi ý ngắn hơn lỗi hàng) / theo nhóm sản phẩm. Cần giá trị cụ thể.
- Hỏi ai: Product Owner / Kế toán trưởng

## Q-008 [HIGH][MISSING][Loại D] Luồng duyệt đơn trên 3.000.000đ
- Nguồn: S-008
- Vì sao quan trọng: quyết định số bước duyệt và ai thấy yêu cầu trước.
- Câu hỏi: Yêu cầu trên 3.000.000đ đi thẳng tới Quản lý CSKH, hay CSKH kiểm tra trước rồi chuyển lên Quản lý? Quản lý CSKH có được duyệt cả yêu cầu nhỏ hơn không? Có bắt buộc ghi lý do không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] CSKH kiểm tra và đề xuất, sau đó chuyển Quản lý CSKH quyết định; bắt buộc ghi lý do (giống mức S-007); Quản lý CSKH được duyệt mọi mức.
- Hỏi ai: Trưởng CSKH

## Q-009 [HIGH][MISSING][Loại D] Vòng đời trạng thái của yêu cầu hoàn tiền
- Nguồn: không có
- Vì sao quan trọng: cần danh sách trạng thái và trạng thái cuối để thiết kế luồng và kiểm thử.
- Câu hỏi: Yêu cầu hoàn tiền có các trạng thái nào, trạng thái nào là cuối? Khách có được hủy yêu cầu đang chờ duyệt không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chờ duyệt → Đã duyệt → Đang hoàn tiền → Đã hoàn tiền (cuối); nhánh Bị từ chối (cuối), Khách đã hủy (cuối, chỉ khi còn Chờ duyệt), Hoàn tiền thất bại (quay lại Đang hoàn tiền khi xử lý lại).
- Hỏi ai: Product Owner

## Q-010 [HIGH][MISSING][Loại D] Hoàn tiền về đâu và ai thực hiện chuyển tiền
- Nguồn: S-004 (nhắc dữ liệu thẻ/tài khoản ngân hàng, không nói cách hoàn)
- Vì sao quan trọng: quyết định dữ liệu cần thu thập (nhất là đơn COD) và vai trò thực hiện sau khi duyệt.
- Câu hỏi: Tiền hoàn về phương thức thanh toán gốc hay vào tài khoản ngân hàng khách cung cấp? Sau khi duyệt, ai thực hiện việc chuyển tiền (tự động, CSKH hay Kế toán)?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Hoàn về phương thức thanh toán gốc; đơn COD thì khách cung cấp tài khoản ngân hàng; Kế toán thực hiện/đối soát chuyển tiền sau khi duyệt.
- Hỏi ai: Kế toán trưởng

## Q-011 [HIGH][MISSING][Loại D] Phạm vi che dữ liệu thẻ/tài khoản ngân hàng
- Nguồn: S-004 ("không hiển thị đầy đủ trên giao diện CSKH, chỉ 4 số cuối")
- Vì sao quan trọng: quy định bảo mật; cần biết rõ ai được xem đầy đủ và áp dụng ở đâu.
- Câu hỏi: Quy tắc chỉ hiện 4 số cuối có áp dụng cho cả Quản lý CSKH, Kế toán, file xuất/báo cáo và thông báo gửi khách không? Có vai trò nào được xem đầy đủ không? Có quy định pháp lý về dữ liệu cá nhân nào khác cần tuân thủ?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Áp dụng cho mọi vai trò nội bộ, mọi màn hình, file xuất và thông báo; không ai xem được đầy đủ trên hệ thống, trừ Kế toán khi thực hiện chuyển tiền (nếu Q-010 cần).
- Hỏi ai: Trang / Compliance

## Q-012 [HIGH][MISSING][Loại V] Thời gian lưu nhật ký truy cập dữ liệu thẻ/tài khoản
- Nguồn: S-005 ("tối thiểu 2 năm theo quy định nội bộ (chờ compliance xác nhận lại)")
- Vì sao quan trọng: nguồn ghi rõ chưa chốt; là giá trị pháp lý phải có con số cuối cùng.
- Câu hỏi: Compliance xác nhận thời gian lưu chính thức là bao lâu, theo văn bản quy định nào? Hết hạn thì xóa hay lưu trữ tiếp?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Nguồn đang nêu mức tối thiểu 2 năm (S-005) nhưng chưa được xác nhận. Các phương án: giữ đúng 2 năm rồi xóa / dài hơn theo quy định pháp lý áp dụng / lưu vô thời hạn. Cần giá trị cụ thể từ Compliance.
- Hỏi ai: Compliance

## Q-013 [MED][MISSING][Loại D] Nhật ký truy cập và nhật ký duyệt ghi những gì, ai được xem
- Nguồn: S-005 (chỉ nói "log truy cập dữ liệu này")
- Vì sao quan trọng: cần biết nội dung ghi nhận để kiểm thử và phục vụ kiểm tra/đối soát.
- Câu hỏi: Nhật ký cần ghi những gì (ai xem dữ liệu thẻ, lúc nào, của đơn nào; ai tạo/duyệt/từ chối yêu cầu, số tiền, lý do)? Ai được xem nhật ký?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Ghi người thực hiện, thời điểm, mã đơn/yêu cầu, hành động, số tiền và lý do; chỉ Compliance và Quản lý CSKH được xem; không ai sửa/xóa được.
- Hỏi ai: Compliance

## Q-014 [MED][MISSING][Loại D] Xử lý khi từ chối yêu cầu
- Nguồn: không có
- Vì sao quan trọng: luồng ngoại lệ chính của quy trình duyệt.
- Câu hỏi: Khi từ chối, người duyệt có bắt buộc ghi lý do không, khách có được báo lý do không, và khách có được gửi lại yêu cầu cho cùng đơn không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Bắt buộc ghi lý do từ chối và báo cho khách; khách được gửi lại yêu cầu mới nếu còn trong thời hạn (Q-007).
- Hỏi ai: Trưởng CSKH

## Q-015 [MED][MISSING][Loại D] Danh sách lý do hoàn tiền và ai xác định lý do "đổi ý"
- Nguồn: S-007 ("ghi nhận lý do bắt buộc"), S-009 ("đổi ý")
- Vì sao quan trọng: lý do quyết định có hoàn phí vận chuyển; nếu lý do nhập tự do thì không áp được S-009.
- Câu hỏi: Lý do hoàn tiền chọn từ danh sách cố định (gồm những lý do nào) hay nhập tự do? Ai chọn lý do (khách hay CSKH), và CSKH có được đổi lý do khách chọn không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chọn từ danh sách cố định (ví dụ: đổi ý, hàng lỗi, giao sai hàng, giao thất bại, khác) kèm ghi chú; khách chọn khi gửi, CSKH được điều chỉnh và phải ghi chú.
- Hỏi ai: Trưởng CSKH / Kế toán trưởng

## Q-016 [MED][MISSING][Loại D] Phí vận chuyển với các lý do khác "đổi ý" và hoàn một phần
- Nguồn: S-009
- Vì sao quan trọng: quyết định cách tính số tiền hoàn.
- Câu hỏi: Với lý do khác "đổi ý", phí vận chuyển có được hoàn không? Có cho hoàn một phần đơn (chỉ vài sản phẩm) không, và khi đó phí vận chuyển xử lý thế nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Hoàn phí vận chuyển với mọi lý do trừ "đổi ý"; cho hoàn một phần, phí vận chuyển chỉ hoàn khi hoàn toàn bộ đơn.
- Hỏi ai: Kế toán trưởng

## Q-017 [MED][MISSING][Loại D] Nhiều yêu cầu cho cùng một đơn và việc chia nhỏ để né ngưỡng
- Nguồn: S-006, S-007, S-008
- Vì sao quan trọng: nếu không cộng dồn, có thể chia nhỏ yêu cầu để tránh cấp Quản lý duyệt.
- Câu hỏi: Một đơn có được nhiều yêu cầu hoàn tiền (cùng lúc hoặc lần lượt) không? Nếu có, ngưỡng duyệt tính theo từng yêu cầu hay cộng dồn mọi khoản đã hoàn của đơn?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chỉ một yêu cầu đang xử lý tại một thời điểm cho mỗi đơn; ngưỡng tính theo tổng cộng dồn đã hoàn và đang xin hoàn của đơn.
- Hỏi ai: Kế toán trưởng

## Q-018 [MED][MISSING][Loại D] Người tạo yêu cầu có được tự duyệt không
- Nguồn: S-006, S-007
- Vì sao quan trọng: kiểm soát nội bộ khi CSKH tạo thay khách rồi tự duyệt.
- Câu hỏi: Nhân viên CSKH tạo yêu cầu thay khách có được tự duyệt chính yêu cầu đó không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Không; yêu cầu do CSKH tạo thay phải do một nhân viên CSKH khác (hoặc Quản lý CSKH) duyệt.
- Hỏi ai: Kế toán trưởng / Trưởng CSKH

## Q-019 [MED][MISSING][Loại V] Thời hạn duyệt và thời hạn tiền về tài khoản khách
- Nguồn: không có
- Vì sao quan trọng: cần mốc đo được để theo dõi trễ hạn và cam kết với khách.
- Câu hỏi: Yêu cầu phải được duyệt trong bao lâu kể từ khi gửi? Tiền phải về tài khoản khách trong bao lâu sau khi duyệt?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: tính theo giờ/ngày làm việc cố định / khác nhau theo cấp duyệt / khác nhau theo phương thức hoàn tiền. Cần giá trị cụ thể.
- Hỏi ai: Trưởng CSKH / Kế toán trưởng

## Q-020 [MED][MISSING][Loại D] Quá hạn duyệt hoặc người duyệt vắng mặt
- Nguồn: S-008
- Vì sao quan trọng: yêu cầu lớn có thể bị treo nếu Quản lý CSKH vắng.
- Câu hỏi: Khi yêu cầu quá thời hạn duyệt (Q-019) hoặc Quản lý CSKH vắng, yêu cầu được chuyển cho ai hoặc nhắc ai?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Nhắc người duyệt khi gần hết hạn; quá hạn thì chuyển cho Quản lý CSKH được chỉ định thay thế.
- Hỏi ai: Trưởng CSKH

## Q-021 [MED][MISSING][Loại D] Chuyển tiền hoàn thất bại
- Nguồn: không có
- Vì sao quan trọng: luồng ngoại lệ khi ngân hàng/cổng thanh toán lỗi hoặc tài khoản khách sai.
- Câu hỏi: Nếu chuyển tiền hoàn thất bại thì ai được báo, có thử lại không, và khách có phải cung cấp lại thông tin tài khoản không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chuyển trạng thái "Hoàn tiền thất bại", báo Kế toán và CSKH; CSKH liên hệ khách xác nhận lại tài khoản rồi thực hiện lại.
- Hỏi ai: Kế toán trưởng

## Q-022 [MED][MISSING][Loại D] Thông báo cho khách
- Nguồn: không có
- Vì sao quan trọng: khách cần biết tiến trình; ảnh hưởng nội dung và thời điểm gửi.
- Câu hỏi: Khách được thông báo ở những thời điểm nào và qua kênh nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Thông báo khi tiếp nhận, khi duyệt/từ chối (kèm lý do) và khi đã hoàn tiền; qua email và thông báo trong app.
- Hỏi ai: Product Owner

## Q-023 [MED][AMBIGUITY][Loại D] Định nghĩa "giao thất bại" (chỉ cần nếu Q-002 là có)
- Nguồn: S-002
- Vì sao quan trọng: quyết định khi nào đếm một lần giao thất bại.
- Câu hỏi: Một lần "giao thất bại" được xác định theo trạng thái nào từ hãng vận chuyển? Đếm 2 lần trên cùng một vận đơn hay tổng các lần giao lại?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Theo trạng thái giao thất bại do hãng vận chuyển gửi về (tương tự cách S-001 dùng trạng thái DELIVERED); đếm tổng số lần trên cùng một đơn.
- Hỏi ai: Hùng / Vận hành

## Q-024 [MED][MISSING][Loại D] Khách báo chưa nhận hàng nhưng hãng vận chuyển báo đã giao
- Nguồn: S-001
- Vì sao quan trọng: "Đã giao" phụ thuộc hoàn toàn vào hãng vận chuyển; cần xử lý khi trạng thái sai hoặc cập nhật chậm.
- Câu hỏi: Khi khách khiếu nại chưa nhận hàng nhưng đơn đã DELIVERED (hoặc trạng thái chưa cập nhật), CSKH xử lý thế nào, có được tạo yêu cầu hoàn tiền không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] CSKH được tạo yêu cầu với lý do "chưa nhận hàng", kèm xác minh với hãng vận chuyển trước khi duyệt.
- Hỏi ai: Trưởng CSKH

## Q-025 [MED][MISSING][Loại D] Vai trò của Kế toán trong quy trình
- Nguồn: S-006 đến S-009 (Kế toán chỉ là người ghi quy tắc)
- Vì sao quan trọng: quyết định có thêm bước/vai trò sau khi duyệt hay không.
- Câu hỏi: Kế toán có tham gia trực tiếp vào quy trình (đối soát, thực hiện chuyển tiền, xem báo cáo hoàn tiền) hay chỉ là bên đặt quy tắc?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Kế toán thực hiện chuyển tiền sau khi duyệt và xem báo cáo hoàn tiền định kỳ.
- Hỏi ai: Kế toán trưởng

## Câu hỏi LOW (rút gọn)
- Q-026 [LOW][MISSING][Loại D] Tiền tệ và làm tròn: chỉ dùng VND, số tiền hoàn làm tròn đến đồng, không có phần lẻ? Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chỉ VND, số nguyên đồng. Hỏi ai: Kế toán trưởng.
- Q-027 [LOW][MISSING][Loại D] Mốc thời gian (thời hạn gửi yêu cầu, hạn duyệt) tính theo giờ Việt Nam và theo ngày lịch hay ngày làm việc? Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Giờ Việt Nam, ngày lịch cho thời hạn của khách, ngày làm việc cho hạn duyệt nội bộ. Hỏi ai: Product Owner.
- Q-028 [LOW][UNTESTABLE][Loại V] Yêu cầu về tốc độ phản hồi và thời gian hoạt động của chức năng hoàn tiền (hiện chưa có nguồn nào nêu). Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Phương án: áp dụng chuẩn chung của hệ thống / đặt mức riêng / không đặt yêu cầu riêng. Cần giá trị cụ thể hoặc xác nhận "áp chuẩn chung". Hỏi ai: Product Owner.
- Q-029 [LOW][MISSING][Loại D] Khách có được xem 4 số cuối thẻ/tài khoản nhận tiền hoàn trong thông báo/trang theo dõi yêu cầu không? Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Có, chỉ 4 số cuối như S-004. Hỏi ai: Trang / Compliance.

## Tóm tắt

| Loại lỗi | HIGH | MED | LOW | Tổng |
|----------|------|-----|-----|------|
| CONFLICT | 0 | 0 | 0 | 0 |
| AMBIGUITY | 3 | 1 | 0 | 4 |
| MISSING | 9 | 12 | 3 | 24 |
| UNTESTABLE | 0 | 0 | 1 | 1 |
| **Tổng** | **12** | **13** | **4** | **29** |

| Loại câu | Số lượng |
|----------|----------|
| Loại D (chấp nhận được bằng "OK") | 25 |
| Loại V (bắt buộc ghi giá trị) | 4 (Q-007, Q-012, Q-019, Q-028) |

Ghi chú: không phát hiện mâu thuẫn trực tiếp giữa các nguồn; các ngưỡng 500.000đ / 3.000.000đ trong S-006 đến S-008 khớp nhau tại các mốc biên (đúng 500.000đ và đúng 3.000.000đ thuộc mức CSKH duyệt có ghi lý do).
