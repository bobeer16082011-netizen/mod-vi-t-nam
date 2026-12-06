execute on target unless entity @s[gamemode=creative] run clear @s #minecraft:fishes[!minecraft:custom_model_data] 2
tag @s remove vn_t_noi_dat
tag @s remove vn_potd
tag @s add vn_t_noi_lau
scoreboard players set @s vn4pot 6
execute positioned ~ ~0.5 ~ as @e[type=minecraft:item_display,tag=vn_t_noi_dat,distance=..0.6,limit=1,sort=nearest] run function vn4:pot/to_lau_d
playsound minecraft:block.brewing_stand.brew block @a ~ ~ ~ 1 1
particle minecraft:cloud ~ ~1 ~ 0.25 0.2 0.25 0.02 10 normal
execute on target run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bạn bỏ 2 con cá vào Nồi đất: thành Nồi lẩu (6 suất). Chuột phải để ăn.","color":"gold","bold":false}]
