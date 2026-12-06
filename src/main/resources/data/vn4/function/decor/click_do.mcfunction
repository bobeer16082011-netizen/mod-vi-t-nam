scoreboard players set #topdone vn4 0
execute if entity @s[tag=vn_tbl] run function vn4:decor/try_top
execute if score #topdone vn4 matches 1 run return 1
execute if entity @s[tag=vn_t_ghe_dau] run return run function vn4:decor/sit {h:"0.72"}
execute if entity @s[tag=vn_t_ghe_tua] run return run function vn4:decor/sit {h:"0.65"}
execute if entity @s[tag=vn_t_vong] run return run function vn4:decor/vong {h:"0.8"}
execute if entity @s[tag=vn_t_vong_xanh] run return run function vn4:decor/vong {h:"0.8"}
execute if entity @s[tag=vn_t_vong_hoa] run return run function vn4:decor/vong {h:"0.8"}
execute if entity @s[tag=vn_t_vong_la] run return run function vn4:decor/vong {h:"0.8"}
execute if entity @s[tag=vn_t_vong_luoi] run return run function vn4:decor/vong {h:"0.8"}
execute if entity @s[tag=vn_t_bo_ban_ghe] run return run function vn4:decor/sit_stool
execute if entity @s[tag=vn_t_ban_tra] run return run function vn4:decor/use_tea
execute if entity @s[tag=vn_t_am_chen] run return run function vn4:decor/use_tea
execute if entity @s[tag=vn_t_ban_tho] run return run function vn4:decor/use_altar
execute if entity @s[tag=vn_t_mam_com] run return run function vn4:decor/use_meal
execute if entity @s[tag=vn_t_trong_ech] run return run function vn4:decor/use_drum
execute if entity @s[tag=vn_t_den_dau] run return run function vn4:decor/use_lamp
execute if entity @s[tag=vn_t_tho_ngoc] run return run function vn4:decor/use_rabbit
execute if entity @s[tag=vn_t_noi_nau] run return run function vn4:pot/click
execute if entity @s[tag=vn_t_noi_dat] run return run function vn4:pot/click_d
execute if entity @s[tag=vn_t_noi_lau] run return run function vn4:lau/click
