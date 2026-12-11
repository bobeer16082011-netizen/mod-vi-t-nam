# tools

Các script ở đây là công cụ **một lần** dùng để chuyển bản datapack cũ (hàm `.mcfunction`, 8.x) sang mã Java (9.0.0):

- `snbt.py`, `gen_decor.py`, `gen_items.py`, `gen_extra.py`: sinh `Decor.java`, `ItemData.java`, mô hình khối, công thức, sách...
  Chúng cần thư mục `data/vn4/function` của bản cũ, nay đã xoá, nên **không chạy lại được** nếu không lấy lại bản cũ từ lịch sử git (commit 861d3c3 trở về trước).
- `apidump.txt`: danh sách lớp/hàm Minecraft cần dump cho CI `apidump`.

Từ 9.0.0, nguồn sự thật là mã Java trong `src/main/java` và JSON trong `src/main/resources`.

## Bộ đồ nội thất mới (9.1.0)

Các script này **chạy lại được** (cần Python + Pillow + numpy), do mình tự thiết kế, không dùng texture/mô hình của mod nào khác:

- `furn_tex.py`: vẽ texture 16x16 vật liệu (gỗ, tre, sơn mài, mây, vải, gốm...).
- `furn_pieces.py`: hình dáng từng món bằng các hộp (`PIECES` = món mới, `REDO` = đồ cũ vẽ lại).
- `furn_render.py`: bộ xem trước 3D đơn giản + tạo icon 2D.
- `furn.py`: sinh mô hình, blockstate, icon, công thức, loot, lang, tag, `Decor.java`. Chạy: `python3 tools/furn.py`.
- `check_assets.py`: kiểm tra blockstate/mô hình/texture/item có đủ và hợp lệ. Chạy: `python3 tools/check_assets.py`.
