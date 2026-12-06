title @a actionbar [{"text":"TẾT TRUNG THU","color":"gold","bold":true},{"text":" · Rước đèn phá cỗ đêm rằm","color":"yellow","bold":false}]
tellraw @a [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Tết Trung Thu! Đêm rằm có lồng đèn và bánh Trung Thu. Nhận quà bằng cách chờ vài giây.","color":"white","bold":false}]
execute as @a at @s run playsound minecraft:entity.firework_rocket.twinkle master @s ~ ~ ~ 1 1
