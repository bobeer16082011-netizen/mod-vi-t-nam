execute if data storage vn4:tmp {id:"noi_nau"} run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_pot
execute if data storage vn4:tmp {id:"noi_dat"} run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_potd
execute if data storage vn4:tmp {id:"noi_lau"} run scoreboard players set @e[type=minecraft:interaction,tag=vn_newi,limit=1] vn4pot 6
execute if data storage vn4:tmp {id:"den_dau"} run data modify entity @e[type=minecraft:item_display,tag=vn_new,limit=1] item set value {id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_model_data":{strings:["den_dau_tat"]}}}
execute if data storage vn4:tmp {id:"ban_tra"} run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_tbl
execute if data storage vn4:tmp {id:"ban_tho"} run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_tbl
execute if data storage vn4:tmp {id:"bo_ban_ghe"} run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_tbl
