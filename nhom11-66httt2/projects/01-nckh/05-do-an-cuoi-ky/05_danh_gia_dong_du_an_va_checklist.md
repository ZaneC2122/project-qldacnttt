# 05. Đánh giá đóng dự án và checklist cuối kỳ

**Nhóm 11 – 66HTTT2 · CSE392** | Vi1004 — BA/QA & Documentation | Cập nhật 29/12/2026. Đây là đánh giá giữa quá trình hoàn thiện, chưa tuyên bố đóng dự án.

## 1. Plan vs Actual (đối chiếu tại ngày rà)

| Trục | Kế hoạch | Thực tế quan sát | Nhận xét |
|---|---|---|---|
| Scope | 22 gói In-Scope, mỗi gói có Issue và AC | 22/22 ánh xạ đúng; 4 Done/22 = 18,18%; 5 In Progress, 7 In Review, 6 Todo | Done không đồng nghĩa đã đủ chứng cứ; còn review AC |
| Schedule | 84 ngày 30/11/2026–21/02/2027; CPM kỹ thuật 79 ngày | Ngày Project khớp 22/22 với bảng đang có; chưa đến ngày kết thúc; chưa có lịch thực tế hoàn thành từng gói | Chưa tính chênh lệch kết thúc; thiếu baseline theo capacity |
| Đóng góp | 5/5 thành viên commit cá nhân theo Task và Final | Vi có commit Task 01/02/03/04 và Final đã kiểm chứng bên dưới; SHA Final của bốn người khác chưa xác nhận | Còn tổng hợp 100% đóng góp; không suy diễn commit của người khác |
| Quality | Đạt DoD và đầy đủ checklist | 4/8 QA hồ sơ Pass = 50%, theo 03_chat_luong_va_truyen_thong.md; S08 đã có bằng chứng, các S còn lại chưa hoàn tất/kiểm chứng | Đây là chất lượng hồ sơ tại thời điểm rà, không phải tỷ lệ test phần mềm |

## 2. Điểm mạnh, hạn chế và bài học

**Điểm mạnh:** (1) WBS, Issue, Estimate và ngày có truy vết 22/22; (2) PERT có dữ liệu ba điểm, tổng E=600h, dự phòng 15%; (3) đã xác định đường găng kỹ thuật và phân biệt LOE, commit theo nhánh nhóm.

**Hạn chế/bài học:** (1) cần chốt AC và approval bằng chứng trước Done; (2) không xem quỹ giờ giả định là capacity thực tế, lấy lịch bận trước khi chốt Duration; (3) phải ghi log API, giấy phép dữ liệu, khảo sát và kết quả kiểm thử thật; (4) đồng bộ label, Gantt, baseline và ảnh từ cùng một phiên bản để tránh sai mốc.

## 3. Checklist F01–F12 (bản đối chiếu tạm theo PDF danh mục sửa, chờ đối chiếu nguyên văn PROJECT_CUOI_KY_QLDACNTT_CSE392_v2.pdf)

- [ ] F01. Charter và Scope Baseline, WBS/RACI/CR đầy đủ, có log sửa Task 01–04 và SHA.
- [ ] F02. GitHub Project 22/22 Issue đúng ánh xạ và đủ chứng cứ vòng đời, approval của A.
- [ ] F03. Resource Baseline PERT, utilization thực tế, Skill Matrix, rủi ro nguồn lực và checklist C01–C15.
- [ ] F04. Schedule Baseline, CPM, Z-score, Gantt, nén tiến độ, critical-path và S01–S15.
- [ ] F05. BAC, PV theo milestone và EVM mốc 50% có SV, CV, SPI, CPI, EAC, VAC và hành động.
- [ ] F06. Risk Register 8–10 rủi ro P×I, owner, chiến lược; ≥3 Issue risk:high.
- [ ] F07. ISO/IEC 25010, DoD, QA review có minh chứng và kiểm thử thật.
- [ ] F08. Stakeholder Register, 10 kênh giao tiếp, Communication Matrix; 2 biên bản họp thật từ 28/12/2026.
- [ ] F09. Hồ sơ gói thầu rút gọn, thang điểm 100, chấm 3 nhà thầu, ngưỡng kỹ thuật và điều khoản.
- [ ] F10. Plan vs Actual, bài học và bảng đóng góp 100% thành viên có SHA Final.
- [ ] F11. Milestone M_FINAL, nhãn final-project/risk:high/quality-gate, 6–10 Issue Final có assignee/ngày và minh chứng Board/Roadmap cuối.
- [ ] F12. Đủ 8 sản phẩm theo danh mục, slide 12–15 trang, ảnh cuối, commit đúng nhánh, đáp ứng hạn khóa repo trước bảo vệ 24 giờ.

