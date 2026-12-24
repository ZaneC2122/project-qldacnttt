# 03. Áp dụng phương pháp CPM xác định đường găng và tổng thời gian dự án

- **Mục đáp ứng:** TH4 — Yêu cầu `03`: *Áp dụng phương pháp CPM để xác định đường găng và tổng thời gian thực hiện dự án*.
- **Dữ liệu đầu vào:** 22 gói công việc `#1–#22` tại [01_danh_sach_cong_viec_va_phu_thuoc.md](./01_danh_sach_cong_viec_va_phu_thuoc.md).
- **Quy ước tính toán (Zero-based day index, Ngày 0 = `30/11/2026`):**
  - Khoảng làm việc của mỗi công việc là `[ES, EF)` với $EF = ES + D$ (ví dụ `#1` có $D = 3$, $ES = 0$, $EF = 3$ tương ứng 3 ngày `30/11`, `01/12`, `02/12`).
  - **Lượt đi (Forward Pass):**
    - $ES_i = \max_{p \in \text{Pred}(i)} (EF_p)$ (với nút đầu $ES = 0$).
    - $EF_i = ES_i + D_i$.
    - Tổng thời gian mạng: $T = \max_i (EF_i)$.
  - **Lượt về (Backward Pass):**
    - $LF_i = \min_{s \in \text{Succ}(i)} (LS_s)$ (với nút cuối $LF = T$).
    - $LS_i = LF_i - D_i$.
  - **Thời gian dự trữ (*Float / Slack*):**
    - **Dự trữ toàn phần (*Total Float*):** $TF_i = LS_i - ES_i = LF_i - EF_i$. Công việc thuộc đường găng khi $TF_i = 0$.
    - **Dự trữ tự do (*Free Float*):** $FF_i = \min_{s \in \text{Succ}(i)}(ES_s) - EF_i$ (với nút cuối $FF_i = T - EF_i$).

---

## 1. Bảng tính CPM cho Mạng sản phẩm (21 gói, tách LOE `#4`, `T = 79 ngày`)

> Tách công việc quản trị xuyên suốt `#4` (*Level of Effort*, họp tuần suốt 12 tuần) giúp nhận diện chính xác chuỗi bàn giao kỹ thuật nào trễ sẽ làm chậm ngày nghiệm thu sản phẩm cuối cùng.

| Issue | WBS | Thời lượng `D` (ngày) | `ES` | `EF` | `LS` | `LF` | `TF` (`LS−ES`) | `FF` | Kết luận |
| :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `#1` | `0.1.1` | 3 | 0 | 3 | 0 | 3 | **0** | 0 | **Găng (0)** |
| `#2` | `0.1.2` | 3 | 3 | 6 | 76 | 79 | **73** | 73 | Không (73) |
| `#3` | `0.1.3` | 5 | 0 | 5 | 74 | 79 | **74** | 74 | Không (74) |
| `#5` | `0.2.1` | 5 | 3 | 8 | 3 | 8 | **0** | 0 | **Găng (0)** |
| `#6` | `0.2.2` | 10 | 8 | 18 | 30 | 40 | **22** | 7 | Không (22) |
| `#7` | `0.2.3` | 7 | 8 | 15 | 8 | 15 | **0** | 0 | **Găng (0)** |
| `#8` | `0.2.4` | 5 | 15 | 20 | 15 | 20 | **0** | 0 | **Găng (0)** |
| `#9` | `0.3.1` | 5 | 20 | 25 | 20 | 25 | **0** | 0 | **Găng (0)** |
| `#10` | `0.3.2` | 7 | 25 | 32 | 25 | 32 | **0** | 0 | **Găng (0)** |
| `#11` | `0.3.3` | 5 | 32 | 37 | 32 | 37 | **0** | 0 | **Găng (0)** |
| `#12` | `0.3.4` | 4 | 37 | 41 | 37 | 41 | **0** | 0 | **Găng (0)** |
| `#13` | `0.3.5` | 13 | 32 | 45 | 66 | 79 | **34** | 34 | Không (34) |
| `#14` | `0.4.1` | 8 | 41 | 49 | 41 | 49 | **0** | 0 | **Găng (0)** |
| `#15` | `0.4.2` | 7 | 49 | 56 | 51 | 58 | **2** | 2 | Cận găng (2) |
| `#16` | `0.4.3` | 9 | 49 | 58 | 49 | 58 | **0** | 0 | **Găng (0)** |
| `#17` | `0.4.4` | 18 | 25 | 43 | 40 | 58 | **15** | 15 | Không (15) |
| `#18` | `0.4.5` | 11 | 58 | 69 | 68 | 79 | **10** | 10 | Không (10) |
| `#19` | `0.5.1` | 25 | 8 | 33 | 33 | 58 | **25** | 25 | Không (25) |
| `#20` | `0.5.2` | 11 | 58 | 69 | 58 | 69 | **0** | 0 | **Găng (0)** |
| `#21` | `0.5.3` | 5 | 69 | 74 | 69 | 74 | **0** | 0 | **Găng (0)** |
| `#22` | `0.5.4` | 5 | 74 | 79 | 74 | 79 | **0** | 0 | **Găng (0)** |

### Kết quả đường găng sản phẩm
- **Đường găng:** **`#1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22`** (13/21 gói sản phẩm).
- **Tổng thời gian thuần `FS`:** **`T = 79 ngày`** (`3 + 5 + 7 + 5 + 5 + 7 + 5 + 4 + 8 + 9 + 11 + 5 + 5 = 79`).
- **Tổng khối lượng giờ công trên đường găng:** **362 / 600 giờ** (chiếm **60,3%** toàn bộ nỗ lực dự án).

