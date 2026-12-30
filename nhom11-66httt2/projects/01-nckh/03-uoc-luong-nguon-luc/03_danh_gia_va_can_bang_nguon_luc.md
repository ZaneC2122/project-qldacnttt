# Đánh giá và cân bằng nguồn lực

**Nhóm 11 · 66HTTT2 · 23/12/2026**

**30/11/2026 – 21/02/2027 · 12 tuần.** Nhóm phân bổ 600 giờ cơ sở cho 22 gói. Bình quân mỗi người làm 10 giờ/tuần, tương đương 86 phút/ngày nếu tính cả cuối tuần. Ngày cao nhất cần 2,73 giờ cho một người. Ngày và giờ trên Issue là kế hoạch, kể cả với thẻ Done.

**Dự toán 34.500.000 đồng** gồm 600 giờ × 50.000 đồng và 90 giờ dự phòng (15%). Giả định mỗi người rảnh trung bình 16 giờ/tuần, hệ số tập trung 0,75. Nhóm có 720 giờ hiệu dụng, dư 30 giờ sau dự phòng. Từng người cần xác nhận lịch thực tế.

[Lịch 84 ngày và ngân sách từng gói](05_lich_va_ngan_sach_12_tuan.md)

## 1. Cơ sở phân bổ

Các vai trò RACI giữ nguyên. Người hỗ trợ nhận một phần giờ từ người phụ trách trong cùng Issue. Mỗi tuần Cường và Vi dành 1 giờ cho #4, ba thành viên còn lại mỗi người 30 phút. Bảng 3.1 ghi cả giờ hỗ trợ và họp. Chi phí theo giờ trong [kế hoạch 12 tuần](05_lich_va_ngan_sach_12_tuan.md).

## 2. Nhu cầu so với quỹ giờ

Quỹ hiệu dụng giả định là 12 tuần × 16 giờ × 0,75 = 144 giờ/người. Tải = giờ cơ sở được giao / 144. Trên 85% là cận biên, trên 100% là quá tải. Quỹ dự phòng quản lý chung.

| Thành viên | Quỹ (h) | Trước (h) | Tải trước | Thay đổi (h) | Sau cả hai bước (h) | Tải sau | Kết quả |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Cường | 144 | 112 | 77,8% | 12 | 124 | 86,1% | Cận biên |
| Đô | 144 | 167 | 116,0% | -40 | 127 | 88,2% | Cận biên |
| Dương | 144 | 104 | 72,2% | 14 | 118 | 81,9% | An toàn |
| Trâm | 144 | 119 | 82,6% | 0 | 119 | 82,6% | An toàn |
| Vi | 144 | 98 | 68,1% | 14 | 112 | 77,8% | An toàn |
| Nhóm | 720 | 600 | 83,3% | 0 | 600 | 83,3% | Chờ xác nhận |

Đô giảm từ 167 xuống 127 giờ. Nhóm giữ nguyên tổng giờ từng Issue và vai trò RACI.

## 3. Hai bước cân bằng theo Issue

**Bước 1.** Dương hỗ trợ Đô 4 giờ đối chiếu trường dữ liệu #14 và 4 giờ kiểm tra chỉ mục #10. Vi nhận 4 giờ rà gợi ý #11. Đô còn 155 giờ.

**Bước 2.** Cường nhận 6 giờ thiết lập #10 và 6 giờ tích hợp #14. Dương nhận 6 giờ kiểm tra truy vấn #11. Vi nhận 6 giờ đối chiếu nguồn #12 và 4 giờ thử giới hạn API #15. Đô còn 127 giờ. Các phần hỗ trợ cần từng người xác nhận.

### Tải từng tuần trước và sau bước 2

Đơn vị giờ công trước → sau bước 2. Công việc chia theo tỷ trọng tuần trong lịch 84 ngày. Trong mỗi tuần, xếp họp Chủ nhật trước, sau đó phân các gói theo mã Issue vào ngày ít tải nhất trong khoảng cho phép.

