# Ước lượng PERT cho 22 gói công việc

**Nhóm 11 · 66HTTT2 · 19/12/2026**

Dự án AI Agent phân tích xu hướng ngành nghề cho học sinh THPT và sinh viên

**30/11/2026 – 21/02/2027 · 12 tuần · 84 ngày lịch.** Nhóm phân bổ 304,78 giờ cơ sở cho 22 gói. Bình quân mỗi người làm 43,5 phút/ngày, giảm từ 129 phút/ngày của lịch 28 ngày. Ngày cao nhất cần 2,31 giờ cho một người. Các mức này chưa dùng dự phòng.

Sau 15% dự phòng, nhóm cần **350,50 giờ**, tương đương **17.525.042 VNĐ**. Nếu mỗi người có trung bình 8 giờ rảnh/tuần và hệ số tập trung 0,75, nhóm có 360 giờ, dư 9,50 giờ. Cần xác nhận lịch học, thi và nghỉ từng tuần.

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
- **Làm tròn** đến hai chữ số thập phân ở bước hiển thị, riêng phương sai giữ bốn chữ số. Tính tổng, căn bậc hai, khoảng và dự phòng từ số gốc. [GitHub Project của nhóm](https://github.com/users/ZaneC2122/projects/2) lưu E làm tròn hai chữ số với dấu chấm, không gộp dự phòng. Bảng tải dùng các giá trị dự kiến nhập.
- **Giả định thống kê** cho phép cộng phương sai khi các sai số độc lập. Lỗi nguồn dữ liệu ở #9 có thể kéo theo #10 và #11 nên độ bất định thật có thể cao hơn. Không cộng trực tiếp các σ.

## 2. Bảng PERT chi tiết và căn cứ ba kịch bản

### 2.1. Khối lượng, người phụ trách và kết quả

Cột R ghi tài khoản GitHub của người phụ trách. Đơn vị h là giờ công. Mỗi dòng là tổng giờ của cả gói. Phần chia cho từng người nằm trong [bảng phân bổ nguồn lực](03_danh_gia_va_can_bang_nguon_luc.md).

| Mã WBS | Issue | Gói công việc | Phụ trách (R) | O (h) | M (h) | P (h) | E (h) | σ (h) | V = σ² (h²) | Cảnh báo | Cơ sở ước lượng (Basis of Estimates) cho M |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `0.1.1` | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | Tổng quan, SMART và phạm vi | ZaneC2122 / Vi1004 | 10,00 | 12,00 | 16,00 | **12,33** | 1,00 | 1,0000 | Thường | 2 tài liệu × 4 h + 2 h đối chiếu 22 hạng mục + 2 h rà chéo |
| `0.1.2` | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | WBS, RACI và thay đổi | thanhdo-1301 / Duonghttt2 / ThuyTram06 | 5,00 | 6,00 | 9,00 | **6,33** | 0,67 | 0,4444 | Thường | 22 mã × 10 phút cho WBS và RACI + 80 phút viết quy trình CR + 1 h kiểm tra |
| `0.1.3` | [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | Kho Git và quy ước nhóm | ZaneC2122 | 4,00 | 6,00 | 10,00 | **6,33** | 1,00 | 1,0000 | Thường | 2 h tạo cấu trúc + 1,5 h viết quy ước + 5 lượt kiểm tra commit × 0,5 h |
| `0.1.4` | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | Họp tuần và quản lý rủi ro | ZaneC2122 / Vi1004 | 15,60 | 21,00 | 35,60 | **22,53** | 3,33 | 11,1111 | **Cao** | 12 buổi × (5 người × 0,25 h họp + 2 người × 0,25 h chuẩn bị và ghi sổ) |
| `0.2.1` | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | Khảo sát và User Stories | Vi1004 | 8,00 | 10,00 | 14,00 | **10,33** | 1,00 | 1,0000 | Thường | 2 nhóm × 1,5 h tổng hợp + 11 story × 0,5 h + 1,5 h truy vết HM–US–WBS |
| `0.2.2` | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | Luồng UX và wireframe | ThuyTram06 | 10,00 | 12,00 | 18,00 | **12,67** | 1,33 | 1,7778 | Thường | 4 màn hình (vai trò, hồ sơ, bảng biểu, chat) × 2 kích thước × 1 h + 2 luồng × 2 h |
| `0.2.3` | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | Kiến trúc Web, API và AI | ZaneC2122 / thanhdo-1301 | 12,00 | 16,00 | 24,00 | **16,67** | 2,00 | 4,0000 | **Cao** | 1 sơ đồ × 4 h + 3 hợp đồng API × 2 h + 2 luồng RAG/công cụ × 2 h + 2 h rà phiên và quyền |
| `0.2.4` | [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | ERD và ràng buộc CSDL | Duonghttt2 | 7,00 | 10,00 | 15,50 | **10,42** | 1,42 | 2,0069 | Thường | 7 bảng thực thể + 1 bảng nối nghề–kỹ năng, mỗi bảng 1 h, thêm 2 h kiểm tra khóa |
| `0.3.1` | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | Dữ liệu nghề và kỹ năng | Duonghttt2 | 11,00 | 16,00 | 26,00 | **16,83** | 2,50 | 6,2500 | **Cao** | 2 nguồn × 1 h + 20 nghề × 0,5 h làm sạch, gán nhãn và gắn nguồn + 4 h viết và thử nạp dữ liệu |
| `0.3.2` | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | Chỉ mục và truy xuất RAG | thanhdo-1301 | 9,00 | 14,00 | 23,00 | **14,67** | 2,33 | 5,4444 | **Cao** | 2 h cấu hình + 4 h phân đoạn và nhúng + 4 h lập chỉ mục + 2 h nối nguồn + 2 h thử 10 truy vấn |
| `0.3.3` | [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | Truy vấn và Skill Gap | thanhdo-1301 | 11,00 | 15,00 | 24,00 | **15,83** | 2,17 | 4,6944 | **Cao** | 3 h đặc tả + 2 công cụ × 4 h + 2 h nhật ký + 2 h kiểm thử gợi ý 3–5 ngành và 3 phần kỹ năng |
| `0.3.4` | [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | Prompt, nguồn và cảnh báo AI | thanhdo-1301 | 7,00 | 11,00 | 18,00 | **11,50** | 1,83 | 3,3611 | Thường | 2 vai trò × 1,5 h + 2 h định dạng nguồn + 3 h quy tắc thiếu dữ liệu + 3 h thử 12 câu |
| `0.3.5` | [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | Đồng bộ định kỳ (Should) | Duonghttt2 | 7,00 | 10,00 | 16,00 | **10,50** | 1,50 | 2,2500 | Thường | 1 lịch chạy × 2 h + 3 h nạp thay đổi + 3 h lập lại chỉ mục + 2 h nhật ký và hướng dẫn |
| `0.4.1` | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | API hồ sơ và hội thoại | ZaneC2122 / thanhdo-1301 | 16,00 | 22,00 | 32,00 | **22,67** | 2,67 | 7,1111 | **Cao** | 2 điểm cuối × 4 h + 4 h quản lý phiên + 6 h tích hợp Agent và nguồn + 4 h chạy 2 luồng |
| `0.4.2` | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | Kiểm tra đầu vào và giới hạn API | thanhdo-1301 | 7,00 | 10,00 | 16,00 | **10,50** | 1,50 | 2,2500 | Thường | 2 h cấu hình + 3 nhóm đầu vào × 1 h + 3 h giới hạn tần suất + 2 mã HTTP × 1 h thử |
| `0.4.3` | [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | Biểu mẫu và Chat UI | ThuyTram06 | 9,00 | 12,00 | 18,00 | **12,50** | 1,50 | 2,2500 | Thường | 2 biểu mẫu × 2 h + 4 h hội thoại + 2 h hiển thị nguồn và trạng thái + 2 h thử trên 2 kích thước |
| `0.4.4` | [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | Dashboard xu hướng | Duonghttt2 / ThuyTram06 | 16,00 | 20,00 | 28,00 | **20,67** | 2,00 | 4,0000 | **Cao** | 2 truy vấn tổng hợp × 3 h + 2 biểu đồ × 4 h + 2 bộ lọc × 2 h + 2 h đo thời gian đáp ứng |
| `0.4.5` | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | Tài khoản, lịch sử, so sánh, quản trị (Should) | thanhdo-1301 / ThuyTram06 | 12,00 | 18,00 | 30,00 | **19,00** | 3,00 | 9,0000 | **Cao** | 4 h tài khoản + 3 h lịch sử + 4 h so sánh 2–3 ngành + 5 h quản trị + 2 h thử quyền |
| `0.5.1` | [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | Test case và bộ câu hỏi AI | Vi1004 | 8,00 | 10,00 | 14,00 | **10,33** | 1,00 | 1,0000 | Thường | 10 story × 2 tình huống × 0,2 h + 20 câu hỏi × 0,2 h + 2 h viết thang đánh giá |
| `0.5.2` | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | Kiểm thử tích hợp và sửa lỗi | Vi1004 | 9,00 | 13,00 | 23,00 | **14,00** | 2,33 | 5,4444 | **Cao** | 40 lượt thử × 0,15 h + 1 h kiểm tra 400/429 + 2 lỗi × 2 h sửa + 2 h thử lại và cập nhật tài liệu |
| `0.5.3` | [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | Demo và hướng dẫn | ZaneC2122 | 8,00 | 10,00 | 16,00 | **10,67** | 1,33 | 1,7778 | Thường | 1 môi trường × 4 h + 2 lượt chạy toàn luồng × 1,5 h + 3 h hướng dẫn |
| `0.5.4` | [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | Báo cáo NCKH và bảo vệ | ThuyTram06 / Vi1004 | 11,00 | 17,00 | 26,00 | **17,50** | 2,50 | 6,2500 | **Cao** | 4 phần báo cáo × 2 h + 10 slide × 0,5 h + 2 h biên tập + 2 người × 1 h tập theo kịch bản |

### 2.2. Vì sao các cận O và P khác nhau?

Hai cột chênh lệch tính theo giờ công. Lấy M trừ phần tiết kiệm để ra O và cộng phần phát sinh để ra P. Mỗi kịch bản vẫn phải đạt tiêu chí nghiệm thu.

| Issue | M − O (h) | Điều kiện thuận lợi | P − M (h) | Trở ngại có thể phát sinh |
| --- | ---: | --- | ---: | --- |
| [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | 2,00 | Đề cương sẵn giúp rút 1 h mỗi tài liệu | 4,00 | Phải sửa cả 2 tài liệu sau phản biện, mỗi bản thêm 2 h |
| [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | 1,00 | Tái dùng danh sách mã, tiết kiệm 1 h nhập liệu | 3,00 | Phải sửa 6 dòng trách nhiệm × 0,5 h |
| [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | 2,00 | Cấu trúc mẫu dùng lại được, bớt 2 h thiết lập | 4,00 | Có 2 xung đột nhánh hoặc sai liên kết tác giả × 2 h xử lý |
| [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 5,40 | 12 buổi × (5 người × 12 phút + 2 người × 9 phút) = 15,6 h | 14,60 | 12 buổi × (5 người họp + 2 người chuẩn bị và ghi sổ) × 24 phút + 2 h xử lý vướng mắc = 35,6 h |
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

**Kiểm tra mẫu với #9.** Hai nguồn cần 2 giờ. Chuẩn hóa 20 nghề cần 10 giờ và nạp thử cần 4 giờ, nên M = 16. Dữ liệu đồng nhất tiết kiệm 5 giờ, cho O = 11. Nếu 10 bản ghi phải xác minh lại, P = 26. Từ đó E = (11 + 4 × 16 + 26) / 6 = 16,83 giờ, σ = 15 / 6 = 2,50 giờ và V = 6,2500 giờ². Gói này thuộc nhóm cảnh báo cao.

### 2.3. Sáu nhóm việc dễ bỏ sót

| Công việc | Đã tính trong gói | Cách kiểm tra và tránh tính hai lần |
| --- | --- | --- |
| Họp và rủi ro | #4 | 12 buổi cuối tuần, gộp rà soát vào họp tuần. Năm người dự, Cường chuẩn bị và Vi ghi biên bản. |
| Thu thập, làm sạch, gán nhãn | #9 | Mỗi bản ghi có nhãn kỹ năng và nguồn. #13 chỉ tính lần cập nhật định kỳ. |
| Tích hợp | #10, #14, #16, #17 | Tách chỉ mục, kết nối Agent, giao diện và dữ liệu biểu đồ. |
| Kiểm thử, sửa lỗi và tài liệu | #19, #20, #21 | #19 thiết kế 20 ca và 20 câu hỏi, #20 chạy thử và sửa lỗi, #21 kiểm tra hướng dẫn ở môi trường demo. |
| Báo cáo nghiên cứu | #22 | Vi viết 4 phần về nghiên cứu, kiến trúc, kiểm thử và bài học quản lý. Vi và Trâm cùng biên tập. |
| Slide và kịch bản bảo vệ | #22 | Trâm soạn 10 slide. Trâm và Vi tập theo kịch bản 1 giờ mỗi người. |

### 2.4. Những gói thay đổi giờ kỳ vọng

So với [bản trước khi tính lại](https://github.com/ZaneC2122/project-qldacnttt/blob/160ef1b/nhom11-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md), 8 gói thay đổi E. Các dòng còn lại giữ kết quả sau khi phân rã lại khối lượng. Ba thay đổi lớn nhất đến từ tính năng mở rộng, hồ sơ bảo vệ và số người dự họp.

| Issue | E cũ (h) | E mới (h) | Giải thích |
| --- | ---: | ---: | --- |
| [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | 6,00 | 6,33 | Tính hai trường hợp cần xử lý xung đột hoặc liên kết tác giả. |
| [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 16,67 | 22,53 | Tăng từ 10 buổi (18,83 giờ) lên 12 buổi, thêm 3,70 giờ. Quy đổi cả thời gian dự họp của 5 người. |
| [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | 10,50 | 10,42 | Tách bảng nối nghề và kỹ năng, rà lại quan hệ. |
| [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | 16,67 | 16,83 | Ước lượng theo số bản ghi phải xác minh lại. |
| [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | 11,67 | 11,50 | Dùng chung mẫu nguồn cho hai vai trò. |
| [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | 12,83 | 19,00 | Tách tài khoản, lịch sử, so sánh, quản trị và kiểm tra quyền. |
| [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | 13,00 | 14,00 | Tách chạy thử, sửa lỗi, kiểm tra lại và sửa tài liệu. |
| [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | 12,67 | 17,50 | Bổ sung giờ biên tập, chuẩn bị kịch bản và tập bảo vệ. |

## 3. Tổng hợp từ dưới lên theo Milestone và dự phòng

| WBS cấp 2 | Milestone | Số gói | ΣO (h) | ΣM (h) | ΣP (h) | ΣE (h) | ΣVᵢ (h²) | √ΣVᵢ (h) | Nhận xét |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `1.0` | [Khởi tạo và quản lý dự án](https://github.com/ZaneC2122/project-qldacnttt/milestone/1) | 4 | 34,60 | 45,00 | 70,60 | 47,53 | 13,5556 | 3,68 | Họp nhiều người làm tăng giờ công. |
| `2.0` | [Phân tích và thiết kế hệ thống](https://github.com/ZaneC2122/project-qldacnttt/milestone/2) | 4 | 37,00 | 48,00 | 71,50 | 50,08 | 8,7847 | 2,96 | Đặc tả giao tiếp có thể phải sửa. |
| `3.0` | [Dữ liệu thị trường và lõi AI Agent](https://github.com/ZaneC2122/project-qldacnttt/milestone/3) | 5 | 45,00 | 66,00 | 107,00 | 69,33 | 22,0000 | 4,69 | Nguồn dữ liệu ảnh hưởng cả truy vấn lẫn chỉ mục. |
| `4.0` | [Ứng dụng Web và tích hợp](https://github.com/ZaneC2122/project-qldacnttt/milestone/4) | 5 | 60,00 | 82,00 | 124,00 | 85,33 | 24,6111 | 4,96 | Phương sai lớn nhất, cần thử tích hợp sớm. |
| `5.0` | [Kiểm thử, đánh giá và bàn giao](https://github.com/ZaneC2122/project-qldacnttt/milestone/5) | 4 | 36,00 | 50,00 | 79,00 | 52,50 | 14,4722 | 3,80 | Sửa lỗi có thể kéo theo sửa báo cáo. |
| **Tổng cơ sở** | Toàn bộ phạm vi | 22 | 212,60 | 291,00 | 452,10 | 304,78 | 83,4236 | 9,13 | 10 gói cảnh báo cao. |
| **Dự phòng** | Contingency Reserve 15% | — | — | — | — | 45,72 | — | — | Quản lý riêng ở cấp dự án. |
| **Tổng kế hoạch** | Cơ sở + dự phòng | 22 | — | — | — | **350,50** | — | — | So với 360,00 giờ giả định. |

**Từ một gói đến một giai đoạn.** Gói #9 ở mục 2.2 đóng góp 16,83 giờ và 6,2500 giờ² vào giai đoạn 3. Cộng năm gói #9–#13 được ΣO = 45,00, ΣM = 66,00 và ΣP = 107,00 giờ. Do đó E của giai đoạn bằng (45 + 4 × 66 + 107) / 6 ≈ 69,33 giờ. Các biên độ P − O lần lượt là 15, 14, 13, 11 và 9 giờ, nên ΣV = (15² + 14² + 13² + 11² + 9²) / 36 = 22,00 giờ² và σ = √22 ≈ 4,69 giờ.

**Toàn dự án.** (212,60 + 4 × 291,00 + 452,10) / 6 = 304,783333 giờ. Tổng phương sai 83,423611 giờ² cho σ ≈ 9,13 giờ. Dự phòng 45,7175 giờ nâng tổng lên 350,500833 giờ. Nhóm làm tròn ở bước hiển thị.

**Lý do chọn 15%.** Có 10 gói bất định cao, trong đó dữ liệu, truy xuất và API có thể cùng bị ảnh hưởng khi nguồn thay đổi. Nhóm chọn mức giữa khung 10–20% vì có thể thử sớm trên mẫu và lùi hai gói Should have. Dùng quỹ khi phải thay nguồn, làm lại tích hợp hoặc kiểm thử lại ngoài dự kiến. PM ghi rõ lý do và giờ đã dùng, tránh tính lại phần sửa lỗi thường lệ của #20. Mức dự phòng này là quyết định quản lý, độc lập với các khoảng thống kê.

## 4. Khoảng tin cậy và khả năng hoàn thành

### 4.1. Tổng giờ công

Dùng xấp xỉ chuẩn cho tổng nỗ lực. Mỗi khoảng hai phía dưới đây so với 5 người × 12 tuần × 8 giờ rảnh/tuần × 0,75 = **360,00 giờ** theo [kịch bản năng lực](01_co_cau_va_nang_luc_nguon_luc.md). Khoảng tính trên E cơ sở, chưa cộng dự phòng.

| Mức tin cậy | Công thức | Khoảng nỗ lực (h) | Quỹ 360 h trừ cận trên | Kết luận trong kịch bản |
| --- | --- | --- | ---: | --- |
| 68,26% | E ± 1σ | [295,65 … 313,92] | 46,08 h | Đủ tổng giờ |
| 95,45% | E ± 2σ | [286,52 … 323,05] | 36,95 h | Đủ tổng giờ |
| 99,73% | E ± 3σ | [277,38 … 332,18] | 27,82 h | Đủ tổng giờ |

Kể cả dự phòng, tải nhóm là 97,36%. Nếu chỉ có 7 giờ rảnh/người/tuần thì quỹ còn 315 giờ, thiếu 35,50 giờ. Cần kiểm tra cả tải từng người theo tuần.

### 4.2. Z-score trên chuỗi phụ thuộc dài nhất

Dùng cột *Depends on* trong [ma trận WBS và Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md) và giả định mỗi gói bắt đầu sau khi tất cả gói trước kết thúc. Với mỗi nút, cộng E của nút vào tổng lớn nhất trong các nhánh đi vào. #4 là công việc quản lý song song. Đây là mô hình minh họa cho luồng bàn giao với tốc độ quy đổi đồng nhất, chưa xét việc một người tham gia nhiều gói đồng thời.

**Đường găng trong mô hình** gồm #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22.

Tổng trên chuỗi là E_CP = 185,92 giờ công, ΣV_CP = 50,5903 giờ² và σ_CP = 7,11 giờ công. Trong 84 ngày từ 30/11/2026 đến 21/02/2027, gọi v là tổng giờ hiệu dụng mỗi ngày mà những người đang phụ trách có thể dành riêng cho chuỗi. T = 84 × v và Z = (T − E_CP) / σ_CP. Tính từ số chưa làm tròn.

| Kịch bản 84 ngày | T (giờ công) | Z | Φ(Z) ước tính cho chuỗi |
| --- | ---: | ---: | ---: |
| 2,00 h/ngày | 168,00 | -2,519 | 0,59% |
| 2,10 h/ngày | 176,40 | -1,338 | 9,05% |
| 2,20 h/ngày | 184,80 | -0,157 | 43,76% |
| 2,40 h/ngày | 201,60 | 2,205 | 98,63% |

Cần bình quân 2,21 giờ công/ngày cho chuỗi để đạt kỳ vọng. Đây là mô hình tốc độ đều cho một chuỗi cố định. Trên lịch chi tiết, riêng #14 cần 22,67 giờ trong tám ngày. Nhóm cần kiểm tra từng lần bàn giao, kể cả công việc song song. Xác suất của chuỗi chưa thể đại diện cho xác suất giao dự án đúng hạn.

## 5. Gói rủi ro cao và biện pháp kiểm soát

Mười gói dưới đây chiếm 74,96% phương sai theo mô hình độc lập. Ưu tiên xử lý #18, #4 và #14 vì mỗi gói có biên độ từ 16 giờ trở lên.

| WBS | Issue | P − O (h) | σ (h) | Nguyên nhân | Người xử lý và biện pháp |
| --- | --- | ---: | ---: | --- | --- |
| `0.4.5` | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | 18,00 | 3,00 | Bốn tính năng dùng chung tài khoản và quyền. | Đô và Trâm thử quyền trên 2 vai trò trước khi nối lịch sử và so sánh. Chỉ mở gói sau khi lõi MVP ổn định. |
| `0.1.4` | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 20,00 | 3,33 | Họp kéo dài làm tăng giờ của cả nhóm. | Cường gửi trước nội dung, giới hạn 15 phút. Vi chốt người xử lý và hạn trong biên bản. Tách thảo luận riêng nếu vượt giờ. |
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
| Nhân công cơ sở | 304,78 | 15.239.167 |
| Dự phòng 15% | 45,72 | 2.285.875 |
| **Tổng nhân công dự kiến** | **350,50** | **17.525.042** |

Chi phí dịch vụ thực tế cần cộng riêng sau khi chốt nhà cung cấp. Dự toán nhân công không phải cam kết thanh toán.

### Tổng hợp số lượng và chi phí theo nguồn lực

Đơn giá tính bằng đồng trên một đơn vị. Với thiết bị có sẵn và dịch vụ có hạn mức miễn phí, bảng chỉ tính phần chi tăng thêm nếu đáp ứng đủ các điều kiện. Các khoản quy đổi dùng số giờ chưa làm tròn.

| Nguồn lực | Đơn vị | Số lượng | Đơn giá (đ) | Thành tiền (đ) | Căn cứ và điều kiện |
| --- | --- | ---: | ---: | ---: | --- |
| Nhân công 5 người | giờ công | 304,783333… | 50.000 | 15.239.167 | 22 gói, gồm họp và xử lý dữ liệu |
| Dự phòng nhân công | giờ công | 45,7175 | 50.000 | 2.285.875 | 15% cơ sở, quản lý chung |
| Máy phát triển và mạng | bộ | 5 | 0 | 0 | Dùng máy và đường truyền hiện có, kiểm thử một máy trước khi triển khai |
| GPU huấn luyện | giờ | 0 | — | 0 | Dùng mô hình có sẵn |
| Nguồn dữ liệu | nguồn | 2 | 0 | 0 | Chỉ dùng nguồn cho phép tái sử dụng miễn phí, 20 bản ghi đã tính công ở #9 |
| Lưu trữ | GB | 1 | 0 | 0 | Dùng dung lượng trống của nhóm |
| GitHub và công cụ lập trình | tài khoản | 5 | 0 | 0 | Hạn mức sẵn có, một Project chung |
| CSDL và chỉ mục | bộ | 1 | 0 | 0 | Chạy cục bộ |
| API mô hình | lượt | 100 | 0 | 0 | Phải đủ 150.000 token vào và 50.000 ra trong hạn mức |
| Hosting và tên miền | tháng | 1 | 0 | 0 | Môi trường demo miễn phí và địa chỉ có sẵn |
| Khảo sát và báo cáo | bộ | 1 | 0 | 0 | Thu trực tuyến, nộp bản điện tử |
| **Tổng quy đổi** | | | | **17.525.042** | Chi trực tiếp dự kiến **0 đồng** nếu đủ điều kiện |

**Nếu hết hạn mức**, ưu tiên 60 lượt đánh giá thật, dùng phản hồi mẫu khi phát triển giao diện và chạy demo cục bộ khi được phép. Ví dụ thử độ nhạy với đơn giá giả định 100.000 đ/triệu token vào, 300.000 đ/triệu token ra và 100.000 đ/tháng hosting. Nếu tính phí toàn bộ, chi thêm 15.000 + 15.000 + 100.000 = 130.000 đồng, tổng quy đổi là **17.655.042 đồng**. Đây là kịch bản tính thử. PM cần báo giá và duyệt trước khi chi.

## 7. Đối chiếu P01–P10

- [x] **P01** · 22 mã WBS khớp 22 Issue và 5 Milestone ở mục 2.1. Loại CR-01.
- [x] **P02** · Sáu nhóm việc ẩn có gói chịu trách nhiệm ở mục 2.3.
- [x] **P03** · 22 dòng thỏa 0 < O ≤ M ≤ P. Hai cận có căn cứ riêng tại mục 2.2.
- [x] **P04** · Kiểm tra lại E, σ và V từ O, M, P từng dòng. Có phép tính mẫu #9.
- [x] **P05** · Mỗi M có số lượng đầu ra và định mức giờ tại mục 2.1.
- [x] **P06** · Các giai đoạn có 4 + 4 + 5 + 5 + 4 = 22 gói. Mục 3 cộng cả O, M, P, E và V.
- [x] **P07** · Căn tổng phương sai 83,4236 giờ² cho σ ≈ 9,13 giờ.
- [x] **P08** · Mục 3 tách 45,72 giờ dự phòng và giải thích tỷ lệ 15%.
- [x] **P09** · Mục 5 ghi nguyên nhân, người xử lý và biện pháp cho 10 gói có σ ≥ 2 giờ.
- [ ] **P10** · [GitHub Project](https://github.com/users/ZaneC2122/projects/2) cần đối chiếu 22 cặp ngày, Estimate #4 là 22,53 giờ và 5 hạn Milestone theo lịch mới. Trạng thái Issue phản ánh tiến độ riêng.

P10 chỉ kiểm tra nỗ lực. Xem [checklist Task 03](04_checklist_kiem_tra_uoc_luong.md) để theo dõi ngày triển khai, năng lực thật và commit cá nhân.
