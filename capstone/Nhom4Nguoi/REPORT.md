# Báo cáo nhóm · Mổ xẻ một sự cố

- **Nhóm:** Nhom4Nguoi
- **Thành viên:**
    - Nguyễn Nam Khánh - 2A202603871
    - Hồ Đức Mạnh - 2A202603609
    - Nguyễn Tuấn Kiệt - 2A202603417
    - Bùi Ngọc Vũ - 2A202603463
- **Ca được giao:** Ca 3 · Robodebt (Chính phủ Úc, 2015–2019)

> [!TIP]
> **Viết theo lối "không đổ lỗi"** (blameless): tìm quyết định và quy trình còn thiếu, không tìm người để trách. Ghi chức danh, không ghi tên người.

## Tóm tắt cho lãnh đạo

- **Kết luận:** sự cố xảy ra vì không có quyết định chính thức chặn việc dùng thu nhập năm chia bình quân làm căn cứ lập nợ khi chưa có xác nhận bằng văn bản rằng cách tính này hợp luật.
- **Con số đáng chú ý nhất:** từ cảnh báo pháp lý (11/2014) đến khi dừng (11/2019) là khoảng 5 năm, và riêng tiền hoàn cùng hai khoản dàn xếp đã khoảng 1,33 tỷ AUD (746 + 112 + 475 triệu; nhóm tự cộng các khoản khác nhau về tính chất).
- **Đề nghị:** nếu áp dụng cho một hệ thống tương tự hôm nay, Giám đốc Chính sách Trợ cấp cần phê duyệt Thẻ 1 (bộ ca kiểm thử kèm xác nhận pháp lý) trước ngày 31/01/2027, và không phát hành phiên bản quy tắc mới khi thẻ này chưa chạy.

## Cách đọc nguồn

