function vn4:item/mut_tet
scoreboard players remove #n vn4 1
execute if score #n vn4 matches 1.. run function vn4:pot/loop_mut_tet
