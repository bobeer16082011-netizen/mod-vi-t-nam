package vn.vietnam4.item;

import net.minecraft.world.item.Item;

/**
 * Đôi đũa. Chuột phải vào món bày trên bàn để gắp: tay kia cầm Bát cơm thì gắp lên cơm, không thì ăn luôn.
 * Phần xử lý nằm ở FoodDatBlock.
 */
public class DoiDuaItem extends Item {
    public DoiDuaItem(Item.Properties props) {
        super(props);
    }
}
