execute on target if score @s vn4use matches 1.. run return run function vn4:decor/cool
execute if score @s vn4pot matches ..0 run return run execute on target run title @s actionbar {"text":"Nồi lẩu đã hết. Nhặt nồi lên và chế thêm nồi lẩu mới","color":"gray"}
scoreboard players remove @s vn4pot 1
scoreboard players operation #left vn4 = @s vn4pot
execute on target run function vn4:lau/eat_p
execute if score @s vn4pot matches ..0 run function vn4:lau/finish
