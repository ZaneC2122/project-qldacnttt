# 01. Quan hệ phụ thuộc và quy đổi thời lượng

- **Mục đáp ứng:** TH4 — Yêu cầu `01`: *Xác định danh sách công việc, thời gian thực hiện và mối quan hệ giữa các công việc trong dự án*.
- **Đơn vị thời lượng lịch:** ngày lịch (*calendar days*, tính cả cuối tuần để đồng bộ với [lịch 84 ngày](../03-uoc-luong-nguon-luc/05_lich_va_ngan_sach_12_tuan.md)).
- **Công thức thời lượng lịch hiện tại (D lịch, không phải quỹ giờ thực tế):** $\text{Duration} = (\text{Target Date} - \text{Start Date}) + 1$ (tính trọn cả ngày bắt đầu và ngày kết thúc).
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
- Vì vậy, trong mục [02_mang_cong_viec_va_duong_gang_cpm.md](./02_mang_cong_viec_va_duong_gang_cpm.md), nhóm trình bày rõ cả hai kết quả CPM:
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


## 4. Giải trình quan hệ từng gói (PDM)

| Issue | Tiền nhiệm | Quan hệ | Căn cứ kỹ thuật |
|---|---|---|---|
| #1 | — | Bắt đầu | Nút bắt đầu: có phạm vi và mục tiêu trước các gói thiết kế/quản trị. |
| #2 | #1 | FS+0 | #1 chốt phạm vi để WBS, RACI và CR truy vết đúng. |
| #3 | — | Bắt đầu | Nút bắt đầu độc lập: thiết lập kho và quy ước làm việc. |
| #4 | #2, #3 | FS+0 | #2 cung cấp WBS/RACI, #3 cung cấp kho theo dõi; LOE lặp suốt lịch. |
| #5 | #1 | FS+0 | #1 cung cấp mục tiêu và đối tượng khảo sát. |
| #6 | #5 | FS+0 | #5 cung cấp User Stories và tiêu chí trải nghiệm. |
| #7 | #5 | FS+0 | #5 xác định yêu cầu chức năng/phi chức năng. |
| #8 | #7 | FS+0 | #7 xác định lớp dữ liệu, dịch vụ và ràng buộc kiến trúc. |
| #9 | #8 | FS+0 | #8 xác định schema đích để làm sạch/nạp dữ liệu. |
| #10 | #9 | FS+0 | #9 cung cấp bộ dữ liệu đủ cấu trúc để lập chỉ mục. |
| #11 | #9, #10 | FS+0 | #9 cung cấp dữ liệu nghề; #10 cung cấp truy xuất RAG. |
| #12 | #10, #11 | FS+0 | #10 cung cấp nguồn truy xuất; #11 cung cấp công cụ phân tích. |
| #13 | #9, #10 | FS+0 | #9 cung cấp dữ liệu mẫu; #10 cung cấp cơ chế cập nhật chỉ mục. |
| #14 | #7, #11, #12 | FS+0 | #7 chốt kiến trúc/API; #11 và #12 cung cấp công cụ & prompt có nguồn. |
| #15 | #14 | FS+0 | #14 có endpoint/hợp đồng API để kiểm tra input và rate limit. |
| #16 | #6, #14 | FS+0 | #6 có wireframe, #14 có endpoint/hợp đồng dữ liệu để tích hợp. |
| #17 | #6, #9 | FS+0 | #6 có UX/dashboard, #9 có dữ liệu nghề/kỹ năng. |
| #18 | #15, #16, #17 | FS+0 | #15 bảo mật, #16 form/chat, #17 dashboard là các thành phần tái dùng. |
| #19 | #5 | FS+0 | #5 cung cấp User Stories và tiêu chí test. |
| #20 | #15, #16, #17, #19 | FS+0 | #15 bảo mật, #16 và #17 các luồng chính, #19 bộ test/golden set. |
| #21 | #20 | FS+0 | #20 có bản tích hợp qua kiểm thử trước khi triển khai. |
| #22 | #20, #21 | FS+0 | #20 cung cấp kết quả kiểm thử; #21 có demo/HDSD để chốt báo cáo. |

Tất cả quan hệ kỹ thuật cơ sở là FS; không ép thêm SS/FF/SF nếu không có điều kiện bàn giao. Mọi cạnh đi từ Issue có số nhỏ hơn sang số lớn hơn, nên không chu trình. Start nối #1, #3; Finish nhận #4, #13, #18, #22; mọi nút nằm trên một đường Start–Finish (22/22). FS+3 ngày ở #1→#5 và FS+2 ngày ở #16→#20 là khoảng chờ chuyển giao trong lịch hiện tại, không phải tăng effort. FS−4 chỉ là kịch bản fast tracking tại file 03, chưa đưa vào baseline.

## 5. Quy đổi effort PERT (h) → duration (ngày lịch) theo nguồn lực

