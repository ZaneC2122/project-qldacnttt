# 01. Cơ cấu và năng lực nguồn lực

- Nhóm: 11 — nhánh nhom11-66httt2
- Đề tài: Xây dựng hệ thống AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên
- Ngày lập bản kế hoạch: 2026-12-23
- Căn cứ: danhsachnhom.md, WBS và RACI Task 01, danh mục Issue/Estimate sơ bộ Task 02.
- Trạng thái: bản kế hoạch định lượng ban đầu; các thành viên cần xác nhận phần giờ, kỹ năng và năng lực thực tế của mình trước khi xem là đường cơ sở.

## 1. Phạm vi và nguyên tắc

WBS cấp 3 gồm 22 gói, tương ứng Issue #1–#22. Kế hoạch này tính cả gói Should have 3.5 và 4.5 để khớp WBS/Issue hiện có; chỉ loại CR-01 #23 về ứng dụng Android/iOS native do đã được ghi nhận ngoài phạm vi. Giờ nhân lực là person-hours; Focus Factor không làm giảm E PERT mà dùng riêng khi tính năng lực khả dụng.

**30/11/2026 – 21/02/2027 · 12 tuần.** Nhóm phân bổ 600 giờ cơ sở cho 22 gói. Bình quân mỗi người làm 10 giờ/tuần, tương đương 86 phút/ngày nếu tính cả cuối tuần. Ngày cao nhất cần 2,73 giờ cho một người. Ngày và giờ trên Issue là kế hoạch, kể cả với thẻ Done. Xem [căn cứ hiệu chỉnh](02_bang_uoc_luong_pert_wbs.md).

## 2. Cơ cấu phân rã nguồn lực (RBS)

**Web MVP · 30/11/2026–21/02/2027 · 22 gói WBS.** Bảng phân rã dưới đây cho biết mỗi gói cần dùng nguồn lực nào, ai kiểm tra và mức nào là đủ. Mã RBS phân loại nguồn lực. Mã # dẫn tới công việc trong [ma trận WBS và Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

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
| Cường | PM, kiến trúc và tích hợp API | #1, #7, #14, #21 | 124 | 1 | 13,29 |
| Đô | Dev backend, RAG và kiểm thử API | #10–#12, #15 | 127 | 5 | 15,70 |
| Dương | Kỹ sư dữ liệu, SQL và xác minh nguồn | #8, #9, #13, #17 | 118 | 4 | 16,70 |
| Trâm | Dev frontend, UX và biểu đồ | #6, #16–#18 | 119 | 3 | 14,01 |
| Vi | BA, QA, tiêu chí nghiệm thu và tài liệu | #5, #19, #20, #22 | 112 | 12 | 13,80 |
| **Tổng giờ công cơ sở** | **5 người** | **22 gói** | **600** | | |

