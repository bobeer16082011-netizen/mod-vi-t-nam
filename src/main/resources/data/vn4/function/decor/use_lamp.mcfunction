scoreboard players set #lp vn4 0
execute on target if items entity @s weapon.mainhand minecraft:flint_and_steel run scoreboard players set #lp vn4 1
execute on target unless items entity @s weapon.mainhand * run scoreboard players set #lp vn4 2
execute if score #lp vn4 matches 1 if entity @s[tag=vn_lit] run return run function vn4:decor/lamp_already
execute if score #lp vn4 matches 1 run return run function vn4:decor/lamp_on
execute if score #lp vn4 matches 2 if entity @s[tag=vn_lit] run return run function vn4:decor/lamp_off
execute on target run title @s actionbar {"text":"Dùng bật lửa (flint and steel) chuột phải vào đèn để thắp sáng","color":"gold"}
