particle minecraft:poof ~ ~1 ~ 0.6 0.8 0.6 0.05 20 normal
playsound minecraft:entity.villager.celebrate neutral @a ~ ~ ~ 1 1
tellraw @a[distance=..48] [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đoàn múa lân đã chào mọi người rồi đi biểu diễn nơi khác. Chúc năm mới an khang!","color":"gold","bold":false}]
kill @s
