---
name: chay-gia-thanh
description: Chạy giá thành / giá xuất kho từ file Excel/CSV xuất từ MISA SME theo công thức của công ty (hiện có bình quân gia quyền; nhập trước xuất trước và định mức sẽ thêm khi có công thức). Dùng khi người dùng nói "chạy giá thành", "tính giá xuất kho", "bình quân gia quyền", "đối chiếu giá thành MISA", hoặc gõ /chay-gia-thanh.
---

# Chạy giá thành

Đọc `~/.ketoan/2-ke-toan/doi-soat/references/nguyen-tac-chung.md`: không bịa, không đoán số, tính bằng code.

## Quy trình
1. Lấy **công thức** từ `gia_xuat_kho` trong `ketoan.json`; không có thì hỏi (bình quân gia quyền cuối kỳ / nhập trước xuất trước / định mức). Chưa xác nhận thì dừng, không tự chọn.
2. Lấy file từ `du-lieu/<kỳ>/` (Kho > Sổ chi tiết vật tư hàng hóa, hoặc Giá thành > bảng tổng hợp). Xem bằng `python3 ~/.ketoan/engine/excel_sang_csv.py <file>`, chuyển sang CSV cột: `ma_hang,ton_dau_sl,ton_dau_gt,nhap_sl,nhap_gt,xuat_sl`. Dùng `ghi_chu_cot_misa` nếu có; chưa có thì lập bảng ghép cột và cho người dùng xác nhận.
3. Bình quân gia quyền:
   ```bash
   python3 ~/.ketoan/1-kho-gia-thanh/chay-gia-thanh/scripts/gia_binh_quan.py du_lieu.csv --out ket-qua/<kỳ>/gia-thanh.csv
   ```
4. **So với số MISA đã chạy**: lệch đơn giá hoặc giá trị xuất mã nào, lệch bao nhiêu, nghi do đâu (làm tròn, phiếu nhập sau ngày chốt, xuất âm). Ghi là giả thuyết.
5. Cuối báo cáo có mục **Cần chị kiểm tra**.

## Quy tắc an toàn
- Chỉ đọc và tính; KHÔNG ghi vào MISA.
- Phương pháp nhập trước xuất trước và định mức: chưa có script. Nhờ người dùng gửi công thức và 1 ví dụ có đáp án rồi mới viết, và phải tái tạo đúng ví dụ đó trước khi dùng.
