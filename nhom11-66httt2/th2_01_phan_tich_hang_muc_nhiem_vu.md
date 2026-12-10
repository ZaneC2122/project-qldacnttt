# TH2 - Yêu Cầu 01: Phân Tích Và Liệt Kê Các Hạng Mục, Nhiệm Vụ Chính Của Dự Án NCKH

- **Học phần:** CSE392 - Quản Lý Dự Án Công Nghệ Thông Tin (`66HTTT2`)
- **Bài thực hành:** TH2 — Ánh xạ phạm vi dự án NCKH vào GitHub Projects để quản lý công việc nhóm
- **Nhóm thực hiện:** `nhom11-66httt2` (Group 11)
- **Đề tài NCKH đã chọn:** **Xây dựng hệ thống AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên**
- **Giảng viên hướng dẫn:** Đỗ Oánh Cường
- **Tài liệu căn cứ (Scope Baseline):**
  - [danhsachnhom.md](../danhsachnhom.md)
  - [01_tong_quan_va_muc_tieu.md](./01_tong_quan_va_muc_tieu.md)
  - [02_tuyen_bo_pham_vi.md](./02_tuyen_bo_pham_vi.md)
  - [04_raci_va_kiem_soat_pham_vi.md](./04_raci_va_kiem_soat_pham_vi.md)
  - [05_kiem_soat_thay_doi_pham_vi.md](./05_kiem_soat_thay_doi_pham_vi.md)

---

## 1. Mục Đích Tài Liệu Và Phương Pháp Phân Tích Phạm Vi

Tài liệu này thực hiện **Yêu cầu 01** trong danh sách kiểm tra của bài thực hành **TH2**: *Phân tích và liệt kê đầy đủ các hạng mục, nhiệm vụ chính của dự án NCKH* để làm đầu vào chuẩn hóa trước khi tạo bảng quản lý và ánh xạ thành các thẻ công việc (cards) trên **GitHub Projects**.

### 1.1. Nguyên tắc phân rã từ phạm vi NCKH sang hạng mục & nhiệm vụ
1. **Bám sát mục tiêu SMART (`MT-01` – `MT-04`):** Mỗi nhiệm vụ đều đóng góp trực tiếp vào 1 trong 4 sản phẩm cốt lõi của phiên bản **Web MVP** (Hồ sơ quản lý dự án & đặc tả, Kho dữ liệu chuẩn hóa & RAG, Dịch vụ AI Agent, Ứng dụng Web Responsive).
2. **Tuân thủ phân loại MoSCoW (`HM-01` – `HM-22`):**
   - Ưu tiên tuyệt đối **9 hạng mục *Must have*** (`HM-02`, `HM-05`, `HM-07`, `HM-09`, `HM-10`, `HM-11`, `HM-15`, `HM-16`, `HM-17`) để bảo đảm hoàn thành MVP đúng mốc *Feature Freeze*.
   - Tách riêng **5 hạng mục *Should have*** (`HM-01`, `HM-03`, `HM-06`, `HM-08`, `HM-14`) thành nhóm nhiệm vụ ưu tiên phụ, chỉ triển khai khi lõi MVP đã ổn định.
   - Loại bỏ khỏi kế hoạch các mục **Out-of-Scope / *Won't have*** (`HM-18` – `HM-22`: Mobile App native, sàn tuyển dụng, tự pre-train LLM, cổng thanh toán, video call 1-1).
3. **Đồng bộ WBS & RACI (`1.1` – `5.4`):** Toàn bộ **5 hạng mục lớn** và **21 gói công việc WBS cấp 3** được phân rã thành các nhiệm vụ cụ thể, gắn rõ người chịu trách nhiệm thực hiện (`R`), người nghiệm thu (`A`), sản phẩm bàn giao (`DEL-01` – `DEL-10`) và thời hạn theo lộ trình **10 tuần (4 Sprint)**.

---

## 2. Cơ Cấu Nhân Sự Phụ Trách Và Lộ Trình Thời Gian (Timeline 10 Tuần)

### 2.1. Thành viên phụ trách theo chuyên môn

