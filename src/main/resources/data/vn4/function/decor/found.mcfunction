scoreboard players set #hit vn4 1
execute if data storage vn4:tmp {id:"ban_che_tao"} run return run function vn4:table/place
execute if data storage vn4:tmp {id:"cui"} run return run function vn4:cui/place
function vn4:decor/size
execute if score #solid vn4 matches 1 align xyz if entity @a[dx=0,dy=0,dz=0] run return run tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Không đặt được vì có người đứng trong ô đó. Hãy bước ra.","color":"gray","bold":false}]
function vn4:decor/place with storage vn4:tmp
execute if data storage vn4:tmp {id:"lich"} run function vn4:lich/info
