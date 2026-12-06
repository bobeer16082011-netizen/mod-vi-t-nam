execute store result score #dn vn4 run time query time
scoreboard players operation #dn vn4 /= #24000 vn4
scoreboard players operation #dn vn4 %= #7 vn4
execute if score #dn vn4 matches 0 run data modify storage vn4:tmp wd set value "Thứ Hai"
execute if score #dn vn4 matches 1 run data modify storage vn4:tmp wd set value "Thứ Ba"
execute if score #dn vn4 matches 2 run data modify storage vn4:tmp wd set value "Thứ Tư"
execute if score #dn vn4 matches 3 run data modify storage vn4:tmp wd set value "Thứ Năm"
execute if score #dn vn4 matches 4 run data modify storage vn4:tmp wd set value "Thứ Sáu"
execute if score #dn vn4 matches 5 run data modify storage vn4:tmp wd set value "Thứ Bảy"
execute if score #dn vn4 matches 6 run data modify storage vn4:tmp wd set value "Chủ Nhật"
execute if score #vs vn4 matches 0 run data modify storage vn4:tmp season set value "Xuân"
execute if score #vs vn4 matches 1 run data modify storage vn4:tmp season set value "Hạ"
execute if score #vs vn4 matches 2 run data modify storage vn4:tmp season set value "Thu"
execute if score #vs vn4 matches 3 run data modify storage vn4:tmp season set value "Đông"
playsound minecraft:item.book.page_turn player @s ~ ~ ~ 1 1
tellraw @s [{"text":"═══ ","color":"red","bold":false},{"text":"LỊCH VIỆT NAM","color":"gold","bold":true},{"text":" ═══","color":"red","bold":false}]
tellraw @s [{"text":"Hôm nay: ","color":"white","bold":false},{"nbt":"wd","storage":"vn4:tmp","color":"yellow","bold":true},{"text":" · ngày ","color":"white","bold":false},{"score":{"name":"#vd","objective":"vn4"},"color":"yellow"},{"text":"/","color":"white","bold":false},{"score":{"name":"#vlen","objective":"vn4"},"color":"yellow"},{"text":" của mùa ","color":"white","bold":false},{"nbt":"season","storage":"vn4:tmp","color":"green","bold":true},{"text":" · năm ","color":"white","bold":false},{"score":{"name":"#vyear","objective":"vn4"},"color":"yellow"}]
execute if score #force vn4 matches 1..5 run tellraw @s {"text":"(Đang bật chế độ thử lễ hội. Tắt: /trigger lehoi set 9)","color":"light_purple","bold":false}
scoreboard players set #best vn4 9999
scoreboard players set #bi vn4 0
scoreboard players set #anyt vn4 0
scoreboard players set #ts vn4 0
scoreboard players set #td vn4 1
function vn4:lich/until
scoreboard players operation #e1 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #fest vn4 matches 1 run scoreboard players set #isb vn4 0
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 1
scoreboard players set #ts vn4 0
scoreboard players set #td vn4 10
function vn4:lich/until
scoreboard players operation #e2 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 2
scoreboard players set #ts vn4 0
scoreboard players set #td vn4 20
function vn4:lich/until
scoreboard players operation #e3 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 3
scoreboard players set #ts vn4 1
scoreboard players set #td vn4 1
function vn4:lich/until
scoreboard players operation #e4 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 4
scoreboard players set #ts vn4 1
scoreboard players set #td vn4 5
function vn4:lich/until
scoreboard players operation #e5 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #fest vn4 matches 2 run scoreboard players set #isb vn4 0
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 5
scoreboard players set #ts vn4 2
scoreboard players set #td vn4 2
function vn4:lich/until
scoreboard players operation #e6 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 6
scoreboard players set #ts vn4 2
scoreboard players set #td vn4 5
function vn4:lich/until
scoreboard players operation #e7 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 7
scoreboard players set #ts vn4 2
scoreboard players set #td vn4 15
function vn4:lich/until
scoreboard players operation #e8 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #fest vn4 matches 3 run scoreboard players set #isb vn4 0
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 8
scoreboard players set #ts vn4 3
scoreboard players set #td vn4 8
function vn4:lich/until
scoreboard players operation #e9 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 9
scoreboard players set #ts vn4 3
scoreboard players set #td vn4 23
function vn4:lich/until
scoreboard players operation #e10 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #fest vn4 matches 4 run scoreboard players set #isb vn4 0
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 10
scoreboard players set #ts vn4 3
scoreboard players operation #td vn4 = #vlen vn4
function vn4:lich/until
scoreboard players operation #e11 vn4 = #out vn4
scoreboard players set #isb vn4 0
execute if score #out vn4 matches 1.. if score #out vn4 < #best vn4 run scoreboard players set #isb vn4 1
execute if score #fest vn4 matches 5 run scoreboard players set #isb vn4 0
execute if score #isb vn4 matches 1 run scoreboard players operation #best vn4 = #out vn4
execute if score #isb vn4 matches 1 run scoreboard players set #bi vn4 11
execute if score #fest vn4 matches 1 run tellraw @s [{"text":"★ Hôm nay là ngày lễ: ","color":"light_purple","bold":true},{"text":"Tết Nguyên Đán","color":"red","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #fest vn4 matches 1 run scoreboard players set #anyt vn4 1
execute if score #e2 vn4 matches 0 run tellraw @s [{"text":"★ Hôm nay là ngày: ","color":"light_purple","bold":true},{"text":"Rằm tháng Giêng (Tết Nguyên Tiêu)","color":"yellow","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #e2 vn4 matches 0 run scoreboard players set #anyt vn4 1
execute if score #e3 vn4 matches 0 run tellraw @s [{"text":"★ Hôm nay là ngày: ","color":"light_purple","bold":true},{"text":"Giỗ Tổ Hùng Vương","color":"gold","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #e3 vn4 matches 0 run scoreboard players set #anyt vn4 1
execute if score #e4 vn4 matches 0 run tellraw @s [{"text":"★ Hôm nay là ngày: ","color":"light_purple","bold":true},{"text":"Thống nhất đất nước · Quốc tế Lao động (30/4 - 1/5)","color":"red","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #e4 vn4 matches 0 run scoreboard players set #anyt vn4 1
execute if score #fest vn4 matches 2 run tellraw @s [{"text":"★ Hôm nay là ngày lễ: ","color":"light_purple","bold":true},{"text":"Tết Đoan Ngọ","color":"green","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #fest vn4 matches 2 run scoreboard players set #anyt vn4 1
execute if score #e6 vn4 matches 0 run tellraw @s [{"text":"★ Hôm nay là ngày: ","color":"light_purple","bold":true},{"text":"Quốc khánh (2/9)","color":"red","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #e6 vn4 matches 0 run scoreboard players set #anyt vn4 1
execute if score #e7 vn4 matches 0 run tellraw @s [{"text":"★ Hôm nay là ngày: ","color":"light_purple","bold":true},{"text":"Lễ Vu Lan (Rằm tháng 7)","color":"light_purple","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #e7 vn4 matches 0 run scoreboard players set #anyt vn4 1
execute if score #fest vn4 matches 3 run tellraw @s [{"text":"★ Hôm nay là ngày lễ: ","color":"light_purple","bold":true},{"text":"Tết Trung Thu","color":"gold","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #fest vn4 matches 3 run scoreboard players set #anyt vn4 1
execute if score #e9 vn4 matches 0 run tellraw @s [{"text":"★ Hôm nay là ngày: ","color":"light_purple","bold":true},{"text":"Ngày Nhà giáo Việt Nam (20/11)","color":"aqua","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #e9 vn4 matches 0 run scoreboard players set #anyt vn4 1
execute if score #fest vn4 matches 4 run tellraw @s [{"text":"★ Hôm nay là ngày lễ: ","color":"light_purple","bold":true},{"text":"Ông Công Ông Táo","color":"yellow","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #fest vn4 matches 4 run scoreboard players set #anyt vn4 1
execute if score #fest vn4 matches 5 run tellraw @s [{"text":"★ Hôm nay là ngày lễ: ","color":"light_purple","bold":true},{"text":"Giao thừa (đêm cuối năm)","color":"dark_red","bold":true},{"text":"!","color":"light_purple","bold":true}]
execute if score #fest vn4 matches 5 run scoreboard players set #anyt vn4 1
execute if score #anyt vn4 matches 0 run tellraw @s {"text":"Hôm nay là một ngày thường, chưa có lễ hội.","color":"gray","bold":false}
execute if score #fest vn4 matches 1..5 run tellraw @s {"text":"Nhận quà lễ hội: gõ /trigger quale (nếu chưa nhận).","color":"yellow","bold":false}
execute if score #bi vn4 matches 1 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Tết Nguyên Đán","color":"red","bold":true},{"text":" (mùa Xuân, ngày 1) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 2 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Rằm tháng Giêng (Tết Nguyên Tiêu)","color":"yellow","bold":true},{"text":" (mùa Xuân, ngày 10) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 3 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Giỗ Tổ Hùng Vương","color":"gold","bold":true},{"text":" (mùa Xuân, ngày 20) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 4 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Thống nhất đất nước · Quốc tế Lao động (30/4 - 1/5)","color":"red","bold":true},{"text":" (mùa Hạ, ngày 1) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 5 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Tết Đoan Ngọ","color":"green","bold":true},{"text":" (mùa Hạ, ngày 5) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 6 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Quốc khánh (2/9)","color":"red","bold":true},{"text":" (mùa Thu, ngày 2) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 7 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Lễ Vu Lan (Rằm tháng 7)","color":"light_purple","bold":true},{"text":" (mùa Thu, ngày 5) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 8 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Tết Trung Thu","color":"gold","bold":true},{"text":" (mùa Thu, ngày 15) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 9 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Ngày Nhà giáo Việt Nam (20/11)","color":"aqua","bold":true},{"text":" (mùa Đông, ngày 8) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 10 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Ông Công Ông Táo","color":"yellow","bold":true},{"text":" (mùa Đông, ngày 23) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #bi vn4 matches 11 run tellraw @s [{"text":"Sắp tới: ","color":"white","bold":true},{"text":"Giao thừa (đêm cuối năm)","color":"dark_red","bold":true},{"text":" (cuối mùa Đông) — còn ","color":"white","bold":false},{"score":{"name":"#best","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
tellraw @s {"text":"Các ngày lễ trong năm:","color":"gold","bold":false}
execute if score #fest vn4 matches 1 run tellraw @s [{"text":"  ▸ Tết Nguyên Đán","color":"red","bold":false},{"text":" (mùa Xuân, ngày 1): ","color":"gray","bold":false},{"text":"đang diễn ra!","color":"light_purple","bold":true}]
execute unless score #fest vn4 matches 1 run tellraw @s [{"text":"  ▸ Tết Nguyên Đán","color":"red","bold":false},{"text":" (mùa Xuân, ngày 1): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e1","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #e2 vn4 matches 0 run tellraw @s [{"text":"  ▸ Rằm tháng Giêng (Tết Nguyên Tiêu)","color":"yellow","bold":false},{"text":" (mùa Xuân, ngày 10): ","color":"gray","bold":false},{"text":"hôm nay!","color":"light_purple","bold":true}]
execute if score #e2 vn4 matches 1.. run tellraw @s [{"text":"  ▸ Rằm tháng Giêng (Tết Nguyên Tiêu)","color":"yellow","bold":false},{"text":" (mùa Xuân, ngày 10): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e2","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #e3 vn4 matches 0 run tellraw @s [{"text":"  ▸ Giỗ Tổ Hùng Vương","color":"gold","bold":false},{"text":" (mùa Xuân, ngày 20): ","color":"gray","bold":false},{"text":"hôm nay!","color":"light_purple","bold":true}]
execute if score #e3 vn4 matches 1.. run tellraw @s [{"text":"  ▸ Giỗ Tổ Hùng Vương","color":"gold","bold":false},{"text":" (mùa Xuân, ngày 20): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e3","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #e4 vn4 matches 0 run tellraw @s [{"text":"  ▸ Thống nhất đất nước · Quốc tế Lao động (30/4 - 1/5)","color":"red","bold":false},{"text":" (mùa Hạ, ngày 1): ","color":"gray","bold":false},{"text":"hôm nay!","color":"light_purple","bold":true}]
execute if score #e4 vn4 matches 1.. run tellraw @s [{"text":"  ▸ Thống nhất đất nước · Quốc tế Lao động (30/4 - 1/5)","color":"red","bold":false},{"text":" (mùa Hạ, ngày 1): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e4","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #fest vn4 matches 2 run tellraw @s [{"text":"  ▸ Tết Đoan Ngọ","color":"green","bold":false},{"text":" (mùa Hạ, ngày 5): ","color":"gray","bold":false},{"text":"đang diễn ra!","color":"light_purple","bold":true}]
execute unless score #fest vn4 matches 2 run tellraw @s [{"text":"  ▸ Tết Đoan Ngọ","color":"green","bold":false},{"text":" (mùa Hạ, ngày 5): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e5","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #e6 vn4 matches 0 run tellraw @s [{"text":"  ▸ Quốc khánh (2/9)","color":"red","bold":false},{"text":" (mùa Thu, ngày 2): ","color":"gray","bold":false},{"text":"hôm nay!","color":"light_purple","bold":true}]
execute if score #e6 vn4 matches 1.. run tellraw @s [{"text":"  ▸ Quốc khánh (2/9)","color":"red","bold":false},{"text":" (mùa Thu, ngày 2): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e6","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #e7 vn4 matches 0 run tellraw @s [{"text":"  ▸ Lễ Vu Lan (Rằm tháng 7)","color":"light_purple","bold":false},{"text":" (mùa Thu, ngày 5): ","color":"gray","bold":false},{"text":"hôm nay!","color":"light_purple","bold":true}]
execute if score #e7 vn4 matches 1.. run tellraw @s [{"text":"  ▸ Lễ Vu Lan (Rằm tháng 7)","color":"light_purple","bold":false},{"text":" (mùa Thu, ngày 5): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e7","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #fest vn4 matches 3 run tellraw @s [{"text":"  ▸ Tết Trung Thu","color":"gold","bold":false},{"text":" (mùa Thu, ngày 15): ","color":"gray","bold":false},{"text":"đang diễn ra!","color":"light_purple","bold":true}]
execute unless score #fest vn4 matches 3 run tellraw @s [{"text":"  ▸ Tết Trung Thu","color":"gold","bold":false},{"text":" (mùa Thu, ngày 15): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e8","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #e9 vn4 matches 0 run tellraw @s [{"text":"  ▸ Ngày Nhà giáo Việt Nam (20/11)","color":"aqua","bold":false},{"text":" (mùa Đông, ngày 8): ","color":"gray","bold":false},{"text":"hôm nay!","color":"light_purple","bold":true}]
execute if score #e9 vn4 matches 1.. run tellraw @s [{"text":"  ▸ Ngày Nhà giáo Việt Nam (20/11)","color":"aqua","bold":false},{"text":" (mùa Đông, ngày 8): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e9","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #fest vn4 matches 4 run tellraw @s [{"text":"  ▸ Ông Công Ông Táo","color":"yellow","bold":false},{"text":" (mùa Đông, ngày 23): ","color":"gray","bold":false},{"text":"đang diễn ra!","color":"light_purple","bold":true}]
execute unless score #fest vn4 matches 4 run tellraw @s [{"text":"  ▸ Ông Công Ông Táo","color":"yellow","bold":false},{"text":" (mùa Đông, ngày 23): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e10","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
execute if score #fest vn4 matches 5 run tellraw @s [{"text":"  ▸ Giao thừa (đêm cuối năm)","color":"dark_red","bold":false},{"text":" (cuối mùa Đông): ","color":"gray","bold":false},{"text":"đang diễn ra!","color":"light_purple","bold":true}]
execute unless score #fest vn4 matches 5 run tellraw @s [{"text":"  ▸ Giao thừa (đêm cuối năm)","color":"dark_red","bold":false},{"text":" (cuối mùa Đông): ","color":"gray","bold":false},{"text":"còn ","color":"white","bold":false},{"score":{"name":"#e11","objective":"vn4"},"color":"yellow"},{"text":" ngày","color":"white","bold":false}]
tellraw @s {"text":"Ngày tính theo lịch trong game (Bốn Mùa). Số ngày còn lại là ước tính theo độ dài mùa hiện tại.","color":"gray","bold":false}
