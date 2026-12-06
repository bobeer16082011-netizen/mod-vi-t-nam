execute if entity @s[tag=vn_ready] run return run function vn4:pot/collect
execute if entity @s[tag=vn_cooking] run return run function vn4:pot/wait
execute on target run function vn4:pot/fresh
