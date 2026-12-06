execute if score #fw vn4 matches 1 if score #vtod vn4 matches 12000..23999 run function vn4:ambient/rockets_a
execute if score #fw vn4 matches 1 if score #vtod vn4 matches 13500..23500 run function vn4:ambient/rockets_b
execute if score #fw vn4 matches 1 if score #vtod vn4 matches 17000..19000 run function vn4:ambient/rockets_c
execute if score #fw vn4 matches 1 if score #vtod vn4 matches 17000..19000 run function vn4:ambient/rockets_a
execute if score #vtod vn4 matches 12000..23999 run function vn4:ambient/phao_sky
execute if score #vtod vn4 matches 18000..18019 run title @s title {"text":"GIAO THỪA","color":"red","bold":true}
execute if score #vtod vn4 matches 18000..18019 run title @s subtitle {"text":"Chúc mừng năm mới!","color":"yellow"}
execute if score #vtod vn4 matches 18000..18019 run playsound minecraft:block.note_block.basedrum master @s ~ ~ ~ 1 0.6
