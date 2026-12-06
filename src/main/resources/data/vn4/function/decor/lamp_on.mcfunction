tag @s add vn_lit
execute if block ~ ~1 ~ #minecraft:air run setblock ~ ~1 ~ minecraft:light[level=14]
summon minecraft:item_display ~ ~ ~ {Tags:["vn_decor","vn_fire"],item_display:"none",item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["lua_trai"]}}},brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[0.4f,0.4f,0.4f],translation:[0f,0.8f,0f]}}
playsound minecraft:item.flintandsteel.use block @a ~ ~ ~ 1 1
particle minecraft:flame ~ ~1.1 ~ 0.1 0.1 0.1 0.01 8 normal
execute on target run title @s actionbar {"text":"Đèn dầu đã thắp sáng","color":"gold"}
