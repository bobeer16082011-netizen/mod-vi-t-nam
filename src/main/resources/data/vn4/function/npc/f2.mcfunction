execute as @e[type=minecraft:item_display,tag=vn_odo_fig] run data modify entity @s item set value {id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["npc_odo_2"]}}}
execute as @e[type=minecraft:item_display,tag=vn_thuong_fig] run data modify entity @s item set value {id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["npc_thuong_2"]}}}
execute as @e[type=minecraft:item_display,tag=vn_lan_fig] run data modify entity @s item set value {id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["lan_dance_2"]}}}
execute as @e[type=minecraft:item_display,tag=vn_lan_fig2] run data modify entity @s item set value {id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["lan_nhac_2"]}}}
execute as @e[type=minecraft:interaction,tag=vn_lan] at @s run function vn4:lan/beat_2
