# 01. Cơ cấu và năng lực nguồn lực

- Nhóm: 11 — nhánh nhom11-66httt2
- Đề tài: Xây dựng hệ thống AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên
- Ngày lập bản kế hoạch: 2026-12-16
- Căn cứ: danhsachnhom.md, WBS và RACI Task 01, danh mục Issue/Estimate sơ bộ Task 02.
- Trạng thái: bản kế hoạch định lượng ban đầu; các thành viên cần xác nhận phần giờ, kỹ năng và năng lực thực tế của mình trước khi xem là đường cơ sở.

## 1. Phạm vi và nguyên tắc

WBS cấp 3 gồm 22 gói, tương ứng Issue #1–#22. Kế hoạch này tính cả gói Should have 3.5 và 4.5 để khớp WBS/Issue hiện có; chỉ loại CR-01 #23 về ứng dụng Android/iOS native do đã được ghi nhận ngoài phạm vi. Giờ nhân lực là person-hours; Focus Factor không làm giảm E PERT mà dùng riêng khi tính năng lực khả dụng.

Ở lần lập kế hoạch đầu tiên, Task 02 có giờ sơ bộ cho 18/22 gói. Bản bổ sung đã tính lại từng gói theo khối lượng và rủi ro cụ thể. Tổng cơ sở là **301,08 giờ công**, gồm cả thời gian họp của 5 thành viên. Xem [báo cáo PERT](02_bang_uoc_luong_pert_wbs.md) để đối chiếu từng Issue. Mức 346,25 giờ sau dự phòng được so với quỹ hiệu dụng giả định ở mục 5.

## 2. RBS — Cấu trúc nguồn lực

| Nhóm RBS | Nguồn lực và đơn vị đo | Hiện trạng có căn cứ | Việc cần xác nhận |
| --- | --- | --- | --- |
| 1. Nhân lực | 5 thành viên; giờ công; vai trò và kỹ năng thang 1–5 | Danh sách tên, tài khoản GitHub và vai trò có trong danhsachnhom.md; giờ WBS theo RACI và Task 02 | Mỗi người tự xác nhận giờ nhận phần việc, giờ rảnh/tuần sau lịch học/thi, ngày bận, kỹ năng và Focus Factor |
| 2. Thiết bị / tính toán | Máy cá nhân (CPU, RAM, GPU), kết nối mạng, GPU/Cloud theo giờ, lưu trữ theo GB/tháng | Chưa có kiểm kê cấu hình máy hoặc tài khoản dịch vụ trong hồ sơ nhóm | Điền cấu hình máy từng người; thử nghiệm nhu cầu embedding/inference; đối chiếu định mức dự kiến ở báo cáo PERT với kết quả chạy thử |
| 3. Phần mềm / API / dữ liệu | Tài khoản, thư viện, token, dung lượng GB, giấy phép dữ liệu | Git, GitHub Issues/Projects và Visual Studio Code được nêu trong quy trình; đề tài dự kiến dùng RAG và LLM API | Chốt nhà cung cấp LLM, vector store, DB/hosting, phiên bản thư viện, dataset, URL, giấy phép, dung lượng và quota |
| 4. Ngân sách / dự phòng | VNĐ; chi phí dịch vụ, khảo sát/in ấn, nhân công quy đổi và contingency | Chưa có dịch vụ trả phí hoặc báo giá nào được ghi nhận | Xác nhận hạn mức nhóm, chi phí thật và người duyệt; không dùng số dự toán thực hành dưới đây làm cam kết chi tiêu |

## 3. Nhân lực theo RACI

