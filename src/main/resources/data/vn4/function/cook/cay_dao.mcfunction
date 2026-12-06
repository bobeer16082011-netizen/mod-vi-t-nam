execute store result score #r0 vn4 run clear @s minecraft:cherry_sapling 0
execute store result score #r1 vn4 run clear @s minecraft:flower_pot 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 cây non anh đào, 1 chậu hoa"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 cây non anh đào, 1 chậu hoa"}
clear @s minecraft:cherry_sapling 1
clear @s minecraft:flower_pot 1
function vn4:item/cay_dao
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Cây đào!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Cây đào!","color":"green","bold":false}]
