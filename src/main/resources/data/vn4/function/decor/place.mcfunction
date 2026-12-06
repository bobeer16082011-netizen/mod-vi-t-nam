$execute align xyz positioned ~0.5 ~ ~0.5 run summon minecraft:interaction ~ ~ ~ {width:$(w)f,height:$(h)f,response:1b,Tags:["vn_decor","vn_hit","vn_newi","vn_t_$(id)"]}
$execute align xyz positioned ~0.5 ~0.5 ~0.5 run summon minecraft:item_display ~ ~ ~ {Tags:["vn_decor","vn_new","vn_t_$(id)"],item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[$(sc)f,$(sc)f,$(sc)f],translation:[0f,$(ty)f,$(tz)f]},item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_data":{vietnam:"$(id)"},"minecraft:custom_model_data":{strings:["$(id)"]}}}}
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation set from entity @s Rotation
execute store result score #yaw vn4 run data get entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[0]
scoreboard players add #yaw vn4 945
scoreboard players operation #yaw vn4 /= #90 vn4
scoreboard players operation #yaw vn4 %= #4 vn4
scoreboard players operation #yaw vn4 *= #90 vn4
scoreboard players remove #yaw vn4 180
execute store result entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[0] float 1 run scoreboard players get #yaw vn4
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[1] set value 0f
execute if score #solid vn4 matches 1 align xyz run setblock ~ ~ ~ minecraft:barrier
execute if score #solid vn4 matches 1 run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_solid
execute if score #act vn4 matches 1 run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_act
function vn4:decor/placed
tag @e[type=minecraft:interaction,tag=vn_newi] remove vn_newi
tag @e[type=minecraft:item_display,tag=vn_new] remove vn_new
$execute unless entity @s[gamemode=creative] run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"$(id)"}] 1
playsound minecraft:block.wood.place block @a ~ ~ ~ 1 1
