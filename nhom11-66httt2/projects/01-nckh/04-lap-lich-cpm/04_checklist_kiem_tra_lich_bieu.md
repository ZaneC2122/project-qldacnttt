# 04. Checklist kiểm tra lịch biểu và đường găng (S01–S15)

**Nhóm:** nhom11-66httt2 · **Người rà soát:** Lê Yến Vi (@Vi1004), BA/QA · **Ngày:** 29/12/2026

Căn cứ Bài thực hành 04 (TH4), Task 03, bảng WBS–Issue và Project live. [x] khi đủ minh chứng; [ ] khi chưa đạt hoặc chưa kiểm chứng đầy đủ.

## 1. Checklist nghiệm thu

- [ ] **S01.** 100% gói WBS cấp 3 In-Scope có trong bảng quy đổi Effort → Duration và bảng CPM, không chứa Out-of-Scope. **Minh chứng:** bảng 01 và bảng QA kiểm tra lại tại mục 4 đủ 22/22 Issue In-Scope, loại CR #23. CPM chính thức vẫn tách 21 dòng sản phẩm và LOE #4; chờ PM hợp nhất và duyệt quy đổi Duration.
- [ ] **S02.** Quy đổi E từ Task 03 sang Duration bằng quỹ giờ khả dụng thực tế, không chia 8h/ngày. **Minh chứng:** bảng 01 hiện dùng Target − Start + 1; cần tính D=ceil(E/(giờ khả dụng/tuần) × 7), quy đổi theo phân công R và lịch thực tế.
- [ ] **S03.** Tính ảnh hưởng lịch thi/tuần bận. **Minh chứng:** Task 03 còn chờ xác nhận giờ rảnh từng tuần, chưa có capacity thực tế.
- [ ] **S04.** Các quan hệ FS/SS/FF/SF, Lead/Lag có giải trình kỹ thuật; mạng DAG không vòng lặp/nút mồ côi. **Minh chứng:** bảng 01 có 22 gói, các tiền nhiệm có mã nhỏ hơn kế nhiệm; cần rà giải trình từng cạnh và lag.
- [ ] **S05.** Duyệt xuôi ES, EF đúng 100% gói. **Minh chứng:** Vi đã kiểm tra duyệt xuôi ES/EF cho 22/22 nút tại mục 4, EF kết thúc = 84 ngày. Kết quả QA khớp mạng hiện tại; chờ PM đưa vào bảng chính thức sau khi duyệt Duration.
- [ ] **S06.** Duyệt ngược LS, LF đúng 100% gói. **Minh chứng:** Vi đã kiểm tra duyệt ngược LS/LF cho đủ 22/22 nút tại mục 4 với T=84 ngày; mạng sản phẩm T=79 tính riêng. Chờ PM hợp nhất bảng chính thức.
- [ ] **S07.** Total Float, Free Float đúng, FF ≤ TF ở mọi gói. **Minh chứng:** Bảng QA mục 4 đã kiểm chứng 22/22 nút: 0 ≤ FF ≤ TF, không Float âm; #15 toàn mạng TF=7, FF=2, mạng sản phẩm TF=FF=2. Chờ PM duyệt bảng chính thức.
- [x] **S08.** Đường găng liên tục TF=0 và tô nổi bật trên Mermaid PDM. **Minh chứng:** file 02 sơ đồ AON có mạng 22 gói và sơ đồ riêng 13 gói găng kỹ thuật, CPM T=79 ngày.
- [ ] **S09.** Tính D_CP, σ_CP=√Σσ²_D, xác suất đúng hạn qua Z-score. **Minh chứng:** D_CP=79 ngày, E đường găng=362h, σ effort=7,11h; cần quy đổi σ từng gói sang ngày và tính Z, xác suất.
- [ ] **S10.** Gantt Mermaid khớp 100% ngày bắt đầu, thời lượng và crit. **Minh chứng:** Gantt trong file 02; cần chuyển file 03 và kiểm lại khi Duration được duyệt.
- [ ] **S11.** Fast Tracking và Crashing trên đường găng; phân tích rework, utilization, đường găng mới. **Minh chứng:** thiếu hai kịch bản nén cho trễ 7 ngày, chi phí/ngày, kiểm tra #15 cận găng.
- [ ] **S12.** Schedule Baseline trong khung học phần, khớp milestone. **Minh chứng:** 30/11/2026–21/02/2027 đúng khung; 22/22 ngày Project khớp bảng hiện tại; cần bảng baseline chính thức, due date milestone và giải trình 5 ngày đệm.
- [ ] **S13.** 100% Issue khớp Start/Target, gắn critical-path và có images/roadmap_baseline.png. **Minh chứng:** Đã tải lại Project và đối chiếu 22/22 cặp Start/Target, Estimate 600h; chưa có label critical-path trên gói nào và chưa có ảnh images/roadmap_baseline.png. Chờ PM thực hiện.
- [ ] **S14.** 100% thành viên tự tham gia và có commit [task04] cá nhân. **Minh chứng:** Vi có commit [task04] hợp lệ 3a773b0 và kiểm tra bổ sung 6019fda, chuyển checklist cef0a12; Cường có 87800ba. Phần Vi hoàn thành; chờ xác nhận commit của Đô, Dương, Trâm.
- [ ] **S15.** Không commit main, không sửa tệp gốc, không đẩy tệp rác. **Minh chứng:** lần sửa của Vi đúng nhánh và thư mục nhóm, PDF ghi main sạch; PM cần rà toàn bộ diff cuối kỳ.

