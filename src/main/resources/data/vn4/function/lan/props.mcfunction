tag @s remove vn_lan_new
scoreboard players set @s vn4pot 180
summon minecraft:item_display ~ ~ ~ {Tags:["vn_lan_d","vn_new","vn_lan_fig"],item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[2.2f,2.2f,2.2f],translation:[0f,1.1f,0f]},item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["lan_dance"]}}}}
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation set from entity @s Rotation
data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] Rotation[1] set value 0f
tag @e[type=minecraft:item_display,tag=vn_new] remove vn_new
summon minecraft:text_display ~ ~3.3 ~ {Tags:["vn_lan_d"],billboard:"center",background:0,shadow:1b,text:{text:"Đoàn múa lân",color:"gold",bold:true},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1.3f,1.3f,1.3f],translation:[0f,0f,0f]}}
execute positioned ^2.9 ^ ^-0.2 run function vn4:lan/nhac
