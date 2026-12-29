# 03. Quản lý chất lượng và truyền thông dự án

**Nhóm 11 – 66HTTT2 | CSE392** · Đề tài: Xây dựng hệ thống AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên. Người phụ trách: Lê Yến Vi (@Vi1004), BA/QA & Documentation. Cập nhật 29/12/2026. Đây là hồ sơ chuẩn bị cuối kỳ, số liệu thực tế được phân biệt với mục tiêu kiểm thử.

## 1. Kế hoạch chất lượng theo ISO/IEC 25010

| Đặc tính chất lượng | Tiêu chí đo/đích nghiệm thu đề xuất | Cách kiểm chứng | Chủ trì |
|---|---|---|---|
| Phù hợp chức năng | 100% Must have có truy vết HM→US→WBS, US-01..US-10 có ca thành công và ngoại lệ | Ma trận truy vết, Test Case #5/#19 | Vi |
| Độ tin cậy | 15–20 câu Golden Evaluation Set có rubric; không bịa số liệu, kiểm tra trích nguồn và thông báo giới hạn AI | Chạy thử, chấm rubric, log phản hồi #19/#20 | Vi, Đô |
| Hiệu năng | Ghi thời gian phản hồi và tỷ lệ timeout; thử trong hạn mức API, thống nhất ngưỡng trước nghiệm thu | Log request, token, 429 #12/#15/#20 | Đô, Vi |
| Khả năng sử dụng | THPT và sinh viên đều hoàn thành luồng chọn đối tượng, nhập hồ sơ, xem kết quả; thông báo lỗi dễ hiểu | Kịch bản UX, khảo sát hai nhóm #5/#6/#16 | Trâm, Vi |
| Bảo mật | Input vượt giới hạn bị xử lý 400; vượt rate limit xử lý 429; không lộ khóa API; 0 lỗi Critical/High chưa xử lý trước bàn giao | Test bảo mật, rà cấu hình và hồi quy #15/#20 | Đô, Vi |

## 2. Definition of Done (DoD)

1. Đầu ra đúng WBS, đủ Acceptance Criteria đã duyệt và không thêm Out-of-Scope.
2. Tài liệu/mã có link minh chứng, đúng thư mục nhóm, commit theo quy định và Refs #id.
3. Test/review theo rubric, có log kết quả; lỗi Critical/High được sửa và kiểm tra lại; không tự ghi Pass khi chưa chạy thử.
4. Project cập nhật Estimate, Start/Target, trạng thái phù hợp và comment nhận việc/tiến độ.
5. Người R hoàn tất minh chứng; người A kiểm duyệt, tick AC và comment phê duyệt trước Done.

## 3. QA review hồ sơ (đối chiếu trực tiếp 29/12/2026)

| Mã | Đối tượng/điều kiện | Kết quả | Minh chứng/việc tiếp theo |
|---|---|---|---|
| QA01 | Scope Statement có đầu ra, AC, In/Out-of-Scope, MoSCoW | Pass | #1; commit 22d90fc; tiêu chí phần Scope đã tick |
| QA02 | 22 WBS có Issue, assignee, Estimate và ngày/trạng thái khớp Project | Pass | Task 02 commit a47e0f6; 22/22, E=600h |
| QA03 | Mọi issue Done có đủ AC và comment A | Fail | #1 còn AC tổng quan/SMART và phê duyệt; người A rà thêm #2/#3/#6 |
| QA04 | PERT sáu gói của Vi khớp công thức | Pass | Task 03 commit dc5f97d; #1/#4/#5/#19/#20/#22 |
| QA05 | Số giờ rảnh, Skill Matrix, log và minh chứng C12 đầy đủ | Fail | Hồ sơ Task 03 còn chờ xác nhận và chứng cứ thật |
| QA06 | Checklist S01–S15 đủ tiêu chí và minh chứng/thiếu sót | Pass | Task 04 commit 3a773b0 |
| QA07 | CPM đủ bảng 22 gói, Duration theo capacity, critical-path và ảnh | Fail | Checklist Task 04, PM bổ sung baseline trước khóa repo |
| QA08 | Test Report, Golden Evaluation Set, lỗi Critical/High có kết quả chạy thật | Fail (chưa có minh chứng) | #19/#20; không suy diễn kết quả phần mềm |

4/8 tiêu chí hồ sơ đạt tại thời điểm rà (50%); không phải tỷ lệ phần mềm chất lượng. Rà lại sau khi có bằng chứng.

## 4. Stakeholder Register (power/interest)

