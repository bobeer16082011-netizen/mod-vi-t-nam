scoreboard players add #t vn4 1
execute if score #t vn4 matches 5 run function vn4:npc/f1
execute if score #t vn4 matches 10 run function vn4:npc/f2
execute if score #t vn4 matches 15 run function vn4:npc/f3
execute if score #t vn4 matches 20.. run function vn4:npc/f0
execute if score #t vn4 matches 20.. run function vn4:second
execute as @e[type=minecraft:interaction,tag=vn_incense] at @s run function vn4:altar/smoke
execute if score #t vn4 matches 0 if score #fest vn4 matches 3 if score #vtod vn4 matches 12500..23500 run function vn4:fest/drum_0
execute if score #t vn4 matches 5 if score #fest vn4 matches 3 if score #vtod vn4 matches 12500..23500 run function vn4:fest/drum_1
execute if score #t vn4 matches 10 if score #fest vn4 matches 3 if score #vtod vn4 matches 12500..23500 run function vn4:fest/drum_2
execute if score #t vn4 matches 15 if score #fest vn4 matches 3 if score #vtod vn4 matches 12500..23500 run function vn4:fest/drum_3
execute as @a[scores={viet=1..}] at @s run function vn4:cmd/viet
execute as @a[scores={sotay=1..}] at @s run function vn4:cmd/sotay
execute as @a[scores={lich=1..}] at @s run function vn4:cmd/lich
execute as @a[scores={chetao=1..}] at @s run function vn4:cmd/chetao
execute as @a[scores={lixi=1..}] at @s run function vn4:cmd/lixi
execute as @a[scores={quale=1..}] at @s run function vn4:cmd/quale
execute as @a[scores={decor=1..}] at @s run function vn4:cmd/decor
execute as @a[scores={lehoi=1..}] at @s run function vn4:cmd/lehoi
execute as @a[scores={vn4put=1..}] at @s run function vn4:decor/use
execute as @e[type=minecraft:interaction,tag=vn_hit] if data entity @s attack at @s run function vn4:hit/decor
execute as @e[type=minecraft:interaction,tag=vn_table] at @s if data entity @s interaction run function vn4:table/click
execute as @e[type=minecraft:interaction,tag=vn_table] at @s if data entity @s attack run function vn4:hit/table
execute as @e[type=minecraft:villager,tag=vn_tablev] at @s run function vn4:table/hurt_check
execute as @e[type=minecraft:interaction,tag=vn_cui] at @s if data entity @s interaction run function vn4:cui/click
execute as @e[type=minecraft:interaction,tag=vn_cui] at @s if data entity @s attack run function vn4:hit/cui
execute as @e[type=minecraft:interaction,tag=vn_act] at @s if data entity @s interaction run function vn4:decor/click
execute as @e[type=minecraft:interaction,tag=vn_lan] at @s if data entity @s interaction run function vn4:lan/click
execute as @e[type=minecraft:interaction,tag=vn_t_lich] at @s if data entity @s interaction run function vn4:lich/click
execute as @e[type=minecraft:interaction,tag=vn_odo] at @s if data entity @s interaction run function vn4:odo/click
execute as @e[type=minecraft:interaction,tag=vn_thuong] at @s if data entity @s interaction run function vn4:thuong/click
execute as @e[scores={vn4hit=1..}] run function vn4:hit/decay
execute as @e[scores={vn4hitc=1..}] run scoreboard players remove @s vn4hitc 1
execute as @a[tag=vn_ngu] at @s run function vn4:decor/ngu_quick
execute if score #t vn4 matches 0 as @a[nbt={SelectedItem:{id:"minecraft:lantern",count:1,components:{"minecraft:custom_data":{vietnam:"long_den"}}}}] run function vn4:lan/sway1
execute if score #t vn4 matches 5 as @a[nbt={SelectedItem:{id:"minecraft:lantern",count:1,components:{"minecraft:custom_data":{vietnam:"long_den"}}}}] run function vn4:lan/sway2
execute if score #t vn4 matches 10 as @a[nbt={SelectedItem:{id:"minecraft:lantern",count:1,components:{"minecraft:custom_data":{vietnam:"long_den"}}}}] run function vn4:lan/sway3
execute if score #t vn4 matches 15 as @a[nbt={SelectedItem:{id:"minecraft:lantern",count:1,components:{"minecraft:custom_data":{vietnam:"long_den"}}}}] run function vn4:lan/sway2
