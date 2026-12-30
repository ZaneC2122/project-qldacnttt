# Minh chứng thiết kế UX/UI — WBS 0.2.2 / Issue #6

**Phạm vi:** Web MVP hướng nghiệp dành cho học sinh THPT và sinh viên (DEL-02).
**Phiên bản:** 30/12/2026 — bản thiết kế wireframe low-fidelity, chờ PM review; không phải giao diện đã lập trình.
**Nguồn:** [Tuyên bố phạm vi](../../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [WBS](../../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [Issue #6](https://github.com/ZaneC2122/project-qldacnttt/issues/6). Màn hình kế thừa cho #16, #17; #18 là Should have.

## 1. Luồng người dùng

```mermaid
flowchart TD
  A[Chọn đối tượng] --> B[THPT]
  A --> C[Sinh viên]
  B --> D[Nhập lớp, môn, tổ hợp, sở thích]
  C --> E[Nhập ngành, năm, kỹ năng, vị trí mục tiêu]
  D --> F{Hồ sơ hợp lệ?}
  E --> F
  F -- Chưa --> G[Hiển thị lỗi tại trường; sửa lại]
  G --> F
  F -- Có --> H[Dashboard theo đối tượng]
  H --> I[Chat tư vấn]
  I --> J{Vai trò}
  J -- THPT --> K[Gợi ý 3–5 nhóm ngành]
  J -- Sinh viên --> L[Đã đáp ứng / Skill Gap / Lộ trình]
  K --> M[Nguồn tham khảo + cảnh báo AI]
  L --> M
  M --> I
  H --> A
```

Không bắt buộc đăng nhập cho luồng MVP; chức năng tài khoản/lịch sử riêng thuộc #18. Không đưa dữ liệu định danh cá nhân thật vào mẫu.

## 2. Desktop (khung 1440 × 900, lưới 12 cột)

### 2.1 Chọn vai trò

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ HƯỚNG NGHIỆP                         Dashboard   Chat   Trợ giúp         │
├──────────────────────────────────────────────────────────────────────────┤
│                     Bạn đang ở giai đoạn nào?                            │
│     ┌─────────────────────────┐      ┌──────────────────────────┐         │
│     │ HỌC SINH THPT           │      │ SINH VIÊN                │         │
│     │ Khám phá nhóm ngành     │      │ Đối chiếu kỹ năng        │         │
│     │ [Chọn THPT]             │      │ [Chọn sinh viên]         │         │
│     └─────────────────────────┘      └──────────────────────────┘         │
│          Thông tin chỉ mang tính tham khảo, không thay thế tư vấn.       │
└──────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Hồ sơ riêng theo đối tượng (hai biến thể)

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ ← Đổi đối tượng                   THPT · Hồ sơ                         │
├───────────────────────────────────┬──────────────────────────────────────┤
│ Lớp [10/11/12 ▼]                 │ Tổ hợp xét tuyển [________]          │
│ Môn thế mạnh [chọn nhiều ▼]       │ Sở thích [________________]          │
│ [Lỗi tại trường bắt buộc nếu có]  │                                      │
│                                   │                         [Tiếp tục]   │
└───────────────────────────────────┴──────────────────────────────────────┘
┌──────────────────────────────────────────────────────────────────────────┐
│ ← Đổi đối tượng                   Sinh viên · Hồ sơ                    │
├───────────────────────────────────┬──────────────────────────────────────┤
│ Chuyên ngành [________]           │ Năm học [▼]                          │
│ Kỹ năng [SQL ×] [Thêm +]          │ Vị trí mục tiêu [________]          │
│ Kỹ năng tự do [____] [Thêm]        │                                      │
│ [Lỗi tại trường bắt buộc nếu có]  │                         [Tiếp tục]   │
└───────────────────────────────────┴──────────────────────────────────────┘
```

### 2.3 Dashboard

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ Vai trò [THPT/SV ▼]   Nhóm ngành [Tất cả ▼]    [Lọc]        [Mở Chat]     │
├───────────────────────────────────┬──────────────────────────────────────┤
│ Tăng trưởng theo nhóm ngành      │ Top kỹ năng                          │
│  % |  ▒ ▒▒ ▒▒▒                   │ Kỹ năng A ▒▒▒▒▒                      │
│    └─────────── năm               │ Kỹ năng B ▒▒▒                        │
│ [Nguồn / năm / đơn vị]            │ [Nguồn / năm / đơn vị]               │
├───────────────────────────────────┴──────────────────────────────────────┤
│ Trạng thái tải · Không dữ liệu · Lỗi và nút thử lại                      │
└──────────────────────────────────────────────────────────────────────────┘
```

Các cột trong hình chỉ là ký hiệu bố cục, không phải số liệu thị trường. Chỉ hiển thị giá trị thật khi API #9/#17 đã kiểm chứng.

### 2.4 Chat tư vấn

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ ← Dashboard                       Chat AI · Vai trò [THPT/SV]          │
├───────────────────────────┬──────────────────────────────────────────────┤
│ Hồ sơ đang tư vấn        │ Bạn: [Câu hỏi]                              │
│ [Tóm tắt vai trò]        │ AI: [Kết quả theo vai trò]                  │
│ [Chỉnh hồ sơ]            │ Nguồn tham khảo [Tên · năm · URL]           │
│                           │ AI chỉ cung cấp thông tin tham khảo.        │
│                           │ [Đang trả lời…] / [Thử lại nếu lỗi]         │
│                           │ [Nhập câu hỏi tối đa 2.000 ký tự] [Gửi]      │
└───────────────────────────┴──────────────────────────────────────────────┘
```

Khóa gửi khi đang streaming; phản hồi 400 hiển thị lỗi input, 429 thông báo giới hạn lượt gọi, timeout cho phép thử lại. Không hiển thị khóa API ở trình duyệt.

## 3. Mobile (390 × 844, bố cục một cột, cuộn dọc)

```text
┌──────────────────────┐  ┌──────────────────────┐
│ HƯỚNG NGHIỆP        │  │ ← Hồ sơ THPT         │
│ Chọn đối tượng       │  │ Lớp [▼]              │
│ [Học sinh THPT]      │  │ Môn thế mạnh [▼]     │
│ [Sinh viên]          │  │ Tổ hợp [____]        │
│ Thông tin tham khảo  │  │ Sở thích [____]      │
│                      │  │ [Tiếp tục]           │
└──────────────────────┘  └──────────────────────┘
┌──────────────────────┐  ┌──────────────────────┐
│ ← Hồ sơ Sinh viên   │  │ Dashboard            │
│ Ngành [____]         │  │ Vai trò [▼] Nhóm [▼] │
│ Năm học [▼]          │  │ Tăng trưởng ngành   │
│ Kỹ năng [tag ×]      │  │ [Biểu đồ cột]        │
│ [Thêm kỹ năng]       │  │ Nguồn · Năm          │
│ Vị trí [____]        │  │ Top kỹ năng          │
│ [Tiếp tục]           │  │ [Biểu đồ thanh]      │
│                      │  │ Nguồn · Năm [Chat]   │
└──────────────────────┘  └──────────────────────┘
┌──────────────────────┐
│ ← Dashboard · Chat  │
│ [Chỉnh hồ sơ]       │
│ Bạn: [Câu hỏi]       │
│ AI: [Kết quả]       │
│ [Nguồn tham khảo]    │
│ Cảnh báo AI          │
│ Đang tải/Thử lại     │
│ [Nhập câu hỏi] [Gửi] │
└──────────────────────┘
```

Quy tắc responsive: dưới 768 px chuyển từ hai cột sang một cột; biểu đồ co theo chiều rộng, nhãn dữ liệu không bị cắt; nút gửi không che nội dung, nhãn input rõ; sử dụng focus bàn phím và thông báo trạng thái.

## 4. Checklist đối chiếu bản thiết kế

| Tiêu chí Issue #6 | Minh chứng thiết kế | Kết quả rà tài liệu |
|---|---|---|
| Chọn vai trò, hồ sơ, Dashboard, Chat | Mục 2.1–2.4 và mục 3 | Có đủ bốn loại màn hình |
| Hai vai trò, desktop + mobile | Luồng mục 1, hai biến thể form và các khung mục 2–3 | Có đủ hai vai trò và hai kích thước |
| Phụ thuộc #5 | Đối chiếu Scope DEL-02/07; US chính thức từ BA | Chờ BA/PM duyệt đồng bộ |

## 5. Handoff triển khai

- #16: dùng form hai vai trò, tag kỹ năng tự do, loading/streaming, khóa gửi trùng, dữ liệu nguồn và cảnh báo AI; kiểm tra 390/1440 px và lỗi 400/429/timeout.
- #17: thống nhất với Dương cấu trúc dữ liệu hai biểu đồ, bộ lọc, đơn vị và thời gian; chỉ nghiệm thu <2s khi có phép đo trên bản tích hợp.
- #18: không đưa các chức năng Should have vào luồng bắt buộc; kiểm tra quyền admin ở máy chủ, không dùng nút ẩn phía client làm cơ chế bảo mật.
- #22: dùng wireframe cùng ảnh demo thật trong slide sau #20/#21; không trình bày bản thiết kế như sản phẩm đã chạy.

Bản này là minh chứng bổ sung của ngày 30/12/2026. Không xác nhận triển khai #16–#18 hoặc phê duyệt thay PM.
