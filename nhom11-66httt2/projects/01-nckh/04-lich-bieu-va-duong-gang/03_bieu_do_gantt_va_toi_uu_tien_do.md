# 03. Biểu đồ Gantt và tối ưu tiến độ

## 1. Schedule Baseline hiện tại (chưa tái duyệt theo capacity)

Nguồn ngày: bảng WBS–Issue Task 02, [lịch và ngân sách 12 tuần Task 03](../03-uoc-luong-nguon-luc/05_lich_va_ngan_sach_12_tuan.md), Project roadmap và milestone GitHub tại thời điểm rà 29–30/12/2026. Không cập nhật ngày Project khi chưa có phê duyệt PM. 30/11/2026–21/02/2027 gồm 84 ngày lịch, 600h PERT; 5 ngày chờ trên CP (#1→#5 +3 ngày, #16→#20 +2 ngày) là khoảng lịch thực tế. Gantt dùng ngày kết thúc bao gồm ngày Target, duration tính Target−Start+1.

| Issue | WBS | E(h) | Start | Target | D lịch | Găng sản phẩm |
|---|---|---:|---|---|---:|---|
| #1 | 0.1.1 | 20 | 2026-11-30 | 2026-12-02 | 3 | Có |
| #2 | 0.1.2 | 14 | 2026-12-03 | 2026-12-05 | 3 | Không |
| #3 | 0.1.3 | 12 | 2026-11-30 | 2026-12-04 | 5 | Không |
| #4 | 0.1.4 | 42 | 2026-12-06 | 2027-02-21 | 78 | LOE |
| #5 | 0.2.1 | 20 | 2026-12-06 | 2026-12-10 | 5 | Có |
| #6 | 0.2.2 | 24 | 2026-12-11 | 2026-12-20 | 10 | Không |
| #7 | 0.2.3 | 30 | 2026-12-11 | 2026-12-17 | 7 | Có |
| #8 | 0.2.4 | 20 | 2026-12-18 | 2026-12-22 | 5 | Có |
| #9 | 0.3.1 | 34 | 2026-12-23 | 2026-12-27 | 5 | Có |
| #10 | 0.3.2 | 30 | 2026-12-28 | 2027-01-03 | 7 | Có |
| #11 | 0.3.3 | 32 | 2027-01-04 | 2027-01-08 | 5 | Có |
| #12 | 0.3.4 | 22 | 2027-01-09 | 2027-01-12 | 4 | Có |
| #13 | 0.3.5 | 22 | 2027-01-18 | 2027-01-30 | 13 | Không |
| #14 | 0.4.1 | 44 | 2027-01-13 | 2027-01-20 | 8 | Có |
| #15 | 0.4.2 | 22 | 2027-01-21 | 2027-01-27 | 7 | Không |
| #16 | 0.4.3 | 26 | 2027-01-21 | 2027-01-29 | 9 | Có |
| #17 | 0.4.4 | 40 | 2026-12-28 | 2027-01-14 | 18 | Không |
| #18 | 0.4.5 | 38 | 2027-02-01 | 2027-02-11 | 11 | Không |
| #19 | 0.5.1 | 24 | 2026-12-15 | 2027-01-08 | 25 | Không |
| #20 | 0.5.2 | 32 | 2027-02-01 | 2027-02-11 | 11 | Có |
| #21 | 0.5.3 | 20 | 2027-02-12 | 2027-02-16 | 5 | Có |
| #22 | 0.5.4 | 32 | 2027-02-17 | 2027-02-21 | 5 | Có |

| Milestone GitHub | Hạn due date | Tổng E(h) |
|---|---|---:|
| [GĐ1 - Khởi tạo & Quản lý dự án](https://github.com/ZaneC2122/project-qldacnttt/milestone/1) | 2027-02-21 | 88 |
| [GĐ2 - Phân tích nghiệp vụ & Thiết kế hệ thống](https://github.com/ZaneC2122/project-qldacnttt/milestone/2) | 2026-12-22 | 94 |
| [GĐ3 - Dữ liệu thị trường & Lõi AI Agent](https://github.com/ZaneC2122/project-qldacnttt/milestone/3) | 2027-01-30 | 140 |
| [GĐ4 - Phát triển Ứng dụng Web & Tích hợp](https://github.com/ZaneC2122/project-qldacnttt/milestone/4) | 2027-02-11 | 170 |
| [GĐ5 - Kiểm thử, Đánh giá & Bàn giao](https://github.com/ZaneC2122/project-qldacnttt/milestone/5) | 2027-02-21 | 108 |

```mermaid
gantt
    title Lịch biểu 12 tuần dự án AI Agent Hướng Nghiệp (30/11/2026 – 21/02/2027)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m

    section GĐ1 - Khởi tạo & QT
    #1 Tổng quan & Phạm vi (crit)     :crit, i1, 2026-11-30, 3d
    #3 Kho Git & Quy ước               :i3, 2026-11-30, 5d
    #2 WBS, RACI & CR                  :i2, 2026-12-03, 3d
    #4 Họp tuần & Rủi ro (LOE)         :active, i4, 2026-12-06, 78d

    section GĐ2 - Phân tích & TK
    #5 Khảo sát & US (crit)            :crit, i5, 2026-12-06, 5d
    #7 Kiến trúc hệ thống (crit)       :crit, i7, 2026-12-11, 7d
    #6 UX & Wireframe                  :i6, 2026-12-11, 10d
    #8 ERD & CSDL (crit)               :crit, i8, 2026-12-18, 5d

    section GĐ3 - Dữ liệu & AI
    #9 Dữ liệu 15-20 nghề (crit)       :crit, i9, 2026-12-23, 5d
    #10 Vector Store RAG (crit)        :crit, i10, 2026-12-28, 7d
    #11 Tool & Skill Gap (crit)        :crit, i11, 2027-01-04, 5d
    #12 Prompt & Citation (crit)       :crit, i12, 2027-01-09, 4d
    #13 Đồng bộ dữ liệu (Should)       :i13, 2027-01-18, 13d

    section GĐ4 - Web & Tích hợp
    #17 Dashboard xu hướng             :i17, 2026-12-28, 18d
    #14 Backend API & Chat (crit)      :crit, i14, 2027-01-13, 8d
    #15 Bảo mật & Rate Limit (near)    :active, i15, 2027-01-21, 7d
    #16 Form & Chat UI (crit)          :crit, i16, 2027-01-21, 9d
    #18 Tài khoản & Admin (Should)     :i18, 2027-02-01, 11d

    section GĐ5 - Kiểm thử & BG
    #19 Test Case & Golden Set         :i19, 2026-12-15, 25d
    #20 Kiểm thử & Sửa lỗi (crit)      :crit, i20, 2027-02-01, 11d
    #21 Deploy Demo & HDSD (crit)      :crit, i21, 2027-02-12, 5d
    #22 Báo cáo & Slide (crit)         :crit, i22, 2027-02-17, 5d
```


## 2. Quy đổi độ lệch chuẩn PERT sang ngày và xác suất đúng hạn

Với i trên đường găng sản phẩm, σ_h=(P−O)/6 theo Task 03. Để không trộn đơn vị giờ/ngày, dùng tốc độ effort ngầm định r_i=E_i/D_lịch (h/ngày), σ_D=σ_h/r_i; mô hình capacity dùng r_i=E_i/D_raw (D_raw chưa làm tròn theo nút thắt). Giả định các sai số effort độc lập, tốc độ không đổi, đường găng không đổi, xấp xỉ chuẩn. Tác động của làm tròn, tranh chấp nhân lực, lịch thi, thay đổi CP và lag bất định chưa được mô hình hóa.

| CP issue | E h | D lịch | σ_h | σ_D lịch (ngày) | σ_D cap (ngày) |
|---|---:|---:|---:|---:|---:|
| #1 | 20 | 3 | 1.0000 | 0.1500 | 0.2333 |
| #5 | 20 | 5 | 1.0000 | 0.2500 | 0.2917 |
| #7 | 30 | 7 | 2.0000 | 0.4667 | 0.4667 |
| #8 | 20 | 5 | 1.4167 | 0.3542 | 0.4132 |
| #9 | 34 | 5 | 2.5000 | 0.3676 | 0.4289 |
| #10 | 30 | 7 | 2.3333 | 0.5444 | 0.6352 |
| #11 | 32 | 5 | 2.1667 | 0.3385 | 0.3950 |
| #12 | 22 | 4 | 1.8333 | 0.3333 | 0.3889 |
| #14 | 44 | 8 | 2.6667 | 0.4848 | 0.5657 |
| #16 | 26 | 9 | 1.5000 | 0.5192 | 0.7224 |
| #20 | 32 | 11 | 2.3333 | 0.8021 | 0.4253 |
| #21 | 20 | 5 | 1.3333 | 0.3333 | 0.3889 |
| #22 | 32 | 5 | 2.5000 | 0.3906 | 0.5469 |

- σ effort CP = 7,11h (không phải độ lệch chuẩn toàn bộ 22 gói 9,13h).
- D_CP thuần lịch=79 ngày; Σσ_D²=2.4972 ngày² ⇒ σ_CP=1.5803 ngày. Nếu cả 5 ngày có thể dùng làm đệm: Z=(84−79)/1.5803≈3,16 ⇒ Φ(Z)≈99,92%. Nếu hai lag là bắt buộc, kỳ vọng D_CP=84, Z=0 ⇒ 50%. Không tuyên bố xác suất thực tế 99,92% khi lag đã nằm trong baseline.
- Kịch bản D_cap kỳ vọng theo lịch rời rạc 92 ngày, Σσ_D²=2.8958 ⇒ σ_CP=1.7017 ngày; Z=(84−92)/1.7017≈−4,70 ⇒ Φ(Z)≈0,00013%. Giá trị chỉ minh họa rủi ro mô hình, không phải dự báo xác suất được hiệu chuẩn; nếu tuân thủ cận 92 ngày cố định thì không thể hoàn thành trong 84 ngày. Chờ quỹ giờ thực tế và PM phê duyệt phương án.

## 3. Nén tiến độ với tình huống #14 trễ 7 ngày

Giả lập trên D lịch (không phải D_cap 92), #14 tăng từ 8→15 ngày, E giữ 44h. Dùng CPM đầy đủ sau mỗi thay đổi, đặc biệt #15 cận găng, không chỉ trừ số ngày trực tiếp. Lag cố định +3/+2 giữ nguyên ở cột cuối; LOE 78 ngày giữ nguyên.

| Kịch bản | Thay đổi | D_CP FS thuần | Toàn mạng với lag | Đường găng sản phẩm FS thuần |
|---|---|---:|---:|---|
| Baseline | Không | 79 | 84 | #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22 |
| Trễ 7 ngày | #14 D=15 | 86 | 91 | #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22 |
| Fast tracking | #14→#16 FS−4 (lead 4 ngày) | 84 | 87 | #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #15 → #20 → #21 → #22 |
| Crashing | #14 D=11 | 82 | 87 | #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22 |
| Kết hợp | D #14=11 và FS−4 | 80 | 84 | #1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #15 → #20 → #21 → #22 |

**Fast tracking:** chốt API contract, mock response/error/citation ở #14 để #16 làm form/chat sớm 4 ngày; chỉ tích hợp thật khi API ổn định. FS thuần chỉ tiết kiệm 2 ngày vì #15 trở thành găng (ES/EF #15=56/63, #16=52/61 khi #14 trễ); với lag cố định, hai nhánh qua #15 và #16 đồng găng tới #20, toàn mạng 87 ngày. Rework nếu schema thay đổi; giới hạn công việc song song ở UI mock, review contract và test lỗi khi server sẵn sàng, ghi CR nếu thay. Chi phí bổ sung không mặc định bằng 0: dự trù rework trong reserve, cần định lượng/duyệt trước.

**Crashing:** sau khi trễ, #14 44h trong 15 ngày tương đương 2,93h/ngày; 11 ngày cần 4h/ngày. Minh họa thêm 12h capacity kỹ thuật (~1,09h/ngày) +2h bàn giao/rà chéo, đơn giá 50.000đ/h = 700.000đ, tiết kiệm 4 ngày, 175.000đ/ngày. Giờ effort dự toán gốc vẫn 44h; 12h là năng lực bổ sung/điều chuyển, 2h là overhead, ước toán chi phí theo giờ huy động chứ không ghi chi thật. Không tự tăng tải cho Trâm; kịch bản Task 03 tải 119/120,75=98,55%, chỉ còn 1,75h trong 12 tuần. Nhóm còn 6,75h ngoài 90h dự phòng theo kịch bản; nếu dùng 14h trong reserve thì không cộng lần hai vào ngân sách 34,5 triệu, nhưng xác nhận đúng người/tuần và chấp thuận trước; nếu mua ngoài, lập CR chi phí. Nếu không có năng lực tăng cường phù hợp, crashing không khả thi.

**Khuyến nghị:** phối hợp cả hai có thể về 84 ngày toàn mạng (chuỗi kỹ thuật 83 có lag, LOE 84); kiểm tra #15, #16 chuyển nhánh găng và #20 hội tụ. Không thay baseline trước khi PM xác nhận năng lực tuần, chốt API, phân công bổ sung, kiểm thử hồi quy. Nếu không thể đáp ứng, trình CR lùi/cắt #13/#18 Should-have theo tiêu chí MVP (không tự xóa issue).

## 4. Minh chứng GitHub Project

[Roadmap theo ngày bắt đầu và ngày kết thúc](https://github.com/users/ZaneC2122/projects/2/views/3). Ảnh ghi nhận lịch 84 ngày. Kịch bản 92 ngày ở trên vẫn đang chờ quyết định của PM.

![Roadmap baseline của Nhóm 11](images/roadmap_baseline.png)

[13 issue có nhãn critical-path](https://github.com/ZaneC2122/project-qldacnttt/issues?q=is%3Aissue%20label%3Acritical-path) tương ứng với chuỗi sản phẩm ở mục 3. #4 thuộc nhánh LOE, #15 có TF bằng 2 ngày ở lịch cơ sở.

## Rà soát của Dương ngày 30/12/2026 · #8, #9, #13, #17

Thử thay riêng quỹ của Dương từ 12 thành 15,75h hiệu dụng/tuần theo [Task 03](../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md). Giữ các giả định khác của mục 01. D_pool = ⌈7E/ΣQ⌉, D_min = max ⌈7hᵢ/Qᵢ⌉ khi không đổi phân công. Hai cột TF dùng CPM lịch FS+0, chưa áp lag.

| Gói | Gantt | E / ΣQ (h / h mỗi tuần) | D_pool | D_min và người giới hạn | TF kỹ thuật / toàn mạng |
|---|---|---|---:|---|---|
| #8 | 18–22/12 | 20 / 39,75 | 4 | 5 · Dương 10h | 0 / 5 |
| #9 | 23–27/12 | 34 / 61,8125 | 4 | 6 · Trâm 8h | 0 / 5 |
| #13 | 18–30/01 | 22 / 49,8125 | 4 | 6 · Dương 12h | 34 / 39 |
| #17 | 28/12–14/01 | 40 / 49,8125 | 6 | 12 · Trâm 16h | 15 / 20 |

#8 → #9 có FF = 0 và mang nhãn critical-path trên GitHub. #13 và #17 không có nhãn này. #13 chờ cả #10, #17 chờ cả #6. Không dùng TF của lịch sớm làm số ngày có thể dời trực tiếp trên Gantt đã đặt muộn.

**Nén #9.** Năm ngày chỉ cho Trâm 5 × 10,0625/7 = 7,19h. Đề nghị chuyển 1h rà nhãn sang Đô (4 → 5h, dưới 8,57h khả dụng trong 5 ngày), kiểm tra cả tải tuần 4 trước khi duyệt. Khi ấy D_min của #9 còn 5 ngày. Có thể chuẩn bị mẫu nhập liệu song song với rà ERD #8, nhưng chỉ nạp sau khi khóa ngoại được duyệt để tránh làm lại.

**Độ nhạy.** Nếu #9 kéo dài thêm một ngày, các việc nối tiếp dịch một ngày khi không bù được. Với độ lệch chuẩn lịch 1,5803 ngày giữ cố định để so sánh, Z = (84 − 80)/1,5803 ≈ 2,53 nếu dùng được toàn bộ đệm. Nếu giữ hai lag tổng 5 ngày thì Z = (84 − 85)/1,5803 ≈ −0,63. Đây là kịch bản riêng, chưa thay baseline hay chạy lại toàn mạng theo quỹ giờ mới.
