# Đánh giá và cân bằng nguồn lực

**Nhóm 11 · 66HTTT2 · 19/12/2026**

**30/11/2026 – 21/02/2027 · 12 tuần · 84 ngày lịch.** Nhóm phân bổ 304,78 giờ cơ sở cho 22 gói. Bình quân mỗi người làm 43,5 phút/ngày, giảm từ 129 phút/ngày của lịch 28 ngày. Ngày cao nhất cần 2,31 giờ cho một người. Các mức này chưa dùng dự phòng.

Sau 15% dự phòng, nhóm cần **350,50 giờ**, tương đương **17.525.042 VNĐ**. Nếu mỗi người có trung bình 8 giờ rảnh/tuần và hệ số tập trung 0,75, nhóm có 360 giờ, dư 9,50 giờ. Cần xác nhận lịch học, thi và nghỉ từng tuần.

[Lịch 84 ngày và ngân sách từng gói](05_lich_va_ngan_sach_12_tuan.md)

## 1. Cơ sở phân bổ

Dùng Estimate dự kiến cho [GitHub Project của nhóm](https://github.com/users/ZaneC2122/projects/2), làm tròn đến 0,01 giờ cho từng Issue. Với gói có nhiều người, chia theo trọng số rồi phân 0,01 giờ còn dư cho phần lẻ lớn nhất. Khi bằng nhau, ưu tiên theo thứ tự cột Cường, Đô, Dương, Trâm, Vi. Riêng #4 phân 22,53 giờ theo 2:1:1:1:2, điều chỉnh 0,01 giờ ở Cường để bảo toàn tổng.

- Chia đều #1, #2, #7, #17 và #18 giữa các R. Chia #14 theo tỷ lệ 10 phần Cường và 12 phần Đô.
- Với #4, mỗi tuần Cường và Vi vừa dự họp vừa chuẩn bị hoặc ghi biên bản. Tỷ lệ giờ của 5 người lần lượt là 2, 1, 1, 1, 2. Ba thành viên được tham vấn chỉ tính giờ dự họp.
- Với #22, Trâm nhận 7 phần (5 giờ slide, 1 giờ biên tập và 1 giờ tập), Vi nhận 10 phần (8 giờ báo cáo, 1 giờ biên tập và 1 giờ tập). Giờ biên tập được chia cho cả hai.
- Các gói khác lấy R duy nhất làm đầu mối trước cân bằng. Tính giờ hỗ trợ trong cùng ngân sách của gói để tránh cộng trùng.

## 2. Nhu cầu so với quỹ giờ

Giả định mỗi người có 12 × 8 × 0,75 = 72 giờ hiệu dụng, tức trung bình 6 giờ mỗi tuần. Tải bằng giờ giao chia cho quỹ giờ. Từ 60% đến 85% là an toàn, trên 85% đến 100% là cận biên và trên 100% là quá tải. Dự phòng nằm ngoài giờ giao.

| Thành viên | Quỹ (h) | Trước (h) | Tải trước | Thay đổi (h) | Sau cả hai bước (h) | Tải sau | Kết quả |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Cường | 72 | 48,24 | 67,0% | 12,00 | 60,24 | 83,7% | An toàn |
| Đô | 72 | 88,03 | 122,3% | -28,50 | 59,53 | 82,7% | An toàn |
| Dương | 72 | 53,42 | 74,2% | 2,50 | 55,92 | 77,7% | An toàn |
| Trâm | 72 | 57,54 | 79,9% | 4,50 | 62,04 | 86,2% | Cận biên |
| Vi | 72 | 57,55 | 79,9% | 9,50 | 67,05 | 93,1% | Cận biên |
| **Nhóm** | **360** | **304,78** | **84,7%** | **0,00** | **304,78** | **84,7%** | **Chờ xác nhận** |

Chênh lệch tải giảm từ 55,3 xuống 15,5 điểm phần trăm. Vi có tải cao nhất toàn kỳ. Cần xác nhận giờ rảnh trước khi giao việc.

## 3. Hai bước cân bằng theo Issue

**Bước 1.** Chuyển 24 giờ từ Đô cho bốn người theo bảng dưới. Đây là phương án trung gian, giữ nguyên trách nhiệm RACI.

| Issue | Phần hỗ trợ đề xuất | Chuyển từ Đô sang | Lý do / điều kiện |
| --- | --- | --- | --- |
| #10 | 5,00 giờ thiết lập/index và kiểm tra kiến trúc cùng R | Cường | Cường đang là A/R kiến trúc #7 và được giao system integration |
| #11 | 4,00 giờ kiểm tra dữ liệu truy vấn và 1,50 giờ kiểm thử kết quả | Dương 4,00 và Vi 1,50 | Dương tư vấn truy vấn dữ liệu, Vi rà logic nghiệp vụ |
| #12 | 2,00 giờ rà Citation/Disclaimer và bộ câu hỏi | Vi | Vai trò BA/QA/Documentation |
| #15 | 3,00 giờ rà cấu hình bảo mật và 1,50 giờ viết/chạy test 400/429 | Cường 3,00 và Vi 1,50 | Cường phụ trách tích hợp, Vi phụ trách kiểm thử |
| #14 | 4,00 giờ API contract/integration pair | Cường | Hai người đã là R trên Issue #14 |
| #7 | 1,50 giờ hoàn thiện kiến trúc và kiểm tra API contract | Cường | Hai người đã là R trên Issue #7 |
| #18 | 1,50 giờ phối hợp giao diện/API | Trâm | Trâm là R giao diện trong RACI |

**Bước 2.** Giữ phần hỗ trợ theo Issue, phân lại theo ngày. Cột tuần dưới đây là khoảng thực hiện mới. #4 họp mỗi Chủ nhật. Với các gói còn lại, chia giờ theo trọng số tuần rồi lần lượt ưu tiên ngày ít giờ nhất của từng người trong khoảng cho phép. Xem [Lịch 84 ngày và ngân sách từng gói](05_lich_va_ngan_sach_12_tuan.md).

| Tuần | Issue | Từ | Sang | Giờ | Phần việc đề xuất |
| --- | --- | --- | --- | ---: | --- |
| 1–1 | #3 | Cường | Đô | 4,00 | Thiết lập và thử quy trình Git |
| 2–3 | #7 | Cường | Dương | 2,00 | Rà lược đồ và luồng dữ liệu |
| 4–4 | #9 | Dương | Trâm | 5,50 | Chuẩn hóa trường hiển thị của hồ sơ nghề |
| 4–4 | #9 | Dương | Vi | 5,00 | Đối chiếu nguồn và đơn vị |
| 3–4 | #8 | Dương | Cường | 2,00 | Kiểm tra khóa và ràng buộc |
| 6–6 | #11 | Đô | Dương | 4,00 | Kiểm tra truy vấn trên dữ liệu mẫu |
| 6–7 | #12 | Đô | Vi | 4,50 | Rà trích dẫn và thử bộ câu hỏi |
| 8–9 | #15 | Đô | Vi | 3,00 | Kiểm thử đầu vào và giới hạn lượt gọi |
| 7–8 | #14 | Đô | Dương | 1,00 | Đối chiếu dữ liệu API |
| 7–8 | #14 | Cường | Dương | 1,50 | Kiểm tra ánh xạ trường dữ liệu |
| 5–7 | #17 | Trâm | Dương | 1,00 | Đối chiếu số liệu biểu đồ |
| 10–11 | #20 | Vi | Cường | 4,00 | Tái hiện lỗi tích hợp |
| 10–11 | #20 | Vi | Đô | 4,00 | Sửa lỗi và chạy lại kiểm thử |
| 10–11 | #18 | Trâm | Dương | 1,50 | Rà dữ liệu lịch sử và so sánh |

### Tải từng tuần trước và sau bước 2

Giờ hiệu dụng trước → sau bước 2. Nhóm phân bổ theo trọng số tuần từng gói. Các số sau bước 2 dưới đây cộng đúng theo ngày.

| Tuần | Cường | Đô | Dương | Trâm | Vi | Tổng sau | Còn trên 30 h |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 13,04 → 9,04 | 2,38 → 6,38 | 2,38 → 2,38 | 2,38 → 2,38 | 8,18 → 8,18 | 28,36 | 1,64 |
| 2 | 5,16 → 4,22 | 3,48 → 3,48 | 0,27 → 1,21 | 5,14 → 5,14 | 9,38 → 9,38 | 23,43 | 6,57 |
| 3 | 5,75 → 5,69 | 3,88 → 3,88 | 5,47 → 5,53 | 8,06 → 8,06 | 3,64 → 3,64 | 26,80 | 3,20 |
| 4 | 0,53 → 1,53 | 0,27 → 0,27 | 22,31 → 10,81 | 0,27 → 5,77 | 3,64 → 8,64 | 27,02 | 2,98 |
| 5 | 5,54 → 5,54 | 9,94 → 9,94 | 3,37 → 3,67 | 3,37 → 3,07 | 3,63 → 3,63 | 25,85 | 4,15 |
| 6 | 0,54 → 0,54 | 14,05 → 8,42 | 7,37 → 11,67 | 3,37 → 3,07 | 3,80 → 5,43 | 29,13 | 0,87 |
| 7 | 7,99 → 7,21 | 10,69 → 7,30 | 4,41 → 6,11 | 4,40 → 4,00 | 1,81 → 4,68 | 29,30 | 0,70 |
| 8 | 8,88 → 8,16 | 7,27 → 5,29 | 2,37 → 3,57 | 5,48 → 5,48 | 1,28 → 2,78 | 25,28 | 4,72 |
| 9 | 2,03 → 2,03 | 3,27 → 1,77 | 8,67 → 8,67 | 7,56 → 7,56 | 1,29 → 2,79 | 22,82 | 7,18 |
| 10 | 0,54 → 2,54 | 4,05 → 6,05 | 0,26 → 0,97 | 5,47 → 4,76 | 7,54 → 3,54 | 17,86 | 12,14 |
| 11 | 6,93 → 8,93 | 4,48 → 6,48 | 0,27 → 1,06 | 6,06 → 5,27 | 7,53 → 3,53 | 25,27 | 4,73 |
| 12 | 4,81 → 4,81 | 0,27 → 0,27 | 0,27 → 0,27 | 7,48 → 7,48 | 10,83 → 10,83 | 23,66 | 6,34 |

Tuần 7 cao nhất với 29,30 giờ. Quỹ dự phòng dùng chung cho toàn kỳ. Từng người cần linh hoạt đổi giờ giữa các tuần. Nếu lịch thực tế không cho phép, PM phải chia lại việc trước khi chốt.

### 3.1. Tải sau phân bổ, tính bằng giờ công

Mỗi dòng cộng ngang bằng Estimate dự kiến cho GitHub Project. Dấu gạch ngang tương ứng với 0 giờ.

| WBS | Issue | Estimate (h) | Cường | Đô | Dương | Trâm | Vi | Tổng giao (h) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `0.1.1` | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | 12,33 | 6,17 | — | — | — | 6,16 | 12,33 |
| `0.1.2` | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | 6,33 | — | 2,11 | 2,11 | 2,11 | — | 6,33 |
| `0.1.3` | [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | 6,33 | 2,33 | 4,00 | — | — | — | 6,33 |
| `0.1.4` | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 22,53 | 6,43 | 3,22 | 3,22 | 3,22 | 6,44 | 22,53 |
| `0.2.1` | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | 10,33 | — | — | — | — | 10,33 | 10,33 |
| `0.2.2` | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | 12,67 | — | — | — | 12,67 | — | 12,67 |
| `0.2.3` | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | 16,67 | 7,84 | 6,83 | 2,00 | — | — | 16,67 |
| `0.2.4` | [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | 10,42 | 2,00 | — | 8,42 | — | — | 10,42 |
| `0.3.1` | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | 16,83 | — | — | 6,33 | 5,50 | 5,00 | 16,83 |
| `0.3.2` | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | 14,67 | 5,00 | 9,67 | — | — | — | 14,67 |
| `0.3.3` | [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | 15,83 | — | 6,33 | 8,00 | — | 1,50 | 15,83 |
| `0.3.4` | [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | 11,50 | — | 5,00 | — | — | 6,50 | 11,50 |
| `0.3.5` | [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | 10,50 | — | — | 10,50 | — | — | 10,50 |
| `0.4.1` | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | 22,67 | 12,80 | 7,37 | 2,50 | — | — | 22,67 |
| `0.4.2` | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | 10,50 | 3,00 | 3,00 | — | — | 4,50 | 10,50 |
| `0.4.3` | [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | 12,50 | — | — | — | 12,50 | — | 12,50 |
| `0.4.4` | [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | 20,67 | — | — | 11,34 | 9,33 | — | 20,67 |
| `0.4.5` | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | 19,00 | — | 8,00 | 1,50 | 9,50 | — | 19,00 |
| `0.5.1` | [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | 10,33 | — | — | — | — | 10,33 | 10,33 |
| `0.5.2` | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | 14,00 | 4,00 | 4,00 | — | — | 6,00 | 14,00 |
| `0.5.3` | [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | 10,67 | 10,67 | — | — | — | — | 10,67 |
| `0.5.4` | [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | 17,50 | — | — | — | 7,21 | 10,29 | 17,50 |
| **Tổng** | 22 | 304,78 | 60,24 | 59,53 | 55,92 | 62,04 | 67,05 | 304,78 |

### 3.2. Tải theo Milestone sau phân bổ

Tổng theo hàng dùng số dự kiến trên Project. Báo cáo PERT cộng trước khi làm tròn, nên ở một số giai đoạn có thể lệch 0,01 giờ. Các giai đoạn chồng lấn và #4 trải dài nhiều tuần. Không cộng lặp quỹ giờ của cùng một tuần cho hai giai đoạn.

| Milestone | Cường | Đô | Dương | Trâm | Vi | Tổng giao (h) | E gốc làm tròn (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GĐ1 | 14,93 | 9,33 | 5,33 | 5,33 | 12,60 | 47,52 | 47,53 |
| GĐ2 | 9,84 | 6,83 | 10,42 | 12,67 | 10,33 | 50,09 | 50,08 |
| GĐ3 | 5,00 | 21,00 | 24,83 | 5,50 | 13,00 | 69,33 | 69,33 |
| GĐ4 | 15,80 | 18,37 | 15,34 | 31,33 | 4,50 | 85,34 | 85,33 |
| GĐ5 | 14,67 | 4,00 | 0,00 | 7,21 | 26,62 | 52,50 | 52,50 |
| **Nhóm** | 60,24 | 59,53 | 55,92 | 62,04 | 67,05 | 304,78 | 304,78 |

**Mốc bàn giao.** #9 xong 27/12, #10 bắt đầu 28/12. #12 kết thúc 12/01. #13 và #18 chỉ làm khi phần chính tương ứng đã ổn định. #20 kiểm tra lại sau khi tích hợp. #21 bắt đầu 12/02, #22 kết thúc 21/02.

## 4. Skill Gap và điểm nghẽn đơn điểm

Các điểm nghẽn dưới đây được suy ra từ phân công. Nhóm cần điểm tự đánh giá ở tệp 01 để xác nhận kỹ năng cần bổ sung.

| Điểm nghẽn cần kiểm tra | WBS/Issue | R hiện tại | Cách giảm rủi ro |
| --- | --- | --- | --- |
| SPOF về vector search, embedding và RAG | 3.2 / #10 | Đô | Pair với Cường ở cấu hình/tích hợp; Dương rà dữ liệu nguồn; lưu hướng dẫn chạy và kiểm tra tái lập |
| SPOF về tool-calling và logic Skill Gap | 3.3 / #11 | Đô | Pair với Dương về truy vấn DB; Vi xây bộ câu hỏi/đối chiếu đầu ra; ghi contract và test |
| SPOF về prompt, citation, disclaimer | 3.4 / #12 | Đô | Vi rà ngôn ngữ và tiêu chí kiểm chứng; Trâm kiểm tra cách trình bày trong UI |
| SPOF về bảo mật API/rate limit | 4.2 / #15 | Đô | Cường pair cấu hình; Vi chuẩn bị test 400/429; lưu checklist secrets và kịch bản kiểm thử |
| Rủi ro về nguồn và chất lượng dữ liệu | 3.1 / #9, 2.4 / #8 | Dương | Vi kiểm chứng trích dẫn; Đô đối chiếu schema cần cho RAG/Agent; lưu nguồn và giấy phép dữ liệu |

Sau khi thành viên tự chấm kỹ năng, ghi rõ khoảng trống kỹ năng đã xác nhận, người dự phòng, gói việc cần đào tạo, số giờ và hạn hoàn tất.

## 5. Tính khả thi của dữ liệu, thiết bị và chi phí

- **Dữ liệu.** 20 nghề × 0,5 giờ chiếm 10 trong 16 giờ ở kịch bản M của #9. Dương cần kiểm tra thời gian thực trên 5 mẫu trước khi mở rộng, lưu nguồn và điều kiện sử dụng cho từng bản ghi.
- **Thiết bị.** Đô chạy thử chỉ mục với mẫu, ghi RAM tối đa và thời gian phản hồi. Chuyển sang lô nhỏ nếu vượt dung lượng. Nhóm chưa có số đo để xác nhận máy đáp ứng.
- **Ngân sách.** Mục 6 của [báo cáo PERT](02_bang_uoc_luong_pert_wbs.md) tính riêng nhân công và nhu cầu 100 lượt gọi. Cần so sánh hạn mức thật trước khi duyệt. Khi thiếu hạn mức, dùng phản hồi mẫu để phát triển giao diện và ưu tiên lượt thật cho bộ đánh giá.

## 6. Đồng bộ với Project

[GitHub Project](https://github.com/users/ZaneC2122/projects/2) cần đối chiếu 22 cặp ngày, Estimate #4 là 22,53 giờ và 5 hạn Milestone theo lịch mới. Trạng thái Issue phản ánh tiến độ riêng.

### Nhận xét về khả năng đạt mục tiêu

Mục tiêu là bàn giao Web MVP có dữ liệu nghề truy xuất được nguồn, chức năng tư vấn và bộ kiểm thử trước khi kết thúc ngày 21/02/2027. Kế hoạch đủ về tổng giờ **nếu** nhóm xác nhận được quỹ giờ và kỹ năng hỗ trợ. Dữ liệu phải qua đối chiếu mẫu, máy thử phải chạy được chỉ mục và hạn mức API phải đủ cho đánh giá thật. Chưa có căn cứ để cam kết ngày giao thực tế.

Nếu hệ số giảm còn 0,70, nhóm có 336 giờ. Đề xuất hoãn #13 và #18 giảm 29,50 giờ cơ sở, còn 316,58 giờ sau dự phòng. Cần phê duyệt trước khi đổi phạm vi.

## 7. Quyết nghị cần ghi nhận

1. Đô rà O/M/P cho #10–#12 và #15. Các R rà lại tám gói đổi E ở mục 2.4 của báo cáo PERT và xác nhận phương án hỗ trợ.
2. Cường, Dương, Trâm, Vi và Đô xác nhận số giờ hiệu dụng còn lại sau khi trừ lịch học và thi, cùng phần việc đồng phụ trách.
3. R của từng Issue xác nhận phân chia hỗ trợ; PM cập nhật assignee/plan nếu cần.
4. Dương xác minh nguồn dữ liệu; Đô đo yêu cầu compute/API; PM chốt hạn mức chi phí.
5. Sau các xác nhận trên, thay Available Hours, tính lại Utilization, chốt lịch; đồng bộ Estimate/Start Date/Target Date trên GitHub Project và ma trận.
