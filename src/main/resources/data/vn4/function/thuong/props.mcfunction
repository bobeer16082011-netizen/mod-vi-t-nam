tag @s remove vn_thuong_new
summon minecraft:item_display ~ ~0.5 ~ {Tags:["vn_thuong_d","vn_new"],item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1.0f,1.0f,1.0f],translation:[0f,0f,0f]},item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["chieu"]}}}}
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation set from entity @s Rotation
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[1] set value 0f
tag @e[type=minecraft:item_display,tag=vn_new] remove vn_new
summon minecraft:item_display ~ ~ ~ {Tags:["vn_thuong_d","vn_new","vn_thuong_fig"],item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[0.9375f,0.9375f,0.9375f],translation:[0f,1.41f,0f]},item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["npc_thuong"]}}}}
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation set from entity @s Rotation
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[1] set value 0f
tag @e[type=minecraft:item_display,tag=vn_new] remove vn_new
summon minecraft:text_display ~ ~2.55 ~ {Tags:["vn_thuong_d"],billboard:"center",background:0,shadow:1b,text:{text:"Ông bán hàng",color:"green",bold:true},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1.3f,1.3f,1.3f],translation:[0f,0f,0f]}}
execute positioned ^1.8 ^ ^0.3 run function vn4:thuong/prop_a
execute positioned ^-1.8 ^ ^0.3 run function vn4:thuong/prop_b
