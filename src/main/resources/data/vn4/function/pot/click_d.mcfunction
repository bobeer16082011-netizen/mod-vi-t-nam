execute if entity @s[tag=vn_ready] run return run function vn4:pot/collect
execute if entity @s[tag=vn_cooking] run return run function vn4:pot/wait
scoreboard players set #hc vn4 0
execute on target if items entity @s weapon.mainhand #minecraft:fishes[!minecraft:custom_model_data] store result score #hc vn4 run data get entity @s SelectedItem.count
execute if score #hc vn4 matches 2.. run return run function vn4:pot/to_lau
execute if score #hc vn4 matches 1 run return run execute on target run function vn4:pot/start_ca_kho1
execute on target run title @s actionbar {"text":"Cầm 1 con cá bất kỳ trên tay để kho Cá kho tộ, hoặc cầm 2 con để làm Nồi lẩu","color":"gold"}
