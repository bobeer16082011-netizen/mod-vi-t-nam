scoreboard players set #held vn4 0
execute unless items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{decor:1b}] run return 0
data modify storage vn4:tmp id set from entity @s SelectedItem.components."minecraft:custom_data".vietnam
scoreboard players set #held vn4 1
