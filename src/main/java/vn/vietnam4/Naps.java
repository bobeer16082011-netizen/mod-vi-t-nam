package vn.vietnam4;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

import net.minecraft.ChatFormatting;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;

/** Ngủ trưa trên chõng/phản có gối: mỗi giây hồi máu; đủ giờ thì dậy khoẻ, hết mệt mỏi. */
final class Naps {
    static final int NAP_SECONDS = 20;
    private static final Map<UUID, Integer> SECONDS = new HashMap<>();

    private Naps() {}

    static void begin(ServerPlayer p) {
        SECONDS.put(p.getUUID(), 0);
        Fx.bar(p, "Bạn nằm ngủ trưa · Shift để dậy sớm", ChatFormatting.AQUA);
    }

    static int count() {
        return SECONDS.size();
    }

    static void tick(MinecraftServer server, boolean second) {
        if (SECONDS.isEmpty()) {
            return;
        }
        List<ServerPlayer> online = new ArrayList<>();
        for (ServerLevel level : server.getAllLevels()) {
            online.addAll(level.players());
        }
        for (ServerPlayer p : online) {
            UUID id = p.getUUID();
            if (!SECONDS.containsKey(id)) {
                continue;
            }
            Entity v = p.getVehicle();
            if (v == null || !v.entityTags().contains(Seats.TAG)) {
                SECONDS.remove(id);
                continue;
            }
            if (p.hurtTime > 0) {
                p.stopRiding();
                SECONDS.remove(id);
                Fx.bar(p, "Bạn bị đánh thức!", ChatFormatting.YELLOW);
                continue;
            }
            if (!second) {
                continue;
            }
            int s = SECONDS.merge(id, 1, Integer::sum);
            p.heal(1.0f);
            if (s >= NAP_SECONDS) {
                wakeRefreshed(p);
            } else {
                Fx.bar(p, "Zzz... ngủ trưa " + s + "/" + NAP_SECONDS + " giây", ChatFormatting.AQUA);
            }
        }
        SECONDS.keySet().removeIf(id -> online.stream().noneMatch(p -> p.getUUID().equals(id)));
    }

    private static void wakeRefreshed(ServerPlayer p) {
        SECONDS.remove(p.getUUID());
        p.stopRiding();
        p.removeEffect(MobEffects.SLOWNESS);
        p.removeEffect(MobEffects.MINING_FATIGUE);
        p.removeEffect(MobEffects.WEAKNESS);
        p.removeEffect(MobEffects.NAUSEA);
        p.removeEffect(MobEffects.HUNGER);
        p.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 100, 0));
        p.addEffect(new MobEffectInstance(MobEffects.SPEED, 600, 0));
        Fx.say(p, "Ngủ trưa dậy khoẻ re: hết mệt mỏi, hồi máu và chạy nhanh một lúc.", ChatFormatting.GREEN);
    }
}