| Tuần | Cường | Đô | Dương | Trâm | Vi | Tổng sau | Dư trên 60 giờ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 13,29 → 13,29 | 11,50 → 11,50 | 11,07 → 11,07 | 6,07 → 6,07 | 10,43 → 10,43 | 52,36 | 7,64 |
| 2 | 8,36 → 8,36 | 6,15 → 6,15 | 6,75 → 6,75 | 11,62 → 11,62 | 11,11 → 11,11 | 43,99 | 16,01 |
| 3 | 10,35 → 10,35 | 9,45 → 9,45 | 9,88 → 9,88 | 14,01 → 14,01 | 7,66 → 7,66 | 51,35 | 8,65 |
| 4 | 10,00 → 10,00 | 7,10 → 7,10 | 16,70 → 16,70 | 9,70 → 9,70 | 11,20 → 11,20 | 54,70 | 5,30 |
| 5 | 5,00 → 11,00 | 21,70 → 15,70 | 11,10 → 11,10 | 8,50 → 8,50 | 6,40 → 6,40 | 52,70 | 7,30 |
| 6 | 8,45 → 8,45 | 22,39 → 14,21 | 10,30 → 16,30 | 6,43 → 6,43 | 10,33 → 12,51 | 57,90 | 2,10 |
| 7 | 8,77 → 11,90 | 20,64 → 13,69 | 10,83 → 10,83 | 10,26 → 10,26 | 5,96 → 9,78 | 56,46 | 3,54 |
| 8 | 10,41 → 13,28 | 17,70 → 12,83 | 6,60 → 6,60 | 10,31 → 10,31 | 5,74 → 7,74 | 50,76 | 9,24 |
| 9 | 8,37 → 8,37 | 10,87 → 8,87 | 11,27 → 11,27 | 12,60 → 12,60 | 4,17 → 6,17 | 47,28 | 12,72 |
| 10 | 6,89 → 6,89 | 10,13 → 10,13 | 5,34 → 5,34 | 8,18 → 8,18 | 6,95 → 6,95 | 37,49 | 22,51 |
| 11 | 13,11 → 13,11 | 13,27 → 13,27 | 6,86 → 6,86 | 10,02 → 10,02 | 8,25 → 8,25 | 51,51 | 8,49 |
| 12 | 9,00 → 9,00 | 4,10 → 4,10 | 5,30 → 5,30 | 11,30 → 11,30 | 13,80 → 13,80 | 43,50 | 16,50 |

Tuần 6 cần 57,90 giờ, còn 2,10 giờ. Quỹ 12 giờ/người/tuần là trung bình. Dương cần 16,70 giờ ở tuần 4. Nếu thiếu giờ, cần điều chuyển phần kiểm tra nguồn trước #10. Kiểm tra riêng lịch nghỉ tháng 2 trước khi chốt demo.

### 3.1. Tải sau phân bổ, tính bằng giờ công

Mỗi dòng cộng ngang bằng Estimate trên GitHub Project.

