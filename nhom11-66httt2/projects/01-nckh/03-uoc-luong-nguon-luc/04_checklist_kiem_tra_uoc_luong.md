# Tự kiểm tra ước lượng nguồn lực

**Nhóm 11 · Task 03 · 23/12/2026**

Đã kiểm tra phần tính PERT theo P01–P10 ở cuối [báo cáo PERT](02_bang_uoc_luong_pert_wbs.md). Bảng dưới theo dõi 15 tiêu chí của toàn bộ Task 03. Các mục để trống cần thêm minh chứng thực tế.

## A. Phạm vi và độ bao phủ

- [x] **C01.** Bao phủ 22/22 gói cấp 3 và các Issue tương ứng. Đối chiếu mục 2.1 của [báo cáo PERT](02_bang_uoc_luong_pert_wbs.md) với [ma trận WBS và Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md).
- [x] **C02.** Mục 2.3 truy vết sáu nhóm việc ẩn tới #4, #9, #10, #14, #16, #17 và #19–#22.
- [x] **C03.** Đã loại yêu cầu ngoài phạm vi CR-01 [#23](https://github.com/ZaneC2122/project-qldacnttt/issues/23). Hai gói Should have vẫn trong WBS.
- [x] **C04.** [RBS mục 2](01_co_cau_va_nang_luc_nguon_luc.md#2-cơ-cấu-phân-rã-nguồn-lực-rbs) tách 4 nhóm, có đơn vị đo, đầu mối, giới hạn miễn phí và phương án thay thế. Chi tiết đơn giá ở mục 6 báo cáo PERT.

## B. Phương pháp và độ tin cậy

- [x] **C05.** Đủ 22 bộ O, M, P thỏa 0 < O ≤ M ≤ P. Mục 1–3 báo cáo PERT tính E, σ, V từng gói, tổng hợp 5 Milestone và căn tổng phương sai.
- [x] **C06.** Mục 5 xác định 10 gói có σ ≥ 2,00 giờ, kèm nguyên nhân và cách giảm thiểu cho từng gói.
- [x] **C07.** Mục 2.1–2.2 giải thích khối lượng, định mức và hai tình huống làm giảm hoặc tăng giờ. Xem ví dụ tính #9.
- [x] **C08.** Hệ số hiệu suất giả định 0,75 tại mục 2 của [bảng phân bổ nguồn lực](03_danh_gia_va_can_bang_nguon_luc.md). Mục 3 báo cáo PERT tách 15% dự phòng (90 giờ) khỏi E cơ sở (600 giờ).

## C. Năng lực và cân bằng

- [ ] **C09.** Trâm đã cung cấp mức 14h/tuần, hai mức tuần bận 10h và 11h; chưa xác định số tuần, chưa đủ 5 người. Xem mục 5 tệp 01.
- [ ] **C10.** Mô phỏng 144 giờ/người và hai bước chia việc. Tải cao nhất 88,2% toàn kỳ, đỉnh tuần của một người là 16,70 giờ. Bổ sung kịch bản Trâm 120,75h hiệu dụng, 98,55% tải, thiếu giờ ở một số tuần ngay cả khi dùng 14h; xem mục 8 tệp 03. Chờ xác nhận tuần bận và điều phối.

- [ ] **C11.** Trâm chưa tự xác nhận 6 điểm; Vi có điểm dự kiến, chưa kiểm định. Cần hoàn tất điểm tự chấm và minh chứng ở mục 4 tệp 01 trước khi xác nhận khoảng trống kỹ năng và người dự phòng ở mục 4 tệp 03.
- [ ] **C12.** Đã đối chiếu hạn mức công bố và điều kiện sử dụng hai nguồn tham khảo. Cần [minh chứng thực tế tại mục 6](01_co_cau_va_nang_luc_nguon_luc.md#6-sổ-kiểm-tra-nguồn-lực-thực-tế) về dữ liệu mẫu, cấu hình máy, chạy thử, hạn mức tài khoản và chi phí nếu có.

## D. GitHub Projects và kỷ luật Git

- [x] **C13.** Đã tải lại [Project](https://github.com/users/ZaneC2122/projects/2/views/1) và kiểm tra đủ 22 cặp Start Date/Target Date, 22 Estimate tổng 600 giờ và [5 hạn Milestone](https://github.com/ZaneC2122/project-qldacnttt/milestones). Không cộng dự phòng vào thẻ. Trạng thái được ghi riêng, không suy ra từ hạn.

- [ ] **C14.** Có các commit [8ae75e7](https://github.com/ZaneC2122/project-qldacnttt/commit/8ae75e7) và [160ef1b](https://github.com/ZaneC2122/project-qldacnttt/commit/160ef1b) của Cường. Vi đã có các commit dc5f97d và ebd42d5; Trâm có bản cập nhật PERT/nguồn lực ngày 30/12, chỉ đánh dấu đạt khi kiểm chứng SHA commit cá nhân trên remote và đủ cả năm thành viên. Không tính commit sai scope.
- [x] **C15.** Làm việc trên `nhom11-66httt2`. Các thay đổi giới hạn trong tài liệu Task 03 và phần đồng bộ Task 02, không sửa tệp gốc hoặc thêm tệp tạm vào bài nộp.
