$data modify storage vn4:tmp id set value "$(id)"
$execute store result score #c vn4 run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"$(id)"}] 0
execute unless score #c vn4 matches 1.. unless entity @s[gamemode=creative] run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bạn chưa có món này trong túi đồ. Gõ /trigger decor để xem danh sách và nhận.","color":"gray","bold":false}]
function vn4:decor/start
