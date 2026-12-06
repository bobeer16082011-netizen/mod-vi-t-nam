scoreboard players operation #out vn4 = #vlen vn4
scoreboard players operation #out vn4 -= #vd vn4
execute if score #ts vn4 > #vs vn4 run function vn4:lich/until_later
execute if score #ts vn4 = #vs vn4 if score #td vn4 >= #vd vn4 run function vn4:lich/until_same
execute if score #ts vn4 = #vs vn4 if score #td vn4 < #vd vn4 run function vn4:lich/until_wrap
execute if score #ts vn4 < #vs vn4 run function vn4:lich/until_wrap
