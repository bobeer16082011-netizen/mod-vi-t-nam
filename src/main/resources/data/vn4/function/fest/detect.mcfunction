scoreboard players set #fest vn4 0
execute if score #vs vn4 matches 0 if score #vd vn4 matches 1..3 run scoreboard players set #fest vn4 1
execute if score #vs vn4 matches 1 if score #vd vn4 matches 5..6 run scoreboard players set #fest vn4 2
execute if score #vs vn4 matches 2 if score #vd vn4 matches 15..16 run scoreboard players set #fest vn4 3
execute if score #vs vn4 matches 3 if score #vd vn4 matches 23..24 run scoreboard players set #fest vn4 4
execute if score #vs vn4 matches 3 if score #vd vn4 >= #vlen vn4 run scoreboard players set #fest vn4 5
scoreboard players operation #key vn4 = #vyear vn4
scoreboard players operation #key vn4 *= #10000 vn4
scoreboard players operation #tmp vn4 = #vs vn4
scoreboard players operation #tmp vn4 *= #100 vn4
scoreboard players operation #key vn4 += #tmp vn4
scoreboard players operation #key vn4 += #vd vn4
scoreboard players operation #dkey vn4 = #key vn4
execute if score #force vn4 matches 1..5 run function vn4:fest/forced
