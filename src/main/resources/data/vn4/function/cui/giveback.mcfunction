scoreboard players set #got vn4 1
execute unless entity @s[gamemode=creative] run function vn4:item/cui
execute unless entity @s[gamemode=creative] if score #gpot vn4 matches 1 run function vn4:item/noi_dat
execute unless entity @s[gamemode=creative] if score #gpot vn4 matches 2 run function vn4:item/noi_lau
