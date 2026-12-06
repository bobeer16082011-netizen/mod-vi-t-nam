scoreboard objectives add vn4 dummy
scoreboard objectives add vn4gift dummy
scoreboard objectives add vn4put minecraft.used:minecraft.carrot_on_a_stick
scoreboard objectives add vn4pot dummy
scoreboard objectives add vn4use dummy
scoreboard objectives add vn4hit dummy
scoreboard objectives add vn4hitt dummy
scoreboard objectives add vn4hitc dummy
scoreboard objectives add vn4sleep dummy
scoreboard objectives add vn4dmg minecraft.custom:minecraft.damage_taken
scoreboard objectives add vn4dmg0 dummy
scoreboard objectives add viet trigger
scoreboard objectives add sotay trigger
scoreboard objectives add lich trigger
scoreboard objectives add chetao trigger
scoreboard objectives add lixi trigger
scoreboard objectives add quale trigger
scoreboard objectives add decor trigger
scoreboard objectives add lehoi trigger
scoreboard players set #24000 vn4 24000
scoreboard players set #30 vn4 30
scoreboard players set #4 vn4 4
scoreboard players set #100 vn4 100
scoreboard players set #120 vn4 120
scoreboard players set #10000 vn4 10000
scoreboard players set #c3 vn4 3
scoreboard players set #2 vn4 2
scoreboard players set #7 vn4 7
scoreboard players set #90 vn4 90
scoreboard players add #t vn4 0
scoreboard players add #own vn4 0
scoreboard players add #force vn4 0
scoreboard players add #fcount vn4 0
scoreboard players add #fest vn4 0
scoreboard players add #key vn4 0
scoreboard players add #vs vn4 0
scoreboard players add #vd vn4 0
scoreboard players add #vlen vn4 0
scoreboard players add #vyear vn4 0
scoreboard players add #vtod vn4 0
scoreboard players add #dkey vn4 0
scoreboard players add #odo vn4 0
scoreboard players add #out vn4 0
scoreboard players add #best vn4 0
scoreboard players add #bi vn4 0
scoreboard players add #sp vn4 0
scoreboard players add #want vn4 0
scoreboard players add #lancool vn4 0
scoreboard players add #lwant vn4 0
execute unless score #bugs vn4 matches -2147483648..2147483647 run scoreboard players set #bugs vn4 1
execute unless score #fw vn4 matches -2147483648..2147483647 run scoreboard players set #fw vn4 1
execute unless score #lastkey vn4 matches -2147483648..2147483647 run scoreboard players set #lastkey vn4 -1
execute unless score #lastday vn4 matches -2147483648..2147483647 run scoreboard players set #lastday vn4 -1
data modify storage vn4:ui msg set value '{"text":"Bấm vào món muốn chế tạo. Món ăn chế ra còn SỐNG (chưa ăn được): hãy cho vào Nồi nấu để nấu chín.","color":"gray"}'
function vn4:init
