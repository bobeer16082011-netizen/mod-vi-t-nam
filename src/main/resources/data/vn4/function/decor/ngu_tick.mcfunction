execute unless score #vskip vn4 matches 0..1 run scoreboard players set #vskip vn4 1
execute as @a[tag=vn_ngu] at @s run function vn4:decor/ngu_check
scoreboard players set #na vn4 0
scoreboard players set #ns vn4 0
execute as @a[gamemode=!spectator] at @s if dimension minecraft:overworld run scoreboard players add #na vn4 1
execute as @a[tag=vn_ngu,scores={vn4sleep=5..},gamemode=!spectator] at @s if dimension minecraft:overworld run scoreboard players add #ns vn4 1
execute if score #vskip vn4 matches 1 if score #ns vn4 matches 1.. if score #ns vn4 = #na vn4 run function vn4:decor/ngu_skip
