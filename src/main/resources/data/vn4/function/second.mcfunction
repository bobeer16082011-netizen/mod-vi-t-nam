scoreboard players set #t vn4 0
scoreboard players enable @a viet
scoreboard players enable @a sotay
scoreboard players enable @a lich
scoreboard players enable @a chetao
scoreboard players enable @a lixi
scoreboard players enable @a quale
scoreboard players enable @a decor
scoreboard players enable @a lehoi
execute as @a[tag=!vn_welcome4] run function vn4:welcome
function vn4:calendar
execute if score #fest vn4 matches 1.. as @a[gamemode=!spectator] unless score @s vn4gift = #key vn4 at @s run function vn4:fest/gift
execute if score #fest vn4 matches 1.. as @a[gamemode=!spectator] at @s if dimension minecraft:overworld run function vn4:fest/ambient
execute as @e[type=minecraft:interaction,tag=vn_table] at @s unless block ~ ~ ~ minecraft:barrier run function vn4:table/orphan
function vn4:table/second_v
execute as @e[type=minecraft:interaction,tag=vn_incense] at @s run function vn4:altar/second
execute as @e[type=minecraft:interaction,tag=vn_cui] at @s run function vn4:cui/second
function vn4:cui/orphans
scoreboard players remove @a[scores={vn4use=1..}] vn4use 1
execute as @e[type=minecraft:interaction,tag=vn_solid] at @s unless block ~ ~ ~ minecraft:barrier run function vn4:decor/orphan
execute as @e[type=minecraft:item_display,tag=vn_seat] at @s run function vn4:decor/seat_check
execute as @e[type=minecraft:armor_stand,tag=vn_seat] at @s run function vn4:decor/seat_check
function vn4:decor/ngu_tick
execute as @e[type=minecraft:interaction,tag=vn_top] at @s positioned ~-0.3 ~-2 ~-0.3 unless entity @e[type=minecraft:interaction,tag=vn_tbl,dx=0.6,dy=2,dz=0.6] run function vn4:decor/top_orphan
execute as @e[type=minecraft:interaction,tag=vn_cooking] at @s run function vn4:pot/second
function vn4:odo/second
function vn4:lan/second
# jb-orphan
execute as @e[type=minecraft:interaction,tag=vn_jb,tag=vn_t_ghe_dau] at @s unless block ~ ~ ~ vn4:ghe_dau run function vn4:decor/orphan
execute as @e[type=minecraft:interaction,tag=vn_jb,tag=vn_t_ghe_tua] at @s unless block ~ ~ ~ vn4:ghe_tua run function vn4:decor/orphan
execute as @e[type=minecraft:interaction,tag=vn_jb,tag=vn_t_ban_tra] at @s unless block ~ ~ ~ vn4:ban_tra run function vn4:decor/orphan
execute as @e[type=minecraft:interaction,tag=vn_jb,tag=vn_t_mam_com] at @s unless block ~ ~ ~ vn4:mam_com run function vn4:decor/orphan
execute as @e[type=minecraft:interaction,tag=vn_jb,tag=vn_t_bo_ban_ghe] at @s unless block ~ ~ ~ vn4:bo_ban_ghe run function vn4:decor/orphan
