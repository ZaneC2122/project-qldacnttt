# 01. Danh sách công việc, thời gian thực hiện và mối quan hệ phụ thuộc

- **Mục đáp ứng:** TH4 — Yêu cầu `01`: *Xác định danh sách công việc, thời gian thực hiện và mối quan hệ giữa các công việc trong dự án*.
- **Đơn vị thời lượng lịch:** ngày lịch (*calendar days*, tính cả cuối tuần để đồng bộ với [lịch 84 ngày](../03-uoc-luong-nguon-luc/05_lich_va_ngan_sach_12_tuan.md)).
- **Công thức thời lượng mỗi gói:** $\text{Duration} = (\text{Target Date} - \text{Start Date}) + 1$ (tính trọn cả ngày bắt đầu và ngày kết thúc).
- **Quy ước quan hệ mặc định:** **FS (*Finish-to-Start*)** — công việc kế nhiệm chỉ bắt đầu sau khi công việc tiền nhiệm hoàn tất.
- **Mốc gốc (Ngày 0):** `30/11/2026` · **Mốc kết thúc kế hoạch (Ngày 84):** `21/02/2027`.

---

## 1. Bảng danh sách 22 công việc, thời lượng và phụ thuộc (`#1–#22`)

| Issue | WBS | Giai đoạn | Tên gói công việc | Giờ cơ sở (h) | Bắt đầu (KH) | Kết thúc (KH) | Thời lượng (ngày) | Tiền nhiệm (`Depends on` - FS) | Kế nhiệm (`Successors`) | Phân loại mạng |
| :---: | :---: | :---: | :--- | ---: | :---: | :---: | ---: | :--- | :--- | :--- |
| `#1` | `0.1.1` | GĐ1 | Xác định tổng quan, mục tiêu SMART & tuyên bố phạm vi | 20 | `2026-11-30` | `2026-12-02` | **3** | Không có | `#2`, `#5` | Sản phẩm & QT |
| `#2` | `0.1.2` | GĐ1 | Xây dựng WBS 3 cấp, ma trận RACI & quy trình Change Control | 14 | `2026-12-03` | `2026-12-05` | **3** | `#1` | `#4` | Quản trị |
| `#3` | `0.1.3` | GĐ1 | Thiết lập kho Git, chuẩn nhánh nhóm & quy ước làm việc | 12 | `2026-11-30` | `2026-12-04` | **5** | Không có | `#4` | Quản trị |
| `#4` | `0.1.4` | GĐ1 | Theo dõi tiến độ Sprint, quản lý rủi ro & điều phối họp tuần | 42 | `2026-12-06` | `2027-02-21` | **78** | `#2`, `#3` | Kết thúc | **LOE (Xuyên suốt)** |
| `#5` | `0.2.1` | GĐ2 | Khảo sát nhu cầu THPT/Sinh viên & đặc tả User Stories | 20 | `2026-12-06` | `2026-12-10` | **5** | `#1` | `#6`, `#7`, `#19` | Sản phẩm |
| `#6` | `0.2.2` | GĐ2 | Thiết kế luồng trải nghiệm người dùng (UX) & Wireframe UI | 24 | `2026-12-11` | `2026-12-20` | **10** | `#5` | `#16`, `#17` | Sản phẩm |
| `#7` | `0.2.3` | GĐ2 | Thiết kế kiến trúc tổng thể (Web – API – RAG – LLM) | 30 | `2026-12-11` | `2026-12-17` | **7** | `#5` | `#8`, `#14` | Sản phẩm |
| `#8` | `0.2.4` | GĐ2 | Thiết kế lược đồ CSDL chuẩn hóa ngành nghề & phiên chat | 20 | `2026-12-18` | `2026-12-22` | **5** | `#7` | `#9` | Sản phẩm |
| `#9` | `0.3.1` | GĐ3 | Thu thập, làm sạch & nạp bộ dữ liệu mẫu ngành nghề/kỹ năng | 34 | `2026-12-23` | `2026-12-27` | **5** | `#8` | `#10`, `#11`, `#13`, `#17` | Sản phẩm |
| `#10` | `0.3.2` | GĐ3 | Xây dựng kho tri thức Vector Store / Index phục vụ RAG | 30 | `2026-12-28` | `2027-01-03` | **7** | `#9` | `#11`, `#12`, `#13` | Sản phẩm |
| `#11` | `0.3.3` | GĐ3 | Xây dựng công cụ truy vấn xu hướng & phân tích Skill Gap | 32 | `2027-01-04` | `2027-01-08` | **5** | `#9`, `#10` | `#12`, `#14` | Sản phẩm |
| `#12` | `0.3.4` | GĐ3 | Tinh chỉnh System Prompt, Source Citation & AI Disclaimer | 22 | `2027-01-09` | `2027-01-12` | **4** | `#10`, `#11` | `#14` | Sản phẩm |
| `#13` | `0.3.5` | GĐ3 | Xây dựng pipeline tự động cập nhật dữ liệu định kỳ *(Should)* | 22 | `2027-01-18` | `2027-01-30` | **13** | `#9`, `#10` | Kết thúc | Mở rộng (*Should*) |
| `#14` | `0.4.1` | GĐ4 | Xây dựng Backend API tiếp nhận hồ sơ & điều phối hội thoại | 44 | `2027-01-13` | `2027-01-20` | **8** | `#7`, `#11`, `#12` | `#15`, `#16` | Sản phẩm |
| `#15` | `0.4.2` | GĐ4 | Cài đặt bảo mật API, kiểm tra input & Rate Limiting | 22 | `2027-01-21` | `2027-01-27` | **7** | `#14` | `#18`, `#20` | Sản phẩm |
| `#16` | `0.4.3` | GĐ4 | Phát triển giao diện chọn đối tượng, nhập hồ sơ & Chat UI | 26 | `2027-01-21` | `2027-01-29` | **9** | `#6`, `#14` | `#18`, `#20` | Sản phẩm |
| `#17` | `0.4.4` | GĐ4 | Phát triển Dashboard trực quan hóa xu hướng ngành & kỹ năng | 40 | `2026-12-28` | `2027-01-14` | **18** | `#6`, `#9` | `#18`, `#20` | Sản phẩm |
| `#18` | `0.4.5` | GĐ4 | Phát triển trang Tài khoản, Lịch sử, So sánh ngành & Admin *(Should)* | 38 | `2027-02-01` | `2027-02-11` | **11** | `#15`, `#16`, `#17` | Kết thúc | Mở rộng (*Should*) |
| `#19` | `0.5.1` | GĐ5 | Lập bộ Test Case chức năng & Golden Evaluation Set cho AI | 24 | `2026-12-15` | `2027-01-08` | **25** | `#5` | `#20` | Kiểm thử |
| `#20` | `0.5.2` | GĐ5 | Thực thi kiểm thử tích hợp, kiểm tra bảo mật & sửa lỗi | 32 | `2027-02-01` | `2027-02-11` | **11** | `#15`, `#16`, `#17`, `#19` | `#21`, `#22` | Kiểm thử |
| `#21` | `0.5.3` | GĐ5 | Triển khai môi trường Demo trực tuyến & viết hướng dẫn sử dụng | 20 | `2027-02-12` | `2027-02-16` | **5** | `#20` | `#22` | Bàn giao |
| `#22` | `0.5.4` | GĐ5 | Tổng hợp báo cáo đồ án cuối kỳ & slide thuyết trình bảo vệ | 32 | `2027-02-17` | `2027-02-21` | **5** | `#20`, `#21` | Kết thúc | Bàn giao |
| **Tổng** | **22 gói** | **GĐ1–GĐ5** | **Toàn bộ phạm vi Web MVP + 2 gói *Should have*** | **600** | **`2026-11-30`** | **`2027-02-21`** | **84 ngày (lịch)** | — | — | Loại `CR-01 #23` |

