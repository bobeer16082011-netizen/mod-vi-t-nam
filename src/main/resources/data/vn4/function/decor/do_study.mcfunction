execute if score @s vn4use matches 1.. run return run function vn4:decor/cool
experience add @s 3 points
playsound minecraft:item.book.page_turn player @a ~ ~ ~ 1 1
scoreboard players set @s vn4use 40
title @s actionbar {"text":"Bạn đọc sách ôn bài: +3 điểm kinh nghiệm","color":"aqua"}
