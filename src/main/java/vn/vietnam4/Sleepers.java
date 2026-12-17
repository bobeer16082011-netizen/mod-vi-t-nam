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

/** Ngủ võng ban đêm: mọi người ở Overworld cùng nằm võng thì qua đêm (có thể tắt bằng /vn4 vongskip off). */
final class Sleepers {
    static boolean skipNight = true;

    private static final Map<UUID, Integer> SECONDS = new HashMap<>();
    private static int ticks;

    private Sleepers() {}

    static boolean isSleeping(UUID id) {
        return SECONDS.containsKey(id);
    }

    static void begin(ServerPlayer p) {
        SECONDS.put(p.getUUID(), 0);
        Fx.bar(p, "Bạn nằm võng ngủ · Shift để dậy", ChatFormatting.AQUA);
    }

    private static void wake(ServerPlayer p, String why) {
        SECONDS.remove(p.getUUID());
        p.removeEffect(MobEffects.BLINDNESS);
        if (why != null) {
            Fx.bar(p, why, ChatFormatting.YELLOW);
        }
    }

    static void tick(MinecraftServer server) {
        ticks++;
        if (ticks % 20 == 0) {
            Seats.sweep(server);
        }
        Naps.tick(server, ticks % 20 == 0);
        if (SECONDS.isEmpty()) {
            return;
        }
        boolean second = ticks % 20 == 0;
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
                wake(p, null);
                continue;
            }
            ServerLevel level = (ServerLevel) p.level();
            if (!level.isDarkOutside()) {
                p.stopRiding();
                wake(p, "Trời sáng rồi, bạn đã ngủ dậy.");
                continue;
            }
            if (p.hurtTime > 0) {
                p.stopRiding();
                wake(p, "Bạn bị đánh thức!");
                continue;
            }
            if (second) {
                int s = SECONDS.merge(id, 1, Integer::sum);
                p.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 60, 0, false, false));
                Fx.bar(p, "Zzz... " + s + " giây", ChatFormatting.AQUA);
            }
        }
        SECONDS.keySet().removeIf(id -> online.stream().noneMatch(p -> p.getUUID().equals(id)));
        if (second && skipNight) {
            checkSkip(server);
        }
    }

    private static void checkSkip(MinecraftServer server) {
        int all = 0;
        int asleep = 0;
        for (ServerPlayer p : server.overworld().players()) {
            if (p.isSpectator()) {
                continue;
            }
            all++;
            Integer s = SECONDS.get(p.getUUID());
            if (s != null && s >= 5) {
                asleep++;
            }
        }
        if (asleep >= 1 && asleep == all) {
            Fx.runServer(server, "time of minecraft:overworld set day");
            Fx.runServer(server, "weather clear");
            for (ServerPlayer p : server.overworld().players()) {
                Fx.say(p, "Mọi người đã ngủ yên một giấc: trời sáng rồi!", ChatFormatting.YELLOW);
            }
        }
    }
}
