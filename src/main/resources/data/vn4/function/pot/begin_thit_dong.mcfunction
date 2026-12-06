tag @s add vn_cooking
tag @s add vn_full
tag @s add vn_dish_thit_dong
scoreboard players set @s vn4pot 15
scoreboard players operation @s vn4use = #n vn4
execute positioned ~ ~0.5 ~ as @e[type=minecraft:item_display,tag=vn_t_noi_nau,distance=..0.6,limit=1,sort=nearest] run function vn4:pot/model_soi_thit_dong
playsound minecraft:block.brewing_stand.brew block @a ~ ~ ~ 1 0.8
playsound minecraft:item.flintandsteel.use block @a ~ ~ ~ 1 1
