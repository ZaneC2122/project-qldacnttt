# 02. Bảng ước lượng PERT WBS cấp 3

- Nhóm 11 — nhánh nhom11-66httt2
- Ngày lập: 2026-12-16
- Đơn vị nỗ lực: giờ công (person-hours); E không bao gồm contingency reserve.
- Nguồn: ước lượng sơ bộ theo gói của Task 02; WBS/RACI Task 01; phân rã đầu việc cho 4 gói chưa có giờ.
- Trạng thái: baseline đề xuất, cần thành viên R rà soát trước khi chốt.

## 1. Phương pháp

Bottom-up: chia gói việc thành đầu việc có thể kiểm tra, ước lượng O/M/P rồi cộng lên theo WBS. PERT: E = (O + 4M + P) / 6; sigma = (P - O) / 6. Tất cả các dòng dưới đây có O ≤ M ≤ P.

Với 18 gói đã có giờ sơ bộ ở bảng Task 02, M giữ nguyên giờ của Task 02. Với #10, #11, #12 và #15 chưa có Estimate, M là ước lượng phân rã ban đầu ghi ngay dưới bảng và cần Nguyễn Thành Đô xác nhận. O/P là mức thuận lợi/rủi ro theo phạm vi, tích hợp và sửa lỗi của từng gói; đây là expert judgment phục vụ kế hoạch, không phải timesheet hay cam kết cá nhân. Giờ đồng phụ trách được phân chia theo tỷ lệ giờ sơ bộ Task 02 để tránh đếm trùng.

## 2. PERT cho 22 gói WBS cấp 3

