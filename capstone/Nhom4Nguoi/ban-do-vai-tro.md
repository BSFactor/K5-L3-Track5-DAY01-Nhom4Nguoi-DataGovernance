# Bản đồ vai trò · CaseCo

Tham chiếu: [Hồ sơ CaseCo](../../docs/handouts/01-ho-so-caseco.md), [Luật Dữ liệu 60/2024](../../docs/handouts/08-trich-luat-du-lieu-60-2024.md), [Luật BVDLCN 91/2025](../../docs/handouts/09-trich-luat-bao-ve-du-lieu-ca-nhan-91-2025.md).

| | Bảng doanh thu theo kênh | Bảng dữ liệu chuyến đi |
|---|---|---|
| **Owner (một chức danh)** | **Trưởng khối Tài chính** — chịu trách nhiệm về độ chính xác số liệu doanh thu và quyết định định nghĩa chỉ số tài chính. | **Trưởng khối Vận hành** — chịu trách nhiệm nghiệp vụ về quy trình chuyến đi, mục đích sử dụng và phê duyệt chia sẻ dữ liệu chuyến đi. |
| **Steward** | Trưởng nhóm Phân tích kinh doanh (soạn và giữ chuẩn định nghĩa cách tổng hợp doanh thu theo kênh). | Điều phối viên Chất lượng Dữ liệu Vận hành (giữ chuẩn định nghĩa trường dữ liệu chuyến đi và quy tắc kiểm tra dữ liệu đầu vào). |
| **Custodian** | Data Engineering (vận hành kho dữ liệu, chạy pipeline xử lý và phân quyền truy cập kỹ thuật theo yêu cầu Owner). | Data Engineering (vận hành kho dữ liệu, lưu trữ an toàn và áp dụng kiểm soát truy cập/mã hóa theo yêu cầu Owner). |
| **Consumer** | Ban điều hành, bộ phận Marketing (đọc dashboard để quyết định và phân bổ ngân sách). | Khối Vận hành, nhóm Phân tích kinh doanh; đối tác bảo hiểm chỉ được xem nếu Owner phê duyệt và tuân thủ pháp lý. |
| **Thuật ngữ Luật Dữ liệu tương ứng (Luật 60/2024)** | **Chủ sở hữu dữ liệu** (Đ.3 k.14): pháp nhân CaseCo (đại diện nội bộ là Trưởng khối Tài chính).<br>**Chủ quản dữ liệu** (Đ.3 k.13): bộ phận vận hành/khai thác theo yêu cầu chủ sở hữu (Data Engineering & Phân tích kinh doanh). | **Chủ sở hữu dữ liệu** (Đ.3 k.14): pháp nhân CaseCo (đại diện nội bộ là Trưởng khối Vận hành).<br>**Chủ quản dữ liệu** (Đ.3 k.13): bộ phận quản lý, vận hành, khai thác dữ liệu theo yêu cầu chủ sở hữu (Data Engineering). |
| **Vai trò theo Luật 91/2025, nếu là dữ liệu cá nhân** | Không thuộc phạm vi dữ liệu cá nhân (Đ.2 k.1) vì là số liệu doanh thu tổng hợp theo kênh, không xác định con người cụ thể. | Có dữ liệu cá nhân (tên, SĐT hành khách) và dữ liệu vị trí cá nhân (điểm đón/trả — Đ.31): **CaseCo** là **Bên kiểm soát và xử lý dữ liệu cá nhân** (Đ.2 k.9). Đối tác bảo hiểm là **Bên thứ ba** (Đ.2 k.10) nếu được cung cấp dữ liệu (phải có sự đồng ý của hành khách theo Đ.9 và Đ.15 k.2b). Hành khách là **Chủ thể dữ liệu cá nhân** (Đ.2 k.5), không phải vai trò quản trị. |
| **Dữ liệu này của ai?** | Tài sản dữ liệu của doanh nghiệp CaseCo, do **Trưởng khối Tài chính** đại diện sở hữu và quyết định. | Tài sản dữ liệu vận hành của CaseCo do **Trưởng khối Vận hành** đại diện quản trị; phần dữ liệu cá nhân gắn với quyền của **chủ thể dữ liệu** (hành khách). |
| **Ai được dùng, vào mục đích gì?** | Ban điều hành và Marketing dùng để theo dõi doanh thu kênh và phân bổ ngân sách; không tự ý suy diễn cắt ngân sách khi chưa đối soát. | Khối Vận hành và nhóm Phân tích dùng để vận hành và cải thiện dịch vụ; **chưa được phép** cấp cho đối tác bảo hiểm nếu chưa có sự đồng ý hợp lệ của hành khách (Đ.15 k.2b Luật 91/2025) và phê duyệt của Trưởng khối Vận hành. |
| **Thế nào là đúng?** | Tổng doanh thu các kênh trên dashboard khớp với sổ cái tài chính (sai lệch trong ngưỡng cho phép) và ghi nhận đủ các kênh thanh toán/đối tác. | Mỗi chuyến đi có đủ trường hợp lệ, giá khớp bảng giá cước ngày chạy, không trùng chuyến, dữ liệu vị trí/SĐT được thu thập đúng mục đích đã thông báo. |
| **Hỏng thì ai sửa, ai ký?** | Data Engineering sửa pipeline kỹ thuật hoặc nhóm Phân tích sửa logic tổng hợp; **Trưởng khối Tài chính** ký xác nhận mở lại/công bố số liệu. | Đội ứng dụng/Data Engineering sửa lỗi ghi hoặc lưu trữ; **Trưởng khối Vận hành** (cùng đầu mối Pháp chế nếu liên quan dữ liệu cá nhân) ký xác nhận khắc phục. |
| **Câu nào nhóm chưa trả lời được?** | 1. Ngưỡng sai lệch bao nhiêu % giữa dashboard và sổ cái thì phải tự động khóa báo cáo cho Ban điều hành?<br>2. Định nghĩa chính thức "doanh thu ghi nhận" (gross vs net sau hoàn/hủy) do ai phê duyệt văn bản chuẩn? | 1. Thời hạn lưu trữ và thời điểm bắt buộc khử nhận dạng (Đ.14 Luật 91/2025) đối với tên, SĐT và tọa độ đón/trả của hành khách là bao lâu?<br>2. CaseCo đã lập hồ sơ đánh giá tác động xử lý dữ liệu cá nhân (Đ.21 Luật 91/2025) gửi cơ quan chuyên trách trong 60 ngày chưa? |

## Tự kiểm trước khi nộp

- [x] Không ô owner nào ghi tên một phòng ban (đều ghi 1 chức danh: Trưởng khối Tài chính, Trưởng khối Vận hành).
- [x] Data Engineering không là owner của bảng nào (chỉ giữ vai Custodian).
- [x] Bảng chuyến đi có ghi vai trò theo Luật 91/2025 (Bên kiểm soát và xử lý dữ liệu cá nhân, Bên thứ ba, Chủ thể dữ liệu cá nhân).
- [x] Hành khách (chủ thể dữ liệu) không bị ghi là một vai trò quản trị.
- [x] Dòng cuối có ít nhất một câu chưa trả lời được để xác định chỗ cần governance.
