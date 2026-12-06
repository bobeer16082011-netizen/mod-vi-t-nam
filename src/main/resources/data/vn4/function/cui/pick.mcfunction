kill @e[type=minecraft:item_display,tag=vn_fire,distance=..0.6,limit=1,sort=nearest]
execute if block ~ ~ ~ minecraft:light run setblock ~ ~ ~ minecraft:air
scoreboard players set #gpot vn4 0
execute if entity @s[tag=vn_haspot] run scoreboard players set #gpot vn4 1
execute if entity @s[tag=vn_haspot] if score @s vn4pot matches 6 run scoreboard players set #gpot vn4 2
execute positioned ~ ~0.5 ~ run kill @e[type=minecraft:item_display,tag=vn_cui_d,distance=..0.6,limit=1,sort=nearest]
execute positioned ~ ~0.5 ~ run kill @e[type=minecraft:item_display,tag=vn_cui_p,distance=..0.6,limit=1,sort=nearest]
scoreboard players set #got vn4 0
execute on attacker run function vn4:cui/giveback
execute if score #got vn4 matches 0 as @p run function vn4:cui/giveback
playsound minecraft:block.wood.break block @a ~ ~ ~ 1 1
kill @s