| Ký hiệu | Nguồn | Mức kiểm chứng |
|---|---|---|
| HS | `docs/ho-so-ca/robodebt.md`, kèm số dòng | Hồ sơ ca trong repo |
| D1–D7 | Dữ kiện đánh số của ca Robodebt trong `docs/lab/lab-ngay-1.html` | Tài liệu lab trong repo |
| TQ | [Overview of Final Report, đăng trên trang APRA](https://www.apra.gov.au/sites/default/files/2024-02/Robodebt%20Royal%20Commision%20-%20Overview%20of%20Final%20Report.pdf) | Bản tổng quan 2 trang, không phải báo cáo gốc; đã đọc toàn văn |
| HRLC | [Tóm tắt phán quyết duyệt dàn xếp ngày 11/06/2021](https://www.hrlc.org.au/case-summaries/2021-9-30-the-federal-court-approves-a-112-million-settlement-for-the-failures-of-the-robodebt-system) | Nguồn thứ cấp; đã đọc trang |
| RC | Royal Commission into the Robodebt Scheme, *Report* (07/07/2023), https://robodebt.royalcommission.gov.au | Báo cáo gốc, **chưa đối chiếu trực tiếp**. Các mốc ghi "RC" mới được kiểm qua tóm tắt tìm kiếm từ nguồn thứ cấp |
| CT | [Canberra Times, về các quyết định của AAT](https://canberratimes.com.au/story/8265616/like-reading-your-own-obituary-leading-robodebt-critic-reacts-to-royal-commission-report) | Nguồn báo chí; mới xem qua tóm tắt tìm kiếm |
| SA | [Services Australia: dàn xếp sau kháng cáo](https://www.servicesaustralia.gov.au/robodebt-class-action-appeal-settlement) | Trang không tải được; số liệu lấy từ tóm tắt tìm kiếm |

## Dòng thời gian

**Thời gian phát hiện:** vấn đề pháp lý đã được nêu từ **11/2014**, trước khi chương trình chạy, nên chỗ thiếu không phải là không ai thấy. **Thời gian kéo dài:** từ khoảng **07/2015** đến **11/2019**, tức hơn 4 năm. Tính từ cảnh báo đầu tiên đến khi dừng là khoảng **5 năm**.

| Ngày | Sự kiện | Ai thấy hoặc làm (chức danh) | Nguồn |
|---|---|---|---|
| 11/2014 | Có tư vấn pháp lý rằng cách chia bình quân thu nhập được đề xuất không phù hợp luật an sinh xã hội | Cố vấn pháp lý, Bộ Dịch vụ Xã hội (DSS) | RC |
| Khoảng 07/2015 | **Lỗi bắt đầu:** chương trình tự động tính nợ bằng thu nhập trung bình, trong khi luật tính theo thu nhập thực từng kỳ | Chương trình do Bộ Dịch vụ Nhân sinh (DHS) phát triển; các nguồn đã đọc không nêu chức danh người phát hành | HS dòng 1, 3; TQ; HRLC (mốc khoảng 01/07/2015) |
| Cuối 2016 | Chương trình bị công chúng chỉ trích mạnh nhưng vẫn tiếp tục | Công chúng | TQ |
| 2017 | Một số quyết định của Tòa Phúc thẩm Hành chính (AAT) kết luận cách tính không đúng luật. Không phải mọi quyết định AAT đều theo hướng này, và chương trình không dừng | Thành viên AAT | RC; CT; TQ (AAT không ngăn được chương trình tiếp tục) |
| 09/2019 | **Được xác nhận ở cấp cao:** ý kiến pháp lý kết luận cách tính trái luật | Tổng cố vấn pháp lý Liên bang (Solicitor-General) | RC |
| 11/2019 | **Dừng:** công bố không còn lập nợ chỉ dựa trên thu nhập bình quân | Chính phủ Liên bang; các nguồn đã đọc không nêu chức danh người ký | TQ |
| 2020 | **Xử lý:** dàn xếp vụ kiện tập thể và quyết định đưa về 0 các khoản nợ lập toàn bộ hoặc một phần bằng thu nhập bình quân | Chính phủ Liên bang | TQ |
| 11/06/2021 | Tòa án Liên bang phê duyệt dàn xếp, trong đó có khoản 112 triệu AUD | Thẩm phán Tòa án Liên bang | HRLC |
| 07/07/2023 | Ủy ban Hoàng gia công bố báo cáo, gọi cơ chế này là "crude and cruel", không công bằng và không hợp pháp, kèm 57 khuyến nghị | Ủy viên Ủy ban Hoàng gia | HS dòng 7; D6, D7 |
| 04/09/2025 đến 23/06/2026 | Công bố thêm khoản dàn xếp 475 triệu AUD sau kháng cáo, sau đó được tòa phê duyệt | Chính phủ Liên bang; Tòa án Liên bang | SA |

## Phần A · Phiếu mổ xẻ

| # | Câu hỏi | Trả lời | Bằng chứng (ký hiệu nguồn, ngày, dòng, mã D) |
|---|---|---|---|
| 1 | Tóm tắt sự cố trong một câu | Từ 2015 đến 2019, chương trình tự động của Chính phủ Úc lập nợ trợ cấp dựa trên thu nhập bình quân thay vì thu nhập thực từng kỳ, dẫn tới việc phải hoàn tiền, xóa nợ và bồi thường trên quy mô lớn. | D1 (2015–2019); HS dòng 3; TQ (07/07/2023) |
| 2 | Lỗi gì tồn tại? | Quy tắc nghiệp vụ lấy thu nhập cả năm chia đều cho từng kỳ, trong khi luật tính theo thu nhập thực của kỳ đó. Số chia đều không cho biết người dân thực sự kiếm được bao nhiêu trong từng kỳ. Tự động hóa đã áp quy tắc sai này trên quy mô lớn; hồ sơ không mô tả đây là lỗi lập trình. | HS dòng 3; D2, D3 |
| 3 | Ai đã thấy, khi nào? | Cố vấn pháp lý DSS (11/2014, trước khi chạy); công chúng chỉ trích mạnh (cuối 2016); một số thành viên AAT (2017); Tổng cố vấn pháp lý Liên bang (09/2019). Trong chuỗi *lỗi tồn tại → có người thấy → quyết định chính thức*, hai bước đầu đã có. | RC (11/2014, 2017, 09/2019); TQ (cuối 2016) |
| 4 | Quyết định nào đã không được ra? | **Chuỗi đứt ở bước 3.** Quyết định bị thiếu: **"Không cho phép dùng thu nhập bình quân làm căn cứ lập nợ cho đến khi có xác nhận bằng văn bản rằng cách tính phù hợp luật."** Quyết định này phải được ra trước khi phát hành và được xét lại mỗi khi có cảnh báo mới. Do không có nó, các cảnh báo về sau cũng không dẫn tới lệnh tạm dừng cho đến 11/2019. | TQ, lời tựa trích từ báo cáo (ít quan tâm đến việc bảo đảm chương trình hợp pháp, triển khai vội); D4 (chạy nhiều năm trước khi dừng) |
| 5 | Vai trò nào lẽ ra phải ra quyết định đó (owner, steward, custodian, consumer)? Ghi một chức danh và lý do | **Owner: Thứ trưởng Thường trực Bộ Dịch vụ Nhân sinh (Secretary of the Department of Human Services).** Lý do: đây là người đứng đầu cơ quan phát triển chương trình, chịu trách nhiệm giải trình và có thẩm quyền cho phép hoặc chặn việc phát hành. Tư vấn pháp lý là đầu vào cho quyết định, còn đội kỹ thuật (custodian) không có thẩm quyền quyết định một cách tính có được dùng hay không. Việc gán chức danh này là lập luận của nhóm. | TQ (chương trình do DHS phát triển) |
| 6 | Gần với kiểu hỏng nào trong 5 kiểu? Dấu hiệu nào lẽ ra đo được từ trước? | **Kiểu 2 · Chính sách không ai thực thi:** quy tắc đã có trong luật nhưng không có cơ chế buộc hệ thống làm theo. **Dấu hiệu đo được trước khi gửi nợ:** (1) số phiên bản quy tắc được phát hành mà không kèm xác nhận pháp lý bằng văn bản (báo động khi lớn hơn 0); (2) tỷ lệ khoản nợ có ít nhất một kỳ chỉ dựa trên thu nhập bình quân, không có bằng chứng thu nhập thực của kỳ đó (báo động khi lớn hơn 0%). Cả hai tính được từ hồ sơ phát hành và dữ liệu hệ thống, không phải chờ khiếu nại. | Danh sách 5 kiểu trong `docs/lab/lab-ngay-1.html`; D2, D3 |
| 7 | Thiệt hại theo 3 loại: trực tiếp, làm lại, cơ hội bị lỡ (ước đoán ghi khoảng và giả định) | **Trực tiếp (khoảng 1,33 tỷ AUD tiền hoàn và dàn xếp):** hoàn 746 triệu cho khoảng 381.000 người; dàn xếp 112 triệu (đã gồm phí pháp lý); thêm 475 triệu sau kháng cáo. Con số 1,751 tỷ nợ bị xóa hoặc giảm đã gồm 746 triệu nên không cộng thêm. Phần còn lại, khoảng 1,005 tỷ, nhóm không tính là tiền chi ra. HRLC ghi số khác (khoảng 751 triệu và 1,763 tỷ); nhóm dùng số trong hồ sơ ca.<br><br>**Làm lại (ước đoán 115–325 triệu AUD):** xử lý hồ sơ 76–191 triệu *(giả định 200–500 AUD/người × 381.000, mỗi người một hồ sơ)*; Ủy ban Hoàng gia khoảng 30 triệu (ngân sách dự kiến); phí pháp lý và quản lý của dàn xếp sau 0–73,5 triệu (trần 13,5 + 60, ngoài 475 triệu); sửa hệ thống và công việc pháp lý khác 10–30 triệu *(giả định)*. Tổng được làm tròn.<br><br>**Cơ hội bị lỡ (ước đoán 40–360 triệu AUD):** công sức lẽ ra dùng cho thu hồi nợ hợp pháp và phục vụ người nhận trợ cấp *(giả định của nhóm, không có số liệu nguồn: 200–600 người toàn thời gian bị kéo sang trong 2–4 năm, chi phí 100.000–150.000 AUD/người/năm)*. Tổn hại về niềm tin và đời sống người dân không được quy ra tiền. | D5 và HS dòng 5 (746 triệu, 381.000, 1,751 tỷ); HRLC (112 triệu); SA (475 triệu, 13,5 triệu, 60 triệu); TQ (ngân sách Ủy ban) |

## Phần B · Thẻ kiểm soát

### Thẻ 1

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Kiểm thử quy tắc tính nợ trước khi phát hành |
| Đặt ở đâu | Cổng phát hành phiên bản mới của quy tắc tính nợ trợ cấp. |
| Ngưỡng hoặc điều kiện | Phiên bản bộ ca phải kèm mã xác nhận pháp lý bằng văn bản rằng kết quả chuẩn phù hợp luật; thiếu mã này là không đạt. 100% ca kiểm thử bắt buộc phải khớp kết quả chuẩn theo từng kỳ. Bộ ca có hai hồ sơ giả lập cùng tổng thu nhập năm nhưng khác phân bố theo kỳ, với kết quả nợ dự kiến khác nhau, và một hồ sơ chỉ có tổng thu nhập năm phải được chuyển sang rà soát. |
| Người ký (một chức danh) | Giám đốc Chính sách Trợ cấp, phê duyệt bộ ca kiểm thử và kết quả chuẩn theo phiên bản. |
| Tự động thế nào | Chạy bộ ca mỗi lần phát hành quy tắc. Tự chặn phát hành nếu có ca sai, ca không chạy, hoặc bộ ca đang dùng thiếu phê duyệt hay thiếu xác nhận pháp lý. |
| Bằng chứng để lại | Báo cáo kiểm thử ghi phiên bản quy tắc, phiên bản bộ ca, kết quả kỳ vọng và thực tế, thời điểm chạy, trạng thái chặn, mã bản ghi phê duyệt và mã xác nhận pháp lý. |
| Đáng làm không (chi phí × số lần chạy so với xác suất × thiệt hại; giả định) | Giả định 400 AUD/lần (khoảng 4 giờ công × 100 AUD) × 12 lần = 4.800 AUD/năm. Với xác suất 10% mỗi năm có lỗi quy tắc thuộc phạm vi kiểm thử và 100.000 AUD thiệt hại tránh được nếu chặn, lợi ích kỳ vọng là 10.000 AUD/năm. Đáng làm theo các giả định này. Mức 100.000 AUD được cố ý đặt rất thấp so với thiệt hại ở câu 7. Chưa tính công lập bộ ca và lấy tư vấn pháp lý ban đầu. |

### Thẻ 2

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Kiểm tra bằng chứng thu nhập trước khi gửi thông báo nợ |
| Đặt ở đâu | Sau khi tính khoản nợ dự kiến, trước khi chuyển thông báo sang hàng đợi gửi. |
| Ngưỡng hoặc điều kiện | 100% kỳ dùng để xác lập khoản nợ phải có bản ghi thu nhập thực tế từ nguồn được phê duyệt và khớp với kỳ đang xét. Chỉ cần thiếu bằng chứng ở một kỳ thì hồ sơ không đủ điều kiện gửi tự động. |
| Người ký (một chức danh) | Giám đốc Vận hành Trợ cấp, phê duyệt danh sách nguồn và điều kiện gửi. |
| Tự động thế nào | Đối chiếu nguồn và kỳ thu nhập cho từng hồ sơ. Nếu không đạt hoặc phép kiểm tra gặp lỗi, giữ thông báo và mở phiếu rà soát. Chỉ đưa lại vào hàng đợi sau khi hồ sơ đạt lần kiểm tra tiếp theo. |
| Bằng chứng để lại | Nhật ký ghi mã hồ sơ nội bộ, kỳ không đạt, lý do giữ, thời điểm kiểm tra, phiên bản quy tắc và mã phiếu rà soát. |
| Đáng làm không | Giả định 500 AUD/lô (khoảng 5 giờ công × 100 AUD) × 52 lô = 26.000 AUD/năm, đã gồm công rà soát phát sinh ở mức giả định; khối lượng thực tế có thể cao hơn nhiều. Với xác suất 20% mỗi năm có lô thiếu bằng chứng và 200.000 AUD thiệt hại tránh được nếu giữ các thông báo đó, lợi ích kỳ vọng là 40.000 AUD/năm. Đáng làm theo các giả định này; điểm hòa vốn là xác suất 13% mỗi năm. |

### Thẻ 3

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Tự động tạm dừng thông báo nợ khi có tín hiệu cách tính trái luật |
| Đặt ở đâu | Khâu theo dõi sau phát hành; cờ tạm dừng nằm ở hàng đợi gửi thông báo nợ, áp theo phiên bản quy tắc. |
| Ngưỡng hoặc điều kiện | Tạm dừng khi gặp một trong ba điều kiện: (1) có 1 quyết định của AAT hoặc tòa án, hoặc 1 ý kiến pháp lý chính thức, kết luận hay cảnh báo cách tính không phù hợp luật; (2) trong 30 ngày gần nhất, trên 5% hồ sơ đã giải quyết khiếu nại bị hủy hoặc điều chỉnh nợ do cách tính (xét khi có từ 20 hồ sơ); (3) dữ liệu theo dõi không cập nhật quá 24 giờ. Các mức 5%, 20 hồ sơ và 24 giờ là giả định của nhóm. |
| Người ký (một chức danh) | Thứ trưởng Thường trực Bộ Dịch vụ Nhân sinh, phê duyệt ngưỡng và lệnh mở lại. |
| Tự động thế nào | Hệ thống quản lý khiếu nại và sổ đăng ký ý kiến pháp lý tự đẩy bản ghi mới sang bộ kiểm tra, có trường bắt buộc "liên quan đến cách tính". Bản ghi để trống trường này quá 1 ngày làm việc được tính là có liên quan và chuyển người rà soát; nếu bản ghi đó kết luận hoặc cảnh báo không phù hợp luật thì khóa gửi. Hệ thống kiểm tra ngay khi có bản ghi mới và ít nhất mỗi ngày một lần. Chạm điều kiện thì tự khóa việc gửi thông báo của phiên bản quy tắc liên quan và mở phiếu sự cố. Hệ thống cũng khóa gửi nếu phép kiểm tra bị lỗi. Chỉ mở khóa khi có lệnh đã ký, nguyên nhân đã được xử lý và bộ kiểm thử ở Thẻ 1 đạt 100%. |
| Bằng chứng để lại | Nhật ký ghi điều kiện bị chạm, mã quyết định hoặc ý kiến pháp lý, tỷ lệ cùng tử số và mẫu số, phiên bản quy tắc, thời điểm khóa và mở, số thông báo bị giữ, mã phiếu sự cố và bản ghi lệnh mở lại. |
| Đáng làm không | Giả định 100 AUD/lần (khoảng 1 giờ công) × 365 lần = 36.500 AUD/năm (gồm vận hành và công phân loại quyết định), cộng 20.000 AUD/năm dự phòng cho tạm dừng nhầm, tổng 56.500 AUD/năm. Với xác suất 10% mỗi năm có cách tính trái luật lọt qua Thẻ 1 và Thẻ 2, và 1.000.000 AUD thiệt hại tránh được nhờ dừng sớm, lợi ích kỳ vọng là 100.000 AUD/năm. Đáng làm theo các giả định này; điểm hòa vốn là xác suất 5,65% mỗi năm. |

## Đề xuất của nhóm

Kiểm soát nhóm đề cử là "rẻ nhất mà vẫn chặn được sự cố", và lý do (một đoạn ngắn):

**Thẻ 1.** Thẻ này có chi phí giả định thấp nhất (4.800 AUD/năm, so với 26.000 của Thẻ 2 và 56.500 của Thẻ 3) và chặn sớm nhất, trước khi có thông báo nợ nào được gửi. Hai hồ sơ cùng tổng thu nhập năm nhưng phân bố khác nhau sẽ ra cùng một kết quả nếu hệ thống chia bình quân, trong khi kết quả chuẩn khác nhau, nên cách tính này không qua được kiểm thử. Điều kiện để thẻ có tác dụng là kết quả chuẩn phải đúng luật: nếu người ký duyệt kết quả chuẩn theo cách chia bình quân thì kiểm thử vẫn đạt. Vì vậy thẻ yêu cầu xác nhận pháp lý bằng văn bản và khóa phát hành khi thiếu xác nhận. Thẻ 1 không thay được Thẻ 2 (thiếu bằng chứng ở từng hồ sơ) và Thẻ 3 (kết luận pháp lý xuất hiện sau khi phát hành).

Bảng dưới là kế hoạch cho tình huống giả định áp dụng các thẻ vào một hệ thống tương tự hôm nay; hạn do nhóm đề xuất.

| Việc cần làm | Chủ trì (một chức danh) | Hạn | Ưu tiên (cao, vừa, thấp) |
|---|---|---|---|
| Lấy xác nhận pháp lý, lập và phê duyệt bộ ca kiểm thử, bật cổng chặn phát hành (Thẻ 1) | Giám đốc Chính sách Trợ cấp | 31/01/2027 | Cao |
| Phê duyệt nguồn thu nhập và bật kiểm tra bằng chứng trước khi gửi thông báo (Thẻ 2) | Giám đốc Vận hành Trợ cấp | 28/02/2027 | Cao |
| Phê duyệt ngưỡng tạm dừng và quy trình mở lại (Thẻ 3) | Thứ trưởng Thường trực Bộ Dịch vụ Nhân sinh | 31/03/2027 | Vừa |
| Rà lại các ngưỡng và giả định chi phí bằng dữ liệu vận hành của quý đầu | Giám đốc Vận hành Trợ cấp | 30/06/2027 | Vừa |