| WBS / Issue | Gói công việc | O | M | P | E PERT | sigma | Cơ sở ước lượng và rủi ro |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1.1 / #1 | Tổng quan, mục tiêu SMART, phạm vi | 10 | 12 | 16 | 12,33 | 1,00 | 2 đầu ra tài liệu, đối chiếu AC và một vòng chỉnh sửa; M theo Task 02. |
| 1.2 / #2 | WBS, RACI, Change Control | 5 | 6 | 9 | 6,33 | 0,67 | Ba phần tài liệu do ba R phụ trách; M theo Task 02. |
| 1.3 / #3 | Kho Git, nhánh và quy ước nhóm | 4 | 6 | 8 | 6,00 | 0,67 | Cấu hình repo, hướng dẫn và xác minh cộng tác; M theo Task 02. |
| 1.4 / #4 | Sprint, rủi ro, họp tuần | 12 | 16 | 24 | 16,67 | 2,00 | 10 cuộc họp × khoảng 1 giờ, cộng chuẩn bị, biên bản và theo dõi; sigma cao, cần log họp thật. |
| 2.1 / #5 | Khảo sát nhu cầu, User Stories | 8 | 10 | 14 | 10,33 | 1,00 | Khảo sát hai nhóm người dùng và viết/đối chiếu US; M theo Task 02. |
| 2.2 / #6 | UX flow, wireframe | 10 | 12 | 18 | 12,67 | 1,33 | Hai nhóm người dùng, desktop/mobile và các màn hình Form, Dashboard, Chat; M theo Task 02. |
| 2.3 / #7 | Kiến trúc Web–API–RAG–LLM | 12 | 16 | 24 | 16,67 | 2,00 | Sơ đồ, API contract, luồng dữ liệu và một vòng rà soát kỹ thuật; sigma cao. |
| 2.4 / #8 | Schema dữ liệu và phiên chat | 8 | 10 | 15 | 10,50 | 1,17 | Các thực thể ngành nghề, kỹ năng, xu hướng, nguồn và phiên; M theo Task 02. |
| 3.1 / #9 | Thu thập/làm sạch dữ liệu mẫu | 12 | 16 | 24 | 16,67 | 2,00 | Mục tiêu 15–20 ngành/vị trí; gồm tìm nguồn, chuẩn hóa và kiểm tra metadata; sigma cao vì nguồn/giấy phép chưa chốt. |
| 3.2 / #10 | Vector Store / Index RAG | 10 | 14 | 22 | 14,67 | 2,00 | M=2h chọn cấu hình + 4h chunk/embedding + 4h index/retrieval + 2h citation/test + 2h tích hợp; giờ mới, Đô cần xác nhận; sigma cao. |
| 3.3 / #11 | Tool truy vấn và Skill Gap | 11 | 15 | 24 | 15,83 | 2,17 | M=3h hợp đồng truy vấn + 4h xu hướng + 4h skill-gap + 2h log/kiểm chứng + 2h test/tích hợp; giờ mới, Đô cần xác nhận; sigma cao. |
| 3.4 / #12 | Prompt, Citation, Disclaimer | 8 | 11 | 18 | 11,67 | 1,67 | M=3h prompt theo hai nhóm + 2h quy tắc dẫn nguồn + 3h disclaimer/guardrail + 3h bộ câu hỏi kiểm tra; giờ mới, Đô cần xác nhận. |
| 3.5 / #13 | Pipeline cập nhật định kỳ (Should) | 7 | 10 | 16 | 10,50 | 1,50 | Lịch chạy, lấy/chuẩn hóa dữ liệu, đồng bộ DB và re-index; M theo Task 02; phụ thuộc nguồn và lõi MVP. |
| 4.1 / #14 | Backend hồ sơ và điều phối chat | 16 | 22 | 32 | 22,67 | 2,67 | Endpoint hồ sơ, session/chat, tích hợp agent và kiểm tra end-to-end; M theo Task 02; sigma cao do tích hợp. |
| 4.2 / #15 | Bảo mật API, validation, rate limit | 7 | 10 | 16 | 10,50 | 1,50 | M=2h secrets/config + 3h input validation + 3h rate limit + 2h test 400/429; giờ mới, Đô cần xác nhận. |
| 4.3 / #16 | Frontend hồ sơ và Chat UI | 9 | 12 | 18 | 12,50 | 1,50 | Form hai đối tượng, chat nhiều lượt, loading/streaming và responsive; M theo Task 02. |
| 4.4 / #17 | Dashboard xu hướng | 16 | 20 | 28 | 20,67 | 2,00 | Hai biểu đồ, bộ lọc và API số liệu; giờ Task 02 chia đều Dương/Trâm; sigma cao vì phụ thuộc dữ liệu. |
| 4.5 / #18 | Tài khoản, lịch sử, so sánh, Admin (Should) | 9 | 12 | 20 | 12,83 | 1,83 | M theo Task 02; chức năng mở rộng, chỉ triển khai sau lõi MVP. |
| 5.1 / #19 | Test Case và Golden Evaluation Set | 8 | 10 | 14 | 10,33 | 1,00 | US-01..US-10, luồng ngoại lệ và 15–20 câu hỏi chuẩn; M theo Task 02. |
| 5.2 / #20 | Kiểm thử tích hợp, bảo mật, sửa lỗi | 10 | 12 | 20 | 13,00 | 1,67 | Tích hợp và mã lỗi 400/429, đánh giá chất lượng, sửa lỗi Critical/High; M theo Task 02. |
| 5.3 / #21 | Demo và hướng dẫn chạy | 8 | 10 | 16 | 10,67 | 1,33 | Cấu hình deploy, chạy thử end-to-end, hướng dẫn cài/chạy; M theo Task 02. |
| 5.4 / #22 | Báo cáo tổng kết và slide | 10 | 12 | 18 | 12,67 | 1,33 | Vi biên tập báo cáo và Trâm làm slide, mỗi người 6h ở Task 02; M theo Task 02. |

Các gói có sigma từ 2 giờ trở lên được cảnh báo cần theo dõi: #4, #7, #9, #10, #11, #14 và #17. Nếu nguồn dữ liệu hoặc API chưa được chốt, giữ P ở mức rủi ro cho đến khi có kết quả thử nghiệm.

## 3. Cộng dồn bottom-up và dự phòng

