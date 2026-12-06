scoreboard players remove @s vn4 1
particle minecraft:flame ~ ~0.35 ~ 0.14 0.06 0.14 0.01 3 normal
particle minecraft:smoke ~ ~0.7 ~ 0.08 0.15 0.08 0.01 2 normal
playsound minecraft:block.campfire.crackle block @a ~ ~ ~ 0.5 1
scoreboard players operation #p vn4 = @s vn4
scoreboard players operation #p vn4 %= #2 vn4
execute if entity @s[tag=vn_haspot] run particle minecraft:cloud ~ ~1.0 ~ 0.12 0.1 0.12 0.01 2 normal
execute if score @s vn4 matches 10 run tellraw @a[distance=..16] [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Lửa sắp tàn...","color":"gray","bold":false}]
execute if score @s vn4 matches 0 run function vn4:cui/out
