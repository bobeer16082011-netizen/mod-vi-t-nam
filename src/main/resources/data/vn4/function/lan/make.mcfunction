scoreboard players set #sp vn4 1
summon minecraft:interaction ~ ~ ~ {Tags:["vn_lan","vn_lan_new"],width:2.6f,height:2.8f,response:1b}
tp @e[type=minecraft:interaction,tag=vn_lan_new,limit=1] ~ ~ ~ facing entity @s
execute as @e[type=minecraft:interaction,tag=vn_lan_new,limit=1] at @s run function vn4:lan/props
particle minecraft:happy_villager ~ ~1 ~ 0.4 0.6 0.4 0 12 normal
playsound minecraft:entity.villager.celebrate neutral @a ~ ~ ~ 1 1
tellraw @a[distance=..48] [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đoàn múa lân đã đến! Nghe tiếng trống, chuột phải vào Lân để xin lộc đầu năm.","color":"gold","bold":false}]
scoreboard players set #lancool vn4 900
