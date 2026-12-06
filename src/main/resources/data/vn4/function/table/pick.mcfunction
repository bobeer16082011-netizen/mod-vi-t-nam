execute positioned ~ ~0.5 ~ run kill @e[type=minecraft:item_display,tag=vn_table_d,distance=..0.6,limit=1,sort=nearest]
setblock ~ ~ ~ minecraft:air
scoreboard players set #got vn4 0
execute on attacker run function vn4:table/giveback
execute if score #got vn4 matches 0 as @p run function vn4:table/giveback
playsound minecraft:block.wood.break block @a ~ ~ ~ 1 1
kill @s