Căn cứ Task 03: hiệu suất tập trung 0,75. Trâm: thông tin cung cấp 14h/tuần, hai tuần bận 10h và 11h chưa xác định số tuần; kịch bản 10×14+10+11=161h thô, 120,75h hiệu dụng/12=10,0625h/tuần. Bốn thành viên khác tạm dùng 16h thô ×0,75=12h/tuần; **không phải quỹ giờ thực tế đã xác nhận**. Không mặc định 8h/ngày. Cường, Đô, Dương, Trâm, Vi là thứ tự các cột phân bổ dưới đây.

Nếu gói i nhận h_ik giờ effort từ thành viên k, q_k giờ hiệu dụng/tuần thì Q_i=Σq_k với h_ik>0. D_pool=ceil(7E_i/Q_i) là cận lạc quan nếu chia đều/tự do. Phân công cố định cho cận D_min=ceil(max_k(7h_ik/q_k)). Chọn D_cap=D_min, riêng #4 giữ LOE 78 ngày: effort rải xuyên dự án, không ép nén thành 7 ngày. Đây là **mô hình nhạy cảm** trước xung đột tài nguyên/tuần thi, không phải lịch cam kết. Không cộng thêm effort nhóm vì tổng của 22 gói đã gồm R và hỗ trợ.

| Issue | E (h) | Phân bổ C/Đ/D/T/V (h) | Q (h/tuần) | D_pool (ngày) | D_min (ngày) | D_lịch | D_cap dùng CPM |
|---|---:|---|---:|---:|---:|---:|---:|
| #1 | 20 | 8 / 0 / 4 / 0 / 8 | 36.0000 | 4 | 5 | 3 | 5 |
| #2 | 14 | 0 / 5 / 4 / 5 / 0 | 34.0625 | 3 | 4 | 3 | 4 |
| #3 | 12 | 4 / 6 / 2 / 0 / 0 | 36.0000 | 3 | 4 | 5 | 4 |
| #4 | 42 | 12 / 6 / 6 / 6 / 12 | 58.0625 | 6 | 7 | 78 | 78 |
| #5 | 20 | 2 / 0 / 4 / 4 / 10 | 46.0625 | 4 | 6 | 5 | 6 |
| #6 | 24 | 0 / 0 / 0 / 20 / 4 | 22.0625 | 8 | 14 | 10 | 14 |
| #7 | 30 | 12 / 12 / 6 / 0 / 0 | 36.0000 | 6 | 7 | 7 | 7 |
| #8 | 20 | 6 / 4 / 10 / 0 / 0 | 36.0000 | 4 | 6 | 5 | 6 |
| #9 | 34 | 6 / 4 / 10 / 8 / 6 | 58.0625 | 5 | 6 | 5 | 6 |
| #10 | 30 | 10 / 14 / 4 / 2 / 0 | 46.0625 | 5 | 9 | 7 | 9 |
| #11 | 32 | 6 / 10 / 10 / 0 / 6 | 48.0000 | 5 | 6 | 5 | 6 |
| #12 | 22 | 4 / 8 / 0 / 2 / 8 | 46.0625 | 4 | 5 | 4 | 5 |
| #13 | 22 | 4 / 4 / 12 / 2 / 0 | 46.0625 | 4 | 7 | 13 | 7 |
| #14 | 44 | 16 / 14 / 6 / 4 / 4 | 58.0625 | 6 | 10 | 8 | 10 |
| #15 | 22 | 6 / 8 / 0 / 0 / 8 | 36.0000 | 5 | 5 | 7 | 5 |
| #16 | 26 | 2 / 2 / 2 / 18 / 2 | 58.0625 | 4 | 13 | 9 | 13 |
| #17 | 40 | 0 / 2 / 18 / 16 / 4 | 46.0625 | 7 | 12 | 18 | 12 |
| #18 | 38 | 4 / 14 / 6 / 12 / 2 | 58.0625 | 5 | 9 | 11 | 9 |
| #19 | 24 | 0 / 2 / 4 / 4 / 14 | 46.0625 | 4 | 9 | 25 | 9 |
| #20 | 32 | 8 / 6 / 4 / 4 / 10 | 58.0625 | 4 | 6 | 11 | 6 |
| #21 | 20 | 10 / 4 / 2 / 2 / 2 | 58.0625 | 3 | 6 | 5 | 6 |
| #22 | 32 | 4 / 2 / 4 / 10 / 12 | 58.0625 | 4 | 7 | 5 | 7 |

Ví dụ #16: E=26h, Q=58.0625h/tuần ⇒ D_pool=4; Trâm 18h ⇒ ceil(7×18/10,0625)=13 ngày, là nút thắt phân công cố định. D_cap 13 ngày so với 9 ngày lịch hiện tại. #4 E=42h, D_min=7 nhưng ngày lịch 78 giữ nguyên.

Kết luận: mô hình chưa tính chồng việc giữa từng gói và chưa biết tuần 10h/11h, cho chuỗi sản phẩm **92 ngày**, vượt hạn 84 ngay cả với giả định không tranh chấp lịch; không thể coi baseline 84 ngày là khả thi tự động. PM cần xác nhận quỹ giờ/kỹ năng từng tuần, phân bổ lại R hoặc điều chỉnh phạm vi/tiến độ qua CR trước khi cập nhật Project. Xem bảng CPM hai kịch bản tại file 02.
