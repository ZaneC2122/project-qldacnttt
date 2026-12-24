# 02. Sơ đồ mạng công việc (AON) và trình tự thực hiện

- **Mục đáp ứng:** TH4 — Yêu cầu `02`: *Vẽ sơ đồ mạng công việc thể hiện trình tự thực hiện các công việc*.
- **Loại sơ đồ:** **AON (*Activity-on-Node*)** — mỗi nút là một gói công việc WBS/Issue (`#1–#22`), mũi tên biểu diễn quan hệ phụ thuộc **FS (*Finish-to-Start*)**.
- **Chú giải màu sắc trên sơ đồ mạng:**
  - **Viền đỏ đậm / nền hồng nhạt:** Đường găng sản phẩm (13 gói, `TF = 0`, tổng thuần FS = **79 ngày**).
  - **Viền cam / nền vàng nhạt:** Gói cận găng (`#15`, `TF = 2 ngày`).
  - **Viền tím nét đứt:** Công việc quản trị xuyên suốt LOE (`#4`, 78 ngày).
  - **Viền xám:** Các gói không găng có thời gian dự trữ lớn (`#2`, `#3`, `#6`, `#13`, `#17`, `#18`, `#19`).

---

## 1. Sơ đồ mạng AON đầy đủ 22 gói công việc (`#1–#22`)

> *Ghi chú đọc nút:* `Issue | WBS | Thời lượng (d) | [ES–EF] / TF` theo mạng sản phẩm thuần FS (`T = 79 ngày`); riêng `#4` ghi độ dài LOE (78 ngày) theo lịch 84 ngày.

```mermaid
flowchart LR
    START(["BẮT ĐẦU<br/>30/11/2026<br/>Ngày 0"])
    FINISH(["KẾT THÚC<br/>21/02/2027<br/>Ngày 84 lịch"])

    subgraph GD1["GĐ1 · Khởi tạo & Quản trị"]
        I1["#1 · 0.1.1 (3d)<br/>Tổng quan & Phạm vi<br/>ES:0 EF:3 | TF:0"]
        I2["#2 · 0.1.2 (3d)<br/>WBS, RACI & CR<br/>ES:3 EF:6 | TF:73"]
        I3["#3 · 0.1.3 (5d)<br/>Git & Quy ước<br/>ES:0 EF:5 | TF:74"]
        I4["#4 · 0.1.4 (78d - LOE)<br/>Họp tuần & Rủi ro<br/>06/12–21/02 | Găng QT"]
    end

    subgraph GD2["GĐ2 · Phân tích & Thiết kế"]
        I5["#5 · 0.2.1 (5d)<br/>Khảo sát & US<br/>ES:3 EF:8 | TF:0"]
        I6["#6 · 0.2.2 (10d)<br/>UX & Wireframe<br/>ES:8 EF:18 | TF:22"]
        I7["#7 · 0.2.3 (7d)<br/>Kiến trúc hệ thống<br/>ES:8 EF:15 | TF:0"]
        I8["#8 · 0.2.4 (5d)<br/>ERD & CSDL<br/>ES:15 EF:20 | TF:0"]
    end

    subgraph GD3["GĐ3 · Dữ liệu & Lõi AI Agent"]
        I9["#9 · 0.3.1 (5d)<br/>Dữ liệu 15-20 nghề<br/>ES:20 EF:25 | TF:0"]
        I10["#10 · 0.3.2 (7d)<br/>Vector Store RAG<br/>ES:25 EF:32 | TF:0"]
        I11["#11 · 0.3.3 (5d)<br/>Tool & Skill Gap<br/>ES:32 EF:37 | TF:0"]
        I12["#12 · 0.3.4 (4d)<br/>Prompt & Citation<br/>ES:37 EF:41 | TF:0"]
        I13["#13 · 0.3.5 (13d)<br/>Đồng bộ (Should)<br/>ES:32 EF:45 | TF:34"]
    end

    subgraph GD4["GĐ4 · Ứng dụng Web & Tích hợp"]
        I14["#14 · 0.4.1 (8d)<br/>Backend API & Chat<br/>ES:41 EF:49 | TF:0"]
        I15["#15 · 0.4.2 (7d)<br/>Bảo mật & Rate Limit<br/>ES:49 EF:56 | TF:2"]
        I16["#16 · 0.4.3 (9d)<br/>Form & Chat UI<br/>ES:49 EF:58 | TF:0"]
        I17["#17 · 0.4.4 (18d)<br/>Dashboard xu hướng<br/>ES:25 EF:43 | TF:15"]
        I18["#18 · 0.4.5 (11d)<br/>TK/Admin (Should)<br/>ES:58 EF:69 | TF:10"]
    end

    subgraph GD5["GĐ5 · Kiểm thử & Bàn giao"]
        I19["#19 · 0.5.1 (25d)<br/>Test Case & Eval Set<br/>ES:8 EF:33 | TF:25"]
        I20["#20 · 0.5.2 (11d)<br/>Kiểm thử & Sửa lỗi<br/>ES:58 EF:69 | TF:0"]
        I21["#21 · 0.5.3 (5d)<br/>Deploy Demo & HDSD<br/>ES:69 EF:74 | TF:0"]
        I22["#22 · 0.5.4 (5d)<br/>Báo cáo & Slide<br/>ES:74 EF:79 | TF:0"]
    end

    %% Start connections
    START --> I1
    START --> I3

    %% Management / LOE branch
    I1 --> I2
    I2 --> I4
    I3 --> I4
    I4 --> FINISH

    %% Product Critical Path & Dependencies
    I1 ==> I5
    I5 --> I6
    I5 ==> I7
    I5 --> I19
    I7 ==> I8
    I8 ==> I9

    I9 ==> I10
    I9 --> I11
    I9 --> I13
    I9 --> I17
    I10 ==> I11
    I10 --> I12
    I10 --> I13
    I11 ==> I12

    I7 --> I14
    I11 --> I14
    I12 ==> I14

    I14 --> I15
    I14 ==> I16
    I6 --> I16
    I6 --> I17

    I15 --> I18
    I16 --> I18
    I17 --> I18

    I15 --> I20
    I16 ==> I20
    I17 --> I20
    I19 --> I20

    I20 ==> I21
    I20 --> I22
    I21 ==> I22

    I13 --> FINISH
    I18 --> FINISH
    I22 ==> FINISH

    %% Styling
    classDef crit fill:#fee2e2,stroke:#b91c1c,stroke-width:2.5px,color:#7f1d1d
    classDef near fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f
    classDef loe fill:#ede9fe,stroke:#6d28d9,stroke-width:2px,stroke-dasharray: 5 5,color:#4c1d95
    classDef norm fill:#f1f5f9,stroke:#64748b,stroke-width:1.2px,color:#0f172a
    classDef term fill:#dbeafe,stroke:#1d4ed8,stroke-width:2px,color:#1e3a8a

    class I1,I5,I7,I8,I9,I10,I11,I12,I14,I16,I20,I21,I22 crit
    class I15 near
    class I4 loe
    class I2,I3,I6,I13,I17,I18,I19 norm
    class START,FINISH term
```

