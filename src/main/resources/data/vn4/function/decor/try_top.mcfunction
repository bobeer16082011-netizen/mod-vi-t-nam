execute on target run function vn4:decor/held_id
execute if score #held vn4 matches 0 run return 0
function vn4:decor/top_ok
execute if score #topok vn4 matches 0 run return 0
execute positioned ~-0.3 ~ ~-0.3 if entity @e[type=minecraft:interaction,tag=vn_top,dx=0.6,dy=2.5,dz=0.6] run return run execute on target run title @s actionbar {"text":"Trên bàn đã có đồ rồi","color":"red"}
execute if entity @s[tag=vn_t_ban_tra] run data modify storage vn4:tmp topy set value "0.82"
execute if entity @s[tag=vn_t_ban_tra] run data modify storage vn4:tmp top5 set value "1.32"
execute if entity @s[tag=vn_t_ban_tho] run data modify storage vn4:tmp topy set value "1.54"
execute if entity @s[tag=vn_t_ban_tho] run data modify storage vn4:tmp top5 set value "2.04"
execute if entity @s[tag=vn_t_bo_ban_ghe] run data modify storage vn4:tmp topy set value "1.04"
execute if entity @s[tag=vn_t_bo_ban_ghe] run data modify storage vn4:tmp top5 set value "1.54"
execute if entity @s[tag=vn_t_ban_tho] run function vn4:decor/alt_adj
execute on target run function vn4:decor/place_top with storage vn4:tmp
scoreboard players set #topdone vn4 1
