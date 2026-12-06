execute as @e[type=minecraft:interaction,tag=vn_table] at @s run setblock ~ ~ ~ minecraft:air
execute as @e[type=minecraft:interaction,tag=vn_cui] at @s if block ~ ~ ~ minecraft:light run setblock ~ ~ ~ minecraft:air
execute as @e[type=minecraft:interaction,tag=vn_solid] at @s if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air
execute as @e[type=minecraft:interaction,tag=vn_lit] at @s if block ~ ~1 ~ minecraft:light run setblock ~ ~1 ~ minecraft:air
kill @e[type=minecraft:item_display,tag=vn_seat]
function vn4:odo/leave_all
function vn4:thuong/leave_all
function vn4:lan/leave_all
kill @e[tag=vn_decor]
kill @e[tag=vn_table]
kill @e[tag=vn_table_d]
kill @e[tag=vn_tablev]
kill @e[tag=vn_tablev_d]
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã xóa mọi đồ trang trí và bàn chế tạo đã đặt.","color":"yellow","bold":false}]
