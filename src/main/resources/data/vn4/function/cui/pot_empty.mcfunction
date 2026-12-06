execute positioned ~ ~0.5 ~ as @e[type=minecraft:item_display,tag=vn_cui_p,distance=..0.6,limit=1,sort=nearest] run function vn4:cui/model_pot_empty
execute on target run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Bạn đã ăn hết nồi lẩu! Đánh vào củi để nhặt nồi lại.","color":"yellow","bold":false}]
