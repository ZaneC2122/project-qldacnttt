# 04. Checklist kiểm tra lịch biểu và đường găng (S01–S15)

**Nhóm:** nhom11-66httt2. Bổ sung rà soát 30/12/2026 trên nền minh chứng BA/QA của Lê Yến Vi (@Vi1004) ngày 29/12/2026. Tích [x] khi tài liệu đủ minh chứng, không đồng nghĩa PM đã nghiệm thu; các thao tác Project live chờ xác nhận.

| Mã | Trạng thái | Minh chứng / điều kiện chốt |
|---|---|---|
| S01 | [x] | File 01 quy đổi đủ 22 nút; file 02 có 22 dòng cả D lịch và D_cap; loại #23 CR. |
| S02 | [ ] | D_pool/D_min theo E và quỹ giờ hiệu dụng đã tính; 4 người chưa xác nhận, Trâm còn thiếu tuần bận cụ thể. |
| S03 | [ ] | Hai tuần bận 10h/11h đã ghi nhận, chưa xác định tuần; cần lịch thực tế của cả nhóm. |
| S04 | [x] | File 01 giải trình từng cạnh FS, +3/+2 lag; lead giả định file 03; DAG và Start/Finish. |
| S05 | [x] | File 02 forward pass 22/22 cả hai mô hình. |
| S06 | [x] | File 02 backward pass 22/22 cả hai mô hình. |
| S07 | [x] | TF/FF xác định đủ 22/22; 0≤FF≤TF; kiểm tra mẫu. |
| S08 | [x] | Mermaid AON toàn mạng, mạng sản phẩm, kịch bản capacity; màu găng và cận găng. |
| S09 | [x] | File 03 σ_D từng gói, σ_CP, Z và điều kiện xấp xỉ; phân biệt lag bắt buộc. |
| S10 | [x] | Gantt Mermaid và bảng 22 Start/Target theo lịch hiện tại, 13 crit. |
| S11 | [x] | Kịch bản trễ 7 ngày, FS−4, crash D=11, chi phí, rework, CP mới, tải nhân sự. |
| S12 | [ ] | Baseline hiện tại 84 ngày và 5 due date milestone khớp; capacity thử 92 ngày, PM chưa duyệt tái cân bằng. |
| S13 | [x] | QA ngày 29/12 đã đối chiếu ngày của 22 gói. Đã bổ sung [ảnh Roadmap](images/roadmap_baseline.png) và kiểm tra trên GitHub đủ 13 nhãn critical-path trùng chuỗi sản phẩm trong tệp 03. |
| S14 | [ ] | Đã xác minh Cường (87800ba), Vi (960ab2d) và Trâm (35bd9f1). Đô và Dương cần tự commit phần rà soát thời lượng và phụ thuộc của các gói mình phụ trách. |
| S15 | [ ] | Bản chỉnh sửa giới hạn thư mục nhóm; PM xác nhận diff toàn nhánh sau khi push, không main, không force push, không file rác. |

## Minh chứng lịch sử QA (29/12/2026; bảo lưu)

## 3. Đối chiếu ngày của BA/QA

| Issue | E(h) | Start | Target | Găng sản phẩm |
|---|---:|---|---|---|
| #1 | 20 | 30/11/2026 | 02/12/2026 | Có |
| #4 | 42 | 06/12/2026 | 21/02/2027 | Không (LOE) |
| #5 | 20 | 06/12/2026 | 10/12/2026 | Có |
| #19 | 24 | 15/12/2026 | 08/01/2027 | Không (TF=25) |
| #20 | 32 | 01/02/2027 | 11/02/2027 | Có |
| #22 | 32 | 17/02/2027 | 21/02/2027 | Có |

Nguồn trực tiếp: https://github.com/users/ZaneC2122/projects/2 ; bảng WBS–Issue, Task 03 và Task 04 trên nhánh nhóm. Không tự đổi ngày, nhãn và Estimate khi chưa duyệt baseline mới. Refs #1, #4, #5, #19, #20, #22.


## 4. Bảng QA kiểm tra lại CPM toàn mạng 22 nút (không thay baseline)

Nguồn: [bảng 01 hiện tại](01_quan_he_phu_thuoc_va_thoi_luong.md). D tính theo ngày lịch (không phải E giờ PERT). Quy ước mốc bắt đầu 0, Finish chung nối #4, #13, #18, #22; EF=ES+D, ES=max(EF tiền nhiệm), LF=min(LS kế nhiệm), LS=LF−D, TF=LS−ES, FF=min(ES kế nhiệm)−EF. Các nút cuối dùng mốc Finish=84.

| Issue | Tiền nhiệm | D | ES | EF | LS | LF | TF | FF |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| #1 | — | 3 | 0 | 3 | 0 | 3 | 0 | 0 |
| #2 | #1 | 3 | 3 | 6 | 3 | 6 | 0 | 0 |
| #3 | — | 5 | 0 | 5 | 1 | 6 | 1 | 1 |
| #4 | #2, #3 | 78 | 6 | 84 | 6 | 84 | 0 | 0 |
| #5 | #1 | 5 | 3 | 8 | 8 | 13 | 5 | 0 |
| #6 | #5 | 10 | 8 | 18 | 35 | 45 | 27 | 7 |
| #7 | #5 | 7 | 8 | 15 | 13 | 20 | 5 | 0 |
| #8 | #7 | 5 | 15 | 20 | 20 | 25 | 5 | 0 |
| #9 | #8 | 5 | 20 | 25 | 25 | 30 | 5 | 0 |
| #10 | #9 | 7 | 25 | 32 | 30 | 37 | 5 | 0 |
| #11 | #9, #10 | 5 | 32 | 37 | 37 | 42 | 5 | 0 |
| #12 | #10, #11 | 4 | 37 | 41 | 42 | 46 | 5 | 0 |
| #13 | #9, #10 | 13 | 32 | 45 | 71 | 84 | 39 | 39 |
| #14 | #7, #11, #12 | 8 | 41 | 49 | 46 | 54 | 5 | 0 |
| #15 | #14 | 7 | 49 | 56 | 56 | 63 | 7 | 2 |
| #16 | #6, #14 | 9 | 49 | 58 | 54 | 63 | 5 | 0 |
| #17 | #6, #9 | 18 | 25 | 43 | 45 | 63 | 20 | 15 |
| #18 | #15, #16, #17 | 11 | 58 | 69 | 73 | 84 | 15 | 15 |
| #19 | #5 | 25 | 8 | 33 | 38 | 63 | 30 | 25 |
| #20 | #15, #16, #17, #19 | 11 | 58 | 69 | 63 | 74 | 5 | 0 |
| #21 | #20 | 5 | 69 | 74 | 74 | 79 | 5 | 0 |
| #22 | #20, #21 | 5 | 74 | 79 | 79 | 84 | 5 | 5 |

**Kết luận:** đủ 22/22 nút kiểm tra, EF lớn nhất 84, không có TF hoặc FF âm. Toàn mạng có đường găng #1 → #2 → #4, với #4 thuộc LOE quản trị; mạng sản phẩm tách LOE có đường găng 13 nút, 79 ngày như mục 2. Float của mạng sản phẩm và toàn mạng khác nhau (ví dụ #19 TF 25 so với TF 30), không dùng lẫn. Các ngày CPM sớm/muộn là kết quả lý thuyết, không ghi đè ngày baseline đã cân bằng nguồn lực trên Project. Bảng này là minh chứng QA lịch sử của Vi; file 02 hiện có bảng chính thức 22 dòng, Gantt ở file 03. Nhãn và ảnh baseline live vẫn cần hoàn thiện.
