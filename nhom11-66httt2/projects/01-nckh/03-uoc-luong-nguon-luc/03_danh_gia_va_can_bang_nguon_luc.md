# 03. Đánh giá và cân bằng nguồn lực

- Nhóm 11 — nhánh nhom11-66httt2
- Ngày lập: 2026-12-16
- Căn cứ giờ: E PERT tại tài liệu 02; tỷ lệ phân chia ban đầu lấy từ Estimate Task 02.
- Lưu ý: phân tích sau đây là mô phỏng kịch bản, không phải xác nhận giờ rảnh hay thay đổi RACI đã được thành viên phê duyệt.

## 1. Demand theo người trước cân bằng

Khi đồng phụ trách, E của gói được chia theo tỷ lệ giờ Task 02 đã ghi: #1 Cường/Vi 6/6; #2 Đô/Dương/Trâm 2/2/2; #4 Cường/Vi 8/8; #7 Cường/Đô 8/8; #14 Cường/Đô 10/12; #17 Dương/Trâm 10/10; #18 Đô/Trâm 6/6; #22 Trâm/Vi 6/6. Các gói một R được tính cho R đó. Đây là giả định phân bổ để tránh đếm trùng E.

| Thành viên | Demand trước (E giờ) | Phần trăm trên tổng E |
| --- | ---: | ---: |
| Phạm Quốc Cường | 49,80 | 17,4% |
| Nguyễn Thành Đô | 81,89 | 28,6% |
| Phạm Huỳnh Đăng Dương | 50,11 | 17,5% |
| Tăng Thùy Trâm | 50,36 | 17,6% |
| Lê Yến Vi | 54,50 | 19,0% |
| **Tổng** | **286,67** | **100%** |

Đô có tải cao hơn rõ rệt vì các gói RAG, Tool/Skill Gap, Prompt và bảo mật API đều đang chỉ có một R. Cần phối hợp hỗ trợ có phạm vi rõ; không chuyển trách nhiệm nghiệm thu khỏi người R/A nếu chưa cập nhật RACI.

## 2. Kịch bản năng lực và mức sử dụng

Giờ rảnh cá nhân sau lịch học/thi chưa có trong repo. Để định lượng cách so sánh trước/sau, bảng minh họa giả định mỗi người có 10 giờ/tuần khả dụng sau lịch học/thi trong 10 tuần, Focus Factor 0,75. Năng lực kịch bản = 10 × 10 × 0,75 = 75 giờ/người. Thay các giả định này bằng dữ liệu từng người trước khi duyệt.

| Thành viên | Available Hours kịch bản | Utilization trước | Trạng thái trước |
| --- | ---: | ---: | --- |
| Cường | 75 | 66,4% | Tối ưu theo kịch bản |
| Đô | 75 | 109,2% | Quá tải theo kịch bản |
| Dương | 75 | 66,8% | Tối ưu theo kịch bản |
| Trâm | 75 | 67,1% | Tối ưu theo kịch bản |
| Vi | 75 | 72,7% | Tối ưu theo kịch bản |

Công thức Utilization = Demand E / Available Hours × 100%. Nếu giờ thực tế khác giả định 10 giờ rảnh mỗi tuần thì các tỷ lệ trên không còn giá trị.

## 3. Phương án cân bằng tải đề xuất

Giữ người đang có R làm đầu mối và nghiệm thu phần mình; bổ sung các giờ pair/review cho thành viên phù hợp để chuyển một phần khối lượng triển khai khỏi Đô. Đây là đề xuất để nhóm duyệt, cần người nhận và người R xác nhận trên Issue trước khi áp dụng:

| Issue | Phần hỗ trợ đề xuất | Chuyển từ Đô sang | Lý do / điều kiện |
| --- | --- | --- | --- |
| #10 | 5,00 giờ thiết lập/index và kiểm tra kiến trúc cùng R | Cường | Cường đang là A/R kiến trúc #7 và được giao system integration |
| #11 | 4,00 giờ kiểm tra dữ liệu truy vấn và 1,50 giờ kiểm thử kết quả | Dương 4,00; Vi 1,50 | Dương là C cho truy vấn DB; Vi là C cho logic nghiệp vụ/QA |
| #12 | 2,00 giờ rà Citation/Disclaimer và bộ câu hỏi | Vi | Vai trò BA/QA/Documentation |
| #15 | 3,00 giờ rà cấu hình bảo mật và 1,50 giờ viết/chạy test 400/429 | Cường 3,00; Vi 1,50 | Cường tích hợp hệ thống; Vi kiểm thử bảo mật theo RACI |
| #14 | 4,00 giờ API contract/integration pair | Cường | Hai người đã là R trên Issue #14 |
| #7 | 1,50 giờ hoàn thiện kiến trúc và kiểm tra API contract | Cường | Hai người đã là R trên Issue #7 |
| #18 | 1,50 giờ phối hợp giao diện/API | Trâm | Trâm là R giao diện trong RACI |

Sau đề xuất, tổng E theo người dự kiến là Cường 63,30; Đô 57,89; Dương 54,11; Trâm 51,86; Vi 59,50 giờ. Tổng vẫn bằng 286,67 giờ; phần hỗ trợ là chia lại Demand, không phát sinh thêm E.

| Thành viên | Demand sau đề xuất | Available Hours kịch bản | Utilization sau | So với trước |
| --- | ---: | ---: | ---: | --- |
| Cường | 63,30 | 75 | 84,4% | +18,0 điểm % |
| Đô | 57,89 | 75 | 77,2% | -32,0 điểm % |
| Dương | 54,11 | 75 | 72,1% | +5,3 điểm % |
| Trâm | 51,86 | 75 | 69,1% | +2,0 điểm % |
| Vi | 59,50 | 75 | 79,3% | +6,6 điểm % |

