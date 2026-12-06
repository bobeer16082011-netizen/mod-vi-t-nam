title @a actionbar [{"text":"GIAO THỪA","color":"dark_red","bold":true},{"text":" · Ngày cuối năm · pháo hoa suốt đêm","color":"yellow","bold":false}]
tellraw @a [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đêm Giao thừa! Pháo hoa bay từ mặt đất lên trời suốt đêm, rộ nhất lúc nửa đêm. Nhận bánh chưng và pháo hoa.","color":"white","bold":false}]
execute as @a at @s run playsound minecraft:entity.firework_rocket.twinkle master @s ~ ~ ~ 1 1
