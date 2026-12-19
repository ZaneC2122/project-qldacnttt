# TH03 · Ước lượng và đánh giá nguồn lực

**Nhóm 11 · 66HTTT2**

Dự án xây dựng Web MVP dùng AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên.

**30/11/2026 – 21/02/2027 · 12 tuần · 84 ngày lịch.** Nhóm phân bổ 304,78 giờ cơ sở cho 22 gói. Bình quân mỗi người làm 43,5 phút/ngày, giảm từ 129 phút/ngày của lịch 28 ngày. Ngày cao nhất cần 2,31 giờ cho một người. Các mức này chưa dùng dự phòng.

Sau 15% dự phòng, nhóm cần **350,50 giờ**, tương đương **17.525.042 VNĐ**. Nếu mỗi người có trung bình 8 giờ rảnh/tuần và hệ số tập trung 0,75, nhóm có 360 giờ, dư 9,50 giờ. Cần xác nhận lịch học, thi và nghỉ từng tuần.

[Lịch 84 ngày và ngân sách từng gói](05_lich_va_ngan_sach_12_tuan.md)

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
| 1. Chọn dự án và liệt kê nguồn lực | [Cơ cấu, RACI và quỹ giờ](01_co_cau_va_nang_luc_nguon_luc.md) | 5 thành viên, thiết bị, phần mềm, dữ liệu, ngân sách và 12 tuần |
| 2. Lập bảng số lượng và chi phí | [Ước lượng PERT 22 gói](02_bang_uoc_luong_pert_wbs.md) · [Bảng dự toán](02_bang_uoc_luong_pert_wbs.md#tổng-hợp-số-lượng-và-chi-phí-theo-nguồn-lực) | 17.525.042 đồng nhân công quy đổi. Chi thêm 0 đồng nếu dùng được nguồn lực sẵn có và đủ hạn mức miễn phí |
| 3. Đánh giá mức độ đáp ứng | [Cân bằng theo tuần](03_danh_gia_va_can_bang_nguon_luc.md#tải-từng-tuần-trước-và-sau-bước-2) · [Nhận xét](03_danh_gia_va_can_bang_nguon_luc.md#nhận-xét-về-khả-năng-đạt-mục-tiêu) | Tuần 7 căng nhất. Phải kiểm tra lịch thật, máy, dữ liệu và hạn mức trước khi chốt |

## Các mốc cần theo dõi

| Tuần | Ngày | Đầu ra | Giờ cơ sở | Cơ sở (đ) | Dự phòng (đ) | Tổng (đ) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 30/11–06/12 | Phạm vi, Git và RACI | 28,36 | 1.417.698 | 212.655 | 1.630.353 |
| 2 | 07/12–13/12 | Khảo sát, bắt đầu UX và kiến trúc | 23,43 | 1.172.493 | 175.874 | 1.348.367 |
| 3 | 14/12–20/12 | Wireframe, kiến trúc và lược đồ | 26,80 | 1.340.226 | 201.033 | 1.541.259 |
| 4 | 21/12–27/12 | CSDL và 20 hồ sơ nghề | 27,02 | 1.350.972 | 202.646 | 1.553.618 |
| 5 | 28/12–03/01 | Chỉ mục RAG và biểu đồ | 25,85 | 1.292.222 | 193.834 | 1.486.056 |
| 6 | 04/01–10/01 | Truy vấn, bộ câu hỏi và trích dẫn | 29,13 | 1.456.313 | 218.447 | 1.674.760 |
| 7 | 11/01–17/01 | Lõi AI, dashboard và tích hợp API | 29,30 | 1.464.436 | 219.665 | 1.684.101 |
| 8 | 18/01–24/01 | API, bảo mật và giao diện | 25,28 | 1.263.834 | 189.575 | 1.453.409 |
| 9 | 25/01–31/01 | Chốt chức năng chính và đồng bộ dữ liệu | 22,82 | 1.140.973 | 171.146 | 1.312.119 |
| 10 | 01/02–07/02 | Kiểm thử và phần mở rộng đã duyệt | 17,86 | 893.889 | 134.083 | 1.027.972 |
| 11 | 08/02–14/02 | Sửa lỗi, kiểm tra lại và triển khai | 25,27 | 1.263.888 | 189.584 | 1.453.472 |
| 12 | 15/02–21/02 | Demo, báo cáo và bảo vệ | 23,66 | 1.182.223 | 177.333 | 1.359.556 |
| Tổng | 84 ngày | 22 gói | 304,78 | 15.239.167 | 2.285.875 | 17.525.042 |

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
