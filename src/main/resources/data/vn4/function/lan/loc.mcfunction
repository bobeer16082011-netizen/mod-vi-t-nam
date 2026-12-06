execute if score @s vn4use matches 1.. run return run function vn4:decor/cool
function vn4:item/li_xi
effect give @s minecraft:luck 180 0
scoreboard players set @s vn4use 60
playsound minecraft:entity.player.levelup player @a ~ ~ ~ 1 1.2
particle minecraft:happy_villager ~ ~1.5 ~ 0.4 0.5 0.4 0 12 normal
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Lân há miệng nhả lộc: bạn nhận được một bao lì xì và Vận may 3 phút!","color":"gold","bold":false}]
