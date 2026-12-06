execute positioned ~ ~0.5 ~ as @e[type=minecraft:item_display,tag=vn_t_noi_lau,distance=..0.6,limit=1,sort=nearest] run function vn4:pot/to_dat_d
tag @s remove vn_t_noi_lau
tag @s add vn_t_noi_dat
tag @s add vn_potd
execute on target run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Nồi lẩu đã hết sạch, nồi trở lại thành Nồi đất.","color":"gray","bold":false}]
