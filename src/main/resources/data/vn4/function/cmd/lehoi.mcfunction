execute if score @s lehoi matches 1..5 run function vn4:cmd/lehoi_do
execute if score @s lehoi matches 9 run function vn4:admin/force_off
execute unless score @s lehoi matches 1..5 unless score @s lehoi matches 9 run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Thử lễ hội: /trigger lehoi set 1 (Tết) 2 (Đoan Ngọ) 3 (Trung Thu) 4 (Ông Táo) 5 (Giao thừa). Tắt: set 9.","color":"gray","bold":false}]
scoreboard players set @s lehoi 0
scoreboard players enable @s lehoi
