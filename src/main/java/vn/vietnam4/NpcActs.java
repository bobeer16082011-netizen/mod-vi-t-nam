package vn.vietnam4;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.UUID;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;

/**
 * Hành vi của khách lễ hội: ông đồ và ông bán hàng đi dạo quanh sạp, ông đồ viết chữ tặng,
 * ông bán hàng được mời trà thì bớt giá, đoàn lân múa theo đường cong Catmull-Rom 15 giây.
 * Trạng thái chỉ giữ trong bộ nhớ: khởi động lại máy chủ thì mọi người trở về chỗ cũ.
 */
final class NpcActs {
    static final int DANCE_TICKS = 300;
    private static final int STROLL_CYCLE = 600;
    /** Đường múa hình số 8 quanh chỗ đứng: {tiến, sang trái} tính bằng ô. */
    private static final double[][] PATH = {
        {0.0, 0.0}, {1.2, 1.6}, {0.0, 2.6}, {-1.2, 1.6}, {0.0, 0.0}, {1.2, -1.6}, {0.0, -2.6}, {-1.2, -1.6},
    };

    /** Một nhóm đang đứng ngoài đời (dựng lại mỗi giây từ thẻ của thực thể). */
    private record Crew(Entity main, List<Entity> parts, int kind, double x, double y, double z, float yaw) {}

    private static final class State {
        int clock;
        double dx;
        double dz;
        boolean away;
        int dance = -1;
    }

    private record Writing(UUID npc, int due) {}

    private static final List<Crew> CREWS = new ArrayList<>();
    private static final Map<UUID, State> STATES = new HashMap<>();
    private static final Map<UUID, Writing> WRITING = new HashMap<>();
    private static final Map<UUID, Long> GIFTED = new HashMap<>();
    private static final Map<UUID, Long> TEA = new HashMap<>();
    private static final Map<UUID, Integer> BLESSED = new HashMap<>();

    private NpcActs() {}

    // ---- thẻ ----

    static String homeTag(double x, double y, double z, float yaw) {
        return String.format(Locale.ROOT, "vn_home:%.3f:%.3f:%.3f:%.2f", x, y, z, yaw);
    }

    private static Crew crew(Entity main, List<Entity> displays, int kind) {
        String group = null;
        double[] home = null;
        for (String t : main.entityTags()) {
            if (t.startsWith("vn_g_")) {
                group = t;
            } else if (t.startsWith("vn_home:")) {
                String[] p = t.split(":");
                try {
                    home = new double[] {Double.parseDouble(p[1]), Double.parseDouble(p[2]), Double.parseDouble(p[3]),
                            Double.parseDouble(p[4])};
                } catch (RuntimeException e) {
                    home = null;
                }
            }
        }
        if (group == null || home == null) {
            return null; // khách gọi từ bản cũ: đứng yên như trước
        }
        List<Entity> parts = new ArrayList<>();
        for (Entity d : displays) {
            if (d.entityTags().contains(group) && d.entityTags().contains("vn_move")) {
                parts.add(d);
            }
        }
        return new Crew(main, parts, kind, home[0], home[1], home[2], (float) home[3]);
    }

    static void collect(List<Entity> odo, List<Entity> odoD, List<Entity> thuong, List<Entity> thuongD,
                        List<Entity> lan, List<Entity> lanD) {
        CREWS.clear();
        add(odo, odoD, Npcs.ODO);
        add(thuong, thuongD, Npcs.THUONG);
        add(lan, lanD, Npcs.LAN);
        STATES.keySet().removeIf(id -> CREWS.stream().noneMatch(c -> c.main().getUUID().equals(id)));
    }

    private static void add(List<Entity> mains, List<Entity> displays, int kind) {
        for (Entity e : mains) {
            Crew c = crew(e, displays, kind);
            if (c != null) {
                CREWS.add(c);
            }
        }
    }

    // ---- nhịp ----

    /** Gọi mỗi 2 tick. */
    static void move(ServerLevel level) {
        int now = level.getServer().getTickCount();
        writingDone(level, now);
        for (Crew c : CREWS) {
            if (c.main().isRemoved()) {
                continue;
            }
            State s = STATES.computeIfAbsent(c.main().getUUID(), k -> new State());
            if (c.kind() == Npcs.LAN) {
                dance(level, c, s);
            } else {
                stroll(level, c, s);
            }
        }
    }

    private static double fx(float yaw) {
        return -Math.sin(Math.toRadians(yaw));
    }

