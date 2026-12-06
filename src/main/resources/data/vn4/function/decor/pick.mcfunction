function vn4:decor/pick_id
execute if entity @s[tag=vn_top] run return run function vn4:decor/pick_top
execute if entity @s[tag=vn_full] run return run function vn4:pot/no_pick
execute if entity @s[tag=vn_tbl] positioned ~-0.3 ~ ~-0.3 if entity @e[type=minecraft:interaction,tag=vn_top,dx=0.6,dy=2.5,dz=0.6] run return run function vn4:decor/table_busy
scoreboard players set #got vn4 0
execute if entity @s[tag=vn_t_noi_lau] if score @s vn4pot matches ..0 run data modify storage vn4:tmp id set value "noi_dat"
execute on attacker run function vn4:decor/giveback with storage vn4:tmp
execute if score #got vn4 matches 0 as @p run function vn4:decor/giveback with storage vn4:tmp
execute if entity @s[tag=vn_lit] if block ~ ~1 ~ minecraft:light run setblock ~ ~1 ~ minecraft:air
execute if entity @s[tag=vn_lit] run kill @e[type=minecraft:item_display,tag=vn_fire,distance=..0.6,limit=1,sort=nearest]
execute positioned ~ ~0.5 ~ run kill @e[type=minecraft:item_display,tag=vn_decor,tag=!vn_top_d,distance=..0.6,limit=1,sort=nearest]
execute if entity @s[tag=vn_solid] if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air
execute if entity @s[tag=vn_jb] run setblock ~ ~ ~ minecraft:air
execute positioned ~-0.4 ~-0.1 ~-0.4 run kill @e[type=minecraft:item_display,tag=vn_seat,dx=0.8,dy=1.4,dz=0.8]
execute if entity @s[tag=vn_t_bo_ban_ghe] run function vn4:decor/kill_stool_seats
playsound minecraft:block.wood.break block @a ~ ~ ~ 1 1
kill @s
