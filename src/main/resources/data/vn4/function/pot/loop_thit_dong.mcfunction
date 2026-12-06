function vn4:item/thit_dong
scoreboard players remove #n vn4 1
execute if score #n vn4 matches 1.. run function vn4:pot/loop_thit_dong
