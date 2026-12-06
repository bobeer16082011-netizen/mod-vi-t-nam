execute unless score #fest vn4 matches 1.. run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Hôm nay không có lễ hội nên chưa có quà. Gõ /trigger lehoi set 1 (đến 5) để thử lễ hội ngay.","color":"gray","bold":false}]
execute if score @s vn4gift = #key vn4 run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bạn đã nhận quà lễ hội này rồi.","color":"gray","bold":false}]
function vn4:fest/gift
