execute align xyz if entity @e[type=minecraft:interaction,tag=vn_cui,dx=0,dy=0,dz=0] run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Ô này đã có bó củi rồi.","color":"gray","bold":false}]
execute align xyz if block ~ ~-1 ~ #minecraft:replaceable run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Hãy đặt bó củi lên mặt đất hoặc một khối vững chắc.","color":"gray","bold":false}]
execute align xyz positioned ~0.5 ~ ~0.5 run summon minecraft:interaction ~ ~ ~ {width:0.9f,height:0.5f,response:1b,Tags:["vn_decor","vn_cui","vn_new"]}
execute align xyz positioned ~0.5 ~0.5 ~0.5 run summon minecraft:item_display ~ ~ ~ {Tags:["vn_decor","vn_cui_d","vn_new"],item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1.0f,1.0f,1.0f],translation:[0f,0f,0f]},item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["cui"]}}}}
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation set from entity @s Rotation
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[1] set value 0f
scoreboard players set @e[type=minecraft:interaction,tag=vn_new] vn4 0
scoreboard players set @e[type=minecraft:interaction,tag=vn_new] vn4pot 0
tag @e[tag=vn_new] remove vn_new
execute unless entity @s[gamemode=creative] run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"cui"}] 1
playsound minecraft:block.wood.place block @a ~ ~ ~ 1 1
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã đặt bó củi. Cầm bật lửa chuột phải vào củi để nhóm lửa (củi tự tắt sau ít phút). Đánh vào củi để nhặt lại.","color":"yellow","bold":false}]