| Thành viên | Mã SV | Vai trò trong dự án | Mảng hạng mục phụ trách chính |
| :--- | :---: | :--- | :--- |
| **Phạm Quốc Cường** | `2451160751` | Nhóm trưởng (PM / System & AI Integration Lead) | Quản trị dự án, Git/GitHub, kiến trúc tổng thể, tích hợp Backend & triển khai Demo |
| **Nguyễn Thành Đô** | `2451160757` | Thành viên (AI Agent & Backend Developer) | WBS, lõi AI Agent (RAG, Vector Store, Tool-calling, Prompt), API & bảo mật |
| **Phạm Huỳnh Đăng Dương** | `2451160765` | Thành viên (Data Engineer & Market Analytics) | RACI, thiết kế lược đồ CSDL, chuẩn hóa 15–20 ngành/kỹ năng, API Dashboard |
| **Tăng Thùy Trâm** | `2451160838` | Thành viên (Frontend & UI/UX Developer) | Change Control, UX/Wireframe, Form hồ sơ THPT/SV, Chat UI, Dashboard UI & Slide |
| **Lê Yến Vi** | `2451160851` | Thành viên (Business Analyst / QA & Documentation) | Tuyên bố phạm vi, khảo sát, User Stories, bộ Test Case, Golden Eval Set & Báo cáo |

### 2.2. Các mốc Sprint và thời hạn dự kiến (Bắt đầu từ `05/12/2026`)

| Giai đoạn / Sprint | Thời lượng | Khoảng thời gian dự kiến | Mốc kiểm soát (Milestone) | Trọng tâm bàn giao |
| :--- | :---: | :---: | :---: | :--- |
| **Sprint 0** | Tuần 1–2 | `05/12/2026` – `19/12/2026` | **M1 — Chốt Scope & Thiết lập** | Hoàn tất hồ sơ phạm vi, WBS, RACI, quy trình CR, Git nhóm & GitHub Projects |
| **Sprint 1** | Tuần 3–5 | `20/12/2026` – `09/01/2027` | **M2 — Dữ liệu & Lõi AI Agent** | Khảo sát, User Stories, Wireframe, Kiến trúc, CSDL 15–20 ngành, Vector Store & Tool-calling |
| **Sprint 2** | Tuần 6–8 | `10/01/2027` – `30/01/2027` | **M3 — Feature Freeze MVP** | Hoàn thiện Backend API, bảo mật/Rate Limit, Form THPT/SV, Chat UI, Dashboard xu hướng |
| **Sprint 3** | Tuần 9–10 | `31/01/2027` – `13/02/2027` | **M4 — Nghiệm thu & Bảo vệ** | Kiểm thử tích hợp, đánh giá *Golden Evaluation Set*, deploy Demo, Báo cáo & Slide |

---

## 3. Phân Tích Chi Tiết Các Hạng Mục Và Nhiệm Vụ Chính Của Dự Án NCKH

Dự án được phân chia thành **5 hạng mục lớn** (tương ứng 5 nhánh công việc / Epics trên GitHub Projects), bao phủ trọn vẹn vòng đời từ lập kế hoạch phạm vi đến nghiệm thu sản phẩm NCKH.

### Hạng mục 1: Khởi tạo, Quản trị & Kiểm soát phạm vi dự án (`Epic-01`)
- **Mục tiêu hạng mục:** Thiết lập nền tảng quản trị dự án chuẩn CSE392, khóa đường cơ sở phạm vi (*Scope Baseline*), chuẩn hóa quy trình làm việc nhóm trên GitHub và duy trì nhịp độ Sprint trong 10 tuần (`DEL-01`, `MT-04`).
- **Danh sách nhiệm vụ chi tiết:**

