# Ma trận truy vết WBS → GitHub Issues

Nền truy vết gồm đủ 22 mã trong bảng từ điển WBS và RACI Task 01. Hai gói 3.5 và 4.5 có mức Should have và được giữ trong danh mục lập kế hoạch. Mã 0.x.y trên GitHub dùng 0 cho nút dự án gốc.

Estimate là giờ kế hoạch đã hiệu chỉnh theo mục tiêu 600 giờ. [Xem cách tính PERT](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md).

| Mã WBS | Tên gói công việc | Mã & Link Issue | Milestone | Người thực hiện (R) | Estimate E PERT (giờ) | Start Date | Target Date | Depends on | Trạng thái |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| 0.1.1 | Xác định tổng quan, mục tiêu SMART & tuyên bố phạm vi | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | GĐ1 | @ZaneC2122, @Vi1004 | 20 | 2026-11-30 | 2026-12-02 | Không có | Done |
| 0.1.2 | Xây dựng WBS 3 cấp, ma trận RACI & quy trình Change Control | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | GĐ1 | @thanhdo-1301, @Duonghttt2, @ThuyTram06 | 14 | 2026-12-03 | 2026-12-05 | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | Done |
| 0.1.3 | Thiết lập kho Git, chuẩn nhánh nhóm & quy ước làm việc | [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | GĐ1 | @ZaneC2122 | 12 | 2026-11-30 | 2026-12-04 | Không có | Done |
| 0.1.4 | Theo dõi tiến độ Sprint, quản lý rủi ro & điều phối họp tuần | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | GĐ1 | @ZaneC2122, @Vi1004 | 42 | 2026-12-06 | 2027-02-21 | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2), [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | In Progress |
| 0.2.1 | Khảo sát nhu cầu THPT/Sinh viên & đặc tả User Stories | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | GĐ2 | @Vi1004 | 20 | 2026-12-06 | 2026-12-10 | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | In Review |
| 0.2.2 | Thiết kế luồng trải nghiệm người dùng (UX) & Wireframe UI | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | GĐ2 | @ThuyTram06 | 24 | 2026-12-11 | 2026-12-20 | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | Done |
| 0.2.3 | Thiết kế kiến trúc tổng thể (Web – API – RAG – LLM) | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | GĐ2 | @ZaneC2122, @thanhdo-1301 | 30 | 2026-12-11 | 2026-12-17 | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | In Review |
| 0.2.4 | Thiết kế lược đồ CSDL chuẩn hóa ngành nghề & phiên chat | [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | GĐ2 | @Duonghttt2 | 20 | 2026-12-18 | 2026-12-22 | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | In Review |
| 0.3.1 | Thu thập, làm sạch & nạp bộ dữ liệu mẫu ngành nghề/kỹ năng | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | GĐ3 | @Duonghttt2 | 34 | 2026-12-23 | 2026-12-27 | [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | In Review |
| 0.3.2 | Xây dựng kho tri thức Vector Store / Index phục vụ RAG | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | GĐ3 | @thanhdo-1301 | 30 | 2026-12-28 | 2027-01-03 | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | In Review |
| 0.3.3 | Xây dựng công cụ truy vấn xu hướng & phân tích Skill Gap | [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | GĐ3 | @thanhdo-1301 | 32 | 2027-01-04 | 2027-01-08 | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9), [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | In Progress |
| 0.3.4 | Tinh chỉnh System Prompt, Source Citation & AI Disclaimer | [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | GĐ3 | @thanhdo-1301 | 22 | 2027-01-09 | 2027-01-12 | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10), [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | In Review |
| 0.3.5 | Xây dựng pipeline tự động cập nhật dữ liệu định kỳ | [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | GĐ3 | @Duonghttt2 | 22 | 2027-01-18 | 2027-01-30 | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9), [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | In Progress |
| 0.4.1 | Xây dựng Backend API tiếp nhận hồ sơ & điều phối hội thoại | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | GĐ4 | @ZaneC2122, @thanhdo-1301 | 44 | 2027-01-13 | 2027-01-20 | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7), [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11), [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | In Progress |
| 0.4.2 | Cài đặt bảo mật API, kiểm tra input & Rate Limiting | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | GĐ4 | @thanhdo-1301 | 22 | 2027-01-21 | 2027-01-27 | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | In Progress |
| 0.4.3 | Phát triển giao diện chọn đối tượng, nhập hồ sơ & Chat UI | [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | GĐ4 | @ThuyTram06 | 26 | 2027-01-21 | 2027-01-29 | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6), [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | Todo |
| 0.4.4 | Phát triển Dashboard trực quan hóa xu hướng ngành & kỹ năng | [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | GĐ4 | @Duonghttt2, @ThuyTram06 | 40 | 2026-12-28 | 2027-01-14 | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6), [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | Todo |
| 0.4.5 | Phát triển trang Tài khoản, Lịch sử, So sánh ngành & Admin | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | GĐ4 | @thanhdo-1301, @ThuyTram06 | 38 | 2027-02-01 | 2027-02-11 | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15), [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16), [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | Todo |
| 0.5.1 | Lập bộ Test Case chức năng & Golden Evaluation Set cho AI | [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | GĐ5 | @Vi1004 | 24 | 2026-12-15 | 2027-01-08 | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | In Review |
| 0.5.2 | Thực thi kiểm thử tích hợp, kiểm tra bảo mật & sửa lỗi | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | GĐ5 | @Vi1004 | 32 | 2027-02-01 | 2027-02-11 | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15), [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16), [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17), [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | Todo |
| 0.5.3 | Triển khai môi trường Demo trực tuyến & viết hướng dẫn sử dụng | [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | GĐ5 | @ZaneC2122 | 20 | 2027-02-12 | 2027-02-16 | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | Todo |
| 0.5.4 | Tổng hợp báo cáo đồ án cuối kỳ & slide thuyết trình bảo vệ | [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | GĐ5 | @ThuyTram06, @Vi1004 | 32 | 2027-02-17 | 2027-02-21 | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20), [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | Todo |

**30/11/2026 – 21/02/2027 · 12 tuần.** Nhóm phân bổ 600 giờ cơ sở cho 22 gói. Bình quân mỗi người làm 10 giờ/tuần, tương đương 86 phút/ngày nếu tính cả cuối tuần. Ngày cao nhất cần 2,73 giờ cho một người. Ngày và giờ trên Issue là kế hoạch, kể cả với thẻ Done.

Đã tải lại [Project](https://github.com/users/ZaneC2122/projects/2/views/1) và kiểm tra đủ 22 cặp Start Date/Target Date, 22 Estimate tổng 600 giờ và [5 hạn Milestone](https://github.com/ZaneC2122/project-qldacnttt/milestones). Không cộng dự phòng vào thẻ. Trạng thái được ghi riêng, không suy ra từ hạn.

[Phân bổ và chi phí](../03-uoc-luong-nguon-luc/05_lich_va_ngan_sach_12_tuan.md)


## QA đối chiếu GitHub Projects — Vi1004 (29/12/2026)

Đối chiếu trực tiếp view Danh mục WBS chi tiết: 22/22 dòng WBS 0.1.1–0.5.4 có Issue tương ứng #1–#22, đúng Assignee, Estimate (ΣE = 600h), Start/Target Date, Status và Milestone. #23 là Change Request, không đưa vào 22 gói In-Scope.

| Status | Issue | Số lượng |
|---|---|---:|
| Done | #1, #2, #3, #6 | 4 |
| In Progress | #4, #11, #13, #14, #15 | 5 |
| In Review | #5, #7, #8, #9, #10, #12, #19 | 7 |
| Todo | #16, #17, #18, #20, #21, #22 | 6 |

- #1: có Scope Statement và commit 22d90fc; đã tick tiêu chí về tuyên bố phạm vi; còn tiêu chí tổng quan SMART và phê duyệt của A cần xác nhận.
- #4, #5, #19, #20, #22: đã cập nhật comment nhận việc/trạng thái; chưa tick AC khi chưa đủ bằng chứng đầu ra.
- Với 16 Issue còn lại, đối chiếu dữ liệu quản lý đã khớp nhưng chưa xác nhận chất lượng từng sản phẩm; người R gửi minh chứng và người A review/tick trước khi Done. Không tự đóng issue hoặc giả lập phê duyệt.
- Link đối chiếu: https://github.com/users/ZaneC2122/projects/2 .


### Kiểm tra trực tiếp checklist nghiệm thu từng Issue (cập nhật 29/12/2026)

Đối chiếu Project live và checklist/trao đổi trực tiếp của #1–#22. Cột minh chứng nêu đầu ra đã thấy hoặc còn cần kiểm tra, không đồng nhất comment nhận việc với phê duyệt nghiệm thu.

| Issue | Status Project | AC đã tick / tổng | Comment | Trao đổi mới nhất | Minh chứng và việc cần kiểm tra |
|---|---|---:|---:|---|---|
| [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | Done | 1/2 | 2 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/1#issuecomment-8187495149) | Có [Scope](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md) và [SMART](../01-pham-vi-du-an/01_tong_quan_va_muc_tieu.md); AC Scope đã tick, chờ A nghiệm thu SMART. |
| [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | Done | 1/3 | 3 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/2#issuecomment-8189538278) | Có [WBS](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [RACI](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md), [CR](../01-pham-vi-du-an/05_kiem_soat_thay_doi_pham_vi.md); AC RACI/CR đã tick, còn 2 AC cần A review. |
| [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | Done | 0/2 | 0 | Chưa có | Đã thấy nhánh và thư mục nhóm cùng danh sách thành viên; cần A kiểm tra commit hợp lệ 5 người. |
| [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | In Progress | 0/2 | 4 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/4#issuecomment-8188525279) | Có kế hoạch 12 tuần, phản hồi nguồn lực #4; chưa thấy biên bản họp và sổ rủi ro đầy đủ. |
| [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | In Review | 0/2 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/5#issuecomment-8187514847) | Có yêu cầu MoSCoW/DEL-02 trong Scope; chưa thấy bộ User Stories, Given–When–Then, truy vết HM–US–WBS và khảo sát thực tế hoàn chỉnh. |
| [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | Done | 0/2 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/6#issuecomment-8189565211) | Có comment nhận việc của Trâm; chưa thấy wireframe 4 màn hình và 2 vai trò, desktop/mobile. |
| [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | In Review | 0/2 | 0 | Chưa có | Chưa thấy sơ đồ kiến trúc Web/API/RAG/LLM, API contract. |
| [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | In Review | 0/3 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/8#issuecomment-7647453266) | Dương đã nhận việc; thiếu ERD, PK/FK, truy nguồn số liệu và phiên chat. |
| [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | In Review | 0/3 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/9#issuecomment-7647454199) | Dương đã nhận việc; thiếu bộ 15–20 mẫu nguồn và seed script chạy thật. |
| [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | In Review | 0/2 | 0 | Chưa có | Thiếu module chỉ mục và truy vấn top-k kèm metadata. |
| [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | In Progress | 0/2 | 0 | Chưa có | Thiếu tool trả gợi ý 3–5 nhóm ngành, Skill Gap 3 phần và log gọi tool. |
| [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | In Review | 0/2 | 0 | Chưa có | Thiếu system prompt hai vai trò, trích dẫn và disclaimer. |
| [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | In Progress | 0/3 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/13#issuecomment-7647455229) | Dương đã nhận việc; thiếu pipeline, cấu hình và log định kỳ. |
| [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | In Progress | 0/2 | 0 | Chưa có | Thiếu API hồ sơ/phiên và minh chứng kết quả trích dẫn tới UI. |
| [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | In Progress | 0/2 | 0 | Chưa có | Thiếu log HTTP 400/429 và kiểm chứng khóa giữ trên máy chủ. |
| [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | Todo | 0/2 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/16#issuecomment-8189594816) | Trâm đã nhận việc; thiếu Form/Chat responsive và bằng chứng loading/streaming. |
| [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | Todo | 0/3 | 2 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/17#issuecomment-8189626592) | Có nhận việc Dương/Trâm; thiếu hai biểu đồ dữ liệu thật, API/filter dưới 2s. |
| [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | Todo | 0/2 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/18#issuecomment-8189656786) | Trâm nhận việc; thiếu minh chứng các luồng Should have và phân quyền. |
| [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | In Review | 0/2 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/19#issuecomment-8187515318) | Vi đã rà yêu cầu DEL-09; thiếu test case US01–10 và Golden Set/rubric 15–20 câu đã hoàn thiện. |
| [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | Todo | 0/2 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/20#issuecomment-8187515773) | Vi đã nhận việc; chưa chạy test, thiếu báo cáo HTTP 400/429, kết quả AI và retest lỗi Critical/High. |
| [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | Todo | 0/2 | 0 | Chưa có | Chưa có URL demo đã kiểm tra và README tái lập. |
| [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | Todo | 0/2 | 1 | [Xem](https://github.com/ZaneC2122/project-qldacnttt/issues/22#issuecomment-8187516275) | Đã nhận việc theo WBS; chỉ kiểm tra metadata, chờ thời điểm triển khai và đầu vào #20/#21. |

**Tổng: 22/22 Issue rà trực tiếp; 2/49 AC đã tick (#1 và #2), 47/49 chưa tick; 21 comment.** 4 Done (#1, #2, #3, #6), 5 In Progress, 7 In Review, 6 Todo. 4 Issue Done đều còn AC chưa hoàn tất; cần người A review/phê duyệt theo TH2. Vi đã comment đủ 6 Issue được giao; không tự tick/phê duyệt thay A. Không đổi Estimate, baseline, trạng thái, assignee hoặc nội dung của thành viên khác. Ảnh Task 02 do PM quản lý (table_view, board_view, roadmap_view, issue_review_sample); không tạo ảnh mới ngoài phân công.


## Rà soát bổ sung frontend/UI-UX — 30/12/2026

- Đối chiếu tự động 22 dòng từ điển WBS, 22 dòng RACI và 22 dòng ma trận với Assignees live: 22 mã duy nhất, mỗi dòng đúng 1 A, ít nhất 1 R, tập R trùng tập assignee theo username của #1–#22. Quy ước `x.y ↔ 0.x.y`; CR #23 ngoài phạm vi. CR-000 ghi 22 gói. Đây là kết quả kiểm tra tài liệu cho #2, không phải phê duyệt của PM.
- Bổ sung [wireframe UX/UI low-fidelity](minh-chung/06_wireframe_ui_ux.md) cho #6 (hai luồng, bốn loại màn hình, hai kích thước). Chờ BA/PM đối chiếu User Stories #5 và review.

| Issue | Vai trò R | Giờ riêng / tổng gói | Mốc kế hoạch | Đầu ra / tình trạng kiểm chứng |
|---|---|---:|---|---|
| #2 | Change Control | 5/14 | 03–05/12/2026 | WBS/RACI/CR đủ 22 mã; đề nghị A nghiệm thu |
| #6 | UX/UI | 20/24 | 11–20/12/2026 | Wireframe mục 1–4; đề nghị A nghiệm thu |
| #16 | Form + Chat | 18/26 | 21–29/01/2027 | Đã có handoff; chưa chạy UI thật |
| #17 | Dashboard | 16/40 | 28/12/2026–14/01/2027 | Thống nhất API với Dương; chưa đo <2s |
| #18 | Giao diện Should have | 12/38 | 01–11/02/2027 | Chờ #15, #16, #17 và chốt lõi MVP |
| #22 | Slide/visual | 10/32 | 17–21/02/2027 | Chờ #20/#21; rà bố cục slide và demo |

Tổng 81h trực tiếp sáu Issue R và 38h hỗ trợ/họp = 119h; không đổi Estimate hoặc mốc baseline. Không tự đóng #16–#18/#22, không tick AC chức năng chưa triển khai.

### Kết quả kiểm tra sau khi bổ sung minh chứng

Bốn issue Done hiện có 8/9 AC được đánh dấu (#1: 2/2, #2: 3/3, #3: 1/2, #6: 2/2). Trong toàn bộ 22 gói, tổng là 8/49 AC. Điều kiện còn mở ở #3 là commit cá nhân hợp lệ của đủ 5 thành viên. [Xem bằng chứng từng issue và phần chờ người A quyết định](03_phan_cong_va_can_bang_tai.md).
***

[Minh chứng dữ liệu #8, #9 và thử nghiệm cho #13, #17](minh-chung/08_du_lieu.md) · Chờ review lược đồ và bộ mẫu. Pipeline định kỳ và dashboard chưa nghiệm thu.


## QA BA/QA — Vi1004 (31/12/2026)

Rà trực tiếp danh sách Issues #1–#22 qua GitHub, đối chiếu ma trận trên: 22/22 mã WBS, tập Assignee/R, Milestone và Depends on khớp; #23 CR ngoài phạm vi, #24/#25 không nằm trong WBS 22 gói, không tự ánh xạ hoặc thay đổi phạm vi. Bảng này là ảnh chụp trạng thái Open/Closed, AC và comment tại lượt kiểm tra, không suy ra trạng thái Project hay phê duyệt từ việc tick. Estimate/Start/Target giữ nguyên dữ liệu baseline; chưa tải lại trường custom Project trong lượt này.

| Issue | Trạng thái Issue | AC tick/tổng | Số comment tại thời điểm kiểm tra | Kết quả QA / điều kiện còn thiếu |
|---|---|---:|---:|---|
| [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | Closed | 2/2 | 2 | 2/2 AC, chưa thấy comment A phê duyệt. |
| [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | Closed | 3/3 | 4 | 3/3 AC, chưa thấy quyết định A. |
| [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | Closed | 1/2 | 0 | 1/2 AC, còn tiêu chí commit đủ thành viên. |
| [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | Open | 0/2 | 6 | Có xác nhận Dương và Trâm; thiếu biên bản/sổ rủi ro đầy đủ. |
| [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | Open | 0/2 | 1 | Chưa có khảo sát thật; #24/#25 chưa có kết quả. |
| [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | Closed | 2/2 | 2 | Có wireframe, 2/2 AC; cần A xác nhận. |
| [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | Open | 0/2 | 0 | Chờ bằng chứng duyệt kiến trúc. |
| [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | Open | 3/3 | 2 | Có ERD và seed thử; 3/3 AC tự đánh dấu; chờ PM duyệt lược đồ. |
| [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | Open | 2/3 | 2 | 20 nghề, seed, 5 mẫu QA đối chiếu; thiếu dải thu nhập và duyệt #8. |
| [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | Open | 0/2 | 0 | Chưa có log chỉ mục RAG. |
| [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | Open | 0/2 | 0 | Chưa có log tool. |
| [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | Open | 0/2 | 0 | Chưa có log API/token. |
| [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | Open | 0/3 | 2 | Có thử upsert SQLite, chưa có pipeline định kỳ thật. |
| [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | Open | 0/2 | 0 | Chưa có API chạy thật được xác nhận. |
| [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | Open | 0/2 | 0 | Chưa có HTTP 400/429. |
| [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | Open | 0/2 | 2 | Có handoff UI, chưa chạy thử. |
| [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | Open | 0/3 | 4 | Có truy vấn mẫu SQLite, chưa có đo UI/API hoặc xu hướng. |
| [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | Open | 0/2 | 2 | Chờ triển khai Should-have. |
| [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | Open | 0/2 | 1 | Chờ Test Case/Golden Set thực tế theo phạm vi. |
| [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | Open | 0/2 | 1 | Chờ kiểm thử tích hợp thật. |
| [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | Open | 0/2 | 0 | Chờ demo đã kiểm tra. |
| [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | Open | 0/2 | 2 | Chỉ kiểm tra metadata WBS, chưa triển khai đồ án. |

Tổng: 13/49 AC được đánh dấu, 36 chưa tick; 33 comment; 4 Closed (#1,#2,#3,#6) và 18 Open. Vi đã nhận việc 6/6 Issue được giao. So với snapshot 29/12, dữ liệu #8/#9 và wireframe #6 đã bổ sung; [bằng chứng C12 5 mẫu](../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md) ghi kết quả đối chiếu nguồn và seed cục bộ. Không xác nhận đã nghiệm thu, không tick thay A, không thay Issue hoặc tài liệu của đồng đội. Refs #1, #4, #5, #19, #20, #22.
