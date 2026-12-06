execute unless score #vs vn4 matches 3 run return run function vn4:cook/fail_season {name:"Khoai nướng",mua:"Đông"}
execute store result score #r0 vn4 run clear @s minecraft:baked_potato 0
execute store result score #r1 vn4 run clear @s minecraft:sugar 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 khoai tây nướng, 1 đường"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 khoai tây nướng, 1 đường"}
clear @s minecraft:baked_potato 2
clear @s minecraft:sugar 1
function vn4:item/khoai_nuong_song
function vn4:item/khoai_nuong_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Khoai nướng (chưa nấu) (x2)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Khoai nướng (chưa nấu) (x2)!","color":"green","bold":false}]