| Mã NV | WBS | Tên nhiệm vụ cụ thể | Đầu ra / Tiêu chí hoàn thành (DoD) | Phụ trách chính (`R`) | Phối hợp / Duyệt (`A`) | Mức ưu tiên | Thời hạn (Deadline) |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **T-1.1a** | `1.1` | Xây dựng tài liệu Tổng quan, bài toán NCKH, mục tiêu SMART và Stakeholders | Hoàn thiện `01_tong_quan_va_muc_tieu.md` đủ 4 mục tiêu `MT-01`–`MT-04` và bảng 6 Stakeholders | Phạm Quốc Cường | Đô, Dương, Trâm, Vi (`A`: Cường) | Must have | `08/12/2026` |
| **T-1.1b** | `1.1` | Xây dựng Tuyên bố phạm vi, phân loại MoSCoW (`HM-01`–`HM-22`), Deliverables & In/Out-of-Scope | Hoàn thiện `02_tuyen_bo_pham_vi.md` đủ `DEL-01`–`DEL-10`, giả định & ràng buộc | Lê Yến Vi | Cường (`A`), cả nhóm tham vấn | Must have | `09/12/2026` |
| **T-1.2a** | `1.2` | Thiết kế sơ đồ cây WBS 3 cấp và Từ điển WBS (`1.1`–`5.4`) | Hoàn thiện `03_wbs_phan_ra_cong_viec.md` mô tả đầy đủ 21 gói công việc | Nguyễn Thành Đô | Cường (`A`), cả nhóm tham vấn | Must have | `12/12/2026` |
| **T-1.2b** | `1.2` | Xây dựng Ma trận RACI ánh xạ WBS & Khung kiểm soát phạm vi | Hoàn thiện `04_raci_va_kiem_soat_pham_vi.md` đảm bảo mỗi dòng đúng 1 `A`, tối thiểu 1 `R` | Phạm Huỳnh Đăng Dương | Cường (`A`), Vi | Must have | `08/12/2026` |
| **T-1.2c** | `1.2` | Thiết lập Quy trình kiểm soát thay đổi phạm vi (CR 6 bước, Template & Change Log) | Hoàn thiện `05_kiem_soat_thay_doi_pham_vi.md` kèm sơ đồ Mermaid và `CR-000` | Tăng Thùy Trâm | Cường (`A`), Vi | Must have | `08/12/2026` |
| **T-1.3** | `1.3` | Thiết lập Fork repo, nhánh `nhom11-66httt2`, `danhsachnhom.md` và bảng GitHub Projects (TH2) | Toàn bộ 5 thành viên có commit hợp lệ; bảng GitHub Projects đủ cột và thẻ công việc | Phạm Quốc Cường | Toàn bộ Nhóm 11 (`A`: Cường) | Must have | `12/12/2026` |
| **T-1.4** | `1.4` | Theo dõi tiến độ Sprint hàng tuần, cập nhật bảng GitHub Projects & quản lý rủi ro | Duy trì họp tuần, cập nhật trạng thái thẻ trên GitHub Projects qua `M1`–`M4` | Phạm Quốc Cường, Lê Yến Vi | Cả nhóm (`A`: Cường) | Must have | `13/02/2027` *(Định kỳ)* |

---

### Hạng mục 2: Khảo sát yêu cầu & Thiết kế kiến trúc – dữ liệu – trải nghiệm (`Epic-02`)
- **Mục tiêu hạng mục:** Làm rõ nhu cầu thực tế của học sinh THPT và sinh viên, chuyển hóa thành đặc tả kỹ thuật (`DEL-02`), thiết kế giao diện trực quan và chốt kiến trúc Web – API – RAG – LLM cùng lược đồ CSDL trước khi lập trình chuyên sâu.
- **Danh sách nhiệm vụ chi tiết:**

| Mã NV | WBS | Tên nhiệm vụ cụ thể | Đầu ra / Tiêu chí hoàn thành (DoD) | Phụ trách chính (`R`) | Phối hợp / Duyệt (`A`) | Mức ưu tiên | Thời hạn (Deadline) |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **T-2.1** | `2.1` | Khảo sát nhu cầu định hướng THPT/Sinh viên & viết bộ User Stories (`US-01`–`US-11`) | Tài liệu tổng hợp khảo sát và danh sách User Stories bao phủ 100% mục *Must have* | Lê Yến Vi | Cường (`A`), Đô, Dương, Trâm | Must have | `24/12/2026` |
| **T-2.2** | `2.2` | Thiết kế luồng người dùng (UX Flow) & bộ Wireframe (THPT, Sinh viên, Chat UI, Dashboard) | Bộ Wireframe đầy đủ cho cả Desktop & Mobile tách rõ 2 luồng đối tượng | Tăng Thùy Trâm | Cường (`A`), Vi | Must have | `28/12/2026` |
| **T-2.3** | `2.3` | Thiết kế kiến trúc tổng thể hệ thống (Web – Backend API – Vector Store – Tool-calling – LLM) & API Contract | Sơ đồ kiến trúc và tài liệu đặc tả JSON Request/Response cho hồ sơ, chat và dashboard | Phạm Quốc Cường, Nguyễn Thành Đô | Dương, Trâm (`A`: Cường) | Must have | `30/12/2026` |
| **T-2.4** | `2.4` | Thiết kế lược đồ CSDL quan hệ chuẩn hóa (Ngành nghề, Kỹ năng, Dải thu nhập, Nguồn trích dẫn, Phiên chat) | Sơ đồ ERD chuẩn hóa kèm định nghĩa bảng, khóa ngoại và ràng buộc dữ liệu | Phạm Huỳnh Đăng Dương | Cường (`A`), Đô, Vi | Must have | `31/12/2026` |