    private static double fz(float yaw) {
        return Math.cos(Math.toRadians(yaw));
    }

    private static float face(double dx, double dz) {
        return (float) Math.toDegrees(Math.atan2(-dx, dz));
    }

    private static void place(Entity e, double x, double y, double z, float yaw) {
        e.snapTo(x, y, z, yaw, 0.0f);
        if (e instanceof LivingEntity l) {
            l.setYHeadRot(yaw);
            l.setYBodyRot(yaw);
        }
    }

    /** Dời người chính, hình và bảng tên; sạp hàng đứng yên. */
    private static void placeCrew(Crew c, double x, double y, double z, float yaw) {
        place(c.main(), x, y, z, yaw);
        for (Entity e : c.parts()) {
            if (e.entityTags().contains("vn_lbl")) {
                place(e, x, y + (c.kind() == Npcs.LAN ? 3.3 : 2.55), z, yaw);
            } else if (!e.entityTags().contains("vn_fig_dia")) {
                place(e, x, y, z, yaw);
            }
        }
    }

    private static boolean playerClose(ServerLevel level, Entity e, double r) {
        for (ServerPlayer p : level.players()) {
            if (!p.isSpectator() && p.distanceToSqr(e) < r * r) {
                return true;
            }
        }
        return false;
    }

    private static boolean clear(ServerLevel level, double x, double y, double z) {
        BlockPos feet = BlockPos.containing(x, y + 0.01, z);
        return level.hasChunkAt(feet) && level.getBlockState(feet).getCollisionShape(level, feet).isEmpty()
                && level.getBlockState(feet.above()).getCollisionShape(level, feet.above()).isEmpty()
                && !level.getBlockState(feet.below()).getCollisionShape(level, feet.below()).isEmpty()
                && level.getFluidState(feet).isEmpty();
    }

    private static void pickTarget(ServerLevel level, Crew c, State s) {
        s.dx = 0.0;
        s.dz = 0.0;
        for (int i = 0; i < 8; i++) {
            double f = 1.4 + level.getRandom().nextDouble() * 1.2;
            double l = level.getRandom().nextDouble() * 5.0 - 2.5;
            double dx = fx(c.yaw()) * f + Math.cos(Math.toRadians(c.yaw())) * l;
            double dz = fz(c.yaw()) * f + Math.sin(Math.toRadians(c.yaw())) * l;
            boolean ok = true;
            for (int k = 1; k <= 4; k++) {
                ok &= clear(level, c.x() + dx * k / 4.0, c.y(), c.z() + dz * k / 4.0);
            }
            if (ok) {
                s.dx = dx;
                s.dz = dz;
                return;
            }
        }
    }

    /** 30 giây một vòng: ngồi sạp 15 giây, đi ra 3 giây, đứng ngắm 5 giây, đi về 3 giây. Có khách đến gần thì dừng. */
    private static void stroll(ServerLevel level, Crew c, State s) {
        if (playerClose(level, c.main(), 2.8) || isWriting(c.main().getUUID())) {
            return;
        }
        s.clock += 2;
        int t = s.clock % STROLL_CYCLE;
        double k;
        float yaw = c.yaw();
        if (t < 300) {
            k = 0.0;
        } else if (t < 360) {
            if (t < 302) {
                pickTarget(level, c, s);
            }
            k = (t - 300) / 60.0;
            yaw = face(s.dx, s.dz);
        } else if (t < 460) {
            k = 1.0;
            yaw = face(s.dx, s.dz) + (float) (45.0 * Math.sin((t - 360) / 16.0));
        } else if (t < 520) {
            k = 1.0 - (t - 460) / 60.0;
            yaw = face(-s.dx, -s.dz);
        } else {
            k = 0.0;
        }
        if (s.dx == 0.0 && s.dz == 0.0) {
            k = 0.0;
            yaw = c.yaw();
        }
        if (k == 0.0 && !s.away) {
            return;
        }
        s.away = k > 0.0;
        boolean walking = (t >= 300 && t < 360) || (t >= 460 && t < 520);
        double bob = walking && k > 0.0 ? 0.05 * Math.abs(Math.sin(t * 0.35)) : 0.0;
        placeCrew(c, c.x() + s.dx * k, c.y() + bob, c.z() + s.dz * k, k > 0.0 ? yaw : c.yaw());
    }

    // ---- múa lân ----

