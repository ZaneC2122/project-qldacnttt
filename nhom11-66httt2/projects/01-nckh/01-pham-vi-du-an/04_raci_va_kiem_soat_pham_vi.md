# 04. Phân Công Trách Nhiệm (RACI) Và Kiểm Soát Phạm Vi

- **Học phần:** CSE392 - Quản Lý Dự Án Công Nghệ Thông Tin (`66HTTT2`)
- **Nhóm thực hiện:** `nhom11-66httt2` (Nhóm 11)
- **Đề tài NCKH:** **Xây dựng hệ thống AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên**
- **Thành viên phụ trách chính tệp tài liệu:** Phạm Huỳnh Đăng Dương (`2451160765` - Data Engineer & Market Analytics)
- **Tài liệu liên quan:**
  - [02_tuyen_bo_pham_vi.md](./02_tuyen_bo_pham_vi.md)
  - [03_wbs_phan_ra_cong_viec.md](./03_wbs_phan_ra_cong_viec.md)
  - [05_kiem_soat_thay_doi_pham_vi.md](./05_kiem_soat_thay_doi_pham_vi.md)

---

## 1. Quy Ước Vai Trò Trong Ma Trận RACI

Để bảo đảm tính minh bạch và tránh chồng chéo hoặc bỏ sót đầu việc trên toàn bộ **22 gói công việc WBS cấp 3**, Nhóm 11 áp dụng ma trận **RACI** với 4 vai trò chuẩn:
- **R (Responsible — Người thực hiện):** Trực tiếp triển khai, tạo ra sản phẩm của gói công việc. Mỗi gói công việc có tối thiểu 01 người giữ vai trò `R`.
- **A (Accountable — Người chịu trách nhiệm cuối cùng / Phê duyệt):** Kiểm duyệt đầu ra đạt tiêu chí nghiệm thu trước khi đóng gói việc. **Mỗi gói công việc chỉ có duy nhất 01 người giữ vai trò `A`** (hoặc `A/R` khi Nhóm trưởng vừa trực tiếp làm vừa chịu trách nhiệm phê duyệt).
- **C (Consulted — Người tham vấn):** Đóng góp ý kiến chuyên môn kỹ thuật, dữ liệu hoặc nghiệp vụ trước khi hoàn thiện sản phẩm (giao tiếp 2 chiều).
- **I (Informed — Người được thông báo):** Được cập nhật trạng thái hoàn thành hoặc thay đổi của gói công việc để đồng bộ phần việc liên quan (giao tiếp 1 chiều).

---

## 2. Ma Trận Trách Nhiệm RACI Ánh Xạ Theo WBS Cấp 3 (`1.1` – `5.4`)

| Mã WBS | Gói công việc (Work Package) | Phạm Quốc Cường *(PM / System Lead)* | Nguyễn Thành Đô *(AI Agent & BE)* | Phạm Huỳnh Đăng Dương *(Data Engineer)* | Tăng Thùy Trâm *(Frontend & UI/UX)* | Lê Yến Vi *(BA / QA & Docs)* |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **1.1** | Tổng quan, mục tiêu SMART & tuyên bố phạm vi (`01_...`, `02_...`) | **A / R** *(01_...)* | C | C | C | **R** *(02_...)* |
| **1.2** | WBS 3 cấp, RACI & quy trình Change Control (`03_...`, `04_...`, `05_...`) | **A** | **R** *(03_...)* | **R** *(04_...)* | **R** *(05_...)* | C |
| **1.3** | Thiết lập kho Git, chuẩn nhánh `nhom11-66httt2` & `danhsachnhom.md` | **A / R** | I *(Commit cá nhân)* | I *(Commit cá nhân)* | I *(Commit cá nhân)* | I *(Commit cá nhân)* |
| **1.4** | Theo dõi tiến độ Sprint, quản lý rủi ro & họp tuần | **A / R** | C | C | C | R *(Thư ký/QA)* |
| **2.1** | Khảo sát nhu cầu THPT/Sinh viên & đặc tả User Stories | **A** | C | C | C | **R** |
| **2.2** | Thiết kế luồng trải nghiệm người dùng (UX) & Wireframe UI | **A** | I | I | **R** | C |
| **2.3** | Thiết kế kiến trúc tổng thể (Web – API – RAG – LLM) | **A / R** | **R** *(RAG/Tool)* | C *(Schema API)* | C *(UI Contract)* | I |
| **2.4** | Thiết kế lược đồ CSDL chuẩn hóa ngành nghề & phiên chat | **A** | C | **R** | I | C |
| **3.1** | Thu thập, làm sạch & nạp bộ dữ liệu mẫu ngành nghề/kỹ năng | **A** | C | **R** | I | C *(Kiểm nguồn)* |
| **3.2** | Xây dựng kho tri thức Vector Store / Index phục vụ RAG | **A** | **R** | C *(Dữ liệu nguồn)* | I | I |
| **3.3** | Xây dựng công cụ truy vấn xu hướng & phân tích *Skill Gap* | **A** | **R** | C *(Truy vấn DB)* | I | C *(Logic THPT/SV)* |
| **3.4** | Tinh chỉnh System Prompt, *Source Citation* & *AI Disclaimer* | **A** | **R** | I | C *(Hiển thị UI)* | C *(Chuẩn ngôn ngữ)* |
| **3.5** | Xây dựng pipeline tự động cập nhật dữ liệu định kỳ *(Should)* | **A** | C | **R** | I | I |
| **4.1** | Xây dựng Backend API tiếp nhận hồ sơ & điều phối hội thoại | **A / R** | **R** *(Agent Service)* | I | C *(Payload FE)* | I |
| **4.2** | Cài đặt bảo mật API, kiểm tra input & *Rate Limiting* | **A** | **R** | I | C *(Xử lý 400/429)* | C *(Test bảo mật)* |
| **4.3** | Phát triển giao diện chọn đối tượng, nhập hồ sơ & Chat UI | **A** | C *(Streaming/Cite)* | I | **R** | C *(UX/Copy)* |
| **4.4** | Phát triển Dashboard trực quan hóa xu hướng ngành & kỹ năng | **A** | I | **R** *(API số liệu)* | **R** *(Biểu đồ UI)* | C |
| **4.5** | Phát triển Tài khoản, Lịch sử, So sánh ngành & Admin *(Should)* | **A** | **R** *(Backend Auth)* | C *(Admin Data)* | **R** *(Giao diện)* | C |
| **5.1** | Lập bộ Test Case chức năng & *Golden Evaluation Set* cho AI | **A** | C | C | C | **R** |
| **5.2** | Thực thi kiểm thử tích hợp, kiểm tra bảo mật & sửa lỗi | C | C *(Fix BE/AI)* | C *(Fix Data)* | C *(Fix UI)* | **A / R** |
| **5.3** | Triển khai môi trường Demo trực tuyến & hướng dẫn sử dụng | **A / R** | C | C | C | C *(Kiểm tra URL)* |
| **5.4** | Tổng hợp báo cáo đồ án cuối kỳ & slide thuyết trình bảo vệ | **A** | C | C | R *(Slide/Visual)* | **R** *(Biên tập báo cáo)* |

