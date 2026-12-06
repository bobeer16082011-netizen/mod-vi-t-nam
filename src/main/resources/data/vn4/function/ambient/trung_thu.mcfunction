particle minecraft:dust{color:[1.0,0.55,0.1],scale:1.6} ~ ~2.5 ~ 8 2 8 0 6 normal @s
particle minecraft:end_rod ~ ~3 ~ 8 3 8 0.01 5 normal @s
execute store result score #q vn4 run random value 1..100
execute if score #q vn4 matches ..40 run playsound minecraft:block.note_block.basedrum ambient @s ~ ~ ~ 0.7 0.8
execute if score #q vn4 matches 41..80 run playsound minecraft:block.note_block.hat ambient @s ~ ~ ~ 0.6 1.2
function vn4:ambient/tho_ngoc