Theo kịch bản, tải lớn nhất 84,4%, không có người trên 100%; chênh lệch lớn nhất–nhỏ nhất giảm từ 42,8 xuống 15,3 điểm %. Kết quả chỉ là simulation; nếu bất kỳ người nào có dưới mức giờ giả định, cần tính lại và resource-leveling lại.

## 4. Skill Gap và điểm nghẽn đơn điểm

Chưa có điểm Skill Matrix tự chấm ở tài liệu 01, vì vậy các mục sau là rủi ro ứng viên suy ra từ phân công, chưa kết luận ai thiếu năng lực:

| Rủi ro ứng viên | WBS/Issue | R hiện tại | Cách giảm rủi ro |
| --- | --- | --- | --- |
| SPOF về vector search, embedding và RAG | 3.2 / #10 | Đô | Pair với Cường ở cấu hình/tích hợp; Dương rà dữ liệu nguồn; lưu hướng dẫn chạy và kiểm tra tái lập |
| SPOF về tool-calling và logic Skill Gap | 3.3 / #11 | Đô | Pair với Dương về truy vấn DB; Vi xây bộ câu hỏi/đối chiếu đầu ra; ghi contract và test |
| SPOF về prompt, citation, disclaimer | 3.4 / #12 | Đô | Vi rà ngôn ngữ và tiêu chí kiểm chứng; Trâm kiểm tra cách trình bày trong UI |
| SPOF về bảo mật API/rate limit | 4.2 / #15 | Đô | Cường pair cấu hình; Vi chuẩn bị test 400/429; lưu checklist secrets và kịch bản kiểm thử |
| Rủi ro về nguồn và chất lượng dữ liệu | 3.1 / #9, 2.4 / #8 | Dương | Vi kiểm chứng trích dẫn; Đô đối chiếu schema cần cho RAG/Agent; lưu nguồn và giấy phép dữ liệu |

Sau khi thành viên tự chấm kỹ năng, thay nhãn “ứng viên” bằng Skill Gap/SPOF đã xác nhận và nêu rõ người backup, kỹ năng cần học, WBS đào tạo, giờ dự phòng và hạn hoàn tất.

## 5. Khả thi dữ liệu, hạ tầng và ngân sách

- Dữ liệu: WBS yêu cầu 15–20 ngành/vị trí, nhưng hồ sơ chưa đưa URL và giấy phép. Chưa xác nhận tính hợp pháp hoặc khối lượng làm sạch/gán nhãn. Dương bổ sung bảng nguồn gồm URL, đơn vị phát hành, giấy phép/điều kiện sử dụng, ngày tải, trường dữ liệu, số bản ghi và người kiểm tra.
- Hạ tầng: chưa có CPU/RAM/GPU máy nhóm hoặc kết quả thử nghiệm. Trước khi chốt cần chạy thử một mẫu dữ liệu với pipeline embedding/index; ghi RAM/VRAM, thời gian và GB. Nếu dùng LLM hosted, tách inference khỏi huấn luyện; ưu tiên mô hình/dịch vụ miễn phí hoặc local nếu đạt tiêu chí chất lượng.
- Phần mềm/API: GitHub Project/Git/VS Code có trong quy trình, nhưng DB, vector store, hosting, LLM và quota chưa có quyết định. Chưa thể xác nhận số token hoặc chi phí API.
- Ngân sách: tài liệu 02 chỉ có kịch bản quy đổi nhân công và contingency thực hành; chưa có báo giá dịch vụ. Không ghi “chi phí thật bằng 0” cho đến khi nhóm xác minh lựa chọn miễn phí và giới hạn sử dụng.

## 6. Đồng bộ GitHub Project và lịch

Ngày 2026-12-16 đã nhập và đối chiếu 22 giá trị Estimate trên GitHub Project với E PERT ở tài liệu 02 và ma trận Task 02. Đây là số đề xuất; người R cần xác nhận các M mới của #10–#12/#15. Giá trị Project cần cập nhật lại nếu nhóm điều chỉnh PERT.

Start Date/Target Date chưa được đánh dấu đã cân bằng. Tại ngày lập 2026-12-16, bảng Task 02 còn mốc #1 và #3 kết thúc ngày 2026-12-13; #1 vẫn mở và #2 phụ thuộc #1. Cần rà lại trạng thái #1/#2/#3 và dời lịch các gói phụ thuộc sau khi nhận Available Hours thật. Không tự đặt ngày mới dựa trên số giờ giả định; nhóm trưởng cập nhật trường Date trên Project và ma trận sau buổi xác nhận nguồn lực.

## 7. Quyết nghị cần ghi nhận

1. Đô xác nhận O/M/P cho #10–#12/#15 và đồng ý/chỉnh phần pair-work.
2. Cường, Dương, Trâm, Vi và Đô xác nhận số giờ/tuần, lịch thi/bận và phần việc đồng phụ trách.
3. R của từng Issue xác nhận phân chia hỗ trợ; PM cập nhật assignee/plan nếu cần.
4. Dương xác minh nguồn dữ liệu; Đô đo yêu cầu compute/API; PM chốt hạn mức chi phí.
5. Sau các xác nhận trên, thay Available Hours, tính lại Utilization, chốt lịch; đồng bộ Estimate/Start Date/Target Date trên GitHub Project và ma trận.
