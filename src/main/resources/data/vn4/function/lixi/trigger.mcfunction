execute store result score #r0 vn4 run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"li_xi"}] 0
execute unless score #r0 vn4 matches 1.. run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bạn không có bao lì xì nào. Lì xì nhận được vào dịp Tết (hoặc /trigger lehoi set 1 để thử).","color":"gray","bold":false}]
function vn4:lixi/open
