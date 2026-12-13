# Phân công và cân bằng tải

## 1. Tải công việc theo RACI

Số issue tính theo lượt phân công R. Một issue đồng phụ trách được tính vào số issue của từng R. Tổng Estimate cá nhân lấy phần giờ thực hiện đã thống nhất, nhằm giữ tổng giờ của nhóm bằng tổng giờ của các gói.

| Thành viên | GitHub | Số gói được phân công | Tổng Estimate (giờ) | Đánh giá mức cân bằng |
| --- | --- | ---: | ---: | --- |
| Phạm Quốc Cường | @ZaneC2122 | 6 | 30 (tạm tính) | Phần dự kiến của #1 (6 giờ), #3 (6 giờ), #4 (8 giờ) và #21 (10 giờ). Chờ phân bổ #7 và #14 với Đô. |
| Nguyễn Thành Đô | @thanhdo-1301 | 8 | 8 (tạm tính) | Phần dự kiến còn lại của #2 (2 giờ) và #18 (6 giờ), chờ Đô xác nhận. Cần nhập kế hoạch #10, #11, #12, #15 và chốt phần giờ #7, #14. |
| Phạm Huỳnh Đăng Dương | @Duonghttt2 | 5 | 48 | Tuần 04–10/01 dự kiến 16 giờ cho #9. Nếu #13 trễ, rà phần tải trùng với #17. |
| Tăng Thùy Trâm | @ThuyTram06 | 6 | 48 | Tuần 18–28/01 trùng tải giữa #16 (12h) và #17 (10h); ưu tiên hoàn tất #16, #17 trước khi triển khai gói Should have #18. |
| Lê Yến Vi | @Vi1004 | 6 | 52 | Tuần 01–08/02 cao điểm 12 giờ cho #20 (+~1 giờ #4). Hoàn thành #19 trước ở Tuần 8 để tránh dồn tải. |

Các số tạm tính lấy phần giờ còn lại từ Estimate của gói sau khi trừ phần đã ghi cho đồng phụ trách. Tổng giờ của Cường và Đô còn chờ xác nhận các gói chung.

Nhóm rà tải theo tuần, đặc biệt các gói đồng phụ trách. Ghi rõ phân bổ hoặc điều chỉnh giờ sau khi từng R xác nhận.

Giờ dự kiến của Dương gồm 2 giờ rà RACI (#2), 10 giờ thiết kế dữ liệu (#8), 16 giờ chuẩn bị dữ liệu mẫu (#9), 10 giờ cho pipeline (#13) và 10 giờ làm API số liệu (#17). Phần giờ của các đồng phụ trách #2 và #17 chờ họ xác nhận.

Giờ dự kiến của Trâm gồm 2 giờ rà Change Control (#2), 12 giờ thiết kế UX & Wireframe (#6), 12 giờ phát triển giao diện hồ sơ & Chat UI (#16), 10 giờ làm giao diện Dashboard (#17), 6 giờ giao diện mở rộng (#18) và 6 giờ thiết kế slide bảo vệ (#22). Phần giờ của Đô ở #2, #18 chờ đồng phụ trách xác nhận.

Giờ dự kiến của Vi gồm 6 giờ tuyên bố phạm vi (#1), 8 giờ theo dõi Sprint & rủi ro (#4), 10 giờ khảo sát & User Stories (#5), 10 giờ bộ Test Case & Golden Evaluation Set (#19), 12 giờ kiểm thử tích hợp (#20) và 6 giờ biên tập báo cáo (#22). Phần giờ của đồng phụ trách #1, #4 (Cường) chờ xác nhận; #22 thống nhất 6 giờ báo cáo (Vi) và 6 giờ slide (Trâm).

## 2. Mô phỏng vòng đời Issue

| Issue | R | A | Commit tham chiếu | Bằng chứng review và đóng |
| --- | --- | --- | --- | --- |
| [#1 — WBS 1.1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | @ZaneC2122, @Vi1004 | @ZaneC2122 | Cường: [`fa5565b`](https://github.com/ZaneC2122/project-qldacnttt/commit/fa5565b617e07a12050682c541b86643db80c21f) (truy vết), Vi: [`31cb4da`](https://github.com/ZaneC2122/project-qldacnttt/commit/31cb4dae2ad58f6d40f3ed68b2e296e86263f754) (rà phạm vi). Cả hai có `Refs #1`. | Project: `In Progress`. Vi đã [nhận việc trên Issue #1](https://github.com/ZaneC2122/project-qldacnttt/issues/1#issuecomment-7669770405) và hoàn tất rà soát `02_tuyen_bo_pham_vi.md`. Chờ bình luận của Cường, gửi link tệp/commit review, `In Review`, phê duyệt checklist, `Done` và đóng Completed. |
| [#2 — WBS 1.2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | @thanhdo-1301, @Duonghttt2, @ThuyTram06 | @ZaneC2122 | Dương: [`c7a5fa1`](https://github.com/ZaneC2122/project-qldacnttt/commit/c7a5fa18ec5f50ea8a2fe7080e7f3334915aae0f) (RACI), Trâm: [`b04b45f`](https://github.com/ZaneC2122/project-qldacnttt/commit/b04b45f67a44385adf029cf7e669e81340449211) (Change Control). Cả hai có `Refs #2`. | Project: `In Progress`. Dương đã [nhận việc ngày 12/12/2026](https://github.com/ZaneC2122/project-qldacnttt/issues/2#issuecomment-7647452292) và [gửi phần RACI cho Cường](https://github.com/ZaneC2122/project-qldacnttt/issues/2#issuecomment-7647482639). Chờ Đô sửa hai chỗ ghi 21 gói, commit `[task02]` có `Refs #2` và gửi review. Trâm xác nhận đầu ra Change Control. Nghiệm thu sau khi #1 hoàn tất. |

Mỗi R ghi giờ bắt đầu trên issue, đẩy commit thật có [task02] và Refs #id, rồi gửi liên kết tệp hoặc commit để A kiểm tra. A đánh dấu từng tiêu chí đã đạt và ghi nhận quyết định trên issue.

## 3. Xử lý yêu cầu thay đổi CR-01

- Issue: [CR-01 — Ứng dụng Android và iOS độc lập](https://github.com/ZaneC2122/project-qldacnttt/issues/23)
- Đề xuất: Hoãn ứng dụng mobile độc lập để giữ phạm vi Web MVP.
- Quyết định của PM: Hoãn ứng dụng Android và iOS độc lập sang giai đoạn sau. Phạm vi hiện tại là Web MVP chạy trên trình duyệt desktop và điện thoại.
- Bằng chứng: [CR-01 #23](https://github.com/ZaneC2122/project-qldacnttt/issues/23) đã gắn nhãn `out-of-scope` và đóng với lý do `not_planned`. [Bình luận ghi quyết định của PM](https://github.com/ZaneC2122/project-qldacnttt/issues/23#issuecomment-7667622255).
