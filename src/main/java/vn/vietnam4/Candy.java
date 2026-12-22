package vn.vietnam4;

import java.util.HashMap;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

import net.minecraft.ChatFormatting;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;

/** Hiệu ứng phụ của bánh kẹo, mứt (ngoài danh sách hiệu ứng trong ItemData) và combo "Thưởng Trà Đón Xuân". */
final class Candy {
    /** Món ngọt ăn kèm trà. */
    private static final Set<String> SWEETS = Set.of("mut_dua", "mut_gung", "mut_bi", "mut_sen", "mut_tet", "banh_com",
            "keo_lac", "keo_me_xung", "banh_dau_xanh");
    /** Trà còn nóng trong 2 phút (tick). */
    private static final int TEA_TICKS = 2400;
    private static final Map<UUID, Integer> TEA = new HashMap<>();

    private Candy() {}

    /** Người chơi vừa nhấp trà nóng (ấm chén, bàn trà). */
    static void tea(ServerPlayer p) {
        TEA.put(p.getUUID(), ((ServerLevel) p.level()).getServer().getTickCount());
    }

    /** Gọi sau khi ăn món (cầm trên tay hoặc ăn từng phần món đặt bàn). */
    static void extra(LivingEntity e, String dishId) {
        if (e.level().isClientSide()) {
            return;
        }
        if (dishId.equals("mut_gung")) {
            e.removeEffect(MobEffects.SLOWNESS);
        }
        if (dishId.equals("keo_lac")) {
            Fx.sound(e.level(), e.blockPosition(), SoundEvents.WOOD_BREAK, 0.5f, 1.7f);
        }
        if (e instanceof ServerPlayer sp && SWEETS.contains(dishId)) {
            if (dishId.equals("banh_dau_xanh")) {
                if (teaHot(sp)) {
                    sp.addEffect(new MobEffectInstance(MobEffects.HASTE, 1200, 0));
                } else {
                    Fx.bar(sp, "Bánh đậu xanh hơi khô... nhấp thêm chén trà nóng nhé!", ChatFormatting.YELLOW);
                }
            }
            // me xung an kem tra: combo keo dai gap doi
            combo(sp, dishId.equals("keo_me_xung") ? 2 : 1);
        }
    }

    private static boolean teaHot(ServerPlayer sp) {
        Integer t = TEA.get(sp.getUUID());
        return t != null && ((ServerLevel) sp.level()).getServer().getTickCount() - t <= TEA_TICKS;
    }

    /** Ăn mứt khi trà còn nóng: hồi phục nhanh + Vận may I. */
    private static void combo(ServerPlayer sp, int times) {
        ServerLevel level = (ServerLevel) sp.level();
        if (!teaHot(sp)) {
            return;
        }
        TEA.remove(sp.getUUID());
        sp.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 200 * times, 1));
        sp.addEffect(new MobEffectInstance(MobEffects.LUCK, 1200 * times, 0));
        Fx.particles(level, ParticleTypes.HAPPY_VILLAGER, sp.getX(), sp.getY() + 1.0, sp.getZ(), 12, 0.4, 0.0);
        Fx.say(sp, "Thưởng Trà Đón Xuân! Nhấp trà nóng, nhâm nhi mứt Tết: hồi phục nhanh và Vận may.", ChatFormatting.GOLD);
    }
}