---

### Hạng mục 3: Chuẩn hóa Dữ liệu thị trường & Xây dựng lõi AI Agent (`Epic-03`)
- **Mục tiêu hạng mục:** Hình thành nguồn dữ liệu thực chứng (*Single Source of Truth*) gồm 15–20 ngành/vị trí có trích dẫn nguồn minh bạch (`DEL-03`, `MT-01`) và hoàn thiện lõi AI Agent sử dụng RAG + Tool-calling chống ảo giác số liệu (`DEL-04`, `DEL-05`, `MT-02`).
- **Danh sách nhiệm vụ chi tiết:**

| Mã NV | WBS | Tên nhiệm vụ cụ thể | Đầu ra / Tiêu chí hoàn thành (DoD) | Phụ trách chính (`R`) | Phối hợp / Duyệt (`A`) | Mức ưu tiên | Thời hạn (Deadline) |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **T-3.1** | `3.1` | Thu thập, làm sạch & viết *seed script* nạp tối thiểu 15–20 ngành nghề/vị trí tại Việt Nam (`HM-05`) | CSDL có >= 15–20 ngành đủ trường (mô tả, kỹ năng lõi, tăng trưởng, thu nhập, năm, URL nguồn); 0 bản ghi thiếu nguồn; seed chạy lại sạch | Phạm Huỳnh Đăng Dương | Cường (`A`), Đô, Vi | Must have | `05/01/2027` |
| **T-3.2** | `3.2` | Xây dựng kho tri thức Vector Store & bộ chỉ mục phục vụ truy xuất ngữ nghĩa RAG (`HM-09`) | Dữ liệu ngành nghề & tài liệu tham khảo được chunking, embedding và truy xuất chính xác theo ngữ cảnh | Nguyễn Thành Đô | Cường (`A`), Dương | Must have | `07/01/2027` |
| **T-3.3** | `3.3` | Phát triển bộ Tool truy vấn xu hướng thị trường & thuật toán phân tích *Skill Gap* (`HM-09`, `HM-11`) | Tool trả về 3–5 nhóm ngành cho THPT hoặc phân tích đủ 3 phần (*Đã đáp ứng / Skill Gap Cốt lõi–Nên bổ sung / Lộ trình*) cho SV; ghi log Tool đã gọi | Nguyễn Thành Đô | Cường (`A`), Dương, Vi | Must have | `09/01/2027` |
| **T-3.4** | `3.4` | Thiết kế System Prompt phân vai THPT/SV, cơ chế *Source Citation* & *AI Disclaimer* (`HM-15`) | Tách biệt giọng văn 2 đối tượng; 100% câu trả lời có số liệu hiển thị khối *"Nguồn tham khảo"* + *AI Disclaimer*; tự báo giới hạn khi ngoài kho tri thức | Nguyễn Thành Đô | Cường (`A`), Trâm, Vi | Must have | `15/01/2027` |
| **T-3.5** | `3.5` | *(Mở rộng - Should have)* Xây dựng script/pipeline đồng bộ và kiểm tra cập nhật dữ liệu định kỳ (`HM-06`) | Script đồng bộ/kiểm tra dữ liệu cũ hoạt động ổn định (chỉ làm sau khi lõi MVP đạt mốc) | Phạm Huỳnh Đăng Dương | Cường (`A`), Đô | Should have | `28/01/2027` |

---

### Hạng mục 4: Phát triển Backend API, Bảo mật & Giao diện Web MVP (`Epic-04`)
- **Mục tiêu hạng mục:** Hoàn thiện ứng dụng Web MVP Responsive kết nối thông suốt Frontend – Backend – AI Agent (`DEL-06`, `DEL-07`, `MT-03`), bảo vệ khóa API và hạn mức LLM trước khi đóng băng tính năng ở cuối Tuần 8.
- **Danh sách nhiệm vụ chi tiết:**

