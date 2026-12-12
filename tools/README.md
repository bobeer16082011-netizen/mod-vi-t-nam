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

## Dựng mô hình kiểu Blockbench (9.2.0)

- `bbgen.py`: dựng mô hình từ danh sách hộp: mỗi mô hình một texture riêng 32x32 (phức tạp hơn thì 64/128), UV tự chia không chồng chéo, tô có đổ bóng, viền sáng cạnh trên/trái, viền tối cạnh dưới/phải, bỏ mặt bị che. Góc xoay làm tròn về -45/-22.5/0/22.5/45 (game chỉ cho các góc này).
- `furn_hand.py`: 10 mô hình dựng tay (ghế tựa, bàn trà, bình hoa đào đã dựng trong Blockbench 5.2.4; ghế đẩu, ghế dài, gối đệm, chậu cây, chum, trống đồng, cờ).
- `retex.py`: dựng lại texture cho mô hình có sẵn mà giữ hình khối (lấy màu trung bình từng mặt, xếp UV lại, tô bóng); texture động giữ số khung hình, mặt nước sôi có sóng và bọt. Đã dùng cho họ nồi (`noi_*`). Chạy: `python3 tools/retex.py block/noi_nau ...`.
- `jrender.py`: xem trước mọi mô hình JSON (uv, xoay, alpha) để so sánh trước/sau: `python3 tools/jrender.py block/ghe_tua -o anh.png`.
- `furn.py` nay dùng `bbgen` + `furn_hand`; bảng 16x16 vật liệu cũ (`furn_tex.py`) chỉ còn làm hoa văn nguồn.

## Tô màu pixel-art và dựng lại đợt 2 (9.3.0)

- `bbpal.json`: bảng màu 4 tông (tối, vừa, sáng, điểm sáng) cho mỗi vật liệu; `bbpaint.py`: tô theo hướng ánh sáng + hoa văn
  (vân gỗ, mắt tre, đan, men sứ, sơn bóng, mặt trống đồng...), viền sáng/tối chỉ trên mặt từ 4 texel. `bbgen.boxes_to_defs` đổi tên gạch cũ sang vật liệu mới.
- `furn_hand2.py`: mô hình dựng tay đợt 2 (ghế dài, mâm ngũ quả, trống đồng, thỏ ngọc, rổ tre, đèn dầu, ấm chén, bàn, tủ, phản, chõng,
  cây/cành đào-mai...). Chạy `python3 tools/furn.py` để sinh mô hình, texture, icon.
- `bbexport2.py <tên>`: in đoạn JS (VN2.q) để nạp mô hình vào Blockbench và chụp viewport kiểm tra tỉ lệ.