## 2. Rà CPM và cấu trúc

Bảng 01 đủ #1–#22, tổng E=600h. Mạng sản phẩm 21 nút có đường găng #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22, T=79 ngày/362h; #15 TF=2 (cận găng). LOE #4 có D=78, ES=max(EF #2=6, EF #3=5)=6, EF=84, LS=6, LF=84, TF=FF=0 trên toàn mạng. Nhánh #1→#2→#4 dài 84 ngày, #3→#4 dài 83 ngày; 5 ngày đệm giữa lịch 84 và CPM sản phẩm 79 ngày. Không trộn Float của hai mạng; tái kiểm khi Duration thay đổi.

| Hạng mục | Hiện trạng | Yêu cầu TH4 |
|---|---|---|
| Thư mục | 04-lap-lich-cpm/ | 04-lich-bieu-va-duong-gang/ (tên chuẩn TH4; chờ PM đổi tên thư mục hiện có, checklist được đặt cùng các tệp 01–03 theo yêu cầu của Vi) |
| File 01 | 01_danh_sach_cong_viec_va_phu_thuoc.md | 01_quan_he_phu_thuoc_va_thoi_luong.md |
| File 02 | 02_so_do_mang_cong_viec.md + 03_tinh_toan_cpm_va_duong_gang.md | 02_mang_cong_viec_va_duong_gang_cpm.md, bảng CPM 22 dòng |
| File 03 | Gantt trong file 02 | 03_bieu_do_gantt_va_toi_uu_tien_do.md, Z-score, nén, baseline |
| File 04 | Checklist này | 04_checklist_kiem_tra_lich_bieu.md |
| Ảnh | Chưa có ảnh baseline | images/roadmap_baseline.png |
| Label | Chưa có critical-path | Tạo màu #B60205, gắn 13 Issue găng nêu trên |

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

Nguồn: [bảng 01 hiện tại](01_danh_sach_cong_viec_va_phu_thuoc.md). D tính theo ngày lịch (không phải E giờ PERT). Quy ước mốc bắt đầu 0, Finish chung nối #4, #13, #18, #22; EF=ES+D, ES=max(EF tiền nhiệm), LF=min(LS kế nhiệm), LS=LF−D, TF=LS−ES, FF=min(ES kế nhiệm)−EF. Các nút cuối dùng mốc Finish=84.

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

**Kết luận:** đủ 22/22 nút kiểm tra, EF lớn nhất 84, không có TF hoặc FF âm. Toàn mạng có đường găng #1 → #2 → #4, với #4 thuộc LOE quản trị; mạng sản phẩm tách LOE có đường găng 13 nút, 79 ngày như mục 2. Float của mạng sản phẩm và toàn mạng khác nhau (ví dụ #19 TF 25 so với TF 30), không dùng lẫn. Các ngày CPM sớm/muộn là kết quả lý thuyết, không ghi đè ngày baseline đã cân bằng nguồn lực trên Project. Bảng này là minh chứng QA của Vi, không thay thế file CPM chính thức 22 dòng do PM hoàn thiện; giữ S tương ứng chờ file đúng tên, Gantt, nhãn và ảnh baseline theo TH4.
