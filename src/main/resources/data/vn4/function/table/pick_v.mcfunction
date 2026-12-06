execute positioned ~ ~0.5 ~ run kill @e[type=minecraft:item_display,tag=vn_tablev_d,distance=..0.7,limit=1,sort=nearest]
scoreboard players set #got vn4 0
execute on attacker run function vn4:table/giveback_p
execute if score #got vn4 matches 0 as @p[distance=..12] run function vn4:table/giveback_p
execute if score #got vn4 matches 0 run summon minecraft:item ~ ~0.4 ~ {Item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_name":{"text":"Bàn chế tạo Việt Nam","color":"gold","italic":false},"minecraft:lore":[{"text":"Chuột phải xuống đất để đặt bàn","color":"gray","italic":false},{"text":"Chuột phải vào bàn để mở bảng giao dịch chế tạo","color":"gray","italic":false},{"text":"Đánh vào bàn để nhặt lại","color":"gray","italic":false}],"minecraft:enchantment_glint_override":true,"minecraft:custom_data":{vietnam:"ban_che_tao",decor:1b},"minecraft:custom_model_data":{strings:["ban_che_tao_i"]}}}}
playsound minecraft:block.wood.break block @a ~ ~ ~ 1 1
kill @s
