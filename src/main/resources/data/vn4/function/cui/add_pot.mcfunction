execute if entity @s[tag=vn_haspot] run return run function vn4:cui/m_haspot
execute on target unless entity @s[gamemode=creative] run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"noi_lau"}] 1
tag @s add vn_haspot
execute if entity @s[tag=vn_lit] as @e[type=minecraft:item_display,tag=vn_fire,distance=..0.6,limit=1,sort=nearest] run data modify entity @s transformation set value {left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[0.6f,0.6f,0.6f],translation:[0f,0.4f,0f]}
scoreboard players set @s vn4pot 6
data modify entity @s height set value 0.9f
execute positioned ~ ~0.5 ~ run summon minecraft:item_display ~ ~ ~ {Tags:["vn_decor","vn_cui_p"],item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1.0f,1.0f,1.0f],translation:[0f,0.38f,0f]},item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["noi_lau"]}}}}
playsound minecraft:block.stone.place block @a ~ ~ ~ 1 0.8
execute on target run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã đặt nồi lẩu lên củi. Nhóm lửa rồi chuột phải vào củi (tay không) để ăn lẩu, mỗi lần một suất.","color":"yellow","bold":false}]
