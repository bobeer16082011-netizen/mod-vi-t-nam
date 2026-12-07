scoreboard players set #held vn4 0
# vn4-real-items
execute if items entity @s weapon.mainhand vn4:mam_com run return run function vn4:decor/held_real {id:"mam_com"}
execute if items entity @s weapon.mainhand vn4:am_chen run return run function vn4:decor/held_real {id:"am_chen"}
execute if items entity @s weapon.mainhand vn4:banh_chung_dat run return run function vn4:decor/held_real {id:"banh_chung_dat"}
execute if items entity @s weapon.mainhand vn4:banh_trung_thu_dat run return run function vn4:decor/held_real {id:"banh_trung_thu_dat"}
execute if items entity @s weapon.mainhand vn4:canh_dao run return run function vn4:decor/held_real {id:"canh_dao"}
execute if items entity @s weapon.mainhand vn4:canh_mai run return run function vn4:decor/held_real {id:"canh_mai"}
execute if items entity @s weapon.mainhand vn4:co_dat run return run function vn4:decor/held_real {id:"co_dat"}
execute if items entity @s weapon.mainhand vn4:den_dau run return run function vn4:decor/held_real {id:"den_dau"}
execute if items entity @s weapon.mainhand vn4:mam_ngu_qua run return run function vn4:decor/held_real {id:"mam_ngu_qua"}
execute if items entity @s weapon.mainhand vn4:noi_dat run return run function vn4:decor/held_real {id:"noi_dat"}
execute if items entity @s weapon.mainhand vn4:pho_dat run return run function vn4:decor/held_real {id:"pho_dat"}
execute if items entity @s weapon.mainhand vn4:banh_mi_dat run return run function vn4:decor/held_real {id:"banh_mi_dat"}
execute if items entity @s weapon.mainhand vn4:banh_tro_dat run return run function vn4:decor/held_real {id:"banh_tro_dat"}
execute if items entity @s weapon.mainhand vn4:nem_ran_dat run return run function vn4:decor/held_real {id:"nem_ran_dat"}
execute if items entity @s weapon.mainhand vn4:com_tam_dat run return run function vn4:decor/held_real {id:"com_tam_dat"}
execute if items entity @s weapon.mainhand vn4:banh_xeo_dat run return run function vn4:decor/held_real {id:"banh_xeo_dat"}
execute if items entity @s weapon.mainhand vn4:ca_phe_dat run return run function vn4:decor/held_real {id:"ca_phe_dat"}
execute if items entity @s weapon.mainhand vn4:ruou_nep_dat run return run function vn4:decor/held_real {id:"ruou_nep_dat"}
execute if items entity @s weapon.mainhand vn4:nuoc_mia_dat run return run function vn4:decor/held_real {id:"nuoc_mia_dat"}
execute if items entity @s weapon.mainhand vn4:ca_kho_dat run return run function vn4:decor/held_real {id:"ca_kho_dat"}
execute if items entity @s weapon.mainhand vn4:bun_cha_dat run return run function vn4:decor/held_real {id:"bun_cha_dat"}
execute if items entity @s weapon.mainhand vn4:xoi_dat run return run function vn4:decor/held_real {id:"xoi_dat"}
execute if items entity @s weapon.mainhand vn4:goi_cuon_dat run return run function vn4:decor/held_real {id:"goi_cuon_dat"}
execute if items entity @s weapon.mainhand vn4:thit_dong_dat run return run function vn4:decor/held_real {id:"thit_dong_dat"}
execute if items entity @s weapon.mainhand vn4:gio_cha_dat run return run function vn4:decor/held_real {id:"gio_cha_dat"}
execute if items entity @s weapon.mainhand vn4:mut_tet_dat run return run function vn4:decor/held_real {id:"mut_tet_dat"}
execute if items entity @s weapon.mainhand vn4:bun_bo_hue_dat run return run function vn4:decor/held_real {id:"bun_bo_hue_dat"}
execute if items entity @s weapon.mainhand vn4:banh_cuon_dat run return run function vn4:decor/held_real {id:"banh_cuon_dat"}
execute if items entity @s weapon.mainhand vn4:cao_lau_dat run return run function vn4:decor/held_real {id:"cao_lau_dat"}
execute if items entity @s weapon.mainhand vn4:che_ba_mau_dat run return run function vn4:decor/held_real {id:"che_ba_mau_dat"}
execute if items entity @s weapon.mainhand vn4:banh_flan_dat run return run function vn4:decor/held_real {id:"banh_flan_dat"}
execute if items entity @s weapon.mainhand vn4:banh_day_dat run return run function vn4:decor/held_real {id:"banh_day_dat"}
execute if items entity @s weapon.mainhand vn4:suong_sao_dat run return run function vn4:decor/held_real {id:"suong_sao_dat"}
execute if items entity @s weapon.mainhand vn4:com_xanh_dat run return run function vn4:decor/held_real {id:"com_xanh_dat"}
execute if items entity @s weapon.mainhand vn4:khoai_nuong_dat run return run function vn4:decor/held_real {id:"khoai_nuong_dat"}
execute unless items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{decor:1b}] run return 0
data modify storage vn4:tmp id set from entity @s SelectedItem.components."minecraft:custom_data".vietnam
scoreboard players set #held vn4 1
