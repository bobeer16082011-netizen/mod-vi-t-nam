scoreboard players set #act vn4 0
execute on target if data entity @s SelectedItem{id:"minecraft:flint_and_steel"} run scoreboard players set #act vn4 1
execute on target if data entity @s SelectedItem{id:"minecraft:fire_charge"} run scoreboard players set #act vn4 2
execute on target if data entity @s SelectedItem.components."minecraft:custom_data"{vietnam:"noi_lau"} run scoreboard players set #act vn4 3
execute on target if data entity @s SelectedItem.components."minecraft:custom_data"{vietnam:"noi_dat"} run scoreboard players set #act vn4 5
execute if score #act vn4 matches 1..2 run function vn4:cui/ignite
execute if score #act vn4 matches 3 run function vn4:cui/add_pot
execute if score #act vn4 matches 5 run function vn4:cui/need_lau
execute if score #act vn4 matches 0 run function vn4:cui/eat
data remove entity @s interaction