---

## 2. Đối chiếu khi gộp cả `#4` (Toàn mạng 22 gói, `T = 84 ngày`)

Khi đưa công việc quản trị xuyên suốt `#4` (`D = 78 ngày`, `Depends on: #2, #3`) vào mạng FS thuần túy (`lag = 0`):

| Chuỗi đường đi | Các gói cấu thành | Tổng độ dài | `TF` (so với `T = 84 ngày`) | Nhận xét |
| :--- | :--- | ---: | ---: | :--- |
| **Nhánh quản trị (LOE)** | **`#1 → #2 → #4`** | **84 ngày** | **0** | **Găng về lịch quản trị** (họp tuần kéo dài tới hết dự án) |
| Nhánh Git → LOE | `#3 → #4` | 83 ngày | 1 | Cận găng trên nhánh khởi tạo Git (`#3` có `TF = 1`, `FF = 1`) |
| **Chuỗi sản phẩm chính** | `#1 → #5 → #7 → #8 → #9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22` | **79 ngày** | **5** | **Đường găng kỹ thuật** (kém 84 ngày đúng 5 ngày đệm lịch) |
| Nhánh bảo mật cận găng | `#1 → … → #14 → #15 → #20 → #21 → #22` | 77 ngày | 7 | Gói `#15` chỉ chậm hơn `#16` đúng 2 ngày |

> **Giải thích 5 ngày chênh lệch (79 ngày thuần FS ↔ 84 ngày lịch kế hoạch):**
> - Trên lịch thực tế [05_lich_va_ngan_sach_12_tuan.md](../03-uoc-luong-nguon-luc/05_lich_va_ngan_sach_12_tuan.md), dự án có tổng cộng **5 ngày đệm chuyển giao** trên chuỗi sản phẩm:
>   1. Giữa `#1` (xong `02/12`) và `#5` (bắt đầu `06/12`): **3 ngày** (chờ chốt `#2` WBS/RACI xong `05/12`).
>   2. Giữa `#16` (xong `29/01`) và `#20` (bắt đầu `01/02`): **2 ngày** (đệm cuối tuần `30–31/01` trước khi vào Tuần 10 kiểm thử tích hợp).
> - Do đó, **tổng thời gian thực hiện toàn dự án theo lịch biểu kế hoạch là `84 ngày` (12 tuần, `30/11/2026` – `21/02/2027`)**, trong đó bản thân mạng phụ thuộc sản phẩm cần tối thiểu **79 ngày**.

---

## 3. Phân tích kiểm tra mẫu các nút hội tụ & phân nhánh quan trọng

1. **Nút `#11` (phụ thuộc `#9` và `#10`):**
   - $ES_{11} = \max(EF_9, EF_{10}) = \max(25, 32) = 32 \Rightarrow EF_{11} = 32 + 5 = 37$.
2. **Nút `#14` (phụ thuộc `#7`, `#11`, `#12`):**
   - $ES_{14} = \max(15, 37, 41) = 41 \Rightarrow EF_{14} = 41 + 8 = 49$.
3. **Nút `#16` (phụ thuộc `#6`, `#14`):**
   - $ES_{16} = \max(18, 49) = 49 \Rightarrow EF_{16} = 49 + 9 = 58$.
4. **Nút `#20` (hội tụ 4 nhánh `#15`, `#16`, `#17`, `#19`):**
   - $ES_{20} = \max(56, 58, 43, 33) = 58 \Rightarrow EF_{20} = 58 + 11 = 69$.
   - Vì `#20` bị chặn bởi `#16` (`EF = 58`), nên `#15` (`EF = 56`) chỉ có **`TF = FF = 2 ngày`**.
5. **Nút `#22` (phụ thuộc `#20`, `#21`):**
   - $ES_{22} = \max(69, 74) = 74 \Rightarrow EF_{22} = 74 + 5 = 79$.

---

## 4. Nhận định quản trị và khuyến nghị kiểm soát đường găng

1. **Kiểm soát chặt 13 gói đường găng sản phẩm (`TF = 0`):** Bất kỳ chậm trễ nào ở chuỗi **`#9 → #10 → #11 → #12 → #14 → #16 → #20 → #21 → #22`** đều trực tiếp ăn vào 5 ngày đệm lịch và có nguy cơ đẩy mốc bảo vệ `21/02/2027`.
2. **Theo dõi sát gói cận găng `#15` (`0.4.2`, `TF = 2 ngày`):** Nếu `#15` (cài đặt bảo mật & Rate Limiting `400/429`) trễ hơn 2 ngày so với kế hoạch sẽ lập tức trở thành đường găng song song với `#16`.
3. **Chủ động lùi/cắt 2 gói *Should have* khi gặp rủi ro:** `#13` (`TF = 34`) và `#18` (`TF = 10`) không nằm trên đường găng nên có thể giữ nguyên chính sách chỉ triển khai khi lõi MVP ổn định.
4. **Đối chiếu tiến độ thực tế tại ngày `24/12/2026`:**
   - Theo lịch biểu 12 tuần, các gói đường găng `#1` (`02/12`), `#5` (`10/12`), `#7` (`17/12`), `#8` (`22/12`) đều đã đến hạn kế hoạch. Cần rà soát đóng `Done` ngay các thẻ còn đang ở `In Review` trên GitHub Project để bảo vệ tiến độ gói **`#9` (`23/12` – `27/12`)** đang chạy hiện tại.
   - Đảm bảo `#19` (bắt đầu `15/12`, `TF = 25 ngày`) giữ đúng nhịp để bộ *Golden Evaluation Set* sẵn sàng trước `01/02/2027`.
