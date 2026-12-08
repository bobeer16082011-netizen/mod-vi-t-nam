execute store success score #ok vn4 run vn4 pot check ca_kho
execute unless score #ok vn4 matches 1 run return 0
execute store result score #r0 vn4 run clear @s #minecraft:fishes[!minecraft:custom_model_data] 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 con cá bất kỳ (cá tuyết, cá hồi...)"}
execute if score #r0 vn4 matches 9.. run scoreboard players set #r0 vn4 8
scoreboard players operation #n vn4 = #r0 vn4
execute store result storage vn4:tmp n int 1 run scoreboard players get #n vn4
data modify storage vn4:tmp item set value '#minecraft:fishes[!minecraft:custom_model_data]'
function vn4:pot/consume with storage vn4:tmp
data modify storage vn4:tmp dish set value "ca_kho"
function vn4:pot/java_begin with storage vn4:tmp
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bắt đầu nấu Cá kho tộ: ","color":"yellow","bold":false},{"score":{"name":"#n","objective":"vn4"},"color":"yellow","bold":false},{"text":" phần, chín sau 10 giây.","color":"yellow","bold":false}]