| WBS | Issue | Estimate (h) | Cường | Đô | Dương | Trâm | Vi | Tổng giao (h) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `0.1.1` | [#1](https://github.com/ZaneC2122/project-qldacnttt/issues/1) | 20 | 8 | 0 | 4 | 0 | 8 | 20 |
| `0.1.2` | [#2](https://github.com/ZaneC2122/project-qldacnttt/issues/2) | 14 | 0 | 5 | 4 | 5 | 0 | 14 |
| `0.1.3` | [#3](https://github.com/ZaneC2122/project-qldacnttt/issues/3) | 12 | 4 | 6 | 2 | 0 | 0 | 12 |
| `0.1.4` | [#4](https://github.com/ZaneC2122/project-qldacnttt/issues/4) | 42 | 12 | 6 | 6 | 6 | 12 | 42 |
| `0.2.1` | [#5](https://github.com/ZaneC2122/project-qldacnttt/issues/5) | 20 | 2 | 0 | 4 | 4 | 10 | 20 |
| `0.2.2` | [#6](https://github.com/ZaneC2122/project-qldacnttt/issues/6) | 24 | 0 | 0 | 0 | 20 | 4 | 24 |
| `0.2.3` | [#7](https://github.com/ZaneC2122/project-qldacnttt/issues/7) | 30 | 12 | 12 | 6 | 0 | 0 | 30 |
| `0.2.4` | [#8](https://github.com/ZaneC2122/project-qldacnttt/issues/8) | 20 | 6 | 4 | 10 | 0 | 0 | 20 |
| `0.3.1` | [#9](https://github.com/ZaneC2122/project-qldacnttt/issues/9) | 34 | 6 | 4 | 10 | 8 | 6 | 34 |
| `0.3.2` | [#10](https://github.com/ZaneC2122/project-qldacnttt/issues/10) | 30 | 10 | 14 | 4 | 2 | 0 | 30 |
| `0.3.3` | [#11](https://github.com/ZaneC2122/project-qldacnttt/issues/11) | 32 | 6 | 10 | 10 | 0 | 6 | 32 |
| `0.3.4` | [#12](https://github.com/ZaneC2122/project-qldacnttt/issues/12) | 22 | 4 | 8 | 0 | 2 | 8 | 22 |
| `0.3.5` | [#13](https://github.com/ZaneC2122/project-qldacnttt/issues/13) | 22 | 4 | 4 | 12 | 2 | 0 | 22 |
| `0.4.1` | [#14](https://github.com/ZaneC2122/project-qldacnttt/issues/14) | 44 | 16 | 14 | 6 | 4 | 4 | 44 |
| `0.4.2` | [#15](https://github.com/ZaneC2122/project-qldacnttt/issues/15) | 22 | 6 | 8 | 0 | 0 | 8 | 22 |
| `0.4.3` | [#16](https://github.com/ZaneC2122/project-qldacnttt/issues/16) | 26 | 2 | 2 | 2 | 18 | 2 | 26 |
| `0.4.4` | [#17](https://github.com/ZaneC2122/project-qldacnttt/issues/17) | 40 | 0 | 2 | 18 | 16 | 4 | 40 |
| `0.4.5` | [#18](https://github.com/ZaneC2122/project-qldacnttt/issues/18) | 38 | 4 | 14 | 6 | 12 | 2 | 38 |
| `0.5.1` | [#19](https://github.com/ZaneC2122/project-qldacnttt/issues/19) | 24 | 0 | 2 | 4 | 4 | 14 | 24 |
| `0.5.2` | [#20](https://github.com/ZaneC2122/project-qldacnttt/issues/20) | 32 | 8 | 6 | 4 | 4 | 10 | 32 |
| `0.5.3` | [#21](https://github.com/ZaneC2122/project-qldacnttt/issues/21) | 20 | 10 | 4 | 2 | 2 | 2 | 20 |
| `0.5.4` | [#22](https://github.com/ZaneC2122/project-qldacnttt/issues/22) | 32 | 4 | 2 | 4 | 10 | 12 | 32 |
| Tổng | 22 | 600 | 124 | 127 | 118 | 119 | 112 | 600 |

### 3.2. Tải theo Milestone sau phân bổ

#4 trải dài cả 12 tuần. Mỗi giờ chỉ tính một lần theo nhóm của Issue.

| Milestone | Cường | Đô | Dương | Trâm | Vi | Tổng giao (h) | E gốc làm tròn (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GĐ1 | 24 | 17 | 16 | 11 | 20 | 88 | 88 |
| GĐ2 | 20 | 16 | 20 | 24 | 14 | 94 | 94 |
| GĐ3 | 30 | 40 | 36 | 14 | 20 | 140 | 140 |
| GĐ4 | 28 | 40 | 32 | 50 | 20 | 170 | 170 |
| GĐ5 | 22 | 14 | 14 | 20 | 38 | 108 | 108 |
| Nhóm | 124 | 127 | 118 | 119 | 112 | 600 | 600 |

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

- **Dữ liệu.** 20 nghề × 0,5 giờ chiếm 10 trong khoảng 33,17 giờ ở kịch bản M của #9. Dương cần kiểm tra thời gian thực trên 5 mẫu trước khi mở rộng, lưu nguồn và điều kiện sử dụng cho từng bản ghi.
- **Thiết bị.** Đô chạy thử chỉ mục với mẫu, ghi RAM tối đa và thời gian phản hồi. Chuyển sang lô nhỏ nếu vượt dung lượng. Nhóm chưa có số đo để xác nhận máy đáp ứng.
- **Ngân sách.** Mục 6 của [báo cáo PERT](02_bang_uoc_luong_pert_wbs.md) tính riêng nhân công và nhu cầu 100 lượt gọi. Cần so sánh hạn mức thật trước khi duyệt. Khi thiếu hạn mức, dùng phản hồi mẫu để phát triển giao diện và ưu tiên lượt thật cho bộ đánh giá.

## 6. Đồng bộ với Project

Đã tải lại [Project](https://github.com/users/ZaneC2122/projects/2/views/1) và kiểm tra đủ 22 cặp Start Date/Target Date, 22 Estimate tổng 600 giờ và [5 hạn Milestone](https://github.com/ZaneC2122/project-qldacnttt/milestones). Không cộng dự phòng vào thẻ. Trạng thái được ghi riêng, không suy ra từ hạn.

### Nhận xét về khả năng đạt mục tiêu

Mục tiêu là bàn giao Web MVP có dữ liệu nghề truy xuất được nguồn, chức năng tư vấn và bộ kiểm thử trước khi kết thúc ngày 21/02/2027. Kế hoạch đủ về tổng giờ **nếu** nhóm xác nhận được quỹ giờ và kỹ năng hỗ trợ. Dữ liệu phải qua đối chiếu mẫu, máy thử phải chạy được chỉ mục và hạn mức API phải đủ cho đánh giá thật. Chưa có căn cứ để cam kết ngày giao thực tế.

Với hệ số 0,70, quỹ 672 giờ thiếu 18 giờ nếu dùng hết dự phòng. Hoãn #13 và #18 sau khi được duyệt sẽ giảm 60 giờ cơ sở, còn 621 giờ gồm dự phòng. Kế hoạch hiện vẫn bao gồm cả hai gói.

## 7. Quyết nghị cần ghi nhận

1. Các R xác nhận định mức và phần rà soát bổ sung ở mục 2.1–2.4 của báo cáo PERT.
2. Cường, Dương, Trâm, Vi và Đô xác nhận số giờ hiệu dụng còn lại sau khi trừ lịch học và thi, cùng phần việc đồng phụ trách.
3. R của từng Issue xác nhận phân chia hỗ trợ; PM cập nhật assignee/plan nếu cần.
4. Dương xác minh nguồn dữ liệu; Đô đo yêu cầu compute/API; PM chốt hạn mức chi phí.
5. Sau các xác nhận trên, thay Available Hours, tính lại Utilization, chốt lịch; đồng bộ Estimate/Start Date/Target Date trên GitHub Project và ma trận.


## 8. Kiểm tra độ nhạy quỹ giờ Trâm — 30/12/2026

Giữ nguyên bảng phân bổ 600h. Dữ liệu được cung cấp: 14h/tuần thông thường; hai mức tuần bận 10h và 11h, chưa gắn tuần. Mô hình kịch bản 10 tuần 14h + hai tuần bận (không coi là lịch đã kiểm chứng). Quỹ hiệu dụng Trâm = (140 + 10 + 11) × 0,75 = **120,75h**, tải 119/120,75 = **98,55%**, dư **1,75h**. Nếu các thành viên còn lại giữ giả định 144h/người thì nhóm có **696,75h**, dư **6,75h** sau 600h cơ sở và 90h dự phòng, thay vì 30h cũ. Không kết luận nhóm đủ giờ thực tế khi 4 người chưa xác nhận.

| Tuần | Nhu cầu Trâm (h) | Dư nếu 14h rảnh → 10,5h hiệu dụng | Dư nếu 10h rảnh → 7,5h | Dư nếu 11h rảnh → 8,25h |
|---:|---:|---:|---:|---:|
| 1 | 6,07 | 4,43 | 1,43 | 2,18 |
| 2 | 11,62 | -1,12 | -4,12 | -3,37 |
| 3 | 14,01 | -3,51 | -6,51 | -5,76 |
| 4 | 9,70 | 0,80 | -2,20 | -1,45 |
| 5 | 8,50 | 2,00 | -1,00 | -0,25 |
| 6 | 6,43 | 4,07 | 1,07 | 1,82 |
| 7 | 10,26 | 0,24 | -2,76 | -2,01 |
| 8 | 10,31 | 0,19 | -2,81 | -2,06 |
| 9 | 12,60 | -2,10 | -5,10 | -4,35 |
| 10 | 8,18 | 2,32 | -0,68 | 0,07 |
| 11 | 10,02 | 0,48 | -2,52 | -1,77 |
| 12 | 11,30 | -0,80 | -3,80 | -3,05 |

Ngay trong tuần thường, tuần 2/3/9/12 vượt lần lượt 1,12/3,51/2,10/0,80 giờ. Tuần bận chưa xác định nên dùng cột độ nhạy để quyết định; không sửa Start/Target Date khi chưa biết tuần cụ thể. Cần PM chuyển phần review #6 sang Vi (nếu Vi xác nhận giờ trống), phối hợp Dương phần tích hợp Dashboard #17; chuẩn bị dàn ý slide #22 từ dữ liệu đã duyệt nhưng giữ bước kiểm thử/demo theo #20/#21. Không bỏ gói Should have khi chưa duyệt CR. Chỉ điều chuyển giờ thực hiện trong cùng Issue, giữ E toàn gói; kiểm tra utilization tuần của người nhận, không mặc định còn năng lực.

**SPOF UI:** Trâm là R duy nhất #6/#16. Đề xuất Vi backup review luồng/QA (2h chuyển giao theo phần hỗ trợ hiện có), Cường hỗ trợ API contract và Dương backup biểu đồ (2h pair trên #17) nếu xác nhận kỹ năng và giờ; chưa tính thành cam kết thực tế. C11 chưa đạt do Skill Matrix chưa xác nhận đủ.
