# 01. Cơ cấu và năng lực nguồn lực

- Nhóm: 11 — nhánh nhom11-66httt2
- Đề tài: Xây dựng hệ thống AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên
- Ngày lập bản kế hoạch: 2026-12-16
- Căn cứ: danhsachnhom.md, WBS và RACI Task 01, danh mục Issue/Estimate sơ bộ Task 02.
- Trạng thái: bản kế hoạch định lượng ban đầu; các thành viên cần xác nhận phần giờ, kỹ năng và năng lực thực tế của mình trước khi xem là đường cơ sở.

## 1. Phạm vi và nguyên tắc

WBS cấp 3 gồm 22 gói, tương ứng Issue #1–#22. Kế hoạch này tính cả gói Should have 3.5 và 4.5 để khớp WBS/Issue hiện có; chỉ loại CR-01 #23 về ứng dụng Android/iOS native do đã được ghi nhận ngoài phạm vi. Giờ nhân lực là person-hours; Focus Factor không làm giảm E PERT mà dùng riêng khi tính năng lực khả dụng.

Ở lần lập kế hoạch đầu tiên, Task 02 có giờ sơ bộ cho 18/22 gói. Bản bổ sung đã tính lại từng gói theo khối lượng và rủi ro cụ thể. Tổng cơ sở là **301,08 giờ công**, gồm cả thời gian họp của 5 thành viên. Xem [báo cáo PERT](02_bang_uoc_luong_pert_wbs.md) để đối chiếu từng Issue. Mức 346,25 giờ sau dự phòng được so với quỹ hiệu dụng giả định ở mục 5.

## 2. Cơ cấu phân rã nguồn lực (RBS)

**Web MVP · 30/11–27/12/2026 · 22 gói WBS.** Bảng phân rã dưới đây cho biết mỗi gói cần dùng nguồn lực nào, ai kiểm tra và mức nào là đủ. Mã RBS phân loại nguồn lực. Mã # dẫn tới công việc trong [ma trận WBS và Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

