scoreboard players operation #force vn4 = @s lehoi
scoreboard players add #fcount vn4 1
function vn4:calendar
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã bật lễ hội thử cho mọi người. Quà sẽ phát trong vài giây. Tắt: /trigger lehoi set 9","color":"white","bold":false}]
