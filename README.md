# ketoan-agent — trợ lý kế toán cho người dùng MISA SME

Bộ skill cho Claude Code, theo kiểu Vuship: **cài một lần, sau đó chỉ cần gõ `/ketoan`**. Agent đọc file Excel xuất từ MISA, đối chiếu, tính toán, và dừng ở bước duyệt — không ghi vào MISA, không khai/nộp thuế thay.

Người mới: đọc **[BAT-DAU.md](BAT-DAU.md)**.

## Thư mục

| Thư mục | Lệnh | Việc |
|---|---|---|
| `0-bat-dau/` | `/ketoan` | Cửa vào: menu, setup công ty, cuối ngày, cuối tháng, thuế, đặt lịch |
| `1-kho-gia-thanh/` | `/doi-ton-kho`, `/chay-gia-thanh` | Viết riêng cho MISA SME (tồn kho, giá xuất kho bình quân) |
| `2-ke-toan/` | `/doi-soat`, `/khoa-so-cuoi-ky`, `/dinh-khoan`, `/bao-cao-tai-chinh`, thuế, lương… | 12 skill từ [nguyenvansuai/skill-ketoan-tai-chinh](https://github.com/nguyenvansuai/skill-ketoan-tai-chinh) (MIT, xem `2-ke-toan/LICENSE-goc.txt`) |
| `engine/` | — | `excel_sang_csv.py`: đọc .xlsx bằng thư viện chuẩn Python, không cần cài gì |
| `templates/` | — | `ketoan.json`, `CLAUDE.md` chép vào thư mục mỗi công ty |

## Cài

```bash
bash install.sh
```

Tạo lối tắt `~/.ketoan`, nối các skill vào `~/.claude/skills`, tạo thư mục `~/KeToan`. Sau đó mở Claude Code ở `~/KeToan/<công ty>` và gõ `/ketoan setup`.

## Cập nhật bộ skill gốc

```bash
git -C _nguon/skill-ketoan-tai-chinh pull && rsync -a --delete --exclude LICENSE-goc.txt _nguon/skill-ketoan-tai-chinh/skills/ 2-ke-toan/
```

(`_nguon/` chỉ dùng để cập nhật; không cần gửi kèm khi chia sẻ bộ cài.)

## Thêm việc riêng
Có Vubuild: `/vu-agents skill` để tạo skill mới vào `3-viec-rieng/<tên>/`, kèm 1 ví dụ có đáp án để kiểm tra, rồi chạy lại `install.sh`.

## Trạng thái
- `/doi-ton-kho`, `/chay-gia-thanh` mới thử trên số liệu giả; cần file MISA thật để chốt cách ghép cột.
- Giá xuất kho nhập trước xuất trước và theo định mức: chưa có.
