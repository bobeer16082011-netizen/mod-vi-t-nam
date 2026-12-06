scoreboard players set #odo vn4 0
execute store result score #q vn4 run random value 1..100
execute if score #q vn4 matches ..25 run scoreboard players set #odo vn4 2
scoreboard players operation #odt vn4 = #vlen vn4
scoreboard players operation #odt vn4 -= #vd vn4
execute if score #vs vn4 matches 3 if score #odt vn4 matches ..5 run scoreboard players set #odo vn4 1
execute if score #vs vn4 matches 0 if score #vd vn4 matches 1..3 run scoreboard players set #odo vn4 1
execute unless score #odo vn4 matches 1 run function vn4:odo/leave_all
scoreboard players set #thuong vn4 0
execute store result score #q vn4 run random value 1..100
execute if score #q vn4 matches ..33 run scoreboard players set #thuong vn4 1
function vn4:thuong/leave_all
