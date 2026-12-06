execute store result score #r0 vn4 run clear @s #vn4:soi 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 lúa mì / mì sợi (hoặc đồ mod bếp)"}
clear @s #vn4:soi 3
function vn4:item/soi_bun
function vn4:item/soi_bun
function vn4:item/soi_bun
function vn4:item/soi_bun
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Sợi bún (x4)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Sợi bún (x4)!","color":"green","bold":false}]
