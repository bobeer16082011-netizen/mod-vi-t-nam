function vn4:item/che_ba_mau
scoreboard players remove #n vn4 1
execute if score #n vn4 matches 1.. run function vn4:pot/loop_che_ba_mau
