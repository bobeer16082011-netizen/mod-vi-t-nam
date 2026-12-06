scoreboard players set #pd vn4 0
execute if entity @s[tag=vn_dish_pho] run scoreboard players set #pd vn4 1
execute if entity @s[tag=vn_dish_banh_mi] run scoreboard players set #pd vn4 2
execute if entity @s[tag=vn_dish_banh_chung] run scoreboard players set #pd vn4 3
execute if entity @s[tag=vn_dish_banh_tro] run scoreboard players set #pd vn4 4
execute if entity @s[tag=vn_dish_banh_trung_thu] run scoreboard players set #pd vn4 5
execute if entity @s[tag=vn_dish_ca_phe] run scoreboard players set #pd vn4 6
execute if entity @s[tag=vn_dish_ruou_nep] run scoreboard players set #pd vn4 7
execute if entity @s[tag=vn_dish_nem_ran] run scoreboard players set #pd vn4 8
execute if entity @s[tag=vn_dish_com_tam] run scoreboard players set #pd vn4 9
execute if entity @s[tag=vn_dish_nuoc_mia] run scoreboard players set #pd vn4 10
execute if entity @s[tag=vn_dish_banh_xeo] run scoreboard players set #pd vn4 11
execute if entity @s[tag=vn_dish_bun_cha] run scoreboard players set #pd vn4 12
execute if entity @s[tag=vn_dish_xoi] run scoreboard players set #pd vn4 13
execute if entity @s[tag=vn_dish_goi_cuon] run scoreboard players set #pd vn4 14
execute if entity @s[tag=vn_dish_thit_dong] run scoreboard players set #pd vn4 15
execute if entity @s[tag=vn_dish_gio_cha] run scoreboard players set #pd vn4 16
execute if entity @s[tag=vn_dish_mut_tet] run scoreboard players set #pd vn4 17
execute if entity @s[tag=vn_dish_bun_bo_hue] run scoreboard players set #pd vn4 18
execute if entity @s[tag=vn_dish_banh_cuon] run scoreboard players set #pd vn4 19
execute if entity @s[tag=vn_dish_cao_lau] run scoreboard players set #pd vn4 20
execute if entity @s[tag=vn_dish_che_ba_mau] run scoreboard players set #pd vn4 21
execute if entity @s[tag=vn_dish_banh_flan] run scoreboard players set #pd vn4 22
execute if entity @s[tag=vn_dish_banh_day] run scoreboard players set #pd vn4 23
execute if entity @s[tag=vn_dish_suong_sao] run scoreboard players set #pd vn4 24
execute if entity @s[tag=vn_dish_com_xanh] run scoreboard players set #pd vn4 25
execute if entity @s[tag=vn_dish_khoai_nuong] run scoreboard players set #pd vn4 26
execute if entity @s[tag=vn_dish_ca_kho] run scoreboard players set #pd vn4 27
scoreboard players operation #n vn4 = @s vn4use
scoreboard players set #got vn4 0
execute on target run function vn4:pot/give_dispatch
execute if score #got vn4 matches 0 as @p run function vn4:pot/give_dispatch
tag @s remove vn_ready
tag @s remove vn_full
tag @s remove vn_dish_pho
tag @s remove vn_dish_banh_mi
tag @s remove vn_dish_banh_chung
tag @s remove vn_dish_banh_tro
tag @s remove vn_dish_banh_trung_thu
tag @s remove vn_dish_ca_phe
tag @s remove vn_dish_ruou_nep
tag @s remove vn_dish_nem_ran
tag @s remove vn_dish_com_tam
tag @s remove vn_dish_nuoc_mia
tag @s remove vn_dish_banh_xeo
tag @s remove vn_dish_bun_cha
tag @s remove vn_dish_xoi
tag @s remove vn_dish_goi_cuon
tag @s remove vn_dish_thit_dong
tag @s remove vn_dish_gio_cha
tag @s remove vn_dish_mut_tet
tag @s remove vn_dish_bun_bo_hue
tag @s remove vn_dish_banh_cuon
tag @s remove vn_dish_cao_lau
tag @s remove vn_dish_che_ba_mau
tag @s remove vn_dish_banh_flan
tag @s remove vn_dish_banh_day
tag @s remove vn_dish_suong_sao
tag @s remove vn_dish_com_xanh
tag @s remove vn_dish_khoai_nuong
tag @s remove vn_dish_ca_kho
execute if entity @s[tag=vn_pot] run execute positioned ~ ~0.5 ~ as @e[type=minecraft:item_display,tag=vn_t_noi_nau,distance=..0.6,limit=1,sort=nearest] run function vn4:pot/model_idle
execute if entity @s[tag=vn_potd] run execute positioned ~ ~0.5 ~ as @e[type=minecraft:item_display,tag=vn_t_noi_dat,distance=..0.6,limit=1,sort=nearest] run function vn4:pot/model_dat_idle
playsound minecraft:entity.item.pickup block @a ~ ~ ~ 1 1
particle minecraft:happy_villager ~ ~1 ~ 0.3 0.2 0.3 0 6 normal