---

## 2. Sơ đồ tóm tắt chuỗi đường găng sản phẩm (13 gói)

```mermaid
flowchart LR
    C1["#1 (3d)<br/>Phạm vi"] ==> C5["#5 (5d)<br/>Khảo sát & US"]
    C5 ==> C7["#7 (7d)<br/>Kiến trúc"]
    C7 ==> C8["#8 (5d)<br/>ERD/CSDL"]
    C8 ==> C9["#9 (5d)<br/>Data 20 nghề"]
    C9 ==> C10["#10 (7d)<br/>Vector RAG"]
    C10 ==> C11["#11 (5d)<br/>Skill Gap"]
    C11 ==> C12["#12 (4d)<br/>Prompt/Cite"]
    C12 ==> C14["#14 (8d)<br/>Backend API"]
    C14 ==> C16["#16 (9d)<br/>Chat UI"]
    C16 ==> C20["#20 (11d)<br/>Kiểm thử"]
    C20 ==> C21["#21 (5d)<br/>Demo"]
    C21 ==> C22["#22 (5d)<br/>Báo cáo/Slide"]

    classDef crit fill:#fee2e2,stroke:#b91c1c,stroke-width:2.5px,color:#7f1d1d
    class C1,C5,C7,C8,C9,C10,C11,C12,C14,C16,C20,C21,C22 crit
```

**Tổng độ dài chuỗi:** `3 + 5 + 7 + 5 + 5 + 7 + 5 + 4 + 8 + 9 + 11 + 5 + 5 = 79 ngày` (thuần FS). Cộng thêm **5 ngày đệm chuyển giao lịch** (`#1→#5`: 3 ngày, `#16→#20`: 2 ngày) = **84 ngày (`30/11/2026` – `21/02/2027`)**.

---

## 3. Biểu đồ Gantt lịch biểu kế hoạch 12 tuần (22 gói)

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
