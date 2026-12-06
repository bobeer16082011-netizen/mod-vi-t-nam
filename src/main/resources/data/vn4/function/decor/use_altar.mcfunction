scoreboard players set #lp vn4 0
execute on target if items entity @s weapon.mainhand minecraft:flint_and_steel run scoreboard players set #lp vn4 1
execute if score #lp vn4 matches 1 if entity @s[tag=vn_incense] run return run execute on target run title @s actionbar {"text":"Nhang đang cháy rồi","color":"gray"}
execute if score #lp vn4 matches 1 run function vn4:altar/light
execute if score #lp vn4 matches 0 unless entity @s[tag=vn_incense] run return run execute on target run title @s actionbar {"text":"Cầm bật lửa chuột phải vào bàn thờ để thắp nhang cầu may","color":"gray"}
execute on target run function vn4:decor/do_altar
