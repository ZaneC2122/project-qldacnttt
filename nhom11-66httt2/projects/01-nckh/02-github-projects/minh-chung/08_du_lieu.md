# Dữ liệu nghề và hội thoại · #8, #9, #13, #17

## #8 · Quan hệ và toàn vẹn

```mermaid
erDiagram
    sector ||--o{ job : groups
    source ||--o{ job : identifies
    job ||--o{ job_skill : requires
    skill ||--o{ job_skill : describes
    job ||--o{ trend : tracks
    source ||--o{ trend : supports
    profile ||--o{ session : starts
    session ||--o{ message : contains
```

| Bảng | Khóa chính | Khóa ngoại và quy tắc |
|---|---|---|
| sector | code | Mã nghề cấp 4, giữ số 0 đầu |
| source | url | Bắt buộc năm ban hành |
| job | title | code → sector, url → source, trang dương. Tên duy nhất trong bộ mẫu |
| skill | name | Tên chuẩn hóa Unicode NFC |
| job_skill | title, name | → job, skill. Mỗi cặp xuất hiện tối đa một lần, mỗi nghề có thể có nhiều kỹ năng |
| trend | title, year, url | → job và source. Năm quan sát độc lập với năm công bố. Tăng trưởng tính bằng %, tối thiểu −100 |
| profile | id | Nhóm đối tượng, không lưu tên thật |
| session | id | profile_id → profile. Một hồ sơ có thể mở nhiều phiên |
| message | session_id, seq | session_id → session. Đọc theo seq tăng từ 1, vai trò user hoặc assistant |

Tra số liệu bằng bộ ba nghề, năm, URL rồi nối source theo URL. Không gộp hai nguồn khác phương pháp. Tách profile khỏi session để tránh sao chép thông tin mỗi lần mở chat. [DDL và kiểm thử](seed.py).

## #9 · Nguồn và kiểm thử C12

[20 vị trí](nghe.csv) được đối chiếu ngày 30/12/2026 với [Quyết định 34/2020/QĐ-TTg](https://vanban.chinhphu.vn/?docid=201721&pageid=27160), [phụ lục 34-2](https://datafiles.chinhphu.vn/cpp/files/vbpq/2020/11/34-2.pdf), trang in 93–107. Cột page là trang in, code là nhóm nghề, không phải mã riêng của từng vị trí. Tên được rút gọn, nhãn kỹ năng do nhóm phân loại từ nhiệm vụ nghề. Văn bản quy phạm pháp luật thuộc diện loại trừ tại [Điều 15 Luật SHTT](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/12/184-vbhn-vpqh.signed.pdf#page=14). Không gán giấy phép Creative Commons cho tệp PDF.

| Mẫu đối chiếu | Mã | Trang | Nhãn sau chuẩn hóa |
|---|---|---:|---|
| Chuyên gia quảng cáo | 2431 | 93 | Lập chiến dịch |
| Chuyên viên liên hệ báo chí | 2432 | 94 | Truyền thông |
| Thanh tra hải quan | 2441 | 97 | Kiểm tra hồ sơ |
| Kỹ sư phần mềm | 2512 | 106 | Lập trình |
| Kiến trúc sư trang web | 2513 | 107 | Thiết kế hệ thống |

Chạy `python -X utf8 seed.py` tại thư mục này với Python 3.11+ và SQLite hỗ trợ serialize. CSV UTF-8 LF 1.266 byte (0,001266 MB), SQLite 61.440 byte (0,06144 MB). Chuẩn hóa NFC, khoảng trắng, kiểm tra mã, trang, trường rỗng và tên trùng. 20/20 hợp lệ, 0 loại. Nạp hai lần vẫn 20 nghề. CSDL từ chối tên trùng, liên kết nghề–kỹ năng mồ côi và tin nhắn thiếu phiên. Nội dung SQL sau phục hồi trùng bản gốc. Chưa đo thời gian biên tập thủ công. Nguồn này không cung cấp dải lương hoặc chuỗi tăng trưởng. Cần Vi đối chiếu và PM duyệt trước khi dùng cho MVP.

## #13 · Thử đồng bộ

Đầu vào là bản CSV đã kiểm duyệt. Chạy lại sau khi cập nhật, kiểm tra hai dòng log có thời điểm, URL, upsert=20, index=by_sector và status=ok. Nếu sai ràng buộc, giao dịch bị hoàn tác. Mẫu dùng RAM, chỉ bổ sung liên kết kỹ năng. Trước khi vận hành cần đối soát các liên kết bị bỏ, cấu hình lịch tuần, nguồn tự động, lưu bền và tích hợp chỉ mục RAG của #10. REINDEX hiện chỉ áp dụng cho SQLite.

## #17 · Hợp đồng dữ liệu thử

`charts(db,"2512")` trả `{"code":"2512","growth":[],"skills":[["Lập trình",2],["Thiết kế hệ thống",1]]}`. Mỗi dòng growth gồm năm, nghề, phần trăm, URL. Hiển thị “Chưa có dữ liệu” khi danh sách rỗng. Cột kỹ năng đếm nghề theo nhãn qua job_skill, khớp ba dòng 2512 trong CSV. 1.000 lượt lọc cục bộ mất 16,69 ms trên lần chạy 30/12. Cần đo lại từ giao diện đến CSDL với Trâm để nghiệm thu ngưỡng 2 giây.
