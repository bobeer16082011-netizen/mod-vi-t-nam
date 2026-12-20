package vn.vietnam4;

import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;

/** Hiệu ứng phụ của bánh kẹo, mứt (ngoài danh sách hiệu ứng trong ItemData). */
final class Candy {
    private Candy() {}

    /** Gọi sau khi ăn món (cầm trên tay hoặc ăn từng phần món đặt bàn). */
    static void extra(LivingEntity e, String dishId) {
        if (dishId.equals("mut_gung") && !e.level().isClientSide()) {
            e.removeEffect(MobEffects.SLOWNESS);
        }
    }
}
