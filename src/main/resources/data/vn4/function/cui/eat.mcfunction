execute unless entity @s[tag=vn_haspot] if entity @s[tag=vn_lit] run return run function vn4:cui/m_b
execute unless entity @s[tag=vn_haspot] run return run function vn4:cui/m_a
execute unless entity @s[tag=vn_lit] run return run function vn4:cui/m_c
execute unless score @s vn4pot matches 1.. run return run function vn4:cui/m_d
scoreboard players remove @s vn4pot 1
scoreboard players operation #left vn4 = @s vn4pot
execute on target run function vn4:cui/eat_fx
execute if score @s vn4pot matches 0 run function vn4:cui/pot_empty
