execute unless entity @e[type=minecraft:interaction,tag=vn_pot,distance=..8] run return run function vn4:shop/far {who:"Nồi nấu"}
scoreboard players set #pst vn4 0
execute as @e[type=minecraft:interaction,tag=vn_pot,distance=..8,sort=nearest,limit=1] run function vn4:pot/state
execute if score #pst vn4 matches 1 run return run function vn4:pot/busy
execute if score #pst vn4 matches 2 run return run function vn4:pot/busy_ready
execute unless score #vs vn4 matches 3 run return run function vn4:cook/fail_season {name:"Khoai nướng",mua:"Đông"}
execute store result score #r0 vn4 run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"khoai_nuong_song"}] 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 Khoai nướng (chưa nấu), chế ở Bàn chế tạo"}
execute if score #r0 vn4 matches 9.. run scoreboard players set #r0 vn4 8
scoreboard players operation #n vn4 = #r0 vn4
execute store result storage vn4:tmp n int 1 run scoreboard players get #n vn4
data modify storage vn4:tmp item set value 'minecraft:carrot_on_a_stick[minecraft:custom_data~{vietnam:"khoai_nuong_song"}]'
function vn4:pot/consume with storage vn4:tmp
execute as @e[type=minecraft:interaction,tag=vn_pot,distance=..8,sort=nearest,limit=1] at @s run function vn4:pot/begin_khoai_nuong
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bắt đầu nấu Khoai nướng: ","color":"yellow","bold":false},{"score":{"name":"#n","objective":"vn4"},"color":"yellow","bold":false},{"text":" phần, chín sau 10 giây.","color":"yellow","bold":false}]
