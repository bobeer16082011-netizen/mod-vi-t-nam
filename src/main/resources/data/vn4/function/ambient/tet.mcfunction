particle minecraft:cherry_leaves ~ ~4 ~ 7 3 7 0.1 12 normal @s
particle minecraft:dust{color:[1.0,0.82,0.0],scale:1.3} ~ ~3 ~ 7 3 7 0 10 normal @s
execute store result score #q vn4 run random value 1..100
execute if score #q vn4 matches ..30 run function vn4:ambient/phao
execute if score #q vn4 matches 31..45 run playsound minecraft:block.note_block.basedrum ambient @s ~ ~ ~ 0.8 0.7
execute if score #fw vn4 matches 1 if score #vtod vn4 matches 12500..23999 run function vn4:ambient/rockets_few
