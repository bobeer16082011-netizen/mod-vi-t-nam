scoreboard players set #sp vn4 0
execute store result score #pick vn4 run random value 1..3
execute if score #pick vn4 matches 1 run function vn4:odo/ring_a
execute if score #pick vn4 matches 2 run function vn4:odo/ring_b
execute if score #pick vn4 matches 3 run function vn4:odo/ring_c
