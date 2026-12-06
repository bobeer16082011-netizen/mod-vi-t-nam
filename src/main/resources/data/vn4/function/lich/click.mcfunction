scoreboard players set #opened vn4 0
execute on target run function vn4:lich/opened
execute if score #opened vn4 matches 0 as @p run function vn4:lich/opened
data remove entity @s interaction
