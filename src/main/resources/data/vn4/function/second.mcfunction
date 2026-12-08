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
execute as @e[type=minecraft:interaction,tag=vn_cui] at @s run function vn4:cui/second
function vn4:cui/orphans
scoreboard players remove @a[scores={vn4use=1..}] vn4use 1
function vn4:odo/second
function vn4:lan/second
