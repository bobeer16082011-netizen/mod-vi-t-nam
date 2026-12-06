scoreboard players remove @s vn4pot 1
execute positioned ~ ~1.1 ~ run particle minecraft:cloud ~ ~ ~ 0.2 0.1 0.2 0.01 3 normal
playsound minecraft:block.lava.pop block @a ~ ~ ~ 0.6 1.2
execute if score @s vn4pot matches ..0 run function vn4:pot/done
