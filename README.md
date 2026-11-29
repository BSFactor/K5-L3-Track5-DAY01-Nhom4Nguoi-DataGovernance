# Track 5 · Ngày 1 · Data Governance: ai quyết định?

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe) và mọi số liệu về CaseCo là giả lập. Ba ca trong `ho-so-ca/` là sự kiện có thật, có ghi nguồn.

Mục tiêu ngày: phân biệt governance với management, gán đúng owner / steward / custodian / consumer, đọc một sự cố thật theo chuỗi *lỗi tồn tại → có người thấy → quyết định chính thức*, và viết thẻ kiểm soát kiểm tra được.

## Lịch 3 giờ

| Giờ | Phần | Tài liệu |
|---|---|---|
| 0:00–0:10 | Mở đầu, bình chọn "Governance dữ liệu là việc của phòng IT" | [Hồ sơ CaseCo](handouts/01-ho-so-caseco.md) |
| 0:10–0:30 | Vòng 1 · Ai quyết định? | [handouts/02](handouts/02-vong-1-ai-quyet-dinh.md) |
| 0:30–0:50 | Vòng 2 · Một dòng RACI | [handouts/03](handouts/03-vong-2-mau-raci.md) |
| 0:50–1:10 | Vòng 3 · Ca nào thiếu gì? | [handouts/04](handouts/04-vong-3-the-ca.md) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | Lab · Mổ xẻ một sự cố | [handouts/05](handouts/05-lab-phieu-mo-xe.md), [ho-so-ca/](ho-so-ca/) |
| 2:10–2:45 | Capstone · Làm quen CaseCo | [handouts/06](handouts/06-capstone-lam-quen-caseco.md) |
| 2:45–3:00 | Chốt bài, phiếu ra lớp | [handouts/07](handouts/07-phieu-ra-lop-va-thang-cham.md) |

Trích luật: [Luật Dữ liệu 60/2024, Điều 3 và 15](handouts/08-trich-luat-du-lieu-60-2024.md), [Luật BVDLCN 91/2025](handouts/09-trich-luat-bao-ve-du-lieu-ca-nhan-91-2025.md) · Slide: [slides/slides-ngay-1.html](slides/slides-ngay-1.html) · Bản lab dạng web: [lab/lab-ngay-1.html](lab/lab-ngay-1.html) (mở bằng trình duyệt).

## Lab mở rộng · Vụ doanh thu kênh Ví "giảm 18%"

Dữ liệu giả lập (seed cố định) để bạn tự truy ra vì sao dashboard báo kênh Ví giảm 18% trong tuần 23/02–01/03, và ai lẽ ra phải quyết.

```bash
pip install duckdb pandas jupyter
```

```bash
cd lab-mo-rong && jupyter notebook day1_lab.ipynb
```

- `data/`: giao dịch, bảng doanh thu dashboard, sổ cái (GL), bảng tham chiếu
- `incident/`: email, ticket, log job ETL, thẻ sự kiện, công sức xử lý
- `assets/`: danh mục tài sản dữ liệu · `params/`: tham số chi phí (có nguồn)
- `MANIFEST.csv`: danh sách file và kích thước để kiểm tra đủ dữ liệu

## Nộp bài

Mỗi nhóm tạo thư mục `capstone/<ten-nhom>/` (trong repo nhóm hoặc nơi giảng viên chỉ định) gồm: phiếu mổ xẻ + 3 thẻ kiểm soát, bản cam kết nhóm, bản đồ vai trò hai bảng. Phiếu ra lớp nộp cá nhân.

Không đưa dữ liệu cá nhân thật vào bài.
