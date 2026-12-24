# TH4 · Lập lịch biểu dự án và xác định đường găng bằng CPM

- **Học phần:** CSE392 — Quản Lý Dự Án Công Nghệ Thông Tin (`66HTTT2`)
- **Nhóm thực hiện:** `nhom11-66httt2` (Nhóm 11)
- **Đề tài:** Xây dựng hệ thống AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên
- **Giảng viên hướng dẫn:** Đỗ Oánh Cường
- **Ngày lập:** `24/12/2026`
- **Tài liệu căn cứ:**
  - [Ma trận WBS → GitHub Issues (`#1–#22`)](../02-github-projects/02_bang_anh_xa_wbs_issues.md)
  - [Kế hoạch 12 tuần & ngân sách 600 giờ](../03-uoc-luong-nguon-luc/05_lich_va_ngan_sach_12_tuan.md)
  - [Ước lượng PERT 22 gói](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md)
  - [Cấu hình GitHub Project](https://github.com/users/ZaneC2122/projects/2/views/1)

---

## 1. Tóm tắt kết quả chính

- **Phạm vi lập lịch:** 22 gói công việc WBS cấp 3 (tương ứng Issue `#1–#22`, đã loại `CR-01 #23` ngoài phạm vi).
- **Khung thời gian kế hoạch (Calendar):** `30/11/2026` – `21/02/2027` (**12 tuần = 84 ngày**, tổng **600 giờ công cơ sở**).
- **Mạng công việc sản phẩm (tách công việc quản trị xuyên suốt `#4`):**
  - Tổng thời gian thuần `FS` (*Finish-to-Start*, không lag): **79 ngày**.
  - **Đường găng sản phẩm (13 gói, `TF = 0`, 362 giờ / 60,3% tổng nỗ lực):**
    `#1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22`
  - **Gói cận găng cần theo dõi sát:** `#15` (`0.4.2`, `TF = 2 ngày`).
  - **Đệm chuyển giao lịch thực tế:** **5 ngày** (`79 + 5 = 84 ngày`), nằm ở hai chuyển tiếp `#1 → #5` (3 ngày) và `#16 → #20` (2 ngày).
- **Toàn mạng 22 gói (tính cả `#4` — LOE 78 ngày):**
  - Tổng thời gian: **84 ngày**.
  - Đường găng lịch quản trị: `#1 (3d) → #2 (3d) → #4 (78d)` (`TF = 0`), trong khi chuỗi bàn giao sản phẩm có `TF = 5 ngày` so với mốc 84 ngày.

---

## 2. Đối chiếu Checklist TH4 (3 mục)

| Mục | Yêu cầu TH4 | Tài liệu đáp ứng | Trạng thái |
| :---: | :--- | :--- | :---: |
| **01** | Xác định danh sách công việc, thời gian thực hiện và mối quan hệ giữa các công việc trong dự án | [01_danh_sach_cong_viec_va_phu_thuoc.md](./01_danh_sach_cong_viec_va_phu_thuoc.md) | Hoàn thành |
| **02** | Vẽ sơ đồ mạng công việc thể hiện trình tự thực hiện các công việc | [02_so_do_mang_cong_viec.md](./02_so_do_mang_cong_viec.md) | Hoàn thành |
| **03** | Áp dụng phương pháp CPM để xác định đường găng và tổng thời gian thực hiện dự án | [03_tinh_toan_cpm_va_duong_gang.md](./03_tinh_toan_cpm_va_duong_gang.md) | Hoàn thành |

---

## 3. Cấu trúc thư mục

```text
04-lap-lich-cpm/
├── README.md                                  # Tổng quan TH4 và đối chiếu Checklist 3 mục
├── 01_danh_sach_cong_viec_va_phu_thuoc.md     # Mục 01: Danh sách 22 gói, thời lượng & tiền nhiệm/kế nhiệm
├── 02_so_do_mang_cong_viec.md                 # Mục 02: Sơ đồ mạng AON (Mermaid) & tiến độ theo 5 Milestone
└── 03_tinh_toan_cpm_va_duong_gang.md          # Mục 03: Forward/Backward Pass, TF/FF, Đường găng & kiểm soát
```
