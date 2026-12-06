scoreboard players set #ok vn4 0
execute store success score #ok vn4 run function vn4:shop/dialog_odo with storage vn4:ui
execute if score #ok vn4 matches 0 run function vn4:shop/chat_odo