| Stakeholder | Quyền lực | Quan tâm | Nhu cầu/kỳ vọng | Chiến lược |
|---|---|---|---|---|
| Giảng viên hướng dẫn/hội đồng | Cao | Cao | Đúng yêu cầu, hồ sơ có minh chứng, bảo vệ | Quản lý sát; báo cáo milestone và nghiệm thu |
| Cường – PM/System Lead | Cao | Cao | Baseline, điều phối, phê duyệt | Quản lý sát; cập nhật rủi ro và tiến độ |
| Đô, Dương, Trâm, Vi | Trung bình | Cao | Phân công rõ, đủ dữ liệu/API, tiến độ và AC | Trao đổi hàng tuần, cập nhật Issue |
| Học sinh THPT | Thấp | Cao | Định hướng dễ hiểu, an toàn, có nguồn | Tham vấn khảo sát và thử UX |
| Sinh viên | Thấp | Cao | Thông tin xu hướng, skill gap, lộ trình có căn cứ | Thu thập phản hồi, kiểm chứng kịch bản |
| Nhà cung cấp API/dữ liệu | Trung bình | Thấp | Đúng hạn mức, giấy phép và điều khoản | Theo dõi log/giới hạn, chuẩn bị phương án thay thế |

Nội bộ 5 người: K=n(n−1)/2=5×4/2=10 kênh giao tiếp tiềm năng. Giảm thất lạc thông tin bằng GitHub Project làm nguồn quản lý chung, không trao đổi quyết định chỉ qua tin nhắn riêng.

## 5. Communication Matrix

| Thông tin | Người gửi | Người nhận | Kênh | Tần suất | Đầu ra |
|---|---|---|---|---|---|
| Tiến độ và trở ngại Sprint | Từng thành viên, Vi tổng hợp | PM, nhóm | Issue + Board | Hàng tuần/ khi thay đổi | Status, action owner, deadline |
| Baseline scope/PERT/CPM | PM | Nhóm, giảng viên khi nghiệm thu | Repo + Project | Mỗi milestone/thay đổi duyệt | Commit SHA, baseline |
| QA/test/defect | Vi | PM, Dev, Data, FE | Issue #19/#20 | Khi phát hiện lỗi, khi review | Test Report, log, mức độ, retest |
| Dữ liệu/API/chi phí | Đô, Dương phối hợp Vi | PM và nhóm | Issue #4 + Task 03 | Mỗi tuần/khi vượt ngưỡng | Link log đã che secret, nguồn/giấy phép |
| Change Request | Người đề xuất, PM | Nhóm, A | Issue #23 (CR) | Khi phát sinh | Phân tích tác động, quyết định |
| Báo cáo cuối kỳ | Vi và Trâm, PM duyệt | Nhóm, giảng viên | Repo, slide, buổi bảo vệ | Trước khóa repo 24h | Báo cáo, slide, minh chứng |

## 6. Hai biên bản họp từ 28/12/2026 — chờ xác nhận sự kiện thực

Các mục dưới đây là mẫu ghi biên bản, không được tính là họp đã diễn ra. Điền từ lịch họp/chat/biên bản thật; xác nhận người tham dự và quyết định trước khi đánh dấu hoàn thành.

### Biên bản 01 — rà soát Task 01–04
- Ngày/giờ thực tế (từ 28/12/2026): [chưa xác nhận]
- Thành viên tham dự/vắng: [chưa xác nhận]
- Nội dung đề xuất: lỗi scope commit, AC, giờ rảnh/Skill Matrix, CPM và cấu trúc tệp.
- Quyết định thực tế: [điền theo cuộc họp]
- Bảng hành động: [việc, owner, hạn, Issue, link minh chứng]
- Xác nhận PM/Thư ký: [chưa xác nhận]

### Biên bản 02 — chốt hồ sơ đồ án cuối kỳ
- Ngày/giờ thực tế (từ 28/12/2026): [chưa xác nhận]
- Thành viên tham dự/vắng: [chưa xác nhận]
- Nội dung đề xuất: quality gate, EVM, Risk Register, slide, checklist F01–F12 và lịch khóa repo.
- Quyết định thực tế: [điền theo cuộc họp]
- Bảng hành động: [việc, owner, hạn, Issue, link minh chứng]
- Xác nhận PM/Thư ký: [chưa xác nhận]

**Nguồn:** Task 01–04, PDF danh mục sửa Nhóm 11, GitHub Project https://github.com/users/ZaneC2122/projects/2. Refs #4, #5, #19, #20, #22.
