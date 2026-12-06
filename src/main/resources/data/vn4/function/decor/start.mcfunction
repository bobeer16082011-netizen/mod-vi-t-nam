scoreboard players set #hit vn4 0
scoreboard players set #steps vn4 60
execute anchored eyes positioned ^ ^ ^ run function vn4:decor/ray
execute if score #hit vn4 matches 0 if data storage vn4:tmp {id:"lich"} run return run function vn4:lich/info
execute if score #hit vn4 matches 0 run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Hãy nhìn vào một khối ở gần để đặt đồ.","color":"gray","bold":false}]