### Kiểm tra tính hợp lệ và cân bằng phân công RACI
- **Quy tắc duy nhất 1 `A`:** Cả 22 gói có đúng một người phê duyệt (`A` hoặc `A/R`). Nhóm trưởng giữ vai trò này ở 21 gói. Lê Yến Vi giữ `A/R` ở gói `5.2` để kiểm thử nghiệm thu độc lập.
- **Quy tắc tối thiểu 1 `R`:** Cả 22 gói đều có ít nhất một người trực tiếp thực hiện.
- **Cân bằng khối lượng theo chuyên môn:**
  - Phạm Quốc Cường: trực tiếp `R` ở 6 gói quản lý, kiến trúc, tích hợp API & triển khai Demo (`1.1`, `1.3`, `1.4`, `2.3`, `4.1`, `5.3`).
  - Nguyễn Thành Đô: trực tiếp `R` ở 8 gói WBS, tập trung lõi AI Agent, RAG, Tool-calling, Prompt & bảo mật (`1.2`, `2.3`, `3.2`, `3.3`, `3.4`, `4.1`, `4.2`, `4.5`).
  - Phạm Huỳnh Đăng Dương: trực tiếp `R` ở 5 gói dữ liệu, lược đồ CSDL, API Dashboard & pipeline cập nhật (`1.2`, `2.4`, `3.1`, `3.5`, `4.4`).
  - Tăng Thùy Trâm: trực tiếp `R` ở 6 gói UX/UI, Frontend Chat/Form, Dashboard & thiết kế slide (`1.2`, `2.2`, `4.3`, `4.4`, `4.5`, `5.4`).
  - Lê Yến Vi: trực tiếp `R` ở 6 gói BA, đặc tả phạm vi/User Stories, kiểm thử QA & tổng hợp báo cáo (`1.1`, `1.4`, `2.1`, `5.1`, `5.2`, `5.4`).

---

## 3. Khung Kiểm Soát Phạm Vi Dự Án (Scope Control Framework)

### 3.1. Đường cơ sở phạm vi (*Scope Baseline*)
Mọi hoạt động phát triển và kiểm thử đều phải đối chiếu với 3 tài liệu gốc cấu thành *Scope Baseline*:
1. [02_tuyen_bo_pham_vi.md](./02_tuyen_bo_pham_vi.md): Ranh giới In-Scope / Out-of-Scope, phân loại MoSCoW và tiêu chí nghiệm thu.
2. [03_wbs_phan_ra_cong_viec.md](./03_wbs_phan_ra_cong_viec.md): Cây WBS 3 cấp và Từ điển WBS (`1.1`–`5.4`).
3. Tài liệu phân rã yêu cầu (*User Stories*) ánh xạ 100% các hạng mục *Must have*.

