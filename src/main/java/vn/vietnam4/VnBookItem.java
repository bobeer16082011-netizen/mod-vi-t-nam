package vn.vietnam4;

import net.minecraft.world.item.Item;
import net.minecraft.world.item.WrittenBookItem;

/** Sổ tay / Sách công thức: mở như sách đã ký, nội dung nằm trong vn4_books/*.json. */
final class VnBookItem extends WrittenBookItem {
    VnBookItem(Item.Properties props) {
        super(props);
    }
}
