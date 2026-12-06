execute store result score #r0 vn4 run clear @s minecraft:cherry_leaves 0
execute store result score #r1 vn4 run clear @s minecraft:stick 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 lá anh đào, 1 que gỗ"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 lá anh đào, 1 que gỗ"}
clear @s minecraft:cherry_leaves 2
clear @s minecraft:stick 1
function vn4:item/canh_dao
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Cành đào!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Cành đào!","color":"green","bold":false}]
