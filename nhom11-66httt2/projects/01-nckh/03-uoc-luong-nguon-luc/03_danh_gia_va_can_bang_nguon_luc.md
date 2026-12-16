# Đánh giá và cân bằng nguồn lực

**Nhóm 11 · 66HTTT2 · 16/12/2026**

Theo [báo cáo PERT](02_bang_uoc_luong_pert_wbs.md), 22 gói cần **301,08 giờ công**. Trong kịch bản 75 giờ hiệu dụng/người, Đô phải đảm nhận 87,50 giờ trước điều chỉnh. Chia lại 24,00 giờ cho bốn người giúp giảm tải của Đô xuống 63,50 giờ. Đây là phương án chờ nhóm xác nhận. RACI và người phụ trách trên các Issue vẫn giữ nguyên.

## 1. Cơ sở phân bổ

Dùng đúng Estimate của [GitHub Project của nhóm](https://github.com/users/ZaneC2122/projects/2), làm tròn đến 0,01 giờ cho từng Issue. Với gói có nhiều người, chia theo trọng số rồi phân 0,01 giờ còn dư cho phần lẻ lớn nhất. Khi bằng nhau, ưu tiên theo thứ tự cột Cường, Đô, Dương, Trâm, Vi.

- Chia đều #1, #2, #7, #17 và #18 giữa các R. Chia #14 theo tỷ lệ 10 phần Cường và 12 phần Đô.
- Với #4, mỗi tuần Cường và Vi vừa dự họp vừa chuẩn bị hoặc ghi biên bản. Tỷ lệ giờ của 5 người lần lượt là 2, 1, 1, 1, 2. Ba thành viên được tham vấn chỉ tính giờ dự họp.
- Với #22, Trâm nhận 7 phần (5 giờ slide, 1 giờ biên tập và 1 giờ tập), Vi nhận 10 phần (8 giờ báo cáo, 1 giờ biên tập và 1 giờ tập). Giờ biên tập được chia cho cả hai.
- Các gói khác lấy R duy nhất làm đầu mối trước cân bằng. Tính giờ hỗ trợ trong cùng ngân sách của gói để tránh cộng trùng.

## 2. Nhu cầu so với quỹ giờ

Kịch bản dùng 10 tuần × 10 giờ rảnh/tuần × 0,75 = 75 giờ hiệu dụng mỗi người. Tỷ lệ sử dụng = giờ được giao / quỹ giờ hiệu dụng × 100%. Dưới 60% là còn dư, 60–85% là an toàn, trên 85% đến 100% là cận biên, trên 100% là quá tải. Quỹ giờ thực tế sau lịch học và thi còn chờ [từng thành viên xác nhận](01_co_cau_va_nang_luc_nguon_luc.md).

| Thành viên | Quỹ (h) | Trước (h) | Tải trước | Thay đổi (h) | Sau (h) | Tải sau | Trạng thái trước → sau |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Cường | 75,00 | 47,19 | 62,9% | +13,50 | 60,69 | 80,9% | An toàn → An toàn |
| Đô | 75,00 | 87,50 | 116,7% | -24,00 | 63,50 | 84,7% | Quá tải → An toàn |
| Dương | 75,00 | 52,89 | 70,5% | +4,00 | 56,89 | 75,9% | An toàn → An toàn |
| Trâm | 75,00 | 57,01 | 76,0% | +1,50 | 58,51 | 78,0% | An toàn → An toàn |
| Vi | 75,00 | 56,49 | 75,3% | +5,00 | 61,49 | 82,0% | An toàn → An toàn |
| **Nhóm** | 375,00 | 301,08 | 80,3% | 0,00 | 301,08 | 80,3% | Cùng tổng E |

Chênh lệch tính từ tỷ lệ chưa làm tròn giữa người cao nhất và thấp nhất giảm từ **53,7 xuống 8,8 điểm phần trăm**. Dự phòng 45,16 giờ thuộc quỹ chung. Nếu sử dụng hết, tổng nhu cầu là 346,25 giờ, còn 28,75 giờ trong kịch bản. Một người bận đột xuất vẫn có thể khiến gói trên đường găng trễ.

## 3. Giờ hỗ trợ đề xuất và đối chiếu theo Issue

| Issue | Phần hỗ trợ đề xuất | Chuyển từ Đô sang | Lý do / điều kiện |
| --- | --- | --- | --- |
| #10 | 5,00 giờ thiết lập/index và kiểm tra kiến trúc cùng R | Cường | Cường đang là A/R kiến trúc #7 và được giao system integration |
| #11 | 4,00 giờ kiểm tra dữ liệu truy vấn và 1,50 giờ kiểm thử kết quả | Dương 4,00 và Vi 1,50 | Dương tư vấn truy vấn dữ liệu, Vi rà logic nghiệp vụ |
| #12 | 2,00 giờ rà Citation/Disclaimer và bộ câu hỏi | Vi | Vai trò BA/QA/Documentation |
| #15 | 3,00 giờ rà cấu hình bảo mật và 1,50 giờ viết/chạy test 400/429 | Cường 3,00 và Vi 1,50 | Cường phụ trách tích hợp, Vi phụ trách kiểm thử |
| #14 | 4,00 giờ API contract/integration pair | Cường | Hai người đã là R trên Issue #14 |
| #7 | 1,50 giờ hoàn thiện kiến trúc và kiểm tra API contract | Cường | Hai người đã là R trên Issue #7 |
| #18 | 1,50 giờ phối hợp giao diện/API | Trâm | Trâm là R giao diện trong RACI |

### 3.1. Tải sau phân bổ, tính bằng giờ công

Mỗi dòng cộng ngang bằng E trên GitHub Project. Dấu gạch ngang tương ứng với 0 giờ.

| WBS | Issue | Estimate (h) | Cường | Đô | Dương | Trâm | Vi | Tổng giao (h) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `0.1.1` | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | 12,33 | 6,17 | — | — | — | 6,16 | 12,33 |
| `0.1.2` | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | 6,33 | — | 2,11 | 2,11 | 2,11 | — | 6,33 |
| `0.1.3` | [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | 6,33 | 6,33 | — | — | — | — | 6,33 |
| `0.1.4` | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 18,83 | 5,38 | 2,69 | 2,69 | 2,69 | 5,38 | 18,83 |
| `0.2.1` | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | 10,33 | — | — | — | — | 10,33 | 10,33 |
| `0.2.2` | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | 12,67 | — | — | — | 12,67 | — | 12,67 |
| `0.2.3` | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | 16,67 | 9,84 | 6,83 | — | — | — | 16,67 |
| `0.2.4` | [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | 10,42 | — | — | 10,42 | — | — | 10,42 |
| `0.3.1` | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | 16,83 | — | — | 16,83 | — | — | 16,83 |
| `0.3.2` | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | 14,67 | 5,00 | 9,67 | — | — | — | 14,67 |
| `0.3.3` | [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | 15,83 | — | 10,33 | 4,00 | — | 1,50 | 15,83 |
| `0.3.4` | [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | 11,50 | — | 9,50 | — | — | 2,00 | 11,50 |
| `0.3.5` | [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | 10,50 | — | — | 10,50 | — | — | 10,50 |
| `0.4.1` | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | 22,67 | 14,30 | 8,37 | — | — | — | 22,67 |
| `0.4.2` | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | 10,50 | 3,00 | 6,00 | — | — | 1,50 | 10,50 |
| `0.4.3` | [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | 12,50 | — | — | — | 12,50 | — | 12,50 |
| `0.4.4` | [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | 20,67 | — | — | 10,34 | 10,33 | — | 20,67 |
| `0.4.5` | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | 19,00 | — | 8,00 | — | 11,00 | — | 19,00 |
| `0.5.1` | [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | 10,33 | — | — | — | — | 10,33 | 10,33 |
| `0.5.2` | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | 14,00 | — | — | — | — | 14,00 | 14,00 |
| `0.5.3` | [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | 10,67 | 10,67 | — | — | — | — | 10,67 |
| `0.5.4` | [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | 17,50 | — | — | — | 7,21 | 10,29 | 17,50 |
| **Tổng** | 22 | 301,08 | 60,69 | 63,50 | 56,89 | 58,51 | 61,49 | 301,08 |

### 3.2. Tải theo Milestone sau phân bổ

Tổng theo hàng dùng số đã nhập lên Project. Báo cáo PERT cộng trước khi làm tròn, nên ở một số giai đoạn có thể lệch 0,01 giờ. Các giai đoạn chồng lấn và #4 trải dài nhiều tuần. Không cộng lặp quỹ giờ của cùng một tuần cho hai giai đoạn.

| Milestone | Cường | Đô | Dương | Trâm | Vi | Tổng giao (h) | E gốc làm tròn (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GĐ1 | 17,88 | 4,80 | 4,80 | 4,80 | 11,54 | 43,82 | 43,83 |
| GĐ2 | 9,84 | 6,83 | 10,42 | 12,67 | 10,33 | 50,09 | 50,08 |
| GĐ3 | 5,00 | 29,50 | 31,33 | 0,00 | 3,50 | 69,33 | 69,33 |
| GĐ4 | 17,30 | 22,37 | 10,34 | 33,83 | 1,50 | 85,34 | 85,33 |
| GĐ5 | 10,67 | 0,00 | 0,00 | 7,21 | 34,62 | 52,50 | 52,50 |
| **Nhóm** | 60,69 | 63,50 | 56,89 | 58,51 | 61,49 | 301,08 | 301,08 |

**Rủi ro theo tuần.** Dương cần 16,83 giờ cho #9 trong tuần 04–10/01, vượt 9,33 giờ so với mức 7,50 giờ/tuần, chưa tính họp. Trâm dự kiến 12,50 giờ cho #16 trong 6 ngày, trùng lịch #17. Cần dời phần chuẩn bị, chia việc hoặc kéo dài mốc sau khi nhóm xác nhận lịch. Chênh lệch tải toàn kỳ nhỏ vẫn có thể đi kèm quá tải theo tuần.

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

Ngày 16/12/2026 đã cập nhật 8 Estimate thay đổi và kiểm tra lại 22/22 dòng trên [GitHub Project của nhóm](https://github.com/users/ZaneC2122/projects/2) với [ma trận WBS và Issue](../02-github-projects/02_bang_anh_xa_wbs_issues.md) và mục 3.1. Không đưa dự phòng vào thẻ. Ngày bắt đầu và kết thúc vẫn thuộc kế hoạch Task 02. #10–#12 và #15 thiếu ngày. #1, #3 có hạn 13/12/2026 đã qua. #4 dự kiến họp 10 tuần nhưng mốc hiện tại chỉ bao phủ 8 tuần. Cần rà các mốc này cùng lịch phụ thuộc trước khi xác nhận C13.

## 7. Quyết nghị cần ghi nhận

1. Đô rà O/M/P cho #10–#12 và #15. Các R rà lại tám gói đổi E ở mục 2.4 của báo cáo PERT và xác nhận phương án hỗ trợ.
2. Cường, Dương, Trâm, Vi và Đô xác nhận số giờ hiệu dụng còn lại sau khi trừ lịch học và thi, cùng phần việc đồng phụ trách.
3. R của từng Issue xác nhận phân chia hỗ trợ; PM cập nhật assignee/plan nếu cần.
4. Dương xác minh nguồn dữ liệu; Đô đo yêu cầu compute/API; PM chốt hạn mức chi phí.
5. Sau các xác nhận trên, thay Available Hours, tính lại Utilization, chốt lịch; đồng bộ Estimate/Start Date/Target Date trên GitHub Project và ma trận.
