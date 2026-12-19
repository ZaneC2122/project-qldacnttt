# TH03 · Ước lượng và đánh giá nguồn lực

**Nhóm 11 · 66HTTT2**

Dự án xây dựng Web MVP dùng AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên.

**Lịch điều chỉnh từ 30/11 đến 27/12/2026.** Bốn tuần thay cho thời lượng trong hồ sơ phạm vi ban đầu. Nhóm cần 301,08 giờ cho 22 gói, tương đương 346,25 giờ khi tính thêm 15% dự phòng. Phương án 24 giờ rảnh mỗi người mỗi tuần tạo ra 360 giờ hiệu dụng. Phần dư 13,75 giờ phụ thuộc vào xác nhận của từng người.

## Bốn nhóm nguồn lực

| Nhóm | Nội dung tra cứu |
| --- | --- |
| [1. Nhân lực](01_co_cau_va_nang_luc_nguon_luc.md#21-nhân-lực) | Vai trò, kỹ năng, tải từng người và độ nhạy với hệ số tập trung 0,70–0,80 |
| [2. Hạ tầng và thiết bị](01_co_cau_va_nang_luc_nguon_luc.md#22-hạ-tầng-và-thiết-bị) | Máy cá nhân, GPU/VRAM, Cloud, CSDL, lưu trữ và môi trường demo |
| [3. Phần mềm, API và dữ liệu](01_co_cau_va_nang_luc_nguon_luc.md#23-phần-mềm-api-và-dữ-liệu) | Công cụ, hạn mức, tốc độ gọi, nguồn dữ liệu, giấy phép và phương án thay thế |
| [4. Ngân sách và dự phòng](01_co_cau_va_nang_luc_nguon_luc.md#24-ngân-sách-và-dự-phòng) | Nhân công, chi trực tiếp, dự phòng 15% và tình huống vượt hạn mức |

[Kiểm kê máy và minh chứng thực tế](01_co_cau_va_nang_luc_nguon_luc.md#6-sổ-kiểm-tra-nguồn-lực-thực-tế) cần được bổ sung trước khi xác nhận C12.

## Đối chiếu ba yêu cầu

| Yêu cầu | Minh chứng | Kết quả chính |
| --- | --- | --- |
| 1. Chọn dự án và liệt kê nguồn lực | [Cơ cấu, RACI và quỹ giờ](01_co_cau_va_nang_luc_nguon_luc.md) | 5 thành viên, thiết bị, phần mềm, dữ liệu, ngân sách và 4 tuần |
| 2. Lập bảng số lượng và chi phí | [Ước lượng PERT 22 gói](02_bang_uoc_luong_pert_wbs.md) · [Bảng dự toán](02_bang_uoc_luong_pert_wbs.md#tổng-hợp-số-lượng-và-chi-phí-theo-nguồn-lực) | 17.312.292 đồng nhân công quy đổi. Chi thêm 0 đồng nếu dùng được nguồn lực sẵn có và đủ hạn mức miễn phí |
| 3. Đánh giá mức độ đáp ứng | [Cân bằng theo tuần](03_danh_gia_va_can_bang_nguon_luc.md#tải-từng-tuần-trước-và-sau-bước-2) · [Nhận xét](03_danh_gia_va_can_bang_nguon_luc.md#nhận-xét-về-khả-năng-đạt-mục-tiêu) | Tuần 3 căng nhất. Phải kiểm tra lịch thật, máy, dữ liệu và hạn mức trước khi chốt |

## Các mốc cần theo dõi

| Tuần | Đầu ra dự kiến | Giờ cơ sở |
| --- | --- | ---: |
| 30/11–06/12 | Phạm vi, phân công và kiến trúc | 68,58 |
| 07–13/12 | Lược đồ, dữ liệu mẫu và chỉ mục truy xuất | 72,21 |
| 14–20/12 | Lõi AI, Dashboard, API và giao diện | 84,84 |
| 21–27/12 | Kiểm thử, demo, báo cáo và hai phần mở rộng nếu đủ điều kiện | 75,45 |

[Project](https://github.com/users/ZaneC2122/projects/2/views/1) · [Lịch và phụ thuộc từng Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md) · [Tự kiểm tra 15 tiêu chí](04_checklist_kiem_tra_uoc_luong.md)

## Phần từng thành viên tự xác nhận

1. Mở [hồ sơ nguồn lực](01_co_cau_va_nang_luc_nguon_luc.md) trên nhánh `nhom11-66httt2`, chọn biểu tượng bút chì. Điền 6 điểm kỹ năng và minh chứng tại mục 4, giờ rảnh từng tuần đã trừ lịch học, tổng giờ hiệu dụng và ước lượng của mình tại mục 5. Chỉ ghi số giờ, giữ riêng lịch cá nhân.
2. Đối chiếu số giờ được đề xuất tại mục 3.1 của [bảng phân bổ](03_danh_gia_va_can_bang_nguon_luc.md). Ghi Issue, phần mình thực hiện, căn cứ và mức giờ có thể nhận. Báo PM nếu cần đổi.
3. Chọn **Commit changes** bằng tài khoản cá nhân trên nhánh nhóm. Ví dụ với Đô sau khi đã rà thực tế, dùng `docs(nhom11-66httt2): [task03] ra soat uoc luong RAG va quy gio (Refs #10)`. Mỗi người thay nội dung và mã Issue theo phần đã làm.

| Người | Phần cần kiểm tra riêng |
| --- | --- |
| Cường | Kiến trúc #7, tích hợp #14, hạn mức chi và tải sau điều phối |
| Đô | O/M/P của #10–#12, #15, RAM và lượt gọi API thử nghiệm |
| Dương | Lược đồ #8, thời gian chuẩn hóa mẫu, URL và quyền sử dụng dữ liệu #9 |
| Trâm | Giờ thực hiện #16–#18 và hỗ trợ chuẩn hóa #9 |
| Vi | Bộ câu hỏi #19, chia việc kiểm thử #20 và báo cáo #22 |
