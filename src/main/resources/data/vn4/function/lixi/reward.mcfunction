execute store result score #r vn4 run random value 1..100
execute if score #r vn4 matches 1..45 run give @s minecraft:emerald 2
execute if score #r vn4 matches 46..70 run give @s minecraft:gold_ingot 2
execute if score #r vn4 matches 71..88 run give @s minecraft:diamond 1
execute if score #r vn4 matches 89..98 run give @s minecraft:golden_apple 1
execute if score #r vn4 matches 99..100 run give @s minecraft:enchanted_golden_apple 1
give @s minecraft:experience_bottle 2
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Chúc mừng năm mới! Phát tài phát lộc!","color":"yellow","bold":false}]
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3
particle minecraft:totem_of_undying ~ ~1 ~ 0.4 0.6 0.4 0.3 20 normal @s