### 3.2. Nguyên tắc kiểm soát và phòng chống phình to phạm vi (*Scope Creep*)
1. **Khóa danh mục *Must have* làm ưu tiên số 1:** Tuyệt đối không bắt đầu làm hạng mục *Should have* (`3.5`, `4.5`) hoặc *Could have* (`HM-04`, `12`, `13`) khi các gói *Must have* trong Sprint hiện tại chưa hoàn thành và kiểm thử đạt chuẩn.
2. **Bảo vệ ranh giới *Won't have*:** Bất kỳ đề xuất nào liên quan đến Mobile App native, cổng thanh toán, tuyển dụng việc làm, video call 1-1 hoặc tự *pre-train* LLM đều bị từ chối mặc định khỏi phạm vi đồ án để bảo toàn tiến độ 12 tuần.
3. **Xác minh phạm vi theo mốc (*Validate Scope*):** Cuối mỗi Sprint (`M1` Tuần 2, `M2` Tuần 7, `M3` Tuần 9, `M4` Tuần 12), người giữ vai trò `A` cùng QA Lead rà soát sản phẩm bàn giao so với *Acceptance Criteria* trong Tuyên bố phạm vi trước khi chuyển sang giai đoạn tiếp theo.
4. **Kênh tiếp nhận và phê duyệt thay đổi bắt buộc:** Mọi thay đổi phát sinh (thêm/bớt tính năng, đổi công nghệ lõi, điều chỉnh tiêu chí nghiệm thu hoặc thay đổi phân công WBS) đều không được tự ý chỉnh sửa trực tiếp vào mã nguồn/tài liệu mà phải đi qua **Quy trình xử lý Yêu cầu thay đổi phạm vi (Change Request)** được quy định chi tiết tại [05_kiem_soat_thay_doi_pham_vi.md](./05_kiem_soat_thay_doi_pham_vi.md).
****


## Tra cứu mã RACI và GitHub

Tiền tố 0 chỉ cấp dự án. Khi tạo yêu cầu thay đổi, dùng mã đầy đủ và liên kết issue tương ứng.

| RACI | WBS | Issue | Gói công việc |
|---|---|---|---|
| 1.1 | 0.1.1 | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | Tổng quan, mục tiêu SMART & tuyên bố phạm vi (`01_...`, `02_...`) |
| 1.2 | 0.1.2 | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | WBS 3 cấp, RACI & quy trình Change Control (`03_...`, `04_...`, `05_...`) |
| 1.3 | 0.1.3 | [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | Thiết lập kho Git, chuẩn nhánh `nhom11-66httt2` & `danhsachnhom.md` |
| 1.4 | 0.1.4 | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | Theo dõi tiến độ Sprint, quản lý rủi ro & họp tuần |
| 2.1 | 0.2.1 | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | Khảo sát nhu cầu THPT/Sinh viên & đặc tả User Stories |
| 2.2 | 0.2.2 | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | Thiết kế luồng trải nghiệm người dùng (UX) & Wireframe UI |
| 2.3 | 0.2.3 | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | Thiết kế kiến trúc tổng thể (Web – API – RAG – LLM) |
| 2.4 | 0.2.4 | [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | Thiết kế lược đồ CSDL chuẩn hóa ngành nghề & phiên chat |
| 3.1 | 0.3.1 | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | Thu thập, làm sạch & nạp bộ dữ liệu mẫu ngành nghề/kỹ năng |
| 3.2 | 0.3.2 | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | Xây dựng kho tri thức Vector Store / Index phục vụ RAG |
| 3.3 | 0.3.3 | [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | Xây dựng công cụ truy vấn xu hướng & phân tích *Skill Gap* |
| 3.4 | 0.3.4 | [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | Tinh chỉnh System Prompt, *Source Citation* & *AI Disclaimer* |
| 3.5 | 0.3.5 | [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | Xây dựng pipeline tự động cập nhật dữ liệu định kỳ *(Should)* |
| 4.1 | 0.4.1 | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | Xây dựng Backend API tiếp nhận hồ sơ & điều phối hội thoại |
| 4.2 | 0.4.2 | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | Cài đặt bảo mật API, kiểm tra input & *Rate Limiting* |
| 4.3 | 0.4.3 | [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | Phát triển giao diện chọn đối tượng, nhập hồ sơ & Chat UI |
| 4.4 | 0.4.4 | [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | Phát triển Dashboard trực quan hóa xu hướng ngành & kỹ năng |
| 4.5 | 0.4.5 | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | Phát triển Tài khoản, Lịch sử, So sánh ngành & Admin *(Should)* |
| 5.1 | 0.5.1 | [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | Lập bộ Test Case chức năng & *Golden Evaluation Set* cho AI |
| 5.2 | 0.5.2 | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | Thực thi kiểm thử tích hợp, kiểm tra bảo mật & sửa lỗi |
| 5.3 | 0.5.3 | [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | Triển khai môi trường Demo trực tuyến & hướng dẫn sử dụng |
| 5.4 | 0.5.4 | [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | Tổng hợp báo cáo đồ án cuối kỳ & slide thuyết trình bảo vệ |
