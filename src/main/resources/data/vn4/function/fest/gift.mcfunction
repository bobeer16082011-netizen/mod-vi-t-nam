scoreboard players operation @s vn4gift = #key vn4
execute if score #fest vn4 matches 1 run function vn4:gift/tet
execute if score #fest vn4 matches 2 run function vn4:gift/doan_ngo
execute if score #fest vn4 matches 3 run function vn4:gift/trung_thu
execute if score #fest vn4 matches 4 run function vn4:gift/ong_tao
execute if score #fest vn4 matches 5 run function vn4:gift/giao_thua
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.2
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bạn đã nhận quà lễ hội, hãy kiểm tra túi đồ!","color":"yellow","bold":false}]
