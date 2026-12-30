# Phân công và cân bằng tải

## 1. Tải công việc theo RACI

Giờ kế hoạch kể cả hỗ trợ. Mỗi đồng phụ trách tính một lượt R. [Xem cách phân bổ](../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md).

| Thành viên | GitHub | Số gói R | Trước (h) | Sau đề xuất (h) | Tải nếu có 144 h/người |
| --- | --- | ---: | ---: | ---: | ---: |
| Phạm Quốc Cường | @ZaneC2122 | 6 | 112 | 124 | 86,1% |
| Nguyễn Thành Đô | @thanhdo-1301 | 8 | 167 | 127 | 88,2% |
| Phạm Huỳnh Đăng Dương | @Duonghttt2 | 5 | 104 | 118 | 81,9% |
| Tăng Thùy Trâm | @ThuyTram06 | 6 | 119 | 119 | 82,6% |
| Lê Yến Vi | @Vi1004 | 6 | 98 | 112 | 77,8% |
| Tổng | 5 người | 22 gói riêng biệt | 600 | 600 | 83,3% |

Đô giảm từ 167 xuống 127 giờ. Nhóm giữ nguyên tổng giờ từng Issue và vai trò RACI.

## 2. Mô phỏng vòng đời Issue

| Issue | R | A | Commit tham chiếu | Bằng chứng review và đóng |
| --- | --- | --- | --- | --- |
| [#1 — WBS 1.1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | @ZaneC2122, @Vi1004 | @ZaneC2122 | Cường: [`fa5565b`](https://github.com/ZaneC2122/project-qldacnttt/commit/fa5565b617e07a12050682c541b86643db80c21f) (truy vết), Vi: [`31cb4da`](https://github.com/ZaneC2122/project-qldacnttt/commit/31cb4dae2ad58f6d40f3ed68b2e296e86263f754) (rà phạm vi). Cả hai có `Refs #1`. | Project đã ghi `Done`, Issue closed (Completed). Vi đã [nhận việc trên Issue #1](https://github.com/ZaneC2122/project-qldacnttt/issues/1#issuecomment-7669770405) và hoàn tất rà soát `02_tuyen_bo_pham_vi.md`. [QA 29/12](https://github.com/ZaneC2122/project-qldacnttt/issues/1#issuecomment-8187495149) đã tick AC phạm vi; chưa thấy PM phê duyệt tiêu chí SMART hoặc bằng chứng chuyển In Review trong trao đổi. Cần A review bổ sung, không coi Done là đã đủ AC. |
| [#2 — WBS 1.2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | @thanhdo-1301, @Duonghttt2, @ThuyTram06 | @ZaneC2122 | Dương: [`c7a5fa1`](https://github.com/ZaneC2122/project-qldacnttt/commit/c7a5fa18ec5f50ea8a2fe7080e7f3334915aae0f) (RACI), Trâm: [`b04b45f`](https://github.com/ZaneC2122/project-qldacnttt/commit/b04b45f67a44385adf029cf7e669e81340449211) (Change Control). Cả hai có `Refs #2`. | Project đã ghi `Done`, Issue closed (Completed). Dương đã [nhận việc ngày 12/12/2026](https://github.com/ZaneC2122/project-qldacnttt/issues/2#issuecomment-7647452292) và [gửi phần RACI cho Cường](https://github.com/ZaneC2122/project-qldacnttt/issues/2#issuecomment-7647482639). [Trâm gửi review CR 29/12](https://github.com/ZaneC2122/project-qldacnttt/issues/2#issuecomment-8189538278). WBS/RACI/CR hiện đã ghi 22 gói; kết quả 22 mã duy nhất, đúng một A và tập R trùng Assignee tại [bảng truy vết](02_bang_anh_xa_wbs_issues.md). PM cần xác nhận phê duyệt, không hồi tố trạng thái In Review. |

Mỗi R ghi giờ bắt đầu trên issue, đẩy commit thật có [task02] và Refs #id, rồi gửi liên kết tệp hoặc commit để A kiểm tra. A đánh dấu từng tiêu chí đã đạt và ghi nhận quyết định trên issue.

### Minh chứng bổ sung #6

Issue [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) đã closed/Done và có [comment nhận việc 29/12](https://github.com/ZaneC2122/project-qldacnttt/issues/6#issuecomment-8189565211). Bản [wireframe low-fidelity ngày 30/12](minh-chung/06_wireframe_ui_ux.md) bổ sung minh chứng thực sự cho cả hai AC; chờ nhóm trưởng phê duyệt thay vì ghi nhận nghiệm thu hồi tố.

## 3. Xử lý yêu cầu thay đổi CR-01

- Issue: [CR-01 — Ứng dụng Android và iOS độc lập](https://github.com/ZaneC2122/project-qldacnttt/issues/23)
- Đề xuất: Hoãn ứng dụng mobile độc lập để giữ phạm vi Web MVP.
- Quyết định của PM: Hoãn ứng dụng Android và iOS độc lập sang giai đoạn sau. Phạm vi hiện tại là Web MVP chạy trên trình duyệt desktop và điện thoại.
- Bằng chứng: [CR-01 #23](https://github.com/ZaneC2122/project-qldacnttt/issues/23) đã gắn nhãn `out-of-scope` và đóng với lý do `not_planned`. [Bình luận ghi quyết định của PM](https://github.com/ZaneC2122/project-qldacnttt/issues/23#issuecomment-7667622255).

## Kết quả đối chiếu sau các lượt review trên

| Issue đã đóng | AC trên GitHub | Bằng chứng đã đối chiếu | Việc còn lại |
| --- | ---: | --- | --- |
| [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | 2/2 | Tệp tổng quan ghi mục tiêu SMART cho THPT và sinh viên. Scope Statement có bảng đầu ra, AC và ranh giới phạm vi. | A ghi quyết định nghiệm thu. |
| [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | 3/3 | Từ điển 22 gói, bảng rà WBS–RACI–Assignees và nhật ký CR-000 thống nhất số gói. | A ghi quyết định nghiệm thu. |
| [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | 1/2 | Đúng nhánh, đúng thư mục và danh sách năm thành viên có phân công. | Đô cần commit đúng scope để A kiểm tra tiêu chí đóng góp của cả 5 người. |
| [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | 2/2 | Wireframe có bốn loại màn hình, hai luồng người dùng và bố cục desktop/mobile. | A ghi quyết định nghiệm thu thiết kế. |

Các lượt kiểm tra này diễn ra sau khi bốn issue đã đóng. Thời điểm nghiệm thu của A cần ghi theo ngày quyết định thực tế.
