package vn.vietnam4;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

import net.minecraft.ChatFormatting;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;

/** Mâm cỗ Tết: ăn đủ bánh chưng, giò chả, thịt đông và mứt trong 5 phút thì nhận buff "No Đủ Ngày Tết". */
final class Banquet {
    static final String[] FEAST = {"banh_chung", "gio_cha", "thit_dong", "mut_tet"};
    static final int WINDOW_TICKS = 6000;

    private static final Map<UUID, Map<String, Integer>> EATEN = new HashMap<>();

    private Banquet() {}

    /** Ghi nhận người chơi vừa ăn món này (từ món đặt trên bàn hoặc cầm trên tay). */
    static void record(ServerPlayer p, String dish) {
        ServerLevel level = (ServerLevel) p.level();
        int now = level.getServer().getTickCount();
        Map<String, Integer> m = EATEN.computeIfAbsent(p.getUUID(), k -> new HashMap<>());
        m.put(dish, now);
        for (String need : FEAST) {
            Integer t = m.get(need);
            if (t == null || now - t > WINDOW_TICKS) {
                return;
            }
        }
        m.clear();
        grant(level, p);
    }

    static boolean complete(ServerPlayer p) {
        Map<String, Integer> m = EATEN.get(p.getUUID());
        if (m == null) {
            return false;
        }
        int now = ((ServerLevel) p.level()).getServer().getTickCount();
        for (String need : FEAST) {
            Integer t = m.get(need);
            if (t == null || now - t > WINDOW_TICKS) {
                return false;
            }
        }
        return true;
    }

    private static void grant(ServerLevel level, ServerPlayer p) {
        p.addEffect(new MobEffectInstance(MobEffects.SATURATION, 200, 0));
        p.addEffect(new MobEffectInstance(MobEffects.LUCK, 3600, 0));
        p.addEffect(new MobEffectInstance(MobEffects.HASTE, 3600, 0));
        Fx.particles(level, ParticleTypes.HAPPY_VILLAGER, p.getX(), p.getY() + 1.0, p.getZ(), 20, 0.5, 0.0);
        Fx.say(p, "No Đủ Ngày Tết! Ăn đủ mâm cỗ: no bụng, may mắn và đào nhanh 3 phút.", ChatFormatting.GOLD);
    }
}
