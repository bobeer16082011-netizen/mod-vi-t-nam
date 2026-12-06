scoreboard players remove #steps vn4 1
execute unless block ~ ~ ~ #minecraft:replaceable positioned ^ ^ ^-0.1 run return run function vn4:decor/found
execute if score #steps vn4 matches 1.. positioned ^ ^ ^0.1 run function vn4:decor/ray
