$data modify storage vn4:ui msg set value '{"text":"$(name) chỉ làm được vào mùa $(mua)!","color":"red"}'
$tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"$(name) là món theo mùa, chỉ làm được vào mùa $(mua) (theo lịch mùa trong game, Four Seasons nếu có cài).","color":"white","bold":false}]
playsound minecraft:entity.villager.no player @s ~ ~ ~ 1 1
