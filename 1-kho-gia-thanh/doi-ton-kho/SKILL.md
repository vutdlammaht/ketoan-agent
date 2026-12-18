---
name: doi-ton-kho
description: Đối chiếu tồn kho cuối ngày từ file Excel/CSV xuất từ MISA SME (tồn kho trên sổ với kiểm kê thực tế), liệt kê mã thừa/thiếu/lệch, cảnh báo tồn âm, tính giá trị chênh lệch. Dùng khi người dùng nói "đối chiếu tồn kho", "cuối ngày kiểm tồn", "kho lệch sổ", "tồn âm", hoặc gõ /doi-ton-kho.
---

# Đối chiếu tồn kho cuối ngày

Đọc `~/.ketoan/2-ke-toan/doi-soat/references/nguyen-tac-chung.md`: không bịa, không đoán số, tính bằng code.

## Quy trình
1. Tìm file trong `du-lieu/<ngày>/`: tồn kho MISA (xuất từ *Kho > Tổng hợp tồn kho*) và bảng kiểm kê/thực tế (nếu có).
2. File `.xlsx`: xem bằng `python3 ~/.ketoan/engine/excel_sang_csv.py <file>`, rồi chuyển sang CSV với các cột `ma_hang,ten_hang,so_luong,gia_tri` (sổ) và `ma_hang,so_luong` (thực tế). Dùng `ghi_chu_cot_misa` trong `ketoan.json` nếu có; chưa có thì lập bảng ghép cột cho người dùng xác nhận, KHÔNG đoán.
3. Chạy:
   ```bash
   python3 ~/.ketoan/1-kho-gia-thanh/doi-ton-kho/scripts/doi_ton_kho.py ton_misa.csv ton_thuc_te.csv --dung-sai <dung_sai_ton_kho> --out ket-qua/<ngày>/doi-ton-kho.csv
   ```
4. Báo cáo ngắn: tổng mã, số mã khớp, danh sách THỪA/THIẾU/CHƯA CÓ TRONG SỔ, giá trị chênh, tồn âm.
5. Gợi ý hướng xử lý (nhập sót phiếu, xuất chưa ghi, sai mã, kiểm kê nhầm) nhưng đánh dấu là **giả thuyết cần kiểm tra**.

## Quy tắc an toàn
- Chỉ đọc file; KHÔNG ghi vào MISA. Mọi bút toán điều chỉnh (ví dụ thiếu: Nợ 1381 / Có 156; thừa: Nợ 156 / Có 3381) chỉ là đề xuất để kế toán duyệt.
- Cuối báo cáo có mục **Cần chị kiểm tra**.
- Chưa có file mẫu thật của MISA thì nói rõ script chưa được thử trên định dạng thật.
