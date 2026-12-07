$data modify storage vn4:tmp id set value "$(id)"
$data modify storage vn4:tmp yaw set value "$(yaw)"
function vn4:decor/size
execute positioned ~0.5 ~ ~0.5 run function vn4:jb/summon with storage vn4:tmp
execute align xyz positioned ~0.5 ~0.5 ~0.5 run function vn4:jb/disp with storage vn4:tmp
execute if score #act vn4 matches 1 run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_act
function vn4:decor/placed
tag @e[type=minecraft:interaction,tag=vn_newi] remove vn_newi
tag @e[type=minecraft:item_display,tag=vn_new] remove vn_new
