# Đánh giá và cân bằng nguồn lực

**Nhóm 11 · 66HTTT2 · 16/12/2026**

**Trong bốn tuần từ 30/11 đến 27/12/2026, nhóm cần 301,08 giờ cơ sở cho 22 gói và 346,25 giờ nếu dùng hết dự phòng.** Phương án 24 giờ rảnh/người/tuần với hệ số 0,75 tạo ra 360 giờ hiệu dụng, còn 13,75 giờ. Mức này cần cả năm người xác nhận. [Xem cách tính PERT và chi phí](02_bang_uoc_luong_pert_wbs.md).

## 1. Cơ sở phân bổ

Dùng đúng Estimate của [GitHub Project của nhóm](https://github.com/users/ZaneC2122/projects/2), làm tròn đến 0,01 giờ cho từng Issue. Với gói có nhiều người, chia theo trọng số rồi phân 0,01 giờ còn dư cho phần lẻ lớn nhất. Khi bằng nhau, ưu tiên theo thứ tự cột Cường, Đô, Dương, Trâm, Vi.

- Chia đều #1, #2, #7, #17 và #18 giữa các R. Chia #14 theo tỷ lệ 10 phần Cường và 12 phần Đô.
- Với #4, mỗi tuần Cường và Vi vừa dự họp vừa chuẩn bị hoặc ghi biên bản. Tỷ lệ giờ của 5 người lần lượt là 2, 1, 1, 1, 2. Ba thành viên được tham vấn chỉ tính giờ dự họp.
- Với #22, Trâm nhận 7 phần (5 giờ slide, 1 giờ biên tập và 1 giờ tập), Vi nhận 10 phần (8 giờ báo cáo, 1 giờ biên tập và 1 giờ tập). Giờ biên tập được chia cho cả hai.
- Các gói khác lấy R duy nhất làm đầu mối trước cân bằng. Tính giờ hỗ trợ trong cùng ngân sách của gói để tránh cộng trùng.

## 2. Nhu cầu so với quỹ giờ

Giả định mỗi người có 4 × 24 × 0,75 = 72 giờ hiệu dụng, tức 18 giờ mỗi tuần. Tải bằng giờ giao chia cho quỹ giờ. Từ 60% đến 85% là an toàn, trên 85% đến 100% là cận biên và trên 100% là quá tải. Dự phòng nằm ngoài giờ giao.

| Thành viên | Quỹ (h) | Trước (h) | Tải trước | Thay đổi (h) | Sau cả hai bước (h) | Tải sau | Kết quả |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Cường | 72 | 47,19 | 65,5% | 12,00 | 59,19 | 82,2% | An toàn |
| Đô | 72 | 87,50 | 121,5% | -28,50 | 59,00 | 81,9% | An toàn |
| Dương | 72 | 52,89 | 73,5% | 2,50 | 55,39 | 76,9% | An toàn |
| Trâm | 72 | 57,01 | 79,2% | 4,50 | 61,51 | 85,4% | Cận biên |
| Vi | 72 | 56,49 | 78,5% | 9,50 | 65,99 | 91,7% | Cận biên |
| **Nhóm** | **360** | **301,08** | **83,6%** | **0,00** | **301,08** | **83,6%** | **Chờ xác nhận** |

Chênh lệch tải toàn kỳ giảm từ 56,0 xuống 14,7 điểm phần trăm. Với mức cũ 10 giờ rảnh/tuần, nhóm chỉ có 150 giờ. Chia lại việc giúp giảm quá tải cục bộ. Để đủ giờ toàn kỳ, nhóm còn cần xác nhận quỹ giờ cao hơn hoặc giảm phạm vi qua quy trình kiểm soát thay đổi.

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

**Bước 2.** Xếp từng phần việc theo ngày của [ma trận 22 Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md), chia đều trong khoảng ngày tính cả hai đầu. Riêng #4 phân theo 2, 3, 3, 2 buổi. Khi làm tròn tới 0,01 giờ, lấy chênh lệch giữa hai tổng lũy kế liên tiếp. Chuyển thêm các phần việc dưới đây trong cùng tuần, giữ nguyên Estimate từng gói.

| Tuần | Issue | Từ | Sang | Giờ | Phần việc đề xuất |
| --- | --- | --- | --- | ---: | --- |
| 1 | #3 | Cường | Đô | 4,00 | Thiết lập và thử quy trình Git |
| 1 | #7 | Cường | Dương | 2,00 | Rà lược đồ và luồng dữ liệu |
| 2 | #9 | Dương | Trâm | 5,50 | Chuẩn hóa trường hiển thị của hồ sơ nghề |
| 2 | #9 | Dương | Vi | 5,00 | Đối chiếu nguồn và đơn vị |
| 2 | #8 | Dương | Cường | 2,00 | Kiểm tra khóa và ràng buộc |
| 3 | #11 | Đô | Dương | 4,00 | Kiểm tra truy vấn trên dữ liệu mẫu |
| 3 | #12 | Đô | Vi | 4,50 | Rà trích dẫn và thử bộ câu hỏi |
| 3 | #15 | Đô | Vi | 3,00 | Kiểm thử đầu vào và giới hạn lượt gọi |
| 3 | #14 | Đô | Dương | 1,00 | Đối chiếu dữ liệu API |
| 3 | #14 | Cường | Dương | 1,50 | Kiểm tra ánh xạ trường dữ liệu |
| 3 | #17 | Trâm | Dương | 1,00 | Đối chiếu số liệu biểu đồ |
| 4 | #20 | Vi | Cường | 4,00 | Tái hiện lỗi tích hợp |
| 4 | #20 | Vi | Đô | 4,00 | Sửa lỗi và chạy lại kiểm thử |
| 4 | #18 | Trâm | Dương | 1,50 | Rà dữ liệu lịch sử và so sánh |

### Tải từng tuần trước và sau bước 2

Đơn vị là giờ hiệu dụng. Cột cuối là 90 giờ mỗi tuần trừ tổng giờ giao. Quỹ dự phòng dùng chung cho cả kỳ.

| Tuần | Cường | Đô | Dương | Trâm | Vi | Tổng | Còn lại |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 30/11–06/12 | 23,42 → 17,42 | 9,48 → 13,48 | 7,86 → 9,86 | 10,25 → 10,25 | 17,57 → 17,57 | 68,58 | 21,42 |
| 07–13/12 | 6,61 → 8,61 | 15,63 → 15,63 | 30,01 → 17,51 | 11,03 → 16,53 | 8,93 → 13,93 | 72,21 | 17,79 |
| 14–20/12 | 18,91 → 17,41 | 29,85 → 17,35 | 7,98 → 15,48 | 18,48 → 17,48 | 9,62 → 17,12 | 84,84 | 5,16 |
| 21–27/12 | 11,75 → 15,75 | 8,54 → 12,54 | 11,04 → 12,54 | 18,75 → 17,25 | 25,37 → 17,37 | 75,45 | 14,55 |

Tuần 3 chỉ còn 5,16 giờ, ít nhất trong kỳ. Tuần 1 và tuần 4, Vi gần chạm giới hạn. Nếu Vi bận, Cường nhận thêm phần rà tài liệu và Đô hỗ trợ tái hiện lỗi. Không dùng số giờ dư của tuần đã qua để bù một việc chưa thể bắt đầu. PM cần rà giờ còn lại trước mỗi lần bàn giao.

### 3.1. Tải sau phân bổ, tính bằng giờ công

Mỗi dòng cộng ngang bằng E trên GitHub Project. Dấu gạch ngang tương ứng với 0 giờ.

| WBS | Issue | Estimate (h) | Cường | Đô | Dương | Trâm | Vi | Tổng giao (h) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `0.1.1` | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | 12,33 | 6,17 | — | — | — | 6,16 | 12,33 |
| `0.1.2` | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | 6,33 | — | 2,11 | 2,11 | 2,11 | — | 6,33 |
| `0.1.3` | [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | 6,33 | 2,33 | 4,00 | — | — | — | 6,33 |
| `0.1.4` | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 18,83 | 5,38 | 2,69 | 2,69 | 2,69 | 5,38 | 18,83 |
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
| **Tổng** | 22 | 301,08 | 59,19 | 59,00 | 55,39 | 61,51 | 65,99 | 301,08 |

### 3.2. Tải theo Milestone sau phân bổ

Tổng theo hàng dùng số đã nhập lên Project. Báo cáo PERT cộng trước khi làm tròn, nên ở một số giai đoạn có thể lệch 0,01 giờ. Các giai đoạn chồng lấn và #4 trải dài nhiều tuần. Không cộng lặp quỹ giờ của cùng một tuần cho hai giai đoạn.

| Milestone | Cường | Đô | Dương | Trâm | Vi | Tổng giao (h) | E gốc làm tròn (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GĐ1 | 13,88 | 8,80 | 4,80 | 4,80 | 11,54 | 43,82 | 43,83 |
| GĐ2 | 9,84 | 6,83 | 10,42 | 12,67 | 10,33 | 50,09 | 50,08 |
| GĐ3 | 5,00 | 21,00 | 24,83 | 5,50 | 13,00 | 69,33 | 69,33 |
| GĐ4 | 15,80 | 18,37 | 15,34 | 31,33 | 4,50 | 85,34 | 85,33 |
| GĐ5 | 14,67 | 4,00 | 0,00 | 7,21 | 26,62 | 52,50 | 52,50 |
| **Nhóm** | 59,19 | 59,00 | 55,39 | 61,51 | 65,99 | 301,08 | 301,08 |

**Mốc bàn giao.** Dữ liệu #9 chuyển sang #10 ngày 11/12. Trâm kết thúc #17 ngày 16/12 trước khi vào #16 ngày 19/12. Hai phần mở rộng #13 và #18 chỉ chạy từ 21 đến 23/12 nếu các chức năng chính đã ổn định. Việc hỗ trợ chưa thay đổi người chịu trách nhiệm chính.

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

Đã tải lại [GitHub Project](https://github.com/users/ZaneC2122/projects/2/views/1) và đối chiếu đủ 22 cặp Start Date và Target Date với [ma trận WBS](../02-github-projects/02_bang_anh_xa_wbs_issues.md). Tổng Estimate là 301,08 giờ, dự phòng quản lý riêng. Các mốc chỉ biểu thị kế hoạch. Công việc đã qua hạn cần xác nhận đầu ra thực tế trước khi đóng Issue.

### Nhận xét về khả năng đạt mục tiêu

Mục tiêu là bàn giao Web MVP có dữ liệu nghề truy xuất được nguồn, chức năng tư vấn và bộ kiểm thử trước khi kết thúc ngày 27/12. Kế hoạch đủ về tổng giờ **nếu** nhóm xác nhận được quỹ giờ và kỹ năng hỗ trợ. Dữ liệu phải qua đối chiếu mẫu, máy thử phải chạy được chỉ mục và hạn mức API phải đủ cho đánh giá thật. Chưa có căn cứ để cam kết ngày giao thực tế.

Nếu chỉ có 21 giờ rảnh/người/tuần, quỹ còn 315 giờ. PM có thể trình nhóm hoãn #13 và #18, giảm 29,50 giờ cơ sở. Khi đó còn 271,58 giờ cơ sở và 312,32 giờ gồm dự phòng, dư 2,68 giờ toàn kỳ. Cần cân bằng lại từng tuần và phê duyệt trước khi đổi phạm vi. Phương án này chưa áp dụng lên Project.

## 7. Quyết nghị cần ghi nhận

1. Đô rà O/M/P cho #10–#12 và #15. Các R rà lại tám gói đổi E ở mục 2.4 của báo cáo PERT và xác nhận phương án hỗ trợ.
2. Cường, Dương, Trâm, Vi và Đô xác nhận số giờ hiệu dụng còn lại sau khi trừ lịch học và thi, cùng phần việc đồng phụ trách.
3. R của từng Issue xác nhận phân chia hỗ trợ; PM cập nhật assignee/plan nếu cần.
4. Dương xác minh nguồn dữ liệu; Đô đo yêu cầu compute/API; PM chốt hạn mức chi phí.
5. Sau các xác nhận trên, thay Available Hours, tính lại Utilization, chốt lịch; đồng bộ Estimate/Start Date/Target Date trên GitHub Project và ma trận.
