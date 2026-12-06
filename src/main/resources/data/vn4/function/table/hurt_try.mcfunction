scoreboard players set #pl vn4 0
execute on attacker if entity @s[type=minecraft:player] run scoreboard players set #pl vn4 1
execute if score #pl vn4 matches 1 run function vn4:hit/villager
