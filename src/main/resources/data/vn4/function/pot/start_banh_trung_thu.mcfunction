execute store success score #ok vn4 run vn4 pot check banh_trung_thu
execute unless score #ok vn4 matches 1 run return 0
execute store result score #r0 vn4 run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"banh_trung_thu_song"}] 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 Bánh Trung Thu (chưa nấu), chế ở Bàn chế tạo"}
execute if score #r0 vn4 matches 9.. run scoreboard players set #r0 vn4 8
scoreboard players operation #n vn4 = #r0 vn4
execute store result storage vn4:tmp n int 1 run scoreboard players get #n vn4
data modify storage vn4:tmp item set value 'minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"banh_trung_thu_song"}]'
function vn4:pot/consume with storage vn4:tmp
data modify storage vn4:tmp dish set value "banh_trung_thu"
function vn4:pot/java_begin with storage vn4:tmp
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bắt đầu nấu Bánh Trung Thu: ","color":"yellow","bold":false},{"score":{"name":"#n","objective":"vn4"},"color":"yellow","bold":false},{"text":" phần, chín sau 15 giây.","color":"yellow","bold":false}]
