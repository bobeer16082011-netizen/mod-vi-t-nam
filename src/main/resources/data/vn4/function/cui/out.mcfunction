tag @s remove vn_lit
kill @e[type=minecraft:item_display,tag=vn_fire,distance=..0.6,limit=1,sort=nearest]
execute positioned ~ ~0.5 ~ as @e[type=minecraft:item_display,tag=vn_cui_d,distance=..0.6,limit=1,sort=nearest] run function vn4:cui/model_tan
execute if block ~ ~ ~ minecraft:light run setblock ~ ~ ~ minecraft:air
playsound minecraft:block.fire.extinguish block @a ~ ~ ~ 0.8 1
particle minecraft:smoke ~ ~0.6 ~ 0.15 0.2 0.15 0.02 12 normal
tellraw @a[distance=..16] [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bó củi đã tự tắt. Dùng bật lửa để nhóm lại.","color":"gray","bold":false}]
