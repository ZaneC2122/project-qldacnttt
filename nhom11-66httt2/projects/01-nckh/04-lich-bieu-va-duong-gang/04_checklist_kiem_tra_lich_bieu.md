# 04. Checklist kiểm tra lịch biểu và đường găng (S01–S15)

**Nhóm:** nhom11-66httt2 · **Người rà soát:** Lê Yến Vi (@Vi1004), BA/QA · **Ngày:** 29/12/2026

Căn cứ Bài thực hành 04 (TH4), Task 03, bảng WBS–Issue và Project live. [x] khi đủ minh chứng; [ ] khi chưa đạt hoặc chưa kiểm chứng đầy đủ.

## 1. Checklist nghiệm thu

- [ ] **S01.** 100% gói WBS cấp 3 In-Scope có trong bảng quy đổi Effort → Duration và bảng CPM, không chứa Out-of-Scope. **Minh chứng:** bảng 01 đủ 22 dòng; CPM 21 dòng mạng sản phẩm và LOE #4 tách riêng. Cần hợp nhất và quy đổi thời lượng; loại CR #23.
- [ ] **S02.** Quy đổi E từ Task 03 sang Duration bằng quỹ giờ khả dụng thực tế, không chia 8h/ngày. **Minh chứng:** bảng 01 hiện dùng Target − Start + 1; cần tính D=ceil(E/(giờ khả dụng/tuần) × 7), quy đổi theo phân công R và lịch thực tế.
- [ ] **S03.** Tính ảnh hưởng lịch thi/tuần bận. **Minh chứng:** Task 03 còn chờ xác nhận giờ rảnh từng tuần, chưa có capacity thực tế.
- [ ] **S04.** Các quan hệ FS/SS/FF/SF, Lead/Lag có giải trình kỹ thuật; mạng DAG không vòng lặp/nút mồ côi. **Minh chứng:** bảng 01 có 22 gói, các tiền nhiệm có mã nhỏ hơn kế nhiệm; cần rà giải trình từng cạnh và lag.
- [ ] **S05.** Duyệt xuôi ES, EF đúng 100% gói. **Minh chứng:** CPM kỹ thuật 21 dòng đúng theo bảng hiện tại; cần bảng đủ 22 gói sau cập nhật Duration.
- [ ] **S06.** Duyệt ngược LS, LF đúng 100% gói. **Minh chứng:** 21 dòng tính theo T=79; cần đối chiếu toàn mạng T=84 sau cập nhật Duration.
- [ ] **S07.** Total Float, Free Float đúng, FF ≤ TF ở mọi gói. **Minh chứng:** 21 dòng hiện tại thỏa điều kiện, #15 TF=FF=2; cần đủ 22 gói.
- [x] **S08.** Đường găng liên tục TF=0 và tô nổi bật trên Mermaid PDM. **Minh chứng:** file 02 sơ đồ AON có mạng 22 gói và sơ đồ riêng 13 gói găng kỹ thuật, CPM T=79 ngày.
- [ ] **S09.** Tính D_CP, σ_CP=√Σσ²_D, xác suất đúng hạn qua Z-score. **Minh chứng:** D_CP=79 ngày, E đường găng=362h, σ effort=7,11h; cần quy đổi σ từng gói sang ngày và tính Z, xác suất.
- [ ] **S10.** Gantt Mermaid khớp 100% ngày bắt đầu, thời lượng và crit. **Minh chứng:** Gantt trong file 02; cần chuyển file 03 và kiểm lại khi Duration được duyệt.
- [ ] **S11.** Fast Tracking và Crashing trên đường găng; phân tích rework, utilization, đường găng mới. **Minh chứng:** thiếu hai kịch bản nén cho trễ 7 ngày, chi phí/ngày, kiểm tra #15 cận găng.
- [ ] **S12.** Schedule Baseline trong khung học phần, khớp milestone. **Minh chứng:** 30/11/2026–21/02/2027 đúng khung; 22/22 ngày Project khớp bảng hiện tại; cần bảng baseline chính thức, due date milestone và giải trình 5 ngày đệm.
- [ ] **S13.** 100% Issue khớp Start/Target, gắn critical-path và có images/roadmap_baseline.png. **Minh chứng:** 22/22 ngày đã khớp; chưa có nhãn critical-path và ảnh baseline.
- [ ] **S14.** 100% thành viên tự tham gia và có commit [task04] cá nhân. **Minh chứng:** Cường có 87800ba; Vi bổ sung checklist bằng commit [task04]; cần kiểm tra Đô, Dương, Trâm.
- [ ] **S15.** Không commit main, không sửa tệp gốc, không đẩy tệp rác. **Minh chứng:** lần sửa của Vi đúng nhánh và thư mục nhóm, PDF ghi main sạch; PM cần rà toàn bộ diff cuối kỳ.

## 2. Rà CPM và cấu trúc

Bảng 01 đủ #1–#22, tổng E=600h. Mạng sản phẩm 21 nút có đường găng #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22, T=79 ngày/362h; #15 TF=2 (cận găng). LOE #4 có D=78, ES=max(EF #2=6, EF #3=5)=6, EF=84, LS=6, LF=84, TF=FF=0 trên toàn mạng. Nhánh #1→#2→#4 dài 84 ngày, #3→#4 dài 83 ngày; 5 ngày đệm giữa lịch 84 và CPM sản phẩm 79 ngày. Không trộn Float của hai mạng; tái kiểm khi Duration thay đổi.

| Hạng mục | Hiện trạng | Yêu cầu TH4 |
|---|---|---|
| Thư mục | 04-lap-lich-cpm/ | 04-lich-bieu-va-duong-gang/ (PM chuyển các tệp cũ; checklist nằm tại thư mục đích) |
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
