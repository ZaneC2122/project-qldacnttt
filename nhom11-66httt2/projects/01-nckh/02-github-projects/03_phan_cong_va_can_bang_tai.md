# Phân công và cân bằng tải

## 1. Tải công việc theo RACI

Dữ liệu cập nhật theo [báo cáo PERT ngày 19/12/2026](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md). Mỗi người đồng phụ trách được tính một lượt R. Giờ thực hiện được chia giữa các thành viên, kể cả giờ tham dự họp #4. Việc nhận hỗ trợ chưa làm thay đổi vai trò R.

| Thành viên | GitHub | Số gói R | Trước (h) | Sau đề xuất (h) | Tải nếu có 72 h/người |
| --- | --- | ---: | ---: | ---: | ---: |
| Phạm Quốc Cường | @ZaneC2122 | 6 | 48,24 | 60,24 | 83,7% |
| Nguyễn Thành Đô | @thanhdo-1301 | 8 | 88,03 | 59,53 | 82,7% |
| Phạm Huỳnh Đăng Dương | @Duonghttt2 | 5 | 53,42 | 55,92 | 77,7% |
| Tăng Thùy Trâm | @ThuyTram06 | 6 | 57,54 | 62,04 | 86,2% |
| Lê Yến Vi | @Vi1004 | 6 | 57,55 | 67,05 | 93,1% |
| **Tổng** | 5 người | 22 gói riêng biệt | 304,78 | 304,78 | 84,7% |

[Phân bổ chi tiết](../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md) giữ nguyên RACI. Chênh lệch tải giảm từ 55,3 xuống 15,5 điểm phần trăm.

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