---

## 2. Giải thích logic phụ thuộc và các điểm đặc biệt

### 2.1. Phân biệt công việc xuyên suốt (LOE) và chuỗi bàn giao sản phẩm
- Gói **`#4` (`0.1.4` — Họp tuần & quản lý rủi ro)** là công việc dạng **LOE (*Level of Effort*)**, kéo dài xuyên suốt 78 ngày từ `06/12/2026` đến `21/02/2027`. Gói này không trực tiếp chặn đầu ra kỹ thuật của `#5`–`#22`, nhưng vẫn phụ thuộc `#2`, `#3` (phải có WBS/RACI và kho Git trước khi vận hành Sprint hàng tuần).
- Vì vậy, trong mục [03_tinh_toan_cpm_va_duong_gang.md](./03_tinh_toan_cpm_va_duong_gang.md), nhóm trình bày rõ cả hai kết quả CPM:
  1. **Toàn mạng 22 gói (gồm `#4`):** tổng **84 ngày**, nhánh găng lịch quản trị `#1 → #2 → #4`.
  2. **Mạng sản phẩm 21 gói (tách `#4`):** tổng thuần FS **79 ngày**, đường găng sản phẩm `#1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22`.

### 2.2. Các công việc chạy song song quan trọng
- **Giai đoạn khởi tạo:** `#1` (3 ngày) và `#3` (5 ngày) bắt đầu đồng thời ngày `30/11/2026`.
- **Thiết kế:** Sau `#5`, ba nhánh chạy song song gồm `#6` (UX/Wireframe), `#7` (Kiến trúc) và `#19` (viết sớm Test Case & Golden Eval Set).
- **Xây dựng dữ liệu & Dashboard:** Sau `#9`, `#17` (Dashboard) chạy song song với `#10 → #11 → #12 → #14 → #16`.
- **Phát triển Backend & Frontend:** Sau `#14`, `#15` (Bảo mật/Rate Limit) và `#16` (Form/Chat UI) chạy song song.
- **Hai gói mở rộng (*Should have*):** `#13` (`0.3.5`) và `#18` (`0.4.5`) không chặn `#20–#22` để có thể lùi/cắt nếu thiếu nguồn lực.

