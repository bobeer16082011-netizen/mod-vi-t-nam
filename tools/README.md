# tools

Các script ở đây là công cụ **một lần** dùng để chuyển bản datapack cũ (hàm `.mcfunction`, 8.x) sang mã Java (9.0.0):

- `snbt.py`, `gen_decor.py`, `gen_items.py`, `gen_extra.py`: sinh `Decor.java`, `ItemData.java`, mô hình khối, công thức, sách...
  Chúng cần thư mục `data/vn4/function` của bản cũ, nay đã xoá, nên **không chạy lại được** nếu không lấy lại bản cũ từ lịch sử git (commit 861d3c3 trở về trước).
- `apidump.txt`: danh sách lớp/hàm Minecraft cần dump cho CI `apidump`.

Từ 9.0.0, nguồn sự thật là mã Java trong `src/main/java` và JSON trong `src/main/resources`.
