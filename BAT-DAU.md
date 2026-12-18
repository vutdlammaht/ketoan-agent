# Bắt đầu với ketoan-agent — cho người mới

Agent là một **trợ lý đọc file và tính toán**. Chị vẫn làm trên MISA như cũ, chỉ thêm 2 việc: xuất file Excel và gõ một lệnh. Agent **không** đụng vào MISA, **không** tự nộp thuế hay ký gì.

## Cài một lần (5 phút)

1. Cài app **Claude** (claude.ai/download), đăng nhập, mở tab **Code**.
2. Nhấp đúp file `ketoan-agent.zip` để giải nén, rồi kéo thư mục `ketoan-agent` vào **thư mục người dùng** (trong Finder: menu *Đi → Nhà*). Không để ở Tải về, vì xoá Tải về là mất.
3. Mở ứng dụng **Terminal**, dán dòng này rồi Enter:
   ```bash
   bash ~/ketoan-agent/install.sh
   ```
4. Tạo thư mục cho công ty trong `KeToan` (trong thư mục người dùng), ví dụ `KeToan/CongTyABC`.
5. Trong app Claude, tab Code, chọn thư mục công ty đó, gõ **`/ketoan setup`** và trả lời 3 câu hỏi.

## Mỗi ngày

| Bước | Chị làm | Agent làm |
|---|---|---|
| 1 | MISA: *Kho → Tổng hợp tồn kho* → Xuất Excel, lưu vào `du-lieu/<hôm nay>/` | — |
| 2 | Gõ `/ketoan cuoi-ngay` | Đọc file, đối chiếu, ghi kết quả vào `ket-qua/<hôm nay>/` |
| 3 | Đọc mục **Cần chị kiểm tra** | Gợi ý nguyên nhân và bút toán (chỉ là đề xuất) |
| 4 | Tự sửa / nhập vào MISA nếu đồng ý | — |

Muốn agent tự chạy lúc 17:30: gõ `/ketoan lich` (máy phải bật, app Claude phải mở).

## Cuối tháng
Gõ `/ketoan cuoi-thang`. Agent đi lần lượt: hoá đơn → đối soát ngân hàng, công nợ → giá thành → khoá sổ, hỏi chị trước mỗi bước.

## Không nhớ lệnh?
Chỉ cần nhớ **`/ketoan`**. Gõ nó, agent sẽ hỏi chị muốn làm gì. Hoặc nói bình thường: "đối chiếu tồn kho hôm nay giúp chị".

## Thư mục công ty trông thế này
```
KeToan/CongTyABC/
  ketoan.json      ← cấu hình (chế độ kế toán, cách tính giá…)
  CLAUDE.md        ← quy tắc cho agent, không cần sửa
  du-lieu/2026-12-18/   ← chị bỏ file Excel MISA vào đây
  ket-qua/2026-12-18/   ← agent ghi kết quả ở đây
```

## Lưu ý
- MISA xuất file `.xls` (đời cũ) thì mở bằng Excel rồi **Lưu thành .xlsx**.
- Lần đầu agent sẽ hỏi cột nào trong file MISA là mã hàng, số lượng, giá trị. Trả lời một lần, lần sau nó nhớ.
- File Excel có tên khách hàng, nhà cung cấp: dữ liệu nằm trên máy chị và được gửi cho Claude để đọc. Không muốn gửi thì xoá các cột đó trước.
