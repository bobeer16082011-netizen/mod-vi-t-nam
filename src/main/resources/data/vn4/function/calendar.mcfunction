execute store result score #vtod vn4 run time query time
scoreboard players operation #vtod vn4 %= #24000 vn4
execute if score #own vn4 matches 1 run function vn4:cal_own
execute unless score #own vn4 matches 1 if data storage seasons:cfg min run function vn4:cal_seasons
execute unless score #own vn4 matches 1 unless data storage seasons:cfg min run function vn4:cal_own
function vn4:fest/detect
execute unless score #dkey vn4 = #lastday vn4 run function vn4:odo/newday
scoreboard players operation #lastday vn4 = #dkey vn4
execute unless score #key vn4 = #lastkey vn4 if score #fest vn4 matches 1.. run function vn4:fest/announce
scoreboard players operation #lastkey vn4 = #key vn4
