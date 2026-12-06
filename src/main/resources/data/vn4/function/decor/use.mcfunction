scoreboard players set @s vn4put 0
execute unless data entity @s SelectedItem run return run function vn4:decor/use_fallback
execute if data entity @s SelectedItem.components."minecraft:custom_data"{vietnam:"li_xi"} run return run function vn4:lixi/open
execute unless data entity @s SelectedItem.components."minecraft:custom_data".decor run return 0
data modify storage vn4:tmp id set from entity @s SelectedItem.components."minecraft:custom_data".vietnam
function vn4:decor/start