| Mã NV | WBS | Tên nhiệm vụ cụ thể | Đầu ra / Tiêu chí hoàn thành (DoD) | Phụ trách chính (`R`) | Phối hợp / Duyệt (`A`) | Mức ưu tiên | Thời hạn (Deadline) |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **T-4.1** | `4.1` | Xây dựng Backend API tiếp nhận hồ sơ THPT/SV & điều phối hội thoại nhiều lượt (`HM-02`, `HM-10`) | API nhận JSON hồ sơ chuẩn, giữ ngữ cảnh hội thoại trong phiên và gọi AI Agent ổn định | Phạm Quốc Cường, Nguyễn Thành Đô | Trâm (`A`: Cường) | Must have | `18/01/2027` |
| **T-4.2** | `4.2` | Cài đặt bảo mật API phía server (`.env`), validation đầu vào & *Rate Limiting* (`HM-16`) | 0 secret lộ ở FE/Git; input rỗng/> 2.000 ký tự/mã độc trả HTTP `400`; vượt > 15 req/phút trả HTTP `429` | Nguyễn Thành Đô | Cường (`A`), Trâm, Vi | Must have | `21/01/2027` |
| **T-4.3** | `4.3` | Phát triển giao diện chọn đối tượng, Form hồ sơ THPT/SV & Chat UI Responsive (`HM-02`, `HM-10`, `HM-11`, `HM-15`) | Form tách rõ trường THPT/SV, chặn gửi rỗng; Chat UI có loading/streaming, khóa gửi trùng lặp, hiển thị trích dẫn & thông báo lỗi thân thiện | Tăng Thùy Trâm | Cường (`A`), Đô, Vi | Must have | `25/01/2027` |
| **T-4.4** | `4.4` | Phát triển API số liệu & Giao diện Dashboard trực quan hóa xu hướng ngành nghề – kỹ năng (`HM-07`) | Dashboard có >= 2 biểu đồ trực quan, bộ lọc phản hồi < 2 giây, hiển thị tốt trên laptop & điện thoại | Phạm Huỳnh Đăng Dương, Tăng Thùy Trâm | Cường (`A`), Vi | Must have | `28/01/2027` |
| **T-4.5** | `4.5` | *(Mở rộng - Should have)* Đăng ký/Đăng nhập, Lịch sử chat, So sánh ngành & Admin Portal (`HM-01`, `HM-03`, `HM-08`, `HM-14`) | Chỉ triển khai phần còn đủ thời gian trước `30/01/2027` khi `T-4.1`–`T-4.4` đã hoàn tất | Nguyễn Thành Đô, Tăng Thùy Trâm | Cường (`A`), Dương, Vi | Should have | `30/01/2027` *(Feature Freeze)* |

---

### Hạng mục 5: Kiểm thử, Đánh giá AI, Triển khai Demo & Hồ sơ bảo vệ (`Epic-05`)
- **Mục tiêu hạng mục:** Bảo đảm chất lượng hệ thống không còn lỗi *Critical/High*, đánh giá độ tin cậy câu trả lời AI bằng bộ câu hỏi chuẩn (`DEL-09`), triển khai môi trường Demo ổn định và hoàn thiện hồ sơ bảo vệ NCKH (`DEL-10`).
- **Danh sách nhiệm vụ chi tiết:**

| Mã NV | WBS | Tên nhiệm vụ cụ thể | Đầu ra / Tiêu chí hoàn thành (DoD) | Phụ trách chính (`R`) | Phối hợp / Duyệt (`A`) | Mức ưu tiên | Thời hạn (Deadline) |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **T-5.1** | `5.1` | Lập bộ Test Case chức năng (`US-01`–`US-10`) & Bộ 15–20 câu hỏi mẫu đánh giá AI (*Golden Evaluation Set*) (`HM-17`) | Bộ Test Case bao phủ luồng chuẩn + ngoại lệ; bộ câu hỏi mẫu đủ 4 nhóm: THPT, SV, ngoài phạm vi, gài bẫy số liệu | Lê Yến Vi | Cường (`A`), Đô, Dương, Trâm | Must have | `02/02/2027` |
| **T-5.2** | `5.2` | Thực thi kiểm thử tích hợp, kiểm thử bảo mật (`400`/`429`), đánh giá AI & theo dõi sửa lỗi | Báo cáo kiểm thử ghi nhận **0 lỗi Critical/High** còn tồn đọng; 100% câu trả lời AI đạt chuẩn trích dẫn | Lê Yến Vi *(A/R)* | Cường, Đô, Dương, Trâm (Fix lỗi) | Must have | `07/02/2027` |
| **T-5.3** | `5.3` | Triển khai bản Demo trực tuyến & viết hướng dẫn cài đặt, tái lập hệ thống | URL Demo truy cập ổn định; README hướng dẫn chạy local/deploy và biến môi trường `.env.example` hoàn chỉnh | Phạm Quốc Cường | Đô, Dương, Trâm, Vi (`A`: Cường) | Must have | `10/02/2027` |
| **T-5.4** | `5.4` | Tổng hợp Báo cáo đồ án NCKH cuối kỳ & Thiết kế Slide thuyết trình nhóm | Hoàn tất báo cáo tổng kết (`PDF`) và slide thuyết trình bảo vệ đồ án trước Hội đồng | Lê Yến Vi, Tăng Thùy Trâm | Cường (`A`), Đô, Dương | Must have | `13/02/2027` |