| Giai đoạn | Gói WBS | Tổng E (giờ) |
| --- | --- | ---: |
| GĐ1 — Khởi tạo & Quản lý | 1.1–1.4 | 41,33 |
| GĐ2 — Phân tích & Thiết kế | 2.1–2.4 | 50,17 |
| GĐ3 — Dữ liệu & AI Agent | 3.1–3.5 | 69,33 |
| GĐ4 — Web & Tích hợp | 4.1–4.5 | 79,17 |
| GĐ5 — Kiểm thử & Bàn giao | 5.1–5.4 | 46,67 |
| **Tổng 22 gói WBS (E)** |  | **286,67** |

Tổng sigma dự án xấp xỉ 7,62 giờ nếu coi bất định các gói độc lập; đây chỉ là chỉ báo, không phải ngày hoàn thành PERT của toàn dự án.

| Mức dự phòng | Cách tính | Dự phòng (giờ) | Tổng E + dự phòng |
| --- | --- | ---: | ---: |
| Thấp 10% | 286,67 × 10% | 28,67 | 315,34 |
| Đề xuất thực hành 15% | 286,67 × 15% | 43,00 | 329,67 |
| Cao 20% | 286,67 × 20% | 57,33 | 344,00 |

Quỹ dự phòng là dòng riêng ở cấp dự án, chưa phân bổ vào Estimate Issue để không làm tăng giả giờ thực hiện.

## 4. Tài nguyên phi nhân lực và dự toán

| Hạng mục | Nhu cầu/đơn vị cần theo dõi | Cơ sở và tình trạng |
| --- | --- | --- |
| Máy cá nhân | Số máy; CPU/RAM/GPU; GB trống; số giờ sử dụng | Chưa có kiểm kê; cần Đô và người chạy dịch vụ AI ghi cấu hình |
| Compute | GPU-hours, GB RAM-hours, GB/tháng | Chưa đo; thử với dữ liệu mẫu. Nếu dùng LLM API hosted thì không giả định cần GPU huấn luyện; vẫn phải đo nhu cầu embedding/vector |
| Phần mềm | Số tài khoản GitHub; số thành viên; thư viện/phiên bản | 5 thành viên có tài khoản GitHub trong danh sách nhóm; Git/GitHub Project/VS Code có trong quy trình |
| API và lưu trữ | Nhà cung cấp/model, request, input/output token, GB dữ liệu, tháng hosting | Chưa chốt nhà cung cấp hoặc quota; yêu cầu lưu link pricing/quota và chọn free tier/local nếu đáp ứng |
| Dataset | URL, giấy phép, số nguồn/bản ghi, GB, giờ gán nhãn | WBS yêu cầu tối thiểu 15–20 ngành/vị trí; chưa có URL/giấy phép xác nhận |
| Chi phí trực tiếp | Cloud, API, tên miền, khảo sát/in ấn, VNĐ | Chưa có dịch vụ trả phí/đơn giá được phê duyệt; phải cập nhật sau khi chốt nhà cung cấp |
| Nhân công quy đổi — kịch bản học tập | Giả định 50.000 VNĐ/giờ × E 286,67 | 14.333.500 VNĐ; đây là giả định phục vụ bài tập, không phải mức lương hoặc cam kết thanh toán |
| Dự phòng quy đổi 15% | 14.333.500 × 15% | 2.150.025 VNĐ; tổng kịch bản nhân công gồm dự phòng: 16.483.525 VNĐ |

Không cộng chi phí API/Cloud chưa có dữ liệu vào tổng tiền. Người phụ trách hạ tầng phải bổ sung báo giá/giới hạn miễn phí và cập nhật tổng ngân sách trước khi chốt C12.

## 5. Giá trị cần đồng bộ sang GitHub Project

Cột Estimate của Project là giờ kỳ vọng E, không phải M và không gồm dự phòng. Cùng giá trị E đã được ghi trong ma trận Task 02 để tra cứu. Ngày 2026-12-16 đã nhập và đối chiếu Estimate của 22 Issue trên GitHub Project. Các giá trị vẫn chờ R xác nhận. Start Date/Target Date chưa được thay đổi ở tài liệu này: một số mốc hiện tại đã qua và lịch học/thi cùng năng lực tuần chưa được thành viên xác nhận. Nhóm trưởng cần thống nhất lịch sau khi nhận số giờ rảnh thực tế rồi mới sửa Date trên Project; không coi Date cũ là lịch đã cân bằng.

