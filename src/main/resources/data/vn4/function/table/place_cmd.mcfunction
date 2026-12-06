data modify storage vn4:tmp id set value "ban_che_tao"
execute store result score #c vn4 run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"ban_che_tao"}] 0
execute unless score #c vn4 matches 1.. unless entity @s[gamemode=creative] run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bạn chưa có Bàn chế tạo. Gõ /trigger chetao set 90 để nhận.","color":"gray","bold":false}]
function vn4:decor/start
