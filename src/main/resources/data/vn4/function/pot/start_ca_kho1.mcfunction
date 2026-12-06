execute unless entity @s[gamemode=creative] run clear @s #minecraft:fishes[!minecraft:custom_model_data] 1
scoreboard players set #n vn4 1
execute as @e[type=minecraft:interaction,tag=vn_potd,distance=..8,sort=nearest,limit=1] at @s run function vn4:pot/begin_ca_kho
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bạn bỏ 1 con cá vào Nồi đất để kho Cá kho tộ, chín sau 10 giây.","color":"yellow","bold":false}]