    /** Catmull-Rom khép kín qua các điểm của PATH; u tính bằng đoạn. */
    static double[] spline(double u) {
        int n = PATH.length;
        double w = ((u % n) + n) % n;
        int i = (int) w;
        double t = w - i;
        double[] out = new double[2];
        for (int k = 0; k < 2; k++) {
            double p0 = PATH[(i + n - 1) % n][k];
            double p1 = PATH[i % n][k];
            double p2 = PATH[(i + 1) % n][k];
            double p3 = PATH[(i + 2) % n][k];
            out[k] = 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                    + (3 * p1 - p0 - 3 * p2 + p3) * t * t * t);
        }
        return out;
    }

    private static double[] world(Crew c, double[] local) {
        double lx = Math.cos(Math.toRadians(c.yaw()));
        double lz = Math.sin(Math.toRadians(c.yaw()));
        return new double[] {c.x() + fx(c.yaw()) * local[0] + lx * local[1], c.z() + fz(c.yaw()) * local[0] + lz * local[1]};
    }

    private static void dance(ServerLevel level, Crew c, State s) {
        if (s.dance < 0) {
            return;
        }
        s.dance += 2;
        int e = s.dance;
        // Ông Địa đứng bên phải đoàn, khi múa thì chạy trước dẫn lân
        double[] diaHome = world(c, new double[] {0.6, -2.4});
        if (e >= DANCE_TICKS) {
            s.dance = -1;
            placeCrew(c, c.x(), c.y(), c.z(), c.yaw());
            for (Entity p : c.parts()) {
                if (p.entityTags().contains("vn_fig_dia")) {
                    place(p, diaHome[0], c.y(), diaHome[1], c.yaw());
                }
            }
            return;
        }
        double u = e * (double) PATH.length / DANCE_TICKS;
        double[] now = world(c, spline(u));
        double[] next = world(c, spline(u + 0.15));
        double hop = Math.abs(Math.sin(Math.PI * e / 20.0)) * ((e / 40) % 2 == 1 ? 0.6 : 0.12);
        placeCrew(c, now[0], c.y() + hop, now[1], face(next[0] - now[0], next[1] - now[1]));
        double blend = Math.min(1.0, Math.min(e, DANCE_TICKS - e) / 40.0);
        double[] lead = world(c, spline(u + 1.0));
        double[] after = world(c, spline(u + 1.15));
        for (Entity p : c.parts()) {
            if (p.entityTags().contains("vn_fig_dia")) {
                double px = diaHome[0] + (lead[0] - diaHome[0]) * blend;
                double pz = diaHome[1] + (lead[1] - diaHome[1]) * blend;
                float yaw = blend < 1.0 ? c.yaw() : face(after[0] - lead[0], after[1] - lead[1]);
                place(p, px, c.y(), pz, yaw);
            }
        }
        if (e % 20 == 0) {
            level.sendParticles(ParticleTypes.FIREWORK, now[0], c.y() + 2.6, now[1], 12, 0.6, 0.4, 0.6, 0.06);
        }
        if (e % 60 == 0) {
            level.playSound(null, BlockPos.containing(now[0], c.y() + 1, now[1]), SoundEvents.FIREWORK_ROCKET_TWINKLE,
                    SoundSource.NEUTRAL, 2.0f, 1.0f);
        }
    }

    static boolean dancing(Entity lion) {
        State s = STATES.get(lion.getUUID());
        return s != null && s.dance >= 0;
    }

    /** Lân bắt đầu múa 15 giây; người đứng quanh được Phúc Lộc (mỗi người 2 phút một lần). */
    static boolean startDance(ServerLevel level, Entity lion) {
        State s = STATES.computeIfAbsent(lion.getUUID(), k -> new State());
        if (s.dance >= 0) {
            return false;
        }
        s.dance = 0;
        int now = level.getServer().getTickCount();
        level.playSound(null, lion.blockPosition(), SoundEvents.FIREWORK_ROCKET_LAUNCH, SoundSource.NEUTRAL, 2.0f, 1.0f);
        for (ServerPlayer p : level.players()) {
            if (p.isSpectator() || p.distanceToSqr(lion) > 16.0 * 16.0) {
                continue;
            }
            Integer until = BLESSED.get(p.getUUID());
            if (until != null && until > now) {
                continue;
            }
            BLESSED.put(p.getUUID(), now + 2400);
            p.addEffect(new MobEffectInstance(MobEffects.LUCK, 300 * 20, 0));
            p.addEffect(new MobEffectInstance(MobEffects.SPEED, 60 * 20, 0));
            PhucLoc.add(level, p, 2);
            Fx.say(p, "Lân múa mừng xuân! Bạn được Phúc Lộc: Vận may 5 phút, Nhanh nhẹn 1 phút.", ChatFormatting.GOLD);
        }
        return true;
    }

    /** Gõ trống ếch: đoàn lân ở gần (16 ô) múa theo. */
    static int drum(ServerLevel level, BlockPos pos) {
        int n = 0;
        for (Crew c : CREWS) {
            if (c.kind() == Npcs.LAN && !c.main().isRemoved()
                    && c.main().distanceToSqr(pos.getX() + 0.5, pos.getY(), pos.getZ() + 0.5) <= 16.0 * 16.0) {
                startDance(level, c.main());
                n++;
            }
        }
        return n;
    }

    // ---- ông đồ viết chữ tặng ----

    private static boolean isWriting(UUID npc) {
        for (Writing w : WRITING.values()) {
            if (w.npc().equals(npc)) {
                return true;
            }
        }
        return false;
    }

    /** Đưa ông đồ một tờ giấy: mỗi ngày một lần ông viết tặng câu đối hoặc tờ lịch. Trả false nếu hôm nay đã tặng. */
    static boolean askCalligraphy(ServerLevel level, ServerPlayer p, Entity odo, ItemStack paper) {
        long day = Cal.day(level.getServer());
        Long last = GIFTED.get(p.getUUID());
        if (!paper.is(Items.PAPER) || WRITING.containsKey(p.getUUID()) || (last != null && last == day)) {
            return false;
        }
        GIFTED.put(p.getUUID(), day);
        if (!p.hasInfiniteMaterials()) {
            paper.shrink(1);
        }
        WRITING.put(p.getUUID(), new Writing(odo.getUUID(), level.getServer().getTickCount() + 60));
        Fx.sound(level, odo.blockPosition(), SoundEvents.BOOK_PAGE_TURN, 1.0f, 1.0f);
        level.sendParticles(ParticleTypes.SQUID_INK, odo.getX(), odo.getY() + 1.1, odo.getZ(), 6, 0.3, 0.1, 0.3, 0.01);
        Fx.say(p, "Ông đồ mài mực, trải giấy đỏ: \"Đợi ta một chút, ta viết tặng con đôi chữ đầu năm.\"", ChatFormatting.GOLD);
        return true;
    }

    private static void writingDone(ServerLevel level, int now) {
        var it = WRITING.entrySet().iterator();
        while (it.hasNext()) {
            var en = it.next();
            if (en.getValue().due() > now) {
                continue;
            }
            ServerPlayer p = level.getServer().getPlayerList().getPlayer(en.getKey());
            it.remove();
            if (p == null) {
                continue;
            }
            int fest = Fest.current(level.getServer());
            String id = fest == 1 || fest == 5 || level.getRandom().nextBoolean() ? "cau_doi" : "lich";
            LiXiItem.give(p, ViItems.stack(id, 1));
            PhucLoc.add(level, p, 1);
            level.playSound(null, p.blockPosition(), SoundEvents.EXPERIENCE_ORB_PICKUP, SoundSource.PLAYERS, 1.0f, 1.0f);
            Fx.say(p, id.equals("cau_doi") ? "Ông đồ tặng bạn đôi câu đối đỏ. Chúc vạn sự như ý!"
                    : "Ông đồ tặng bạn tờ lịch đầu năm. Chúc năm mới bình an!", ChatFormatting.GOLD);
        }
    }

    // ---- ông bán hàng: mời trà thì bớt giá ----

    static boolean hasTea(ServerPlayer p) {
        Long day = TEA.get(p.getUUID());
        return day != null && day == Cal.day(((ServerLevel) p.level()).getServer());
    }

    static void offerTea(ServerLevel level, ServerPlayer p, ItemStack held) {
        if (!"am_chen".equals(ViItems.idOf(held)) || hasTea(p)) {
            return;
        }
        if (!p.hasInfiniteMaterials()) {
            held.shrink(1);
        }
        TEA.put(p.getUUID(), Cal.day(level.getServer()));
        Fx.sound(level, p.blockPosition(), SoundEvents.GENERIC_DRINK, 1.0f, 1.0f);
        Fx.say(p, "Ông bán hàng nhấp chén trà: \"Quý quá! Hôm nay bác bớt cho cháu.\"", ChatFormatting.GREEN);
    }
}