**1.2. Quỹ giờ rảnh.** Mỗi người trừ lịch học, thi và việc riêng trước khi điền từng tuần tại mục 5. Kịch bản đề xuất cần trung bình 16 giờ rảnh/người/tuần. Xem [tải trước và sau khi chia việc](03_danh_gia_va_can_bang_nguon_luc.md#tải-từng-tuần-trước-và-sau-bước-2).

**1.3. Hệ số tập trung.** Tính quỹ hiệu dụng bằng tổng giờ rảnh nhân hệ số tập trung. Bảng giữ nguyên trung bình 16 giờ rảnh/người/tuần để kiểm tra độ nhạy.

| Hệ số | Giờ hiệu dụng/người/tuần | Giờ/người trong 12 tuần | Quỹ nhóm (giờ) | So với 690 giờ gồm dự phòng |
| ---: | ---: | ---: | ---: | ---: |
| 0,70 | 11,20 | 134,40 | 672 | Thiếu 18 |
| 0,75 | 12,00 | 144,00 | 720 | Dư 30 |
| 0,80 | 12,80 | 153,60 | 768 | Dư 78 |

Quỹ 12 giờ hiệu dụng mỗi tuần là trung bình. Dương cần 16,70 giờ ở tuần 4, tương đương 22,27 giờ rảnh. [Lịch chi tiết](05_lich_va_ngan_sach_12_tuan.md).

### 2.2. Hạ tầng và thiết bị

Các mức sau là nhu cầu dự kiến. Mục 6 dành cho kết quả đo và hạn mức thực của tài khoản.

| Mã | Tài nguyên và định mức | Giới hạn cần kiểm tra | Nếu thiếu hoặc hết hạn mức |
| --- | --- | --- | --- |
| 2.1 | 5 máy cá nhân có mạng, trong đó 1 máy thử #10 dự kiến có 4 lõi CPU, 8 GB RAM và 5 GB trống | Ghi CPU, RAM, GPU, VRAM và dung lượng trống của từng máy. Dùng CPU cho chỉ mục nhỏ, gọi LLM qua API. Dự kiến 0 giờ huấn luyện GPU, không yêu cầu VRAM riêng cho phương án này | Đô giảm số bản ghi mỗi lô, thử lại trên máy đủ RAM và ghi thời gian phản hồi |
| 2.2 | Dự kiến thử bằng CPU cục bộ. Nếu cần, dùng 1 notebook Colab trong tối đa 2 phiên × 1 giờ để thử embedding #10. Không dự trù thuê VPS hoặc dùng Kaggle | [Colab miễn phí](https://research.google.com/colaboratory/faq.html) phân bổ tài nguyên linh hoạt, không bảo đảm GPU, VRAM hay thời lượng phiên. Hai giờ là mức nhóm dự kiến dùng | Lưu kết quả sau từng lô, tải bản sao về máy. Khi mất phiên hoặc không có GPU, chạy tiếp trên CPU |
| 2.3 | Đề xuất 1 CSDL PostgreSQL và 1 chỉ mục pgvector cho #8–#11. Dành 1 GB gồm 0,10 GB dữ liệu, 0,40 GB chỉ mục và 0,50 GB bản sao | Dương kiểm tra kích thước sau khi nạp mẫu và phục hồi thử. Dung lượng phụ thuộc ổ đĩa máy, ngưỡng rà soát nội bộ là 0,80 GB | Loại bản trùng, dựng lại chỉ mục từ dữ liệu đã kiểm tra, chuyển bản sao sang máy dự phòng |
| 2.4 | 1 dịch vụ web demo #21 trong tháng 02/2027. Cửa sổ 12–21/02 cần tối đa 240 giờ nếu chạy liên tục | [Render Free](https://render.com/docs/free) có 750 giờ máy/tháng dùng chung cho workspace. Dịch vụ ngủ sau 15 phút không có yêu cầu đến. Tệp ghi cục bộ có thể mất khi khởi động lại | Cường kiểm tra số giờ còn lại, thử khởi động trước demo và giữ dữ liệu gốc ngoài dịch vụ. Nếu thiếu quota, chạy demo cục bộ. Nếu phải có URL công khai, xin duyệt hosting trước khi nghiệm thu |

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
| 4.1 | Nhân công quy đổi | 600 giờ × 50.000 VNĐ/giờ | 30.000.000 |
| 4.2a | Máy, mạng, Cloud và CSDL | Thiết bị có sẵn, 0 giờ GPU thuê, không thuê VPS, 1 GB cục bộ | 0 |
| 4.2b | Phần mềm, API và dữ liệu | 5 bộ công cụ, 100 lượt trong hạn mức, 2 nguồn đủ điều kiện | 0 |
| 4.2c | Hosting, tên miền, khảo sát và báo cáo | 1 môi trường demo trong 1 tháng, địa chỉ có sẵn, nộp điện tử | 0 |
| 4.3 | Dự phòng nhân công 15% | 90 giờ × 50.000 VNĐ/giờ | 4.500.000 |
| | **Tổng quy đổi gồm dự phòng** | **690 giờ sau làm tròn** | **34.500.000** |

Chi trực tiếp dự kiến **0 VNĐ** nếu đủ hạn mức. Nếu phải trả toàn bộ phí API và hosting theo kịch bản thử ở báo cáo PERT, chi thêm 130.000 VNĐ, tổng quy đổi lên 34.630.000 VNĐ. Chi phí phát sinh khác cần báo giá riêng. PM ghi lý do, số tiền, số giờ và người duyệt trước khi sử dụng dự phòng. Khoản 4.500.000 VNĐ đã nằm trong tổng quy đổi, không cộng thêm 15% lần nữa.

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
| PM, lập kế hoạch, Git/GitHub | Chưa tự chấm | Chưa tự chấm | 5 | Chưa tự chấm | 2 (tự đánh giá dự kiến) | Repo, issue, kế hoạch đã làm |
| Python / AI / RAG / đánh giá LLM | Chưa tự chấm | Chưa tự chấm | 5 | Chưa tự chấm | 2 (tự đánh giá dự kiến) | Mã hoặc bài tập liên quan |
| Backend / API / bảo mật | Chưa tự chấm | Chưa tự chấm | 5 | Chưa tự chấm | 2 (tự đánh giá dự kiến) | API, kiểm thử hoặc triển khai đã làm |
| SQL / xử lý và kiểm chứng dữ liệu | Chưa tự chấm | Chưa tự chấm | 5 | Chưa tự chấm | 3 (tự đánh giá dự kiến) | Schema, pipeline hoặc dữ liệu đã làm |
| Frontend / UX / trực quan hóa | Chưa tự chấm | Chưa tự chấm | 5 | Chưa tự chấm | 3 (tự đánh giá dự kiến) | Wireframe, giao diện hoặc biểu đồ |
| QA / viết báo cáo / nghiên cứu | Chưa tự chấm | Chưa tự chấm | 5 | Chưa tự chấm | 3 (tự đánh giá dự kiến) | Test case, báo cáo hoặc khảo sát |

### Hướng dẫn thành viên hoàn tất

**Vi (cập nhật 31/12/2026):** tự đánh giá dự kiến 2/2/2/3/3/3, phù hợp BA/QA. Căn cứ: đã thực hành Git/GitHub, Python/AI, PHP/Laravel/API ở mức cơ bản; SQL Server, giao diện và viết báo cáo/QA ở mức trung bình. Minh chứng tại dự án: commit `22d90fc`, `a47e0f6`, `dc5f97d`, `3a773b0`, `ebd42d5` và comment #1, #4, #5, #19, #20, #22. Đây là tự đánh giá lập kế hoạch, không phải kết quả kiểm định kỹ năng kỹ thuật; PM cần xác nhận.

**Trâm (30/12/2026):** chưa tự xác nhận điểm 1–5; giữ nguyên sáu ô chưa tự chấm. Minh chứng đã có: các comment nhận việc #2, #6, #16–#18 và hồ sơ wireframe bổ sung. Các minh chứng này không đủ để tự suy ra điểm AI, backend, SQL hoặc QA. Cần tự chấm và PM xác nhận sau.

Mỗi người thay “Chưa tự chấm” ở cột mình bằng 1–5 và thêm minh chứng ở mục này hoặc bình luận trong Issue tương ứng. Sau khi điền, nhóm trưởng đối chiếu điểm với độ khó WBS để chốt Skill Gap và người dự phòng trong tài liệu 03.

## 5. Quỹ giờ khả dụng

**Dự toán 34.500.000 đồng** gồm 600 giờ × 50.000 đồng và 90 giờ dự phòng (15%). Giả định mỗi người rảnh trung bình 16 giờ/tuần, hệ số tập trung 0,75. Nhóm có 720 giờ hiệu dụng, dư 30 giờ sau dự phòng. Từng người cần xác nhận lịch thực tế.

Quỹ hiệu dụng = tổng giờ rảnh × hệ số tập trung. Với hệ số 0,75, mức hòa vốn là 15,34 giờ rảnh/người/tuần. Mỗi giờ rảnh tăng thêm mỗi tuần ở cả năm người tạo thêm 45 giờ hiệu dụng toàn kỳ.

### Xác nhận cá nhân trên nhánh nhóm

Vi chọn kịch bản 12 tuần ngày 31/12/2026: 16, 18, 16, 20, 12, 18, 16, 14, 12, 14, 16, 20 giờ rảnh (192h tổng, 16h/tuần bình quân). Đây là lịch dự kiến cần đối chiếu lịch học/thi, không phải lịch rảnh đã đo. Căn cứ bảng ngày trong [05_lich_va_ngan_sach_12_tuan.md](05_lich_va_ngan_sach_12_tuan.md). Điền giờ rảnh từng tuần sau khi trừ học, thi và việc riêng. Ghi thêm Issue, O/M/P hoặc phần hỗ trợ và căn cứ ước lượng.

| Tuần | Ngày | Cường | Đô | Dương | Trâm | Vi |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 30/11–06/12 | — | — | 21 | — | 16 (dự kiến) |
| 2 | 07/12–13/12 | — | — | 21 | — | 18 (dự kiến) |
| 3 | 14/12–20/12 | — | — | 21 | — | 16 (dự kiến) |
| 4 | 21/12–27/12 | — | — | 21 | — | 20 (dự kiến) |
| 5 | 28/12–03/01 | — | — | 21 | — | 12 (dự kiến) |
| 6 | 04/01–10/01 | — | — | 21 | — | 18 (dự kiến) |
| 7 | 11/01–17/01 | — | — | 21 | — | 16 (dự kiến) |
| 8 | 18/01–24/01 | — | — | 21 | — | 14 (dự kiến) |
| 9 | 25/01–31/01 | — | — | 21 | — | 12 (dự kiến) |
| 10 | 01/02–07/02 | — | — | 21 | — | 14 (dự kiến) |
| 11 | 08/02–14/02 | — | — | 21 | — | 16 (dự kiến) |
| 12 | 15/02–21/02 | — | — | 21 | — | 20 (dự kiến) |

| Thành viên | Tổng giờ rảnh | Hệ số dự kiến | Giờ hiệu dụng | Issue và căn cứ |
| --- | --- | --- | --- | --- |
| Cường | — | 0,75 | — | Chờ xác nhận |
| Đô | — | 0,75 | — | Chờ xác nhận |
| Dương | 252 | 0,75 | 189 | #4 · 118/189 = 62,43%, còn 71h |
| Trâm | 161 (kịch bản dự kiến) | 0,75 | 120,75 | 119h theo PERT; tải 98,55%; còn 1,75h. 14h/tuần thông thường, hai mức tuần bận 10h và 11h; chưa chốt số tuần. |
| Vi | 192 (dự kiến) | 0,75 | 144 | 112h theo PERT và lịch 12 tuần; 77,78% utilization; chờ kiểm chứng lịch cá nhân |

### Cập nhật khả dụng của Trâm (30/12/2026)

Trâm cung cấp mức 14 giờ/tuần và hai mức tuần bận 10h, 11h nhưng chưa chỉ rõ tuần nào. Kịch bản tạm để tính: 10 tuần × 14h + 10h + 11h = 161h rảnh; nhân 0,75 = 120,75h hiệu dụng. Không điền 14h vào từng dòng khi chưa biết vị trí hai tuần bận. Nếu chỉ dùng 14h cố định thì quỹ sẽ là 126h; đây là một kịch bản khác, không thay thế xác nhận tuần thực tế. Tải 119h tương đương 98,55% trong kịch bản có tuần bận; nhóm cần điều phối trước mốc #6/#16–#18/#22, không giao thêm nếu chưa chốt capacity. [Phân tích tuần và đề xuất](03_danh_gia_va_can_bang_nguon_luc.md).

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
| Dương · #8, #9 | Thử 5 hồ sơ, kiểm tra quyền tái sử dụng và kích thước sau lọc | URL, giấy phép và ngày lấy từng nguồn, số MB, phút/hồ sơ, kết quả nạp và phục hồi | [20 mẫu và kết quả phục hồi](../02-github-projects/minh-chung/08_du_lieu.md); QA 31/12 đối chiếu 5 mẫu và chạy lại seed cục bộ thành công; còn thiếu dải thu nhập/xu hướng, thời gian biên tập và PM duyệt lược đồ |
| Đô · #10 | Dựng chỉ mục trên máy thử, đo tài nguyên | Cấu hình, số bản ghi, RAM cao nhất, dung lượng chỉ mục và thời gian truy vấn | Chưa đo |
| Đô và Vi · #12, #19, #20 | Kiểm tra hạn mức, chạy thử câu hỏi và đếm token | Tên mô hình, hạn mức thực, lượt thành công, token thực dùng và số lần bị giới hạn. Che khóa API | Chưa có nhật ký |
| Trâm và Cường · #16, #21 | Kiểm tra thư viện và chạy lại demo sau khi khởi động lại | Phiên bản, giấy phép, URL demo, số giờ dịch vụ còn lại, kết quả phục hồi | Chưa chạy thử |
| Cường · #4 | So sánh chi thực tế với dự toán | Hạn mức miễn phí đã xác nhận hoặc báo giá, chi phí và quyết định duyệt nếu phát sinh | Chưa duyệt chi |

## 7. Điều kiện chốt kế hoạch

Năm thành viên xác nhận kỹ năng và giờ rảnh trong mục 4–5 theo [yêu cầu tại Issue #4](https://github.com/ZaneC2122/project-qldacnttt/issues/4#issuecomment-7864654524). Sau khi có minh chứng ở mục 6, nhóm trưởng tính lại tải từng tuần, cập nhật các khoản phát sinh và đối chiếu [checklist Task 03](04_checklist_kiem_tra_uoc_luong.md). Nếu thay đổi ước lượng hoặc lịch, cập nhật cả báo cáo PERT, ma trận WBS và GitHub Project.


## 7. Đối chiếu PERT và minh chứng BA/QA — Vi1004 (29/12/2026)

Đối chiếu bảng 02 của Task 03 bằng E = (O + 4M + P)/6, σ = (P − O)/6. Sai khác dưới 0,01h do O/M/P đã làm tròn 2 chữ số.

| Issue | O(h) | M(h) | P(h) | E(h) | σ(h) | Kết quả rà soát và cơ sở |
|---|---:|---:|---:|---:|---:|---|
| #1 | 17,67 | 19,67 | 23,67 | 20 | 1,00 | Khớp; 2 tài liệu và rà phạm vi |
| #4 | 32 | 42 | 52 | 42 | 3,33 | Khớp; 12 buổi họp, cần kiểm soát thời lượng |
| #5 | 17,67 | 19,67 | 23,67 | 20 | 1,00 | Khớp; 2 nhóm đối tượng và 11 User Stories |
| #19 | 21,67 | 23,67 | 27,67 | 24 | 1,00 | Khớp; 20 ca kiểm thử, 20 câu hỏi, rubric |
| #20 | 27 | 31 | 41 | 32 | 2,33 | Khớp; kiểm thử chức năng, 400/429, hồi quy |
| #22 | 25,50 | 31,50 | 40,50 | 32 | 2,50 | Khớp; báo cáo, slide và diễn tập |

E trên là tổng nỗ lực gói (không phải toàn bộ giờ cá nhân Vi). Giữ nguyên phân bổ sau cân bằng 112h. Với giả định 12 tuần × 16h × 0,75 = 144h, utilization = 112/144 × 100% = 77,78% (tối ưu theo TH3). Mức giờ rảnh tối thiểu trung bình để không quá tải = 112/(12 × 0,75) = 12,44h/tuần; chưa phải giờ rảnh thực tế. Tuần 12 cần 13,80h hiệu dụng (18,40h rảnh). Đã điền kịch bản điểm kỹ năng và quỹ giờ dự kiến của Vi tại mục 4–5. Chưa xác nhận lịch thực tế; không tick C09–C11 trước khi đủ dữ liệu cả nhóm.



**Kiểm tra tải Vi theo tuần (kịch bản dự kiến):**

| Tuần | PERT phân bổ (h) | Giờ rảnh dự kiến (h) | Hiệu dụng (h, FF=0,75) | Utilization |
|---:|---:|---:|---:|---:|
| 1 | 10.43 | 16 | 12.00 | 86.92% |
| 2 | 11.11 | 18 | 13.50 | 82.30% |
| 3 | 7.66 | 16 | 12.00 | 63.83% |
| 4 | 11.20 | 20 | 15.00 | 74.67% |
| 5 | 6.40 | 12 | 9.00 | 71.11% |
| 6 | 12.51 | 18 | 13.50 | 92.67% |
| 7 | 9.78 | 16 | 12.00 | 81.50% |
| 8 | 7.74 | 14 | 10.50 | 73.71% |
| 9 | 6.17 | 12 | 9.00 | 68.56% |
| 10 | 6.95 | 14 | 10.50 | 66.19% |
| 11 | 8.25 | 16 | 12.00 | 68.75% |
| 12 | 13.80 | 20 | 15.00 | 92.00% |
| Tổng | 112,00 | 192 | 144,00 | 77,78% |

Điều chỉnh quỹ giờ dự kiến theo tải, không thay O/M/P hoặc Estimate của nhóm. Tuần 12 cao nhất 13,80h PERT, bố trí 20h rảnh để có 15h hiệu dụng. Tuần 1, 6, 12 cận biên (>85%); không tuần nào vượt 100% trong kịch bản. Không giao thêm việc ở tuần cận biên; cần Vi đối chiếu lịch học thật và PM chốt.

### C12 — kiểm tra kế hoạch API, chi phí, dữ liệu và khảo sát

| Minh chứng | Giá trị kế hoạch đối chiếu | Kết quả thực tế / hành động |
|---|---|---|
| Hạn mức LLM API | 100 lượt, 150.000 token vào, 50.000 token ra; tổng 200.000 token | Chưa chạy thử; Đô phối hợp Vi ghi thời gian, model, request thành công/429, token vào/ra và log (không chứa API key). Chia theo ngày nếu chạm giới hạn. |
| Chi phí | 34.500.000 VNĐ nhân công quy đổi gồm 15% dự phòng; kịch bản trả phí API/hosting thêm 130.000 VNĐ | Chưa có hóa đơn/hạn mức tài khoản xác nhận; không ghi nhận chi thực tế giả định. |
| Mẫu dữ liệu | Đối chiếu 5 mẫu với Dương: nguồn, năm, giấy phép, dung lượng và trường bắt buộc | Đã nhận bộ 20 nghề của Dương; đối chiếu 5 mẫu với nguồn công khai và chạy lại seed thành công trong môi trường QA. Xem kết quả dưới bảng; chưa chốt C12 toàn nhóm. |
| Khảo sát | Hai đối tượng THPT/SV; truy vết HM–US–WBS (#5) | Chờ phiếu phản hồi thực tế/kết quả tổng hợp; không tạo số liệu khảo sát giả. |

**Cập nhật kiểm tra 31/12/2026:** nguồn dữ liệu Dương tại [08_du_lieu.md](../02-github-projects/minh-chung/08_du_lieu.md), [nghe.csv](../02-github-projects/minh-chung/nghe.csv), [seed.py](../02-github-projects/minh-chung/seed.py), commit [0e03072](https://github.com/ZaneC2122/project-qldacnttt/commit/0e03072), [comment #9](https://github.com/ZaneC2122/project-qldacnttt/issues/9#issuecomment-8222976652). Đã mở trực tiếp [phụ lục QĐ 34/2020/QĐ-TTg](https://datafiles.chinhphu.vn/cpp/files/vbpq/2020/11/34-2.pdf) và so sánh 5 dòng CSV với trang in (PDF bắt đầu ở trang in 93). Nhãn kỹ năng là nhãn phân loại của nhóm, không phải số liệu thống kê gốc.

| Mẫu | Mã nhóm | Trang in / trang PDF | Kết quả truy vết |
|---|---|---|---|
| Chuyên gia quảng cáo | 2431 | 93 / 1 | Khớp tên, nhóm; nhãn lập chiến dịch hợp lý |
| Chuyên viên liên hệ báo chí | 2432 | 94 / 2 | Khớp nội dung nghề, tên CSV rút gọn; nhãn truyền thông phù hợp |
| Thanh tra hải quan | 2441 | 97 / 5 | Khớp tên, nhóm; nhãn kiểm tra hồ sơ là phân loại nội bộ |
| Kỹ sư phần mềm | 2512 | 106 / 14 | Khớp tên, nhóm; nhãn lập trình phù hợp |
| Kiến trúc sư trang web | 2513 | 107 / 15 | Khớp tên, nhóm; nhãn thiết kế hệ thống là phân loại nội bộ |

Kiểm thử độc lập bằng bản sao tạm của CSV/seed trong môi trường QA (Python/SQLite RAM, không kết nối CSDL nhóm): exit code 0; hai lượt upsert=20, 20 nghề sau nạp lại; các assert từ chối bản ghi trùng/khóa ngoại sai/tin nhắn thiếu phiên và phục hồi SQL đều qua. CSV 1.265 byte, DB 61.440 byte; 1.000 lượt lọc cục bộ thử 11,11 ms; kết quả nhóm 2512 có 2 nhãn lập trình, 1 thiết kế hệ thống, growth rỗng. Đây không phải kết quả đo máy cá nhân hoặc API/UI thật. Dữ liệu không chứa thông tin cá nhân; thiếu dải thu nhập, chuỗi tăng trưởng, thời gian biên tập thực tế và phê duyệt lược đồ #8. Chưa có log API/quota/token/chi phí hoặc khảo sát thật; C12 giữ chưa đạt tổng thể. Không tick AC thay A. Refs #4, #5, #9, #19, #20.

### Dương · Xác nhận ngày 30/12/2026 · #4

Tự chấm 5/5 cho sáu kỹ năng. Minh chứng PM/Git và QA gồm RACI (1cd6545), đối chiếu 22 mã (b3f53e1), kiểm thử dữ liệu Python/SQL và hàm truy vấn cho biểu đồ (0e03072). Đây là điểm tự đánh giá. Chưa kiểm định riêng năng lực hướng dẫn về RAG, bảo mật API và UX.

Khoảng 3h/ngày × 7 ngày × 12 tuần = 252h rảnh. Hệ số 0,75 cho 15,75h/tuần. Tuần 4 cần 16,70h (106,03%). Đề nghị PM giao Đô 1h kiểm tra nguồn trước #10 nếu Đô đồng ý. Khi đó tải tuần của Dương còn 15,70h, Đô tăng từ 7,10 lên 8,10h. Giữ nguyên baseline đến khi duyệt.

| Issue | O | M | P | E làm tròn (h) | Căn cứ rà soát |
|---|---:|---:|---:|---:|---|
| #2 | 12,67 | 13,67 | 16,67 | 14 | Khớp 22 mã RACI và WBS |
| #8 | 16,58 | 19,58 | 25,08 | 20 | Tách hồ sơ và phiên, thử khóa ngoại trên 9 bảng |
| #9 | 28,17 | 33,17 | 43,17 | 34 | 20 vị trí, còn rủi ro thiếu nguồn thu nhập |
| #13 | 18,50 | 21,50 | 27,50 | 22 | Thử nạp lại, cần kiểm tra cập nhật chỉ mục RAG |
| #17 | 35,33 | 39,33 | 47,33 | 40 | Hai truy vấn và kiểm tra bộ lọc cùng Trâm |

Xác nhận E = (O + 4M + P)/6 theo số làm tròn trong bảng PERT. Tổng 130h là công của cả năm gói, gồm cả người phối hợp. Tải cá nhân 118h tính trên toàn bộ phân công sau cân bằng.
