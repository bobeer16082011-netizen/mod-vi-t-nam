$summon minecraft:interaction ~ ~$(topy) ~ {width:1.06f,height:0.7f,response:1b,Tags:["vn_decor","vn_hit","vn_top","vn_newi","vn_t_$(id)"]}
$summon minecraft:item_display ~ ~$(top5) ~ {Tags:["vn_decor","vn_top_d","vn_new","vn_t_$(id)"],item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[$(sc)f,$(sc)f,$(sc)f],translation:[0f,$(ty)f,$(tz)f]},item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_data":{vietnam:"$(id)"},"minecraft:custom_model_data":{strings:["$(id)"]}}}}
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation set from entity @s Rotation
execute store result score #yaw vn4 run data get entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[0]
scoreboard players add #yaw vn4 945
scoreboard players operation #yaw vn4 /= #90 vn4
scoreboard players operation #yaw vn4 %= #4 vn4
scoreboard players operation #yaw vn4 *= #90 vn4
scoreboard players remove #yaw vn4 180
execute store result entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[0] float 1 run scoreboard players get #yaw vn4
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[1] set value 0f
execute if score #alt vn4 matches 1 positioned ~ ~0.5 ~ run data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation set from entity @e[type=minecraft:item_display,tag=vn_t_ban_tho,tag=!vn_top_d,distance=..0.6,limit=1,sort=nearest] Rotation
execute if score #act vn4 matches 1 run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_act
function vn4:decor/placed
tag @e[type=minecraft:interaction,tag=vn_newi] remove vn_newi
tag @e[type=minecraft:item_display,tag=vn_new] remove vn_new
$execute unless entity @s[gamemode=creative] run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"$(id)"}] 1
playsound minecraft:block.wood.place block @a ~ ~ ~ 1 1
$execute unless entity @s[gamemode=creative] run clear @s vn4:$(id) 1