| Thành viên | Vai trò theo hồ sơ | Các gói có vai trò R chính trong RACI |
| --- | --- | --- |
| Phạm Quốc Cường (@ZaneC2122) | PM / System & AI Integration Lead | 1.1, 1.3, 1.4, 2.3, 4.1, 5.3 |
| Nguyễn Thành Đô (@thanhdo-1301) | AI Agent & Backend Developer | 1.2, 2.3, 3.2, 3.3, 3.4, 4.1, 4.2, 4.5 |
| Phạm Huỳnh Đăng Dương (@Duonghttt2) | Data Engineer & Market Analytics | 1.2, 2.4, 3.1, 3.5, 4.4 |
| Tăng Thùy Trâm (@ThuyTram06) | Frontend & UI/UX Developer | 1.2, 2.2, 4.3, 4.4, 4.5, 5.4 |
| Lê Yến Vi (@Vi1004) | Business Analyst / QA & Documentation | 1.1, 1.4, 2.1, 5.1, 5.2, 5.4 |

RACI thể hiện vai trò được giao, không thay cho tự đánh giá năng lực hoặc xác nhận quỹ giờ cá nhân.

## 4. Skill Matrix — tự chấm thang 1–5

Quy ước: 1 = mới làm quen, 2 = cơ bản, 3 = tự làm được việc vừa, 4 = thành thạo, 5 = có thể hướng dẫn người khác. Dấu “chưa tự chấm” là chủ ý; không suy diễn điểm từ chức danh hoặc RACI. Mỗi thành viên điền điểm và ghi một minh chứng ngắn (môn học, sản phẩm, bài tập hoặc kinh nghiệm).

| Kỹ năng | Cường | Đô | Dương | Trâm | Vi | Minh chứng cần ghi |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| PM, lập kế hoạch, Git/GitHub | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Repo, issue, kế hoạch đã làm |
| Python / AI / RAG / đánh giá LLM | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Mã hoặc bài tập liên quan |
| Backend / API / bảo mật | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | API, kiểm thử hoặc triển khai đã làm |
| SQL / xử lý và kiểm chứng dữ liệu | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Schema, pipeline hoặc dữ liệu đã làm |
| Frontend / UX / trực quan hóa | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Wireframe, giao diện hoặc biểu đồ |
| QA / viết báo cáo / nghiên cứu | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Chưa tự chấm | Test case, báo cáo hoặc khảo sát |

### Hướng dẫn thành viên hoàn tất

Mỗi người thay “Chưa tự chấm” ở cột mình bằng 1–5 và thêm minh chứng ở mục này hoặc bình luận trong Issue tương ứng. Sau khi điền, nhóm trưởng đối chiếu điểm với độ khó WBS để chốt Skill Gap và người dự phòng trong tài liệu 03.

## 5. Quỹ giờ khả dụng

Kế hoạch điều chỉnh từ **30/11 đến 27/12/2026**, tính cả hai đầu mốc, gồm 28 ngày và 4 tuần. Đây là lịch mục tiêu thay thế thời lượng ban đầu ở Task 01. Chưa có lịch học, lịch thi hoặc lịch bận cá nhân của thành viên nên chưa thể tính Available Hours thực tế.

Công thức: Available Hours = số tuần × giờ rảnh/tuần sau khi trừ lịch học/thi/bận cá nhân × Focus Factor. Mốc mô phỏng ở Task 03 dùng Focus Factor 0,75 (nằm trong khoảng 0,70–0,80), nhưng giờ rảnh/tuần dưới đây chỉ là kịch bản để kiểm tra độ nhạy, không phải dữ liệu cá nhân đã xác nhận.

| Thành viên | Số tuần | Giờ rảnh/tuần đã trừ lịch học/thi — cần tự điền | Focus Factor tạm dùng | Available Hours thực tế |
| --- | ---: | ---: | ---: | ---: |
| Cường | 4 | Chưa xác nhận | 0,75 | Chưa tính |
| Đô | 4 | Chưa xác nhận | 0,75 | Chưa tính |
| Dương | 4 | Chưa xác nhận | 0,75 | Chưa tính |
| Trâm | 4 | Chưa xác nhận | 0,75 | Chưa tính |
| Vi | 4 | Chưa xác nhận | 0,75 | Chưa tính |

### Các mức quỹ giờ trong bốn tuần

