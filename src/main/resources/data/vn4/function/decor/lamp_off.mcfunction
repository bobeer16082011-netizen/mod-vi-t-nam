tag @s remove vn_lit
execute if block ~ ~1 ~ minecraft:light run setblock ~ ~1 ~ minecraft:air
kill @e[type=minecraft:item_display,tag=vn_fire,distance=..0.6,limit=1,sort=nearest]
playsound minecraft:block.fire.extinguish block @a ~ ~ ~ 0.6 1
particle minecraft:smoke ~ ~1.1 ~ 0.1 0.1 0.1 0.01 6 normal
execute on target run title @s actionbar {"text":"Bạn đã thổi tắt đèn","color":"gray"}
