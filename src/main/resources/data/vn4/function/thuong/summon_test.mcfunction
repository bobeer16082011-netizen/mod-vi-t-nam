execute if entity @e[tag=vn_thuong,distance=..48] run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Ông bán hàng đang ở gần bạn rồi (nhìn quanh).","color":"gray","bold":false}]
scoreboard players set #kind vn4 2
scoreboard players set #sp vn4 0
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^3 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^3 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^3 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^3 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^3 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^3 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^3 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^3 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^3 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^4 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^4 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^4 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^4 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^4 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^4 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^4 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^4 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^4 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^2 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^2 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^0 ^ ^2 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^2 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^2 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^2 ^ ^2 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^2 positioned ~ ~0 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^2 positioned ~ ~1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 rotated ~ 0 positioned ^-2 ^ ^2 positioned ~ ~-1 ~ run function vn4:odo/cand
execute if score #sp vn4 matches 0 run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Không tìm được chỗ trống gần bạn. Hãy ra chỗ thoáng hơn rồi thử lại.","color":"gray","bold":false}]
