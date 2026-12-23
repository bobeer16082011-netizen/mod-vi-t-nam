package vn.vietnam4;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.function.Supplier;

import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.Items;

/**
 * Cấu hình một món bày cỗ (xxx_dat), lấy từ dữ liệu vật phẩm ItemData nên thêm món mới không phải viết thêm code.
 *
 * @param maxServings         số phần ăn (3 phần, khớp 3 nấc vơi của mô hình)
 * @param nutritionPerServing độ no mỗi phần
 * @param saturationModifier  độ bão hòa mỗi phần (dùng cho miếng cắt)
 * @param sliceItem           vật phẩm nhận được khi dùng dao cắt (null nếu món không cắt được)
 * @param containerItem       đĩa/bát nhận lại khi dọn bàn
 * @param effects             hiệu ứng riêng của món kèm xác suất
 * @param alwaysEdible        ăn được cả khi đã no (món có hiệu ứng, trà, bánh kẹo)
 */
record FeastFoodProperties(int maxServings, int nutritionPerServing, float saturationModifier,
                           Supplier<Item> sliceItem, Supplier<Item> containerItem, List<Eff> effects,
                           boolean alwaysEdible) {

    record Eff(Supplier<MobEffectInstance> effect, float chance) {}

    /** Món cắt được bằng dao: có vật phẩm miếng "xxx_mieng". */
    static final Set<String> SLICEABLE = Set.of("banh_chung", "banh_tro", "banh_trung_thu", "gio_cha", "thit_dong",
            "banh_flan", "banh_day", "banh_mi");

    private static final Map<String, FeastFoodProperties> CACHE = new HashMap<>();

    static FeastFoodProperties of(String dishId) {
        return CACHE.computeIfAbsent(dishId, FeastFoodProperties::build);
    }

    private static FeastFoodProperties build(String dishId) {
        ItemData.Def d = null;
        for (ItemData.Def x : ItemData.LIST) {
            if (x.id().equals(dishId)) {
                d = x;
                break;
            }
        }
        int nutrition = d != null && d.nutrition() >= 0 ? d.nutrition() : 8;
        float sat = d != null && d.nutrition() >= 0 ? d.saturation() : 6.0f;
        List<Eff> fx = new ArrayList<>();
        if (d != null && !d.effects().isEmpty()) {
            for (String spec : d.effects().split(";")) {
                String one = spec;
                fx.add(new Eff(() -> ViItems.effectList(one).get(0), 1.0f));
            }
        }
        boolean always = d != null && (d.always() || !d.effects().isEmpty() || d.anim().equals("drink"));
        Supplier<Item> slice = SLICEABLE.contains(dishId) ? () -> ViItems.BY_ID.get(dishId + "_mieng") : null;
        return new FeastFoodProperties("ca_kho".equals(dishId) ? 4 : 3, Math.max(2, (nutrition + 2) / 3), sat / 3.0f, slice, () -> Items.BOWL, fx, always);
    }
}
