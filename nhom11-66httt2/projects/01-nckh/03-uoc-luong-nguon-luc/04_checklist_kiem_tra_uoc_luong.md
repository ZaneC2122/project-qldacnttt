# 04. Checklist tự kiểm tra ước lượng nguồn lực

Nhóm 11 — Task 03 — rà soát ngày 2026-12-16

Dấu [x] chỉ cho biết tiêu chí có minh chứng trong bản kế hoạch này; không có nghĩa thành viên đã xác nhận mọi giả định. Dấu [ ] là mục còn phải hoàn thành trước khi nộp.

## Nhóm A — Phạm vi và độ bao phủ

- [x] **C01.** 100% gói WBS cấp 3 In-Scope và GitHub Issues tương ứng có dòng ước lượng. **Minh chứng:** tài liệu 02 có 22 mã 1.1–5.4, đối chiếu Issues #1–#22 và ma trận WBS–Issue Task 02.
- [x] **C02.** Đã đưa họp, làm/làm sạch dữ liệu, tích hợp, kiểm thử, sửa lỗi, báo cáo và slide vào ước lượng. **Minh chứng:** các phần này đã được đưa vào cơ sở của #4, #9, #14, #20, #22 tại tài liệu 02; cần R rà soát để chắc không đếm thiếu hoặc trùng.
- [x] **C03.** Loại hạng mục ngoài phạm vi. **Minh chứng:** không ước lượng ứng dụng native Android/iOS trong CR-01 Issue #23; chỉ tính WBS/Issue #1–#22.

## Nhóm B — Phương pháp và độ tin cậy

- [ ] **C04.** Tách nhân lực và phi nhân lực, đơn vị nhất quán. **Minh chứng hiện có:** tài liệu 01 có RBS 4 nhóm; tài liệu 02 tách person-hours, thiết bị, dữ liệu, API, ngân sách. Tính khả thi/đơn giá thật còn cần xác nhận ở C12.
- [x] **C05.** Dùng PERT 3 điểm, O ≤ M ≤ P, tính E và sigma cho mọi gói. **Minh chứng:** 22 dòng PERT ở tài liệu 02; kiểm tra công thức trong bảng và đối chiếu tổng.
- [x] **C06.** Gắn cờ bất định cao. **Minh chứng:** tài liệu 02 cảnh báo các gói sigma ≥ 2 giờ: #4, #7, #9, #10, #11, #14, #17.
- [x] **C07.** Có Basis of Estimates cho mọi gói. **Minh chứng:** cột cơ sở ước lượng cho từng mã trong tài liệu 02; #10–#12/#15 ghi rõ đây là phân rã mới chờ Đô xác nhận.
- [x] **C08.** Dùng Focus Factor 0,70–0,80 và tách contingency 10%–20%. **Minh chứng:** tài liệu 01 dùng 0,75 làm giả định minh họa; tài liệu 02 tách dự phòng 10%, 15%, 20% khỏi E. Focus Factor và quỹ giờ cần thành viên xác nhận trước khi chốt.

## Nhóm C — Năng lực và cân bằng

- [ ] **C09.** Available Hours từng người đã trừ lịch học, thi, bận cá nhân. **Minh chứng hiện có:** chưa nhận lịch/giờ rảnh từng người; tài liệu 01 để chỗ điền, tài liệu 03 chỉ mô phỏng.
- [ ] **C10.** Sau cân bằng không ai >100% và độ chênh utilization hợp lý. **Minh chứng hiện có:** phương án pair-work cho kết quả mô phỏng trong tài liệu 03 là 69,1%–84,4%, chênh 15,3 điểm % với giả định 75 giờ/người; cần thay bằng capacity thật và R xác nhận chuyển phần việc.
- [ ] **C11.** Hoàn thành Skill Matrix, xác nhận Skill Gap/SPOF và biện pháp. **Minh chứng hiện có:** tài liệu 01 tạo ma trận nhưng chưa có điểm tự chấm; tài liệu 03 nêu điểm nghẽn ứng viên và kế hoạch pair/backup, chưa được thành viên xác nhận.
- [ ] **C12.** Đã kiểm tra dữ liệu, phần cứng/Cloud và ngân sách. **Minh chứng hiện có:** tài liệu 01–03 liệt kê đơn vị đo và kiểm tra cần làm; repo chưa có URL/giấy phép dataset, cấu hình máy, kết quả benchmark hoặc báo giá đã xác nhận.

## Nhóm D — GitHub Project và kỷ luật Git

- [ ] **C13.** Estimate/Start Date/Target Date trên GitHub Project khớp sau cân bằng tải. **Minh chứng hiện có:** E đề xuất ghi ở tài liệu 02 và ma trận Task 02; chưa xác nhận cập nhật UI Project. Date cần lập lại vì #1/#3 có mốc kết thúc 2026-12-13 đã qua và năng lực cá nhân chưa biết.
- [ ] **C14.** 100% thành viên trong danhsachnhom.md tự tham gia và có ít nhất một commit [task03] từ tài khoản cá nhân. **Minh chứng hiện có:** đã có commit [task03] của Cường (8ae75e7, 9539dc2); Đô, Dương, Trâm, Vi cần tự cập nhật phần việc và commit bằng tài khoản cá nhân. Kiểm tra liên kết tài khoản GitHub của từng commit.
- [x] **C15.** Không commit main, không sửa README.md/.gitignore/_template_nhom, không thêm tệp rác. **Minh chứng:** thay đổi nằm trong thư mục nhóm (các tài liệu Task 03 và bảng Estimate Task 02); kiểm tra git status trước commit và lịch sử commit sau khi đẩy.

## Điều kiện để đóng checklist

Đổi C02, C08–C14 thành [x] chỉ sau khi có bằng chứng thành viên xác nhận giờ, kỹ năng, nguồn dữ liệu, điều chỉnh Issue/Project và commit cá nhân. Không đánh dấu hoàn thành bằng giả định trong tài liệu.

