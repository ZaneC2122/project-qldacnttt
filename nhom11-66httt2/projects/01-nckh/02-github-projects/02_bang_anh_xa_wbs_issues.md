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


### Kiểm tra trực tiếp checklist nghiệm thu từng Issue (29/12/2026)

| Issue | Status trên Project | AC đã tick / tổng | Comment | Liên kết truy vết trong phần trao đổi | Kết luận QA |
|---|---|---:|---:|---:|---|
| [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | Done | 1/2 | 2 | 10 | Có Scope; còn 1 AC và phê duyệt A |
| [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | Done | 0/3 | 2 | 9 | Done nhưng AC chưa tick; cần A xác nhận |
| [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | Done | 0/2 | 0 | 0 | Done nhưng AC chưa tick; cần A xác nhận |
| [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | In Progress | 0/2 | 3 | 12 | Đang thực hiện; chưa đủ AC |
| [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | In Review | 0/2 | 1 | 4 | Chờ minh chứng và A review |
| [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | Done | 0/2 | 0 | 0 | Done nhưng AC chưa tick; cần A xác nhận |
| [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | In Review | 0/2 | 0 | 0 | Chờ minh chứng và A review |
| [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | In Review | 0/3 | 1 | 1 | Chờ minh chứng và A review |
| [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | In Review | 0/3 | 1 | 1 | Chờ minh chứng và A review |
| [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | In Review | 0/2 | 0 | 0 | Chờ minh chứng và A review |
| [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | In Progress | 0/2 | 0 | 0 | Đang thực hiện; chưa đủ AC |
| [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | In Review | 0/2 | 0 | 0 | Chờ minh chứng và A review |
| [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | In Progress | 0/3 | 1 | 2 | Đang thực hiện; chưa đủ AC |
| [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | In Progress | 0/2 | 0 | 0 | Đang thực hiện; chưa đủ AC |
| [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | In Progress | 0/2 | 0 | 0 | Đang thực hiện; chưa đủ AC |
| [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | Todo | 0/2 | 0 | 0 | Chưa nghiệm thu theo kế hoạch |
| [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | Todo | 0/3 | 1 | 2 | Chưa nghiệm thu theo kế hoạch |
| [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | Todo | 0/2 | 0 | 0 | Chưa nghiệm thu theo kế hoạch |
| [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | In Review | 0/2 | 1 | 4 | Chờ minh chứng và A review |
| [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | Todo | 0/2 | 1 | 5 | Chưa nghiệm thu theo kế hoạch |
| [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | Todo | 0/2 | 0 | 2 | Chưa nghiệm thu theo kế hoạch |
| [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | Todo | 0/2 | 1 | 4 | Chưa nghiệm thu theo kế hoạch |

Tổng: 22/22 Issue đã rà trực tiếp, 1/49 AC được tick; 48/49 chưa tick. Số liên kết truy vết (blob/commit) chỉ phản ánh liên kết xuất hiện trong phần trao đổi, không đồng nghĩa minh chứng đạt AC. Đặc biệt #1, #2, #3, #6 đang Done nhưng chưa hoàn tất checklist. Vi đã comment trên 6 Issue được phân công (#1, #4, #5, #19, #20, #22); không tự phê duyệt thay người A. R bổ sung minh chứng gắn từng AC; A review, xác nhận checklist và cập nhật trạng thái theo quy trình TH2. #22 chỉ rà metadata/checklist theo TH2, không triển khai đồ án cuối kỳ.
