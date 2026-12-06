function vn4:decor/pick_id
scoreboard players set #got vn4 0
execute if entity @s[tag=vn_t_noi_lau] if score @s vn4pot matches ..0 run data modify storage vn4:tmp id set value "noi_dat"
execute on attacker run function vn4:decor/giveback with storage vn4:tmp
execute if score #got vn4 matches 0 as @p run function vn4:decor/giveback with storage vn4:tmp
execute if entity @s[tag=vn_lit] if block ~ ~1 ~ minecraft:light run setblock ~ ~1 ~ minecraft:air
execute if entity @s[tag=vn_lit] run kill @e[type=minecraft:item_display,tag=vn_fire,distance=..0.6,limit=1,sort=nearest]
execute positioned ~ ~0.5 ~ run kill @e[type=minecraft:item_display,tag=vn_top_d,distance=..0.6,limit=1,sort=nearest]
playsound minecraft:block.wood.break block @a ~ ~ ~ 1 1
kill @s