| Giờ rảnh mỗi người mỗi tuần | Hiệu dụng mỗi người (h) | Hiệu dụng cả nhóm (h) | Dư hoặc thiếu so với 346,25 h |
| ---: | ---: | ---: | ---: |
| 10 | 30 | 150 | −196,25 |
| 20 | 60 | 300 | −46,25 |
| 22 | 66 | 330 | −16,25 |
| 23 | 69 | 345 | −1,25 |
| **24** | **72** | **360** | **+13,75** |

Mỗi giờ rảnh tăng thêm mỗi tuần ở cả năm người tạo thêm 15 giờ hiệu dụng cho toàn kỳ. Ngưỡng bình quân là 346,245833 / (5 × 4 × 0,75) ≈ 23,0831 giờ. Chọn 24 để thử phương án tròn giờ. Đây là yêu cầu về năng lực của phương án đủ 22 gói. Từng người cần đối chiếu với lịch học trước khi cam kết.

### Xác nhận cá nhân trên nhánh nhóm

Điền sáu điểm và minh chứng ở mục 4, giờ khả dụng tại mục 5 và một dòng dưới đây. Chỉ ghi tổng giờ sau khi trừ lịch bận. Nếu quỹ giờ thay đổi theo tuần, lấy tổng giờ rảnh bốn tuần nhân hệ số tập trung. Đối chiếu [phân bổ cuối theo Issue](03_danh_gia_va_can_bang_nguon_luc.md) và nêu rõ phần ước lượng mình đồng ý hoặc đề xuất sửa, kèm lý do.

| Người | 30/11–06/12 | 07–13/12 | 14–20/12 | 21–27/12 | Issue, O/M/P hoặc giờ hỗ trợ và căn cứ |
| --- | ---: | ---: | ---: | ---: | --- |
| Cường | — | — | — | — | Chờ xác nhận |
| Đô | — | — | — | — | Chờ xác nhận |
| Dương | — | — | — | — | Chờ xác nhận |
| Trâm | — | — | — | — | Chờ xác nhận |
| Vi | — | — | — | — | Chờ xác nhận |

## 6. Kiểm kê phi nhân lực cần chốt

Mục 6 của [báo cáo PERT](02_bang_uoc_luong_pert_wbs.md) nêu số máy, dung lượng, số lượt gọi, token và dự toán để thử nghiệm. Bảng dưới theo dõi những gì cần xác minh trước khi phê duyệt.

| Hạng mục | Kế hoạch/đơn vị theo dõi | Trạng thái |
| --- | --- | --- |
| Máy cá nhân | CPU, RAM, GPU, ổ đĩa trống, mạng; ghi cho từng máy | Chưa kiểm kê |
| Compute cho RAG/AI | GPU-hours, GB RAM-hours, GB/tháng | Chưa đo; thử với dữ liệu mẫu. Nếu dùng LLM API hosted thì không giả định cần GPU huấn luyện; vẫn phải đo nhu cầu embedding/vector |
| Phần mềm | Số tài khoản GitHub; số thành viên; thư viện/phiên bản | 5 thành viên có tài khoản GitHub trong danh sách nhóm; Git/GitHub Project/VS Code có trong quy trình |
| API | Tên model/nhà cung cấp, số request/token, quota và hạn mức | Chưa xác định; không có căn cứ để chốt chi phí |
| Dataset | URL, giấy phép, ngày truy cập, số bản ghi/GB, công làm sạch/gán nhãn | WBS dự kiến tối thiểu 15–20 ngành/vị trí; URL và giấy phép nguồn chưa ghi trong Task 01/02 |
| Ngân sách tiền mặt | Cloud/API/hosting/tên miền/khảo sát/in ấn, VNĐ | Chưa có khoản trả phí được xác nhận; cần cập nhật sau khi chọn dịch vụ |

## 7. Mốc chốt dữ liệu

Trước khi nhóm duyệt đường cơ sở Task 03, từng thành viên cần tự điền: giờ rảnh/tuần; lịch bận/thi; điểm kỹ năng và minh chứng; phần Estimate mình nhận trong các Issue đồng phụ trách; cấu hình thiết bị nếu dùng cho huấn luyện hoặc chạy thử. Sau đó cập nhật dữ liệu đã thống nhất vào tài liệu 02–03 và GitHub Project.