| Mã | Nhóm nguồn lực | Các thành phần | Đầu mối |
| --- | --- | --- | --- |
| RBS 1 | [Nhân lực](#21-nhân-lực) | 1.1 Vai trò và kỹ năng · 1.2 Giờ rảnh · 1.3 Hệ số tập trung | Cả 5 thành viên |
| RBS 2 | [Hạ tầng và thiết bị](#22-hạ-tầng-và-thiết-bị) | 2.1 Máy cá nhân · 2.2 Cloud thử nghiệm · 2.3 CSDL và lưu trữ · 2.4 Máy chủ demo | Đô, Dương, Cường |
| RBS 3 | [Phần mềm, API và dữ liệu](#23-phần-mềm-api-và-dữ-liệu) | 3.1 Công cụ và thư viện · 3.2 API mô hình · 3.3 Dữ liệu nghề và xu hướng | Cường, Trâm, Đô, Dương, Vi |
| RBS 4 | [Ngân sách và dự phòng](#24-ngân-sách-và-dự-phòng) | 4.1 Nhân công · 4.2 Chi trực tiếp · 4.3 Dự phòng | Cường cùng người phụ trách từng khoản |

### 2.1. Nhân lực

**1.1. Vai trò và kỹ năng.** Nhóm có 5 người. Vi kiêm BA và QA. Các kỹ năng trong bảng là năng lực cần cho công việc. Mỗi người tự chấm từ 1 đến 5 và ghi minh chứng ở mục 4. Cường đối chiếu với phân công ở mục 3 trước khi duyệt người hỗ trợ.

| Thành viên | Vai trò và kỹ năng trọng tâm | Issue tiêu biểu | Giờ sau cân bằng | Tuần cao nhất | Giờ cao nhất |
| --- | --- | --- | ---: | ---: | ---: |
| Cường | PM, kiến trúc và tích hợp API | #1, #7, #14, #21 | 59,19 | 1 | 17,42 |
| Đô | Dev backend, RAG và kiểm thử API | #10–#12, #15 | 59,00 | 3 | 17,35 |
| Dương | Kỹ sư dữ liệu, SQL và xác minh nguồn | #8, #9, #13, #17 | 55,39 | 2 | 17,51 |
| Trâm | Dev frontend, UX và biểu đồ | #6, #16–#18 | 61,51 | 3 | 17,48 |
| Vi | BA, QA, tiêu chí nghiệm thu và tài liệu | #5, #19, #20, #22 | 65,99 | 1 | 17,57 |
| **Tổng giờ công cơ sở** | **5 người** | **22 gói** | **301,08** | | |

**1.2. Quỹ giờ rảnh.** Mỗi người trừ lịch học, thi và việc riêng trước khi điền từng tuần tại mục 5. Kịch bản đề xuất cần 24 giờ rảnh/người/tuần. Xem [tải trước và sau khi chia việc](03_danh_gia_va_can_bang_nguon_luc.md#tải-từng-tuần-trước-và-sau-bước-2).

**1.3. Hệ số tập trung.** Tính quỹ hiệu dụng bằng tổng giờ rảnh nhân hệ số tập trung. Bảng giữ nguyên 24 giờ rảnh/người/tuần để kiểm tra độ nhạy.

| Hệ số | Giờ hiệu dụng/người/tuần | Giờ/người trong 4 tuần | Quỹ nhóm (giờ) | So với 346,25 giờ gồm dự phòng |
| ---: | ---: | ---: | ---: | ---: |
| 0,70 | 16,80 | 67,20 | 336,00 | Thiếu 10,25 |
| **0,75** | **18,00** | **72,00** | **360,00** | **Dư 13,75** |
| 0,80 | 19,20 | 76,80 | 384,00 | Dư 37,75 |

Với hệ số 0,75, tuần đầu Vi chỉ còn 0,43 giờ. Nếu quỹ giờ thực tế thấp hơn nhu cầu, Cường rà phần tài liệu có thể nhận thêm trước khi xét hoãn #13 và #18. Chỉ điều chỉnh phạm vi sau khi nhóm phê duyệt.

### 2.2. Hạ tầng và thiết bị

Các mức sau là nhu cầu dự kiến. Mục 6 dành cho kết quả đo và hạn mức thực của tài khoản.

| Mã | Tài nguyên và định mức | Giới hạn cần kiểm tra | Nếu thiếu hoặc hết hạn mức |
| --- | --- | --- | --- |
| 2.1 | 5 máy cá nhân có mạng, trong đó 1 máy thử #10 dự kiến có 4 lõi CPU, 8 GB RAM và 5 GB trống | Ghi CPU, RAM, GPU, VRAM và dung lượng trống của từng máy. Dùng CPU cho chỉ mục nhỏ, gọi LLM qua API. Dự kiến 0 giờ huấn luyện GPU, không yêu cầu VRAM riêng cho phương án này | Đô giảm số bản ghi mỗi lô, thử lại trên máy đủ RAM và ghi thời gian phản hồi |
| 2.2 | Dự kiến thử bằng CPU cục bộ. Nếu cần, dùng 1 notebook Colab trong tối đa 2 phiên × 1 giờ để thử embedding #10. Không dự trù thuê VPS hoặc dùng Kaggle | [Colab miễn phí](https://research.google.com/colaboratory/faq.html) phân bổ tài nguyên linh hoạt, không bảo đảm GPU, VRAM hay thời lượng phiên. Hai giờ là mức nhóm dự kiến dùng | Lưu kết quả sau từng lô, tải bản sao về máy. Khi mất phiên hoặc không có GPU, chạy tiếp trên CPU |
| 2.3 | Đề xuất 1 CSDL PostgreSQL và 1 chỉ mục pgvector cho #8–#11. Dành 1 GB gồm 0,10 GB dữ liệu, 0,40 GB chỉ mục và 0,50 GB bản sao | Dương kiểm tra kích thước sau khi nạp mẫu và phục hồi thử. Dung lượng phụ thuộc ổ đĩa máy, ngưỡng rà soát nội bộ là 0,80 GB | Loại bản trùng, dựng lại chỉ mục từ dữ liệu đã kiểm tra, chuyển bản sao sang máy dự phòng |
| 2.4 | 1 dịch vụ web demo #21 trong tháng 12. Cửa sổ 24–27/12 cần tối đa 96 giờ nếu chạy liên tục | [Render Free](https://render.com/docs/free) có 750 giờ máy/tháng dùng chung cho workspace. Dịch vụ ngủ sau 15 phút không có yêu cầu đến. Tệp ghi cục bộ có thể mất khi khởi động lại | Cường kiểm tra số giờ còn lại, thử khởi động trước demo và giữ dữ liệu gốc ngoài dịch vụ. Nếu thiếu quota, chạy demo cục bộ. Nếu phải có URL công khai, xin duyệt hosting trước khi nghiệm thu |

### 2.3. Phần mềm, API và dữ liệu

**3.1. Công cụ phát triển.** Nhóm dùng Git, 5 tài khoản GitHub và [1 Project](https://github.com/users/ZaneC2122/projects/2) cho 22 thẻ. [GitHub giới hạn 50.000 mục mỗi Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project), kể cả lưu trữ. Nếu không cập nhật được Project, ghi thay đổi vào ma trận WBS, rồi đồng bộ khi khôi phục quyền truy cập.

Đề xuất mỗi máy dùng VS Code hoặc trình soạn thảo sẵn có. Đô thử Python, FastAPI và thư viện kết nối PostgreSQL cho #14. Trâm thử React và Chart.js cho #16–#17. Các công cụ chạy cục bộ phụ thuộc cấu hình và giấy phép từng phiên bản. Trước khi tích hợp, lưu phiên bản, giấy phép và tệp khóa phụ thuộc. Nếu không cài được, dùng môi trường đã kiểm thử của nhóm.

**3.2. LLM API cho #11, #12, #19 và #20.** Đô kiểm tra giới hạn theo mô hình và tài khoản trước khi chạy. Vi giữ riêng 60 lượt đánh giá thật.

| Đợt gọi | Lượt | Token vào | Token ra | Tổng token |
| --- | ---: | ---: | ---: | ---: |
| 20 câu hỏi × 3 lần | 60 | 90.000 | 30.000 | 120.000 |
| Tích hợp và demo | 40 | 60.000 | 20.000 | 80.000 |
| **Tổng dự kiến** | **100** | **150.000** | **50.000** | **200.000** |

- **Hạn mức tham khảo.** [Groq, mô hình `openai/gpt-oss-20b`](https://console.groq.com/docs/rate-limits) công bố 10 yêu cầu/phút, 100 yêu cầu/ngày, 8.000 token/phút và 200.000 token/ngày trong bảng miễn phí. Đây là phương án tham khảo, chưa đặt dịch vụ. Đối chiếu [hạn mức thực tế](https://console.groq.com/settings/limits) và các giới hạn riêng cho đầu vào, đầu ra trước khi dùng.
- **Giới hạn của nhóm.** Mỗi lượt dự trù 1.500 token vào và 500 token ra. Giới hạn 3 lượt/phút, tương đương 6.000 token/phút. Tách 60 lượt và 40 lượt sang các ngày khác nhau để còn chỗ thử lại. Đếm cả yêu cầu phát sinh do gọi công cụ và thử lại theo nhật ký sử dụng.
- **Khi chạm giới hạn.** Dừng gửi, kiểm tra thời gian chờ và quota còn lại. Dùng phản hồi mẫu cho thử giao diện, chuyển đánh giá thật sang kỳ hạn mức kế tiếp. Không tính phản hồi mẫu vào kết quả đánh giá.

**3.3. Hai nguồn dữ liệu đề xuất cho #9 và #17.** Dự kiến 20 hồ sơ nghề, giới hạn phần dữ liệu sau lọc là 0,10 GB trong quỹ 1 GB ở RBS 2.3. Dương đo thời gian xử lý 5 mẫu rồi đối chiếu với định mức 0,5 giờ/hồ sơ. Công chuẩn hóa 10 giờ đã nằm trong #9.

| Nguồn | Phạm vi sử dụng | Điều kiện sử dụng và cách xử lý khi thiếu dữ liệu |
| --- | --- | --- |
| [O*NET Database](https://www.onetcenter.org/database.html) | Tham khảo mô tả nghề và kỹ năng, dự trù tối đa 0,08 GB sau lọc | [Giấy phép O*NET](https://www.onetcenter.org/license_db.html) áp dụng CC BY 4.0 cho nội dung đủ điều kiện. Kiểm tra ngoại lệ từng tệp, ghi công và nêu phần dịch, chỉnh sửa. Loại nội dung chưa rõ quyền sử dụng |
| [World Bank, tỷ trọng việc làm dịch vụ tại Việt Nam](https://data.worldbank.org/indicator/SL.SRV.EMPL.ZS?locations=VN) | Bối cảnh việc làm theo năm, dự trù tối đa 0,02 GB. Nguồn gốc là ước tính của ILO | Chỉ báo có giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Ghi ILO, World Bank, mã chỉ báo và năm. Nếu thiếu kỳ, hiển thị khoảng trống hoặc dùng bản đã lưu có nguồn |

Dùng tệp tải về theo phiên bản, không phụ thuộc lượt gọi trực tuyến lúc demo. Dữ liệu O*NET mô tả thị trường Mỹ. Tỷ trọng việc làm dịch vụ của Việt Nam chỉ phản ánh cấp ngành. Trước khi công bố xu hướng tuyển dụng cho từng nghề tại Việt Nam, cần nguồn trong nước phù hợp cho từng nhận định. Khi thiếu căn cứ, hiển thị “chưa đủ dữ liệu”. Mỗi bản ghi phải lưu URL, phiên bản, ngày lấy, giấy phép, đơn vị và phạm vi địa lý.

### 2.4. Ngân sách và dự phòng

Đơn vị là VNĐ. [Dự toán chi tiết và đơn giá](02_bang_uoc_luong_pert_wbs.md#tổng-hợp-số-lượng-và-chi-phí-theo-nguồn-lực) tính trên giờ chưa làm tròn.

| Mã | Khoản mục | Căn cứ | Giá trị dự kiến (VNĐ) |
| --- | --- | --- | ---: |
| 4.1 | Nhân công quy đổi | 301,083333… giờ × 50.000 VNĐ/giờ | 15.054.167 |
| 4.2a | Máy, mạng, Cloud và CSDL | Thiết bị có sẵn, 0 giờ GPU thuê, không thuê VPS, 1 GB cục bộ | 0 |
| 4.2b | Phần mềm, API và dữ liệu | 5 bộ công cụ, 100 lượt trong hạn mức, 2 nguồn đủ điều kiện | 0 |
| 4.2c | Hosting, tên miền, khảo sát và báo cáo | 1 môi trường demo trong 1 tháng, địa chỉ có sẵn, nộp điện tử | 0 |
| 4.3 | Dự phòng nhân công 15% | 45,1625 giờ × 50.000 VNĐ/giờ | 2.258.125 |
| | **Tổng quy đổi gồm dự phòng** | **346,25 giờ sau làm tròn** | **17.312.292** |

Chi trực tiếp dự kiến **0 VNĐ** nếu đủ hạn mức. Nếu phải trả toàn bộ phí API và hosting theo kịch bản thử ở báo cáo PERT, chi thêm 130.000 VNĐ, tổng quy đổi lên 17.442.292 VNĐ. Chi phí phát sinh khác cần báo giá riêng. PM ghi lý do, số tiền, số giờ và người duyệt trước khi sử dụng dự phòng. Khoản 2.258.125 VNĐ đã nằm trong tổng quy đổi, không cộng thêm 15% lần nữa.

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

## 6. Sổ kiểm tra nguồn lực thực tế

### Kiểm kê máy cá nhân

Mỗi người điền cấu hình thực tế. Nếu dùng đồ họa tích hợp, ghi “dùng chung RAM” ở cột VRAM. Không đưa số sê-ri hoặc thông tin tài khoản lên repo. Dấu “—” nghĩa là chưa có số đo.

| Người kiểm tra | CPU và số lõi | RAM (GB) | GPU | VRAM (GB) | Đĩa trống (GB) | Kết quả chạy thử |
| --- | --- | ---: | --- | --- | ---: | --- |
| Cường | — | — | — | — | — | — |
| Đô | — | — | — | — | — | — |
| Dương | — | — | — | — | — | — |
| Trâm | — | — | — | — | — | — |
| Vi | — | — | — | — | — | — |

### Bằng chứng cần lưu cho C12

| Phụ trách | Kiểm tra trước khi nghiệm thu | Bằng chứng cần ghi vào Issue | Trạng thái |
| --- | --- | --- | --- |
| Dương · #8, #9 | Thử 5 hồ sơ, kiểm tra quyền tái sử dụng và kích thước sau lọc | URL, giấy phép và ngày lấy từng nguồn, số MB, phút/hồ sơ, kết quả nạp và phục hồi | Đã chọn nguồn tham khảo, chưa kiểm chứng mẫu |
| Đô · #10 | Dựng chỉ mục trên máy thử, đo tài nguyên | Cấu hình, số bản ghi, RAM cao nhất, dung lượng chỉ mục và thời gian truy vấn | Chưa đo |
| Đô và Vi · #12, #19, #20 | Kiểm tra hạn mức, chạy thử câu hỏi và đếm token | Tên mô hình, hạn mức thực, lượt thành công, token thực dùng và số lần bị giới hạn. Che khóa API | Chưa có nhật ký |
| Trâm và Cường · #16, #21 | Kiểm tra thư viện và chạy lại demo sau khi khởi động lại | Phiên bản, giấy phép, URL demo, số giờ dịch vụ còn lại, kết quả phục hồi | Chưa chạy thử |
| Cường · #4 | So sánh chi thực tế với dự toán | Hạn mức miễn phí đã xác nhận hoặc báo giá, chi phí và quyết định duyệt nếu phát sinh | Chưa duyệt chi |

## 7. Điều kiện chốt kế hoạch

Năm thành viên xác nhận kỹ năng và giờ rảnh trong mục 4–5 theo [yêu cầu tại Issue #4](https://github.com/ZaneC2122/project-qldacnttt/issues/4#issuecomment-7864654524). Sau khi có minh chứng ở mục 6, nhóm trưởng tính lại tải từng tuần, cập nhật các khoản phát sinh và đối chiếu [checklist Task 03](04_checklist_kiem_tra_uoc_luong.md). Nếu thay đổi ước lượng hoặc lịch, cập nhật cả báo cáo PERT, ma trận WBS và GitHub Project.