## 4. Bảng đóng góp (đang cập nhật, không xác nhận 100% khi chưa có SHA)

| Thành viên | Phần việc | SHA xác minh |
|---|---|---|
| Phạm Quốc Cường | PM, baseline, EVM/chi phí, hồ sơ gói thầu, hạ tầng Final | Chờ SHA [final] |
| Nguyễn Thành Đô | AI/backend, Risk Register | Chờ SHA [final] |
| Phạm Huỳnh Đăng Dương | Data, nguồn dữ liệu và minh chứng | Chờ SHA [final] |
| Tăng Thùy Trâm | Frontend, slide, hình ảnh minh chứng | Chờ SHA [final] |
| Lê Yến Vi | BA/QA, hồ sơ chất lượng/truyền thông, checklist | 22d90fc [task01]; a47e0f6 [task02]; dc5f97d [task03]; 3a773b0 [task04]; d299ffe [final] |

## 5. EVM — kịch bản mô phỏng để PM tích hợp vào hồ sơ chi phí (không phải số thực chi)

Theo PDF yêu cầu mức 150–250 nghìn VNĐ/giờ, chọn 200.000 VNĐ/h để minh họa (chưa được PM duyệt), E=600h, cloud/API giả định 130.000 VNĐ, 10% dự phòng cuối kỳ (tách khỏi dự phòng Task 03 15%). BAC=(600×200.000+130.000)×1,10=132.143.000 VNĐ. Không cộng khoản 15% Task 03 lần nữa.

Mốc 50% lịch 84 ngày: hết ngày 10/01/2027. Giả định PV phân bổ tuyến tính E theo từng khoảng Start–Target (bao gồm ngày đầu/cuối), phân bổ BAC tỷ lệ E. E kế hoạch lũy kế theo milestone: GĐ1 65,38h (#1–#3 và #4 theo 36/78 ngày); GĐ2 94h; GĐ3 107h (#9–#11 hoàn tất, #12 2/4 ngày); GĐ4 31,11h (#17 14/18 ngày); GĐ5 24h (#19). Tổng xấp xỉ 321,49h, PV≈70,80 triệu VNĐ.

Giả lập EV=280h tương đương 61,67 triệu VNĐ và AC=75 triệu VNĐ để luyện đánh giá, không phải kết quả thực tế.

| Chỉ số | Công thức | Giá trị mô phỏng | Nhận xét |
|---|---|---:|---|
| BAC | ngân sách kế hoạch | 132,143 triệu | Căn cứ giả định nêu trên |
| PV | BAC×321,49/600 | 70,80 triệu | Giá trị dự kiến mốc giữa |
| EV | BAC×280/600 | 61,67 triệu | Giá trị khối lượng hoàn thành giả lập |
| AC | chi phí giả lập | 75,00 triệu | Phải thay bằng log thực chi khi có |
| SV | EV−PV | −9,13 triệu | Chậm tiến độ |
| CV | EV−AC | −13,33 triệu | Vượt chi phí |
| SPI | EV/PV | 0,87 | Dưới 1 |
| CPI | EV/AC | 0,82 | Dưới 1 |
| EAC | BAC/CPI (dùng CPI chưa làm tròn) | ≈160,71 triệu | Nếu hiệu suất chi phí giữ nguyên |
| VAC | BAC−EAC | ≈−28,57 triệu | Dự báo vượt BAC |

**Hành động:** (1) ưu tiên gói găng và xem xét nén tiến độ sau khi rà capacity/#15 cận găng; (2) kiểm soát token/API, phân tích chi phí rework, PM duyệt khoản phát sinh và tái lập forecast mỗi tuần.

Chỉ chốt F05 sau khi PM xác nhận đơn giá/chi phí và ghi dữ liệu EV/AC thực tế hoặc ghi rõ kịch bản mô phỏng theo đề; chuyển bảng vào 02_chi_phi_evm_va_rui_ro.md khi PM tích hợp.

Nguồn: PDF danh mục cần sửa, Project live https://github.com/users/ZaneC2122/projects/2, Task 01–04. Refs #4, #19, #20, #22.
