execute if score @s vn4 matches 1.. run return run function vn4:cui/m_burning
scoreboard players set @s vn4 150
execute if score #act vn4 matches 2 on target run clear @s minecraft:fire_charge 1
tag @s add vn_lit
execute positioned ~ ~0.5 ~ as @e[type=minecraft:item_display,tag=vn_cui_d,distance=..0.6,limit=1,sort=nearest] run function vn4:cui/model_chay
execute unless entity @s[tag=vn_haspot] run summon minecraft:item_display ~ ~ ~ {Tags:["vn_decor","vn_fire"],item_display:"none",item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["lua_trai"]}}},brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[0.9f,0.9f,0.9f],translation:[0f,0.55f,0f]}}
execute if entity @s[tag=vn_haspot] run summon minecraft:item_display ~ ~ ~ {Tags:["vn_decor","vn_fire"],item_display:"none",item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["lua_trai"]}}},brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[0.6f,0.6f,0.6f],translation:[0f,0.4f,0f]}}
execute if block ~ ~ ~ minecraft:air run setblock ~ ~ ~ minecraft:light[level=13]
playsound minecraft:item.flintandsteel.use block @a ~ ~ ~ 1 1
particle minecraft:flame ~ ~0.3 ~ 0.2 0.1 0.2 0.02 12 normal
execute on target run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Củi đã cháy! Lửa sẽ tự tắt sau khoảng 2 phút rưỡi.","color":"gold","bold":false}]