### 2.3. Độ trễ chuyển giao (`FS lag`) giữa lịch kế hoạch và mạng FS thuần túy
- Các gói được gán `Start Date` theo lịch tuần thực tế nên có một số khoảng đệm giữa `Target Date` tiền nhiệm và `Start Date` kế nhiệm (ví dụ: `#1` kết thúc `02/12` nhưng `#5` bắt đầu `06/12` → `lag +3 ngày`; `#16` kết thúc `29/01` nhưng `#20` bắt đầu `01/02` → `lag +2 ngày` qua cuối tuần).
- Bỏ qua các nhánh không găng (đã có `TF` lớn), hai khoảng đệm `+3` và `+2` trên chuỗi sản phẩm dài nhất chính là **5 ngày đệm** tạo chênh lệch giữa **79 ngày** (FS thuần túy) và **84 ngày** (lịch 12 tuần `30/11/2026` – `21/02/2027`).

---

## 3. Tổng hợp số lượng gói và thời gian theo 5 Milestone

| Milestone | Tên giai đoạn | Số gói | Tổng giờ (h) | Bắt đầu sớm nhất | Hạn Milestone |
| :---: | :--- | :---: | ---: | :---: | :---: |
| **GĐ1** | Khởi tạo & Quản lý dự án | 4 (`#1–#4`) | 88 | `2026-11-30` | `2027-02-21` |
| **GĐ2** | Phân tích nghiệp vụ & Thiết kế hệ thống | 4 (`#5–#8`) | 94 | `2026-12-06` | `2026-12-22` |
| **GĐ3** | Dữ liệu thị trường & Lõi AI Agent | 5 (`#9–#13`) | 140 | `2026-12-23` | `2027-01-30` |
| **GĐ4** | Phát triển Ứng dụng Web & Tích hợp | 5 (`#14–#18`) | 170 | `2026-12-28` | `2027-02-11` |
| **GĐ5** | Kiểm thử, Đánh giá & Bàn giao | 4 (`#19–#22`) | 108 | `2026-12-15` | `2027-02-21` |
| **Tổng** | **5 Giai đoạn** | **22 gói** | **600** | **`2026-11-30`** | **`2027-02-21`** |
**
