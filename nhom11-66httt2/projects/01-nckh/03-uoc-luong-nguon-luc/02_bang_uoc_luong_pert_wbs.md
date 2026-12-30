# Ước lượng PERT cho 22 gói công việc

**Nhóm 11 · 66HTTT2 · 23/12/2026**

Dự án AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên

**30/11/2026 – 21/02/2027 · 12 tuần.** Nhóm phân bổ 600 giờ cơ sở cho 22 gói. Bình quân mỗi người làm 10 giờ/tuần, tương đương 86 phút/ngày nếu tính cả cuối tuần. Ngày cao nhất cần 2,73 giờ cho một người. Ngày và giờ trên Issue là kế hoạch, kể cả với thẻ Done.

**Dự toán 34.500.000 đồng** gồm 600 giờ × 50.000 đồng và 90 giờ dự phòng (15%). Giả định mỗi người rảnh trung bình 16 giờ/tuần, hệ số tập trung 0,75. Nhóm có 720 giờ hiệu dụng, dư 30 giờ sau dự phòng. Từng người cần xác nhận lịch thực tế.

## 1. Phạm vi, cách tính và ngưỡng cảnh báo

Đối chiếu [từ điển WBS](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [tiêu chí nghiệm thu](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [ma trận RACI](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md) và [ma trận WBS và Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md). Mã GitHub `0.x.y` tương ứng mã `x.y` ở Task 01. Hai gói #13 và #18 thuộc nhóm Should have, được tính vào tổng và chỉ triển khai sau lõi MVP. Loại [CR-01 #23](https://github.com/ZaneC2122/project-qldacnttt/issues/23) về ứng dụng di động ngoài phạm vi.

Mỗi gói có ba kịch bản cho **cùng đầu ra**. O là số giờ thuận lợi khi có thể dùng lại tài liệu hoặc mã. M là số giờ khả dĩ nhất tính từ khối lượng và định mức ở mục 2. P là số giờ khi rủi ro cụ thể xảy ra. Số đầu ra lấy từ WBS và tiêu chí Issue. Định mức, số lần thử, lỗi phát sinh và số lượng ngoài tiêu chí là giả định lập kế hoạch, cần người phụ trách kiểm chứng bằng nhật ký thực hiện.

| Đại lượng | Công thức | Đơn vị |
| --- | --- | --- |
| Cận hợp lệ | 0 < Oᵢ ≤ Mᵢ ≤ Pᵢ | giờ công |
| Kỳ vọng | Eᵢ = (Oᵢ + 4Mᵢ + Pᵢ) / 6 | giờ công |
| Độ lệch chuẩn | σᵢ = (Pᵢ − Oᵢ) / 6 | giờ công |
| Phương sai | Vᵢ = σᵢ² = (Pᵢ − Oᵢ)² / 36 | giờ công² |
| Giai đoạn hoặc dự án | E = ΣEᵢ, V = ΣVᵢ, σ = √(ΣVᵢ) | giờ công cho E và σ, giờ công² cho V |

- **Cảnh báo cao** khi σᵢ ≥ 2,00 giờ, tương đương Pᵢ − Oᵢ ≥ 12,00 giờ. Các gói còn lại theo dõi định kỳ.
- **Làm tròn** đến hai chữ số thập phân ở bước hiển thị, riêng phương sai giữ bốn chữ số. Tính tổng, căn bậc hai, khoảng và dự phòng từ số gốc. [GitHub Project của nhóm](https://github.com/users/ZaneC2122/projects/2) lưu E làm tròn hai chữ số với dấu chấm, không gộp dự phòng. Bảng tải dùng các giá trị đã đối chiếu.
- **Giả định thống kê** cho phép cộng phương sai khi các sai số độc lập. Lỗi nguồn dữ liệu ở #9 có thể kéo theo #10 và #11 nên độ bất định thật có thể cao hơn. Không cộng trực tiếp các σ.

## 2. Bảng PERT chi tiết và căn cứ ba kịch bản

### 2.1. Khối lượng, người phụ trách và kết quả

**Cách hiệu chỉnh theo ngân sách giờ.** Giữ ba điểm gốc của [bản 12 tuần](https://github.com/ZaneC2122/project-qldacnttt/blob/6dce266/nhom11-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) làm chuẩn. Nhóm phân bổ thêm thời gian rà soát có giới hạn cho từng gói. Với mỗi gói ngoài #4, lấy Δ = giờ giao − E gốc, cộng Δ vào cả O, M và P. Vì vậy E khớp kế hoạch theo thiết kế, độ phân tán giữ nguyên. Đây là kịch bản theo mục tiêu 600 giờ, chưa có số đo độc lập chứng minh nhu cầu tăng. Không tính phần rà soát đã lên lịch vào dự phòng lần hai. Bảng hiển thị đến 0,01 giờ, tính từ số gốc.

| Mã WBS | Issue | Gói công việc | Phụ trách (R) | O (h) | M (h) | P (h) | E (h) | σ (h) | V = σ² (h²) | Cảnh báo | Cơ sở ước lượng (Basis of Estimates) cho M |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `0.1.1` | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | Tổng quan, SMART và phạm vi | ZaneC2122 / Vi1004 | 17,67 | 19,67 | 23,67 | **20** | 1,00 | 1,0000 | Thường | 2 tài liệu × 4 h + 2 h đối chiếu 22 hạng mục + 2 h rà chéo + 7,67 h kiểm tra liên kết giữa mục tiêu và tiêu chí nghiệm thu |
| `0.1.2` | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | WBS, RACI và thay đổi | thanhdo-1301 / Duonghttt2 / ThuyTram06 | 12,67 | 13,67 | 16,67 | **14** | 0,67 | 0,4444 | Thường | 22 mã × 10 phút cho WBS và RACI + 80 phút viết quy trình CR + 1 h kiểm tra + 7,67 h rà chéo 22 dòng WBS với RACI |
| `0.1.3` | [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | Kho Git và quy ước nhóm | ZaneC2122 | 9,67 | 11,67 | 15,67 | **12** | 1,00 | 1,0000 | Thường | 2 h tạo cấu trúc + 1,5 h viết quy ước + 5 lượt kiểm tra commit × 0,5 h + 5,67 h thử quy trình nhánh và phục hồi bản làm việc |
| `0.1.4` | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | Họp tuần và quản lý rủi ro | ZaneC2122 / Vi1004 | 32,00 | 42,00 | 52,00 | **42** | 3,33 | 11,1111 | **Cao** | 12 buổi × (5 người × 0,5 h họp + 2 người × 0,5 h chuẩn bị hoặc ghi sổ) |
| `0.2.1` | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | Khảo sát và User Stories | Vi1004 | 17,67 | 19,67 | 23,67 | **20** | 1,00 | 1,0000 | Thường | 2 nhóm × 1,5 h tổng hợp + 11 story × 0,5 h + 1,5 h truy vết HM–US–WBS + 9,67 h đối chiếu câu trả lời giữa hai nhóm người dùng |
| `0.2.2` | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | Luồng UX và wireframe | ThuyTram06 | 21,33 | 23,33 | 29,33 | **24** | 1,33 | 1,7778 | Thường | 4 màn hình (vai trò, hồ sơ, bảng biểu, chat) × 2 kích thước × 1 h + 2 luồng × 2 h + 11,33 h thử luồng với hai kích thước màn hình và chỉnh bố cục |
| `0.2.3` | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | Kiến trúc Web, API và AI | ZaneC2122 / thanhdo-1301 | 25,33 | 29,33 | 37,33 | **30** | 2,00 | 4,0000 | **Cao** | 1 sơ đồ × 4 h + 3 hợp đồng API × 2 h + 2 luồng RAG/công cụ × 2 h + 2 h rà phiên và quyền + 13,33 h rà giao tiếp giữa Web, API và công cụ AI |
| `0.2.4` | [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | ERD và ràng buộc CSDL | Duonghttt2 | 16,58 | 19,58 | 25,08 | **20** | 1,42 | 2,0069 | Thường | 7 bảng thực thể + 1 bảng nối nghề–kỹ năng, mỗi bảng 1 h, thêm 2 h kiểm tra khóa + 9,58 h nạp thử dữ liệu và kiểm tra ràng buộc |
| `0.3.1` | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | Dữ liệu nghề và kỹ năng | Duonghttt2 | 28,17 | 33,17 | 43,17 | **34** | 2,50 | 6,2500 | **Cao** | 2 nguồn × 1 h + 20 nghề × 0,5 h làm sạch, gán nhãn và gắn nguồn + 4 h viết và thử nạp dữ liệu + 17,17 h đối chiếu chéo nguồn, đơn vị và giấy phép cho 20 nghề |
| `0.3.2` | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | Chỉ mục và truy xuất RAG | thanhdo-1301 | 24,33 | 29,33 | 38,33 | **30** | 2,33 | 5,4444 | **Cao** | 2 h cấu hình + 4 h phân đoạn và nhúng + 4 h lập chỉ mục + 2 h nối nguồn + 2 h thử 10 truy vấn + 15,33 h đo độ phù hợp của kết quả tìm kiếm trên 10 truy vấn |
| `0.3.3` | [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | Truy vấn và Skill Gap | thanhdo-1301 | 27,17 | 31,17 | 40,17 | **32** | 2,17 | 4,6944 | **Cao** | 3 h đặc tả + 2 công cụ × 4 h + 2 h nhật ký + 2 h kiểm thử gợi ý 3–5 ngành và 3 phần kỹ năng + 16,17 h kiểm tra gợi ý kỹ năng trên hai nhóm hồ sơ |
| `0.3.4` | [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | Prompt, nguồn và cảnh báo AI | thanhdo-1301 | 17,50 | 21,50 | 28,50 | **22** | 1,83 | 3,3611 | Thường | 2 vai trò × 1,5 h + 2 h định dạng nguồn + 3 h quy tắc thiếu dữ liệu + 3 h thử 12 câu + 10,50 h đánh giá trích dẫn và cảnh báo trên 12 câu |
| `0.3.5` | [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | Đồng bộ định kỳ (Should) | Duonghttt2 | 18,50 | 21,50 | 27,50 | **22** | 1,50 | 2,2500 | Thường | 1 lịch chạy × 2 h + 3 h nạp thay đổi + 3 h lập lại chỉ mục + 2 h nhật ký và hướng dẫn + 11,50 h thử đồng bộ lại khi dữ liệu thay đổi hoặc gián đoạn |
| `0.4.1` | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | API hồ sơ và hội thoại | ZaneC2122 / thanhdo-1301 | 37,33 | 43,33 | 53,33 | **44** | 2,67 | 7,1111 | **Cao** | 2 điểm cuối × 4 h + 4 h quản lý phiên + 6 h tích hợp Agent và nguồn + 4 h chạy 2 luồng + 21,33 h rà hai luồng hội thoại, đối chiếu phiên và dữ liệu nguồn |
| `0.4.2` | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | Kiểm tra đầu vào và giới hạn API | thanhdo-1301 | 18,50 | 21,50 | 27,50 | **22** | 1,50 | 2,2500 | Thường | 2 h cấu hình + 3 nhóm đầu vào × 1 h + 3 h giới hạn tần suất + 2 mã HTTP × 1 h thử + 11,50 h kiểm tra phản hồi 400/429 theo vai trò và ghi minh chứng |
| `0.4.3` | [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | Biểu mẫu và Chat UI | ThuyTram06 | 22,50 | 25,50 | 31,50 | **26** | 1,50 | 2,2500 | Thường | 2 biểu mẫu × 2 h + 4 h hội thoại + 2 h hiển thị nguồn và trạng thái + 2 h thử trên 2 kích thước + 13,50 h thử biểu mẫu, trạng thái chờ và lỗi trên hai kích thước |
| `0.4.4` | [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | Dashboard xu hướng | Duonghttt2 / ThuyTram06 | 35,33 | 39,33 | 47,33 | **40** | 2,00 | 4,0000 | **Cao** | 2 truy vấn tổng hợp × 3 h + 2 biểu đồ × 4 h + 2 bộ lọc × 2 h + 2 h đo thời gian đáp ứng + 19,33 h đối chiếu biểu đồ với dữ liệu gốc theo bộ lọc |
| `0.4.5` | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | Tài khoản, lịch sử, so sánh, quản trị (Should) | thanhdo-1301 / ThuyTram06 | 31,00 | 37,00 | 49,00 | **38** | 3,00 | 9,0000 | **Cao** | 4 h tài khoản + 3 h lịch sử + 4 h so sánh 2–3 ngành + 5 h quản trị + 2 h thử quyền + 19,00 h thử quyền truy cập và lịch sử trên hai vai trò |
| `0.5.1` | [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | Test case và bộ câu hỏi AI | Vi1004 | 21,67 | 23,67 | 27,67 | **24** | 1,00 | 1,0000 | Thường | 10 story × 2 tình huống × 0,2 h + 20 câu hỏi × 0,2 h + 2 h viết thang đánh giá + 13,67 h rà chéo nhãn kỳ vọng cho 20 câu hỏi và 20 ca thử |
| `0.5.2` | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | Kiểm thử tích hợp và sửa lỗi | Vi1004 | 27,00 | 31,00 | 41,00 | **32** | 2,33 | 5,4444 | **Cao** | 40 lượt thử × 0,15 h + 1 h kiểm tra 400/429 + 2 lỗi × 2 h sửa + 2 h thử lại và cập nhật tài liệu + 18,00 h chạy hồi quy và đối chiếu 60 phản hồi mẫu đánh giá |
| `0.5.3` | [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | Demo và hướng dẫn | ZaneC2122 | 17,33 | 19,33 | 25,33 | **20** | 1,33 | 1,7778 | Thường | 1 môi trường × 4 h + 2 lượt chạy toàn luồng × 1,5 h + 3 h hướng dẫn + 9,33 h diễn tập triển khai và thử hướng dẫn từ máy khác |
| `0.5.4` | [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | Báo cáo NCKH và bảo vệ | ThuyTram06 / Vi1004 | 25,50 | 31,50 | 40,50 | **32** | 2,50 | 6,2500 | **Cao** | 4 phần báo cáo × 2 h + 10 slide × 0,5 h + 2 h biên tập + 2 người × 1 h tập theo kịch bản + 14,50 h rà số liệu, hoàn chỉnh phụ lục và diễn tập bảo vệ |

### 2.2. Vì sao các cận O và P khác nhau?

Hai cột chênh lệch tính theo giờ công. Lấy M trừ phần tiết kiệm để ra O và cộng phần phát sinh để ra P. Mỗi kịch bản vẫn phải đạt tiêu chí nghiệm thu.

| Issue | M − O (h) | Điều kiện thuận lợi | P − M (h) | Trở ngại có thể phát sinh |
| --- | ---: | --- | ---: | --- |
| [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | 2,00 | Đề cương sẵn giúp rút 1 h mỗi tài liệu | 4,00 | Phải sửa cả 2 tài liệu sau phản biện, mỗi bản thêm 2 h |
| [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | 1,00 | Tái dùng danh sách mã, tiết kiệm 1 h nhập liệu | 3,00 | Phải sửa 6 dòng trách nhiệm × 0,5 h |
| [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | 2,00 | Cấu trúc mẫu dùng lại được, bớt 2 h thiết lập | 4,00 | Có 2 xung đột nhánh hoặc sai liên kết tác giả × 2 h xử lý |
| [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 10 | 12 buổi × (5 × 24 + 2 × 20) phút = 32 h | 10 | 12 buổi × (5 × 36 + 2 × 40) phút = 52 h |
| [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | 2,00 | Có bộ câu hỏi phân loại sẵn cho cả 2 nhóm, bớt 2 h | 4,00 | Phỏng vấn bổ sung 2 nhóm và sửa tiêu chí, mỗi nhóm thêm 2 h |
| [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | 2,00 | Dùng chung thành phần điều hướng, tiết kiệm 2 h | 6,00 | Làm lại 4 bố cục di động × 1,5 h |
| [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | 4,00 | Tái dùng sơ đồ và định dạng phản hồi, bớt 4 h | 8,00 | Đổi luồng truyền dữ liệu và phiên, 2 vòng × 4 h |
| [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | 3,00 | Tái sử dụng mô hình cho 3 bảng danh mục, bớt 3 h | 5,50 | Tách lại 3 quan hệ × 1,5 h và kiểm tra khóa thêm 1 h |
| [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | 5,00 | 20 bản ghi đồng nhất chỉ cần 15 phút/bản, giảm 5 h | 10,00 | 10 bản ghi thiếu nguồn hoặc sai đơn vị, mỗi bản cần thêm 1 h đối chiếu |
| [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | 5,00 | Tái dùng bộ nhúng và ánh xạ siêu dữ liệu, giảm 2 h cấu hình và 3 h lập chỉ mục | 9,00 | Lập lại chỉ mục 2 lần × 3 h và sửa liên kết nguồn 3 h |
| [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | 4,00 | Đã có truy vấn gộp cho cả hai công cụ, giảm 2 h mỗi công cụ | 9,00 | Ba nhóm kỹ năng cần ánh xạ lại và kiểm thử, thêm 3 h/nhóm |
| [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | 4,00 | Dùng lại quy tắc phản hồi và mẫu nguồn, giảm 2 h mỗi phần | 7,00 | Hai vòng sửa lời dẫn × 2 h và chạy lại 12 câu × 0,25 h |
| [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | 3,00 | Dùng lại bước nạp của #9, giảm 3 h | 6,00 | Đổi định dạng nguồn 4 h và thử chạy lại 2 h |
| [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | 6,00 | Thư viện phiên và truyền phản hồi dùng được ngay, bớt 4 h và 2 h | 10,00 | Hai lỗi mất ngữ cảnh hoặc gián đoạn phản hồi × 5 h sửa và thử lại |
| [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | 3,00 | Thư viện có sẵn bộ kiểm tra và giới hạn, bớt 3 h | 6,00 | Hai môi trường cho kết quả giới hạn khác nhau, thêm 3 h/môi trường |
| [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | 3,00 | Tái dùng trường nhập và bố cục, giảm 3 h | 6,00 | Sửa 3 trạng thái truyền, chờ và gửi trùng × 2 h |
| [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | 4,00 | Thư viện cung cấp sẵn bố cục cho 2 biểu đồ, bớt 2 h/biểu đồ | 8,00 | Hai truy vấn vượt 2 giây, mỗi truy vấn thêm 4 h tối ưu và đo lại |
| [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | 6,00 | Tái dùng thư viện tài khoản và bảng quản trị, giảm 3 h mỗi phần | 12,00 | Phải sửa 2 luồng phân quyền × 4 h và đồng bộ lịch sử thêm 4 h |
| [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | 2,00 | Mẫu tiêu chí đã chuẩn giúp giảm 2 h viết ca thử | 4,00 | Cần phân loại lại 4 nhóm câu hỏi × 1 h |
| [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | 4,00 | Không phát hiện lỗi phải sửa, giảm 4 h | 10,00 | Phát sinh 2 lỗi nghiêm trọng × 4 h và 2 h hồi quy |
| [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | 2,00 | Dùng cấu hình triển khai mẫu, bớt 2 h | 6,00 | Chuyển môi trường 4 h và chạy lại 2 luồng × 1 h |
| [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | 6,00 | Tái dùng 4 phần đã viết và mẫu slide, bớt 4 h và 2 h | 9,00 | Sửa 2 phần × 2 h, làm lại 6 slide × 0,5 h và tập thêm 2 người × 1 h |

**Kiểm tra mẫu #9.** Với 20 nghề, kỳ vọng cũ là (11 + 4 × 16 + 26)/6 = 16,8333 giờ. Dành thêm 17,1667 giờ đối chiếu nguồn, khoảng 51,5 phút/nghề, ta có O ≈ 28,17, M ≈ 33,17, P ≈ 43,17. Trước làm tròn E = 34 giờ, σ = 2,50 giờ, V = 6,25 giờ². Hai biên vẫn cách M lần lượt 5 và 10 giờ.

### 2.3. Sáu nhóm việc dễ bỏ sót

| Công việc | Đã tính trong gói | Cách kiểm tra và tránh tính hai lần |
| --- | --- | --- |
| Họp và rủi ro | #4 | 12 buổi cuối tuần, gộp rà soát vào họp tuần. Năm người dự, Cường chuẩn bị và Vi ghi biên bản. |
| Thu thập, làm sạch, gán nhãn | #9 | Mỗi bản ghi có nhãn kỹ năng và nguồn. #13 chỉ tính lần cập nhật định kỳ. |
| Tích hợp | #10, #14, #16, #17 | Tách chỉ mục, kết nối Agent, giao diện và dữ liệu biểu đồ. |
| Kiểm thử, sửa lỗi và tài liệu | #19, #20, #21 | #19 thiết kế 20 ca và 20 câu hỏi, #20 chạy thử và sửa lỗi, #21 kiểm tra hướng dẫn ở môi trường demo. |
| Báo cáo nghiên cứu | #22 | Vi viết 4 phần về nghiên cứu, kiến trúc, kiểm thử và bài học quản lý. Vi và Trâm cùng biên tập. |
| Slide và kịch bản bảo vệ | #22 | Trâm soạn 10 slide. Trâm và Vi tập theo kịch bản 1 giờ mỗi người. |

### 2.4. Đối chiếu kế hoạch

Kỳ vọng gốc 304,78 giờ tăng khoảng 295,22 giờ để đạt 600 giờ. Mỗi phần tăng có nội dung ở cột cuối bảng 2.1. Riêng #4 tính lại từ 12 buổi với thời lượng chuẩn 30 phút. Các R cần kiểm tra lại định mức sau lần chạy thử, đặc biệt với công việc đã hoàn tất.


## 3. Tổng hợp từ dưới lên theo Milestone và dự phòng

| WBS cấp 2 | Milestone | Số gói | ΣO (h) | ΣM (h) | ΣP (h) | ΣE (h) | ΣVᵢ (h²) | √ΣVᵢ (h) | Nhận xét |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `1.0` | [Khởi tạo và quản lý dự án](https://github.com/ZaneC2122/project-qldacnttt/milestone/1) | 4 | 72,00 | 87,00 | 108,00 | 88,00 | 13,5556 | 3,68 | Họp nhiều người làm tăng giờ công. |
| `2.0` | [Phân tích và thiết kế hệ thống](https://github.com/ZaneC2122/project-qldacnttt/milestone/2) | 4 | 80,92 | 91,92 | 115,42 | 94,00 | 8,7847 | 2,96 | Đặc tả giao tiếp có thể phải sửa. |
| `3.0` | [Dữ liệu thị trường và lõi AI Agent](https://github.com/ZaneC2122/project-qldacnttt/milestone/3) | 5 | 115,67 | 136,67 | 177,67 | 140,00 | 22,0000 | 4,69 | Nguồn dữ liệu ảnh hưởng cả truy vấn lẫn chỉ mục. |
| `4.0` | [Ứng dụng Web và tích hợp](https://github.com/ZaneC2122/project-qldacnttt/milestone/4) | 5 | 144,67 | 166,67 | 208,67 | 170,00 | 24,6111 | 4,96 | Phương sai lớn nhất, cần thử tích hợp sớm. |
| `5.0` | [Kiểm thử, đánh giá và bàn giao](https://github.com/ZaneC2122/project-qldacnttt/milestone/5) | 4 | 91,50 | 105,50 | 134,50 | 108,00 | 14,4722 | 3,80 | Sửa lỗi có thể kéo theo sửa báo cáo. |
| **Tổng cơ sở** | Toàn bộ phạm vi | 22 | 504,75 | 587,75 | 744,25 | 600,00 | 83,4236 | 9,13 | 10 gói cảnh báo cao. |
| **Dự phòng** | Contingency Reserve 15% | — | — | — | — | 90 | — | — | Quản lý riêng ở cấp dự án. |
| **Tổng kế hoạch** | Cơ sở + dự phòng | 22 | — | — | — | **690** | — | — | So với 720,00 giờ giả định. |

**GĐ3.** Năm gói #9–#13 cần 34 + 30 + 32 + 22 + 22 = 140 giờ. Tổng phương sai là (15² + 14² + 13² + 11² + 9²)/36 = 22 giờ².

**Toàn dự án.** Tổng E = 600 giờ. Phương sai 83,4236 giờ² cho σ ≈ 9,13 giờ. Dự phòng 90 giờ nâng tổng lên 690 giờ.

**Lý do chọn 15%.** Có 10 gói bất định cao, trong đó dữ liệu, truy xuất và API có thể cùng bị ảnh hưởng khi nguồn thay đổi. Nhóm chọn mức giữa khung 10–20% vì có thể thử sớm trên mẫu và lùi hai gói Should have. Dùng quỹ khi phải thay nguồn, làm lại tích hợp hoặc kiểm thử lại ngoài dự kiến. PM ghi rõ lý do và giờ đã dùng, tránh tính lại phần sửa lỗi thường lệ của #20. Mức dự phòng này là quyết định quản lý, độc lập với các khoảng thống kê.

## 4. Khoảng tin cậy và khả năng hoàn thành

### 4.1. Tổng giờ công

Dùng xấp xỉ chuẩn cho tổng nỗ lực. Mỗi khoảng hai phía dưới đây so với 5 người × 12 tuần × 16 giờ rảnh/tuần × 0,75 = **720,00 giờ** theo [kịch bản năng lực](01_co_cau_va_nang_luc_nguon_luc.md). Khoảng tính trên E cơ sở, chưa cộng dự phòng.

| Mức tin cậy | Công thức | Khoảng nỗ lực (h) | Quỹ 720 h trừ cận trên | Kết luận trong kịch bản |
| --- | --- | --- | ---: | --- |
| 68,26% | E ± 1σ | [590,87 … 609,13] | 110,87 h | Đủ tổng giờ |
| 95,45% | E ± 2σ | [581,73 … 618,27] | 101,73 h | Đủ tổng giờ |
| 99,73% | E ± 3σ | [572,60 … 627,40] | 92,60 h | Đủ tổng giờ |

Tải kể cả dự phòng là 95,83% trên quỹ giả định 720 giờ. Nếu chỉ rảnh 15 giờ/tuần, quỹ còn 675 giờ, thiếu 15 giờ. Khoảng trên giả định khối lượng rà soát cố định nên có thể đánh giá thấp rủi ro.

### 4.2. Z-score trên chuỗi phụ thuộc dài nhất

Dùng cột *Depends on* trong [ma trận WBS và Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md) và giả định mỗi gói bắt đầu sau khi tất cả gói trước kết thúc. Với mỗi nút, cộng E của nút vào tổng lớn nhất trong các nhánh đi vào. #4 là công việc quản lý song song. Đây là mô hình minh họa cho luồng bàn giao với tốc độ quy đổi đồng nhất, chưa xét việc một người tham gia nhiều gói đồng thời.

**Chuỗi dài nhất theo giờ công** gồm #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22.

Chuỗi cần 362 giờ, tổng phương sai 50,5903 giờ² và σ = 7,11 giờ. Với v là giờ công mỗi ngày dành cho chuỗi, T = 84 × v và Z = (T − E) / σ.

| Kịch bản 84 ngày | T (giờ công) | Z | Φ(Z) ước tính cho chuỗi |
| --- | ---: | ---: | ---: |
| 4,10 h/ngày | 344,40 | -2,474 | 0,67% |
| 4,20 h/ngày | 352,80 | -1,293 | 9,79% |
| 4,30 h/ngày | 361,20 | -0,112 | 45,52% |
| 4,40 h/ngày | 369,60 | 1,069 | 85,74% |

Cần trung bình 4,31 giờ công/ngày cho chuỗi. Tốc độ đều chỉ là giả định, xác suất trên không đại diện cho khả năng giao toàn dự án đúng hạn.

## 5. Gói rủi ro cao và biện pháp kiểm soát

Mười gói dưới đây chiếm 74,96% phương sai theo mô hình độc lập. Ưu tiên xử lý #18, #4 và #14 vì mỗi gói có biên độ từ 16 giờ trở lên.

| WBS | Issue | P − O (h) | σ (h) | Nguyên nhân | Người xử lý và biện pháp |
| --- | --- | ---: | ---: | --- | --- |
| `0.4.5` | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | 18,00 | 3,00 | Bốn tính năng dùng chung tài khoản và quyền. | Đô và Trâm thử quyền trên 2 vai trò trước khi nối lịch sử và so sánh. Chỉ mở gói sau khi lõi MVP ổn định. |
| `0.1.4` | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 20,00 | 3,33 | Họp kéo dài làm tăng giờ của cả nhóm. | Cường gửi trước nội dung, giới hạn 30 phút. Vi chốt người xử lý và hạn trong biên bản. Tách thảo luận riêng nếu vượt giờ. |
| `0.4.1` | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | 16,00 | 2,67 | Phiên bị lẫn hoặc mất nguồn trong hội thoại nhiều lượt. | Cường và Đô kiểm tra 2 phiên chạy song song bằng phản hồi mẫu. Chỉ nối dịch vụ thật sau khi phiên và nguồn tách biệt. |
| `0.3.1` | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | 15,00 | 2,50 | Các nguồn có đơn vị thu nhập hoặc điều kiện sử dụng khác nhau. | Dương rà thử 5 nghề. Chỉ nạp khi có nguồn, năm và đơn vị. Vi đối chiếu mẫu trước khi mở rộng lên 20 nghề. |
| `0.5.4` | [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | 15,00 | 2,50 | Số liệu kiểm thử thay đổi sát buổi bảo vệ. | Vi chốt bảng số liệu sau #20. Trâm dùng cùng bảng cho slide, chạy thử kịch bản với bản demo #21 và lưu bản trình chiếu dự phòng. |
| `0.3.2` | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | 14,00 | 2,33 | Đoạn truy xuất mất liên kết đến nguồn khi phân đoạn lại. | Đô giữ mã nguồn cho từng đoạn, lưu cấu hình và đối chiếu kết quả của 10 truy vấn trước và sau mỗi lần tạo chỉ mục. |
| `0.5.2` | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | 14,00 | 2,33 | Lỗi tích hợp có thể buộc chạy lại bộ kiểm thử. | Vi ghi cách tái hiện, chuyển lỗi về đúng người phụ trách và kiểm thử lại. Chưa bàn giao nếu còn lỗi Critical/High. |
| `0.3.3` | [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | 13,00 | 2,17 | Tên kỹ năng không thống nhất giữa truy vấn và hồ sơ. | Đô và Dương chốt từ điển kỹ năng. Vi kiểm tra ví dụ của cả 2 vai trò và đối chiếu nhật ký với CSDL. |
| `0.2.3` | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | 12,00 | 2,00 | Giao diện và máy chủ hiểu khác định dạng phiên hoặc dữ liệu truyền từng phần. | Cường và Đô thống nhất ví dụ phản hồi cho 2 vai trò rồi thử với dữ liệu giả lập trước #14. |
| `0.4.4` | [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | 12,00 | 2,00 | Bộ lọc làm truy vấn vượt mốc 2 giây. | Dương đo từng truy vấn, Trâm thử cả 2 biểu đồ. Nếu chậm, tổng hợp trước theo nhóm ngành rồi đo lại cùng bộ lọc. |

## 6. Tài nguyên và dự toán đi kèm

Đây là phương án tính thử cho MVP dùng dịch vụ suy luận qua API. Định mức bên dưới dùng để xét khả năng đáp ứng. Nhóm chưa đo cấu hình máy, xác nhận quyền dùng bộ dữ liệu hoặc phê duyệt khoản mua dịch vụ.

| Hạng mục | Nhu cầu dự kiến và căn cứ | Cách kiểm tra |
| --- | --- | --- |
| Máy và tính toán | 5 máy phát triển, gồm 1 máy thử có 4 lõi CPU, 8 GB RAM và 5 GB trống. Dự kiến 0 giờ GPU huấn luyện vì chỉ thử truy xuất và gọi mô hình có sẵn. | Đô đo RAM, thời gian lập chỉ mục và tốc độ truy vấn ở #10. Nếu thiếu RAM, giảm kích thước lô. |
| Dữ liệu và lưu trữ | 2 nguồn dự kiến, 20 bản ghi nghề × 0,5 h = 10 h xử lý đã tính trong #9. Dự trù 1 GB cho dữ liệu, chỉ mục và bản sao. | Dương ghi URL, điều kiện sử dụng, ngày lấy và dung lượng thực. Loại bản ghi không truy được nguồn. |
| Công cụ và môi trường | 5 tài khoản GitHub, 1 Project, 1 CSDL, 1 chỉ mục và 1 môi trường demo trong 1 tháng. | Dùng Git, trình soạn thảo và CSDL cục bộ khi phát triển. Xác nhận hạn mức lưu trữ và URL trước #21. |
| Mô hình ngôn ngữ | 20 câu × 3 lượt + 40 lượt tích hợp và demo = 100 lượt. Dự trù 1.500 token vào và 500 token ra mỗi lượt, tổng 150.000 vào và 50.000 ra. | Đô đối chiếu nhật ký token với hạn mức. Dùng phản hồi mẫu cho thử giao diện, dành truy vấn thật cho đánh giá AI. |
| Chi phí trực tiếp | Phương án cơ sở dùng hạn mức miễn phí, tên miền có sẵn, khảo sát trực tuyến và báo cáo điện tử. Mục tiêu chi thêm 0 đồng nếu các hạn mức đáp ứng. | Nếu vượt hạn mức, tính chi phí theo 0,15 × đơn giá triệu token vào + 0,05 × đơn giá triệu token ra + 1 tháng hosting và các dịch vụ bổ sung. Cần báo giá trước khi duyệt. |

Dùng đơn giá quy đổi thực hành **50.000 đồng/giờ** cho mọi vai trò. Tính từ số giờ chưa làm tròn và làm tròn tiền đến đồng.

| Thành phần | Giờ công | Quy đổi (đồng) |
| --- | ---: | ---: |
| Nhân công cơ sở | 600 | 30.000.000 |
| Dự phòng 15% | 90 | 4.500.000 |
| **Tổng nhân công dự kiến** | **690** | **34.500.000** |

Chi phí dịch vụ thực tế cần cộng riêng sau khi chốt nhà cung cấp. Dự toán nhân công không phải cam kết thanh toán.

### Tổng hợp số lượng và chi phí theo nguồn lực

Đơn giá tính bằng đồng trên một đơn vị. Với thiết bị có sẵn và dịch vụ có hạn mức miễn phí, bảng chỉ tính phần chi tăng thêm nếu đáp ứng đủ các điều kiện. Các khoản quy đổi dùng số giờ chưa làm tròn.

| Nguồn lực | Đơn vị | Số lượng | Đơn giá (đ) | Thành tiền (đ) | Căn cứ và điều kiện |
| --- | --- | ---: | ---: | ---: | --- |
| Nhân công 5 người | giờ công | 600 | 50.000 | 30.000.000 | 22 gói, gồm họp và xử lý dữ liệu |
| Dự phòng nhân công | giờ công | 90 | 50.000 | 4.500.000 | 15% cơ sở, quản lý chung |
| Máy phát triển và mạng | bộ | 5 | 0 | 0 | Dùng máy và đường truyền hiện có, kiểm thử một máy trước khi triển khai |
| GPU huấn luyện | giờ | 0 | — | 0 | Dùng mô hình có sẵn |
| Nguồn dữ liệu | nguồn | 2 | 0 | 0 | Chỉ dùng nguồn cho phép tái sử dụng miễn phí, 20 bản ghi đã tính công ở #9 |
| Lưu trữ | GB | 1 | 0 | 0 | Dùng dung lượng trống của nhóm |
| GitHub và công cụ lập trình | tài khoản | 5 | 0 | 0 | Hạn mức sẵn có, một Project chung |
| CSDL và chỉ mục | bộ | 1 | 0 | 0 | Chạy cục bộ |
| API mô hình | lượt | 100 | 0 | 0 | Phải đủ 150.000 token vào và 50.000 ra trong hạn mức |
| Hosting và tên miền | tháng | 1 | 0 | 0 | Môi trường demo miễn phí và địa chỉ có sẵn |
| Khảo sát và báo cáo | bộ | 1 | 0 | 0 | Thu trực tuyến, nộp bản điện tử |
| **Tổng quy đổi** | | | | **34.500.000** | Chi trực tiếp dự kiến **0 đồng** nếu đủ điều kiện |

**Nếu hết hạn mức**, ưu tiên 60 lượt đánh giá thật, dùng phản hồi mẫu khi phát triển giao diện và chạy demo cục bộ khi được phép. Ví dụ thử độ nhạy với đơn giá giả định 100.000 đ/triệu token vào, 300.000 đ/triệu token ra và 100.000 đ/tháng hosting. Nếu tính phí toàn bộ, chi thêm 15.000 + 15.000 + 100.000 = 130.000 đồng, tổng quy đổi là **34.630.000 đồng**. Đây là kịch bản tính thử. PM cần báo giá và duyệt trước khi chi.

## 7. Đối chiếu P01–P10

- [x] **P01** · 22 mã WBS khớp 22 Issue và 5 Milestone ở mục 2.1. Loại CR-01.
- [x] **P02** · Sáu nhóm việc ẩn có gói chịu trách nhiệm ở mục 2.3.
- [x] **P03** · 22 dòng thỏa 0 < O ≤ M ≤ P. Hai cận có căn cứ riêng tại mục 2.2.
- [x] **P04** · Kiểm tra lại E, σ và V từ O, M, P từng dòng. Có phép tính mẫu #9.
- [x] **P05** · Mỗi M có số lượng đầu ra và định mức giờ tại mục 2.1.
- [x] **P06** · Các giai đoạn có 4 + 4 + 5 + 5 + 4 = 22 gói. Mục 3 cộng cả O, M, P, E và V.
- [x] **P07** · Căn tổng phương sai 83,4236 giờ² cho σ ≈ 9,13 giờ.
- [x] **P08** · 90 giờ dự phòng quản lý riêng.
- [x] **P09** · Mục 5 ghi nguyên nhân, người xử lý và biện pháp cho 10 gói có σ ≥ 2 giờ.
- [x] **P10** · Đã tải lại [Project](https://github.com/users/ZaneC2122/projects/2/views/1) và kiểm tra đủ 22 cặp Start Date/Target Date, 22 Estimate tổng 600 giờ và [5 hạn Milestone](https://github.com/ZaneC2122/project-qldacnttt/milestones). Không cộng dự phòng vào thẻ. Trạng thái được ghi riêng, không suy ra từ hạn.

P10 chỉ kiểm tra nỗ lực. Xem [checklist Task 03](04_checklist_kiem_tra_uoc_luong.md) để theo dõi ngày triển khai, năng lực thật và commit cá nhân.


## Rà soát PERT phần Frontend/UI-UX (30/12/2026)

Đối chiếu cơ sở ba điểm với Task 02 và phân bổ mục 3.1. Tất cả là ước lượng kế hoạch, không phải giờ đã thực hiện. Không thay E, O/M/P hoặc Reserve khi chưa có đo thực tế và CR của PM.

| Issue | O | M | P | E toàn gói | σ | V | Giờ phân bổ Trâm | Căn cứ rà soát / kiểm soát |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| #2 | 12,67 | 13,67 | 16,67 | 14,00 | 0,67 | 0,4444 | 5 | WBS/RACI/CR 22 mã; review chéo |
| #6 | 21,33 | 23,33 | 29,33 | 24,00 | 1,33 | 1,7778 | 20 | 4 loại màn hình × 2 kích thước, hai vai trò |
| #16 | 22,50 | 25,50 | 31,50 | 26,00 | 1,50 | 2,2500 | 18 | 2 form, UI chat + nguồn/loading; dùng API mock trước, kiểm tra lỗi thật sau tích hợp |
| #17 | 35,33 | 39,33 | 47,33 | 40,00 | 2,00 | 4,0000 | 16 | 2 biểu đồ, 2 bộ lọc; thống nhất schema và đo <2s |
| #18 | 31,00 | 37,00 | 49,00 | 38,00 | 3,00 | 9,0000 | 12 | 4 nhóm tính năng Should have, kiểm tra quyền; triển khai sau lõi |
| #22 | 25,50 | 31,50 | 40,50 | 32,00 | 2,50 | 6,2500 | 10 | 4 phần báo cáo và 10 slide; chờ minh chứng kiểm thử/demo |

Sáu Issue R: 81h trực tiếp Trâm; 38h còn lại là họp/hỗ trợ phân bổ, tổng 119h. #17, #18, #22 đạt ngưỡng σ ≥ 2h: khóa API contract, dùng dữ liệu mẫu ghi rõ chưa kiểm chứng, review theo mốc và giữ phạm vi Should. #9 hỗ trợ làm sạch/đối chiếu nguồn 8h; cần Dương cung cấp mẫu thật trước khi khẳng định hoàn tất. Các tổng 600h, 83,4234h², σ≈9,13h, dự phòng 90h giữ nguyên. Cần PM cập nhật kế hoạch sử dụng quỹ giờ khi chốt tuần bận.
