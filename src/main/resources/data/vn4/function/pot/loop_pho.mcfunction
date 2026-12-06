function vn4:item/pho
scoreboard players remove #n vn4 1
execute if score #n vn4 matches 1.. run function vn4:pot/loop_pho