---

## 4. Bảng Tổng Hợp Ánh Xạ Nhiệm Vụ Chuẩn Bị Cho GitHub Projects (Đầu Vào Yêu Cầu 02 & 03)

Bảng dưới đây tổng hợp toàn bộ **25 thẻ công việc (Cards/Issues)** chuẩn hóa từ 5 hạng mục ở Mục 3 để nhóm thực hiện ánh xạ trực tiếp lên bảng Kanban của **GitHub Projects** (gồm các cột đề xuất: `Backlog / Scope`, `To Do`, `In Progress`, `In Review / QA`, `Done`):

| STT | Mã thẻ | Hạng mục (Label / Epic) | Tiêu đề thẻ trên GitHub Project | Ưu tiên | Người phụ trách (Assignee) | Sprint | Thời hạn (Deadline) | Trạng thái khởi tạo gợi ý |
| :-: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| 1 | `T-1.1a` | `Epic-01: Quản trị & Phạm vi` | Soạn thảo Tổng quan & Mục tiêu SMART (`01_...`) | P0 - Must | Phạm Quốc Cường | Sprint 0 | `2026-12-08` | `Done` |
| 2 | `T-1.1b` | `Epic-01: Quản trị & Phạm vi` | Soạn thảo Tuyên bố phạm vi & MoSCoW (`02_...`) | P0 - Must | Lê Yến Vi | Sprint 0 | `2026-12-09` | `Done` |
| 3 | `T-1.2a` | `Epic-01: Quản trị & Phạm vi` | Xây dựng Cây WBS 3 cấp & Từ điển WBS (`03_...`) | P0 - Must | Nguyễn Thành Đô | Sprint 0 | `2026-12-12` | `In Progress` |
| 4 | `T-1.2b` | `Epic-01: Quản trị & Phạm vi` | Xây dựng Ma trận RACI & Kiểm soát phạm vi (`04_...`) | P0 - Must | Phạm Huỳnh Đăng Dương | Sprint 0 | `2026-12-08` | `Done` |
| 5 | `T-1.2c` | `Epic-01: Quản trị & Phạm vi` | Xây dựng Quy trình kiểm soát thay đổi CR (`05_...`) | P0 - Must | Tăng Thùy Trâm | Sprint 0 | `2026-12-08` | `Done` |
| 6 | `T-1.3` | `Epic-01: Quản trị & Phạm vi` | Thiết lập Repo nhánh nhóm, `danhsachnhom.md` & GitHub Project | P0 - Must | Phạm Quốc Cường | Sprint 0 | `2026-12-12` | `In Progress` |
| 7 | `T-1.4` | `Epic-01: Quản trị & Phạm vi` | Điều phối họp Sprint tuần & cập nhật tiến độ bảng | P0 - Must | Phạm Quốc Cường, Lê Yến Vi | Sprint 0–3 | `2027-02-13` | `In Progress` |
| 8 | `T-2.1` | `Epic-02: Yêu cầu & Thiết kế` | Khảo sát nhu cầu THPT/SV & đặc tả User Stories (`US-01`–`US-11`) | P0 - Must | Lê Yến Vi | Sprint 1 | `2026-12-24` | `To Do` |
| 9 | `T-2.2` | `Epic-02: Yêu cầu & Thiết kế` | Thiết kế UX Flow & Wireframe Web Responsive | P0 - Must | Tăng Thùy Trâm | Sprint 1 | `2026-12-28` | `To Do` |
| 10 | `T-2.3` | `Epic-02: Yêu cầu & Thiết kế` | Thiết kế kiến trúc Web–API–RAG–LLM & API Contract | P0 - Must | Phạm Quốc Cường, Nguyễn Thành Đô | Sprint 1 | `2026-12-30` | `To Do` |
| 11 | `T-2.4` | `Epic-02: Yêu cầu & Thiết kế` | Thiết kế lược đồ ERD & CSDL chuẩn hóa ngành nghề | P0 - Must | Phạm Huỳnh Đăng Dương | Sprint 1 | `2026-12-31` | `To Do` |
| 12 | `T-3.1` | `Epic-03: Dữ liệu & AI Agent` | Thu thập, làm sạch & Seed 15–20 ngành nghề kèm nguồn | P0 - Must | Phạm Huỳnh Đăng Dương | Sprint 1 | `2027-01-05` | `To Do` |
| 13 | `T-3.2` | `Epic-03: Dữ liệu & AI Agent` | Xây dựng kho tri thức Vector Store phục vụ RAG | P0 - Must | Nguyễn Thành Đô | Sprint 1 | `2027-01-07` | `To Do` |
| 14 | `T-3.3` | `Epic-03: Dữ liệu & AI Agent` | Phát triển Tool truy vấn xu hướng & phân tích Skill Gap | P0 - Must | Nguyễn Thành Đô | Sprint 1 | `2027-01-09` | `To Do` |
| 15 | `T-3.4` | `Epic-03: Dữ liệu & AI Agent` | Tinh chỉnh System Prompt THPT/SV, Citation & Disclaimer | P0 - Must | Nguyễn Thành Đô | Sprint 2 | `2027-01-15` | `To Do` |
| 16 | `T-3.5` | `Epic-03: Dữ liệu & AI Agent` | *(Should)* Pipeline tự động kiểm tra/cập nhật dữ liệu định kỳ | P1 - Should | Phạm Huỳnh Đăng Dương | Sprint 2 | `2027-01-28` | `Backlog` |
| 17 | `T-4.1` | `Epic-04: Backend & Web MVP` | Xây dựng Backend API hồ sơ & điều phối hội thoại | P0 - Must | Phạm Quốc Cường, Nguyễn Thành Đô | Sprint 2 | `2027-01-18` | `To Do` |
| 18 | `T-4.2` | `Epic-04: Backend & Web MVP` | Cài đặt bảo mật API (`.env`), Validation (`400`) & Rate Limit (`429`) | P0 - Must | Nguyễn Thành Đô | Sprint 2 | `2027-01-21` | `To Do` |
| 19 | `T-4.3` | `Epic-04: Backend & Web MVP` | Phát triển Form hồ sơ THPT/SV & Chat UI Responsive | P0 - Must | Tăng Thùy Trâm | Sprint 2 | `2027-01-25` | `To Do` |
| 20 | `T-4.4` | `Epic-04: Backend & Web MVP` | Phát triển API số liệu & Dashboard biểu đồ xu hướng | P0 - Must | Phạm Huỳnh Đăng Dương, Tăng Thùy Trâm | Sprint 2 | `2027-01-28` | `To Do` |
| 21 | `T-4.5` | `Epic-04: Backend & Web MVP` | *(Should)* Tài khoản, Lịch sử chat, So sánh ngành & Admin | P1 - Should | Nguyễn Thành Đô, Tăng Thùy Trâm | Sprint 2 | `2027-01-30` | `Backlog` |
| 22 | `T-5.1` | `Epic-05: Kiểm thử & Demo` | Lập Test Case (`US-01`–`US-10`) & Golden Evaluation Set (15–20 câu) | P0 - Must | Lê Yến Vi | Sprint 3 | `2027-02-02` | `To Do` |
| 23 | `T-5.2` | `Epic-05: Kiểm thử & Demo` | Kiểm thử tích hợp, bảo mật, đánh giá AI & xác nhận sửa lỗi | P0 - Must | Lê Yến Vi | Sprint 3 | `2027-02-07` | `To Do` |
| 24 | `T-5.3` | `Epic-05: Kiểm thử & Demo` | Triển khai Demo trực tuyến & Tài liệu hướng dẫn sử dụng | P0 - Must | Phạm Quốc Cường | Sprint 3 | `2027-02-10` | `To Do` |
| 25 | `T-5.4` | `Epic-05: Kiểm thử & Demo` | Hoàn thiện Báo cáo đồ án NCKH & Slide thuyết trình | P0 - Must | Lê Yến Vi, Tăng Thùy Trâm | Sprint 3 | `2027-02-13` | `To Do` |
