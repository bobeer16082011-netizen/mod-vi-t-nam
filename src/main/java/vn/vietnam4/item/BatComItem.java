package vn.vietnam4.item;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;

import net.minecraft.ChatFormatting;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.Style;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.component.CustomModelData;
import net.minecraft.world.item.component.ItemLore;
import net.minecraft.world.level.Level;

import vn.vietnam4.FoodDatBlock;

/**
 * Bát cơm: giữ chuột phải để ăn (cơm vơi dần), ăn xong còn bát không. Đũa gắp được tối đa 3 miếng lên cơm,
 * lưu trong custom_model_data (vừa để hiện miếng trên mô hình, vừa để cộng tác dụng lúc ăn).
 */
public class BatComItem extends Item {
    public static final int MAX = 3;
    /** Món gắp được lên cơm; món nước (phở, bún...) thì chỉ ăn tại đĩa. */
    public static final Set<String> PINCHABLE = Set.of("gio_cha", "banh_day", "nem_ran", "goi_cuon", "banh_cuon",
            "thit_dong", "bun_cha", "ca_kho", "banh_chung", "banh_xeo", "khoai_nuong",
            "mut_tet", "mut_bi", "mut_dua", "mut_gung", "mut_sen");

    public BatComItem(Item.Properties props) {
        super(props);
    }

    public static List<String> pieces(ItemStack stack) {
        CustomModelData data = stack.get(DataComponents.CUSTOM_MODEL_DATA);
        return data == null ? List.of() : data.strings();
    }

    /** Thêm một miếng lên cơm; false nếu bát đã đủ 3 miếng. */
    public static boolean addPiece(ItemStack bowl, String dishId) {
        List<String> old = pieces(bowl);
        if (old.size() >= MAX) {
            return false;
        }
        List<String> next = new ArrayList<>(old);
        next.add(dishId);
        bowl.set(DataComponents.CUSTOM_MODEL_DATA, new CustomModelData(List.of(), List.of(), next, List.of()));
        List<Component> lore = new ArrayList<>();
        lore.add(line(Component.literal("Trên cơm có:"), ChatFormatting.GRAY));
        for (String id : next) {
            lore.add(line(Component.literal("• ").append(Component.translatable("block.vn4." + id + "_dat")), ChatFormatting.YELLOW));
        }
        bowl.set(DataComponents.LORE, new ItemLore(lore));
        return true;
    }

    private static Component line(net.minecraft.network.chat.MutableComponent text, ChatFormatting color) {
        return text.withStyle(Style.EMPTY.withColor(color).withItalic(false));
    }

    @Override
    public ItemStack finishUsingItem(ItemStack stack, Level level, LivingEntity entity) {
        List<String> got = List.copyOf(pieces(stack));
        ItemStack rest = super.finishUsingItem(stack, level, entity);
        if (entity instanceof ServerPlayer sp) {
            FoodDatBlock.homeMeal(sp, got);
        }
        return rest;
    }
}
