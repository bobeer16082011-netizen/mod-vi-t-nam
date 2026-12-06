scoreboard players set #need vn4 5
execute on attacker if items entity @s weapon.mainhand #minecraft:swords run scoreboard players set #need vn4 3
execute on attacker if items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set #need vn4 3
execute on attacker if items entity @s weapon.mainhand #minecraft:shovels run scoreboard players set #need vn4 3
execute on attacker if items entity @s weapon.mainhand #minecraft:pickaxes run scoreboard players set #need vn4 2
execute on attacker if items entity @s weapon.mainhand #minecraft:axes run scoreboard players set #need vn4 2
execute on attacker if entity @s[gamemode=creative] run scoreboard players set #need vn4 1
scoreboard players add @s vn4hit 1
scoreboard players set @s vn4hitt 0
scoreboard players operation #cur vn4 = @s vn4hit
