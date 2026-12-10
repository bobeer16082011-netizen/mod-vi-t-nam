package vn.vietnam4;

import java.util.ArrayList;
import java.util.List;

import it.unimi.dsi.fastutil.ints.IntList;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Holder;
import net.minecraft.core.particles.DustParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.monster.spider.CaveSpider;
import net.minecraft.world.entity.monster.Silverfish;
import net.minecraft.world.entity.projectile.FireworkRocketEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.component.FireworkExplosion;
import net.minecraft.world.item.component.Fireworks;
import net.minecraft.core.component.DataComponents;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.phys.AABB;

/**
 * Lịch lễ hội (bản Java của calendar/fest/gift/announce/ambient trong datapack cũ):
 * 11 ngày lễ trong năm 120 ngày, 5 lễ hội lớn có quà, pháo hoa, trống... và thông báo.
 */
final class Fest {
    /** season: 0..3, day: 1..30; fest: 0 hoặc số lễ hội lớn (1 Tết, 2 Đoan Ngọ, 3 Trung Thu, 4 Ông Táo, 5 Giao thừa). */
    record Ev(int season, int day, String name, ChatFormatting color, String where, int fest) {}

    static final Ev[] EVENTS = {
        new Ev(0, 1, "Tết Nguyên Đán", ChatFormatting.RED, "mùa Xuân, ngày 1", 1),
        new Ev(0, 10, "Rằm tháng Giêng (Tết Nguyên Tiêu)", ChatFormatting.YELLOW, "mùa Xuân, ngày 10", 0),
        new Ev(0, 20, "Giỗ Tổ Hùng Vương", ChatFormatting.GOLD, "mùa Xuân, ngày 20", 0),
        new Ev(1, 1, "Thống nhất đất nước · Quốc tế Lao động (30/4 - 1/5)", ChatFormatting.RED, "mùa Hạ, ngày 1", 0),
        new Ev(1, 5, "Tết Đoan Ngọ", ChatFormatting.GREEN, "mùa Hạ, ngày 5", 2),
        new Ev(2, 2, "Quốc khánh (2/9)", ChatFormatting.RED, "mùa Thu, ngày 2", 0),
        new Ev(2, 5, "Lễ Vu Lan (Rằm tháng 7)", ChatFormatting.LIGHT_PURPLE, "mùa Thu, ngày 5", 0),
        new Ev(2, 15, "Tết Trung Thu", ChatFormatting.GOLD, "mùa Thu, ngày 15", 3),
        new Ev(3, 8, "Ngày Nhà giáo Việt Nam (20/11)", ChatFormatting.AQUA, "mùa Đông, ngày 8", 0),
        new Ev(3, 23, "Ông Công Ông Táo", ChatFormatting.YELLOW, "mùa Đông, ngày 23", 4),
        new Ev(3, 30, "Giao thừa (đêm cuối năm)", ChatFormatting.DARK_RED, "cuối mùa Đông", 5),
    };

    static final String[] WEEKDAYS = {"Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ Nhật"};

    /** Lễ hội thử do người chơi bật (0 = tắt, 1..5). */
    static int forced = 0;
    private static int forcedCount = 0;
    /** Bật/tắt pháo hoa bay lên trời (lệnh /vn4 phaohoa). */
    static boolean rockets = true;

    private static long lastKey = -1;
    private static int tick = 0;

    private Fest() {}

    // ---- ngày giờ ----

    static int natural(MinecraftServer s) {
        int se = Cal.season(s);
        int d = Cal.dayOfSeason(s);
        if (se == 3 && d >= 30) {
            return 5;
        }
        if (se == 0 && d <= 3) {
            return 1;
        }
        if (se == 1 && d >= 5 && d <= 6) {
            return 2;
        }
        if (se == 2 && d >= 15 && d <= 16) {
            return 3;
        }
        if (se == 3 && d >= 23 && d <= 24) {
            return 4;
        }
        return 0;
    }

    /** Lễ hội đang diễn ra: 0 nếu không có. */
    static int current(MinecraftServer s) {
        return forced > 0 ? forced : natural(s);
    }

    /** Khóa của ngày lễ (mỗi ngày một khóa) để mỗi người chỉ nhận quà một lần. */
    static long key(MinecraftServer s) {
        return forced > 0 ? 90000000L + forcedCount : Cal.year(s) * 10000L + Cal.season(s) * 100L + Cal.dayOfSeason(s);
    }

    static void force(MinecraftServer s, int which) {
        forced = which;
        forcedCount++;
        lastKey = -1;
    }

    /** Còn bao nhiêu ngày nữa đến ngày lễ (0 = hôm nay). */
    static int until(MinecraftServer s, Ev e) {
        int cur = Cal.season(s) * 30 + Cal.dayOfSeason(s);
        int tgt = e.season() * 30 + e.day();
        return Math.floorMod(tgt - cur, 120);
    }

    // ---- nhịp chạy mỗi tick ----

    static void tick(MinecraftServer server) {
        int t = tick++ % 20;
        int fest = current(server);
        if (fest == 3 && t % 5 == 0) {
            int tod = Cal.timeOfDay(server);
            if (tod >= 12500 && tod <= 23500) {
                drums(server, t / 5);
            }
        }
        if (t == 0) {
            second(server, fest);
            Npcs.second(server);
        }
        Npcs.tick(server, t);
    }

    private static void second(MinecraftServer server, int fest) {
        long key = key(server);
        if (key != lastKey) {
            lastKey = key;
            if (fest >= 1) {
                announce(server, fest);
            }
        }
        int tod = Cal.timeOfDay(server);
        for (ServerPlayer p : new ArrayList<>(server.getPlayerList().getPlayers())) {
            if (!p.entityTags().contains("vn_welcome4")) {
                Welcome.greet(p);
            }
            if (p.isSpectator() || fest < 1) {
                continue;
            }
            if (!hasGift(p, key)) {
                gift(p, fest, key);
            }
            if (p.level() instanceof ServerLevel sl && sl.dimension() == Level.OVERWORLD) {
                ambient(sl, p, fest, tod);
            }
        }
    }

    // ---- quà ----

    private static boolean hasGift(ServerPlayer p, long key) {
        return p.entityTags().contains("vn_gift_" + key);
    }

    static boolean claim(ServerPlayer p, MinecraftServer s) {
        int fest = current(s);
        if (fest < 1) {
            Fx.say(p, "Hôm nay không có lễ hội nên chưa có quà. Gõ /lehoi 1 (đến 5) để thử lễ hội ngay.", ChatFormatting.GRAY);
            return false;
        }
        long key = key(s);
        if (hasGift(p, key)) {
            Fx.say(p, "Bạn đã nhận quà lễ hội này rồi.", ChatFormatting.GRAY);
            return false;
        }
        gift(p, fest, key);
        return true;
    }

    static void gift(ServerPlayer p, int fest, long key) {
        for (String t : new ArrayList<>(p.entityTags())) {
            if (t.startsWith("vn_gift_")) {
                p.removeTag(t);
            }
        }
        p.addTag("vn_gift_" + key);
        switch (fest) {
            case 1 -> {
                give(p, "li_xi", 1);
                give(p, "banh_chung", 2);
            }
            case 2 -> {
                give(p, "banh_tro", 2);
                give(p, "ruou_nep", 1);
            }
            case 3 -> {
                give(p, "banh_trung_thu", 2);
                give(p, "long_den", 1);
                give(p, "tho_ngoc", 1);
            }
            case 4 -> give(p, "ca_chep", 3);
            default -> {
                give(p, "banh_chung", 1);
                give(p, "phao_hoa", 3);
            }
        }
        if (p.level() instanceof ServerLevel sl) {
            sl.playSound(null, p.blockPosition(), SoundEvents.PLAYER_LEVELUP, SoundSource.PLAYERS, 1.0f, 1.2f);
        }
        Fx.say(p, "Bạn đã nhận quà lễ hội, hãy kiểm tra túi đồ!", ChatFormatting.YELLOW);
    }

    private static void give(ServerPlayer p, String id, int n) {
        LiXiItem.give(p, ViItems.stack(id, n));
    }

    // ---- thông báo ----

    private static void announce(MinecraftServer server, int fest) {
        String[] head = {"", "TẾT NGUYÊN ĐÁN", "TẾT ĐOAN NGỌ", "TẾT TRUNG THU", "ÔNG CÔNG ÔNG TÁO", "GIAO THỪA"};
        String[] tail = {"", " · Chúc mừng năm mới · hoa đào, hoa mai nở rộ", " · Diệt sâu bọ · bánh tro và rượu nếp",
            " · Rước đèn phá cỗ đêm rằm", " · Cá chép tiễn Táo quân về trời", " · Ngày cuối năm · pháo hoa suốt đêm"};
        ChatFormatting[] col = {ChatFormatting.WHITE, ChatFormatting.RED, ChatFormatting.GREEN, ChatFormatting.GOLD,
            ChatFormatting.YELLOW, ChatFormatting.DARK_RED};
        String[] chat = {"",
            "Tết Nguyên Đán (3 ngày đầu Xuân)! Mỗi ngày bạn nhận bao lì xì và bánh chưng. Chuột phải bao lì xì để nhận lộc.",
            "Tết Đoan Ngọ (mùng 5 tháng 5)! Diệt sâu bọ: nhận bánh tro và rượu nếp.",
            "Tết Trung Thu! Đêm rằm có lồng đèn, thỏ ngọc và bánh Trung Thu. Quà tự vào túi sau vài giây.",
            "Ông Công Ông Táo (23 tháng Chạp)! Nhận cá chép, thả xuống nước để tiễn Táo quân.",
            "Đêm Giao thừa! Pháo hoa bay từ mặt đất lên trời suốt đêm, rộ nhất lúc nửa đêm. Nhận bánh chưng và pháo hoa."};
        for (ServerPlayer p : server.getPlayerList().getPlayers()) {
            p.sendOverlayMessage(Component.empty()
                    .append(Component.literal(head[fest]).withStyle(col[fest], ChatFormatting.BOLD))
                    .append(Component.literal(tail[fest]).withStyle(ChatFormatting.YELLOW)));
            Fx.say(p, chat[fest], ChatFormatting.WHITE);
            p.level().playSound(null, p.blockPosition(), SoundEvents.FIREWORK_ROCKET_TWINKLE, SoundSource.MASTER, 1.0f, 1.0f);
        }
    }

    // ---- không khí lễ hội (mỗi giây, quanh từng người chơi ở Overworld) ----

    static void ambient(ServerLevel level, ServerPlayer p, int fest, int tod) {
        double x = p.getX();
        double y = p.getY();
        double z = p.getZ();
        int q = level.getRandom().nextInt(100) + 1;
        switch (fest) {
            case 1 -> {
                level.sendParticles(ParticleTypes.CHERRY_LEAVES, x, y + 4, z, 12, 7, 3, 7, 0.1);
                level.sendParticles(new DustParticleOptions(0xFFD100, 1.3f), x, y + 3, z, 10, 7, 3, 7, 0);
                if (q <= 30) {
                    burst(level, x, y + 12, z, 6, 3, 70);
                } else if (q <= 45) {
                    level.playSound(null, p.blockPosition(), SoundEvents.NOTE_BLOCK_BASEDRUM.value(), SoundSource.AMBIENT, 0.8f, 0.7f);
                }
                if (rockets && tod >= 12500) {
                    rockets(level, p, 6, 30);
                }
            }
            case 2 -> {
                level.sendParticles(ParticleTypes.HAPPY_VILLAGER, x, y + 1, z, 6, 3, 1, 3, 0);
                p.removeEffect(MobEffects.POISON);
                AABB box = p.getBoundingBox().inflate(24);
                for (Silverfish s : level.getEntitiesOfClass(Silverfish.class, box)) {
                    s.discard();
                }
                for (CaveSpider s : level.getEntitiesOfClass(CaveSpider.class, box)) {
                    s.discard();
                }
            }
            case 3 -> {
                if (tod >= 12500 && tod <= 23500) {
                    level.sendParticles(new DustParticleOptions(0xFF8C1A, 1.6f), x, y + 2.5, z, 6, 8, 2, 8, 0);
                    level.sendParticles(ParticleTypes.END_ROD, x, y + 3, z, 5, 8, 3, 8, 0.01);
                    if (q <= 40) {
                        level.playSound(null, p.blockPosition(), SoundEvents.NOTE_BLOCK_BASEDRUM.value(), SoundSource.AMBIENT, 0.7f, 0.8f);
                    } else if (q <= 80) {
                        level.playSound(null, p.blockPosition(), SoundEvents.NOTE_BLOCK_HAT.value(), SoundSource.AMBIENT, 0.6f, 1.2f);
                    }
                    if (level.getRandom().nextInt(100) < 12) {
                        thoNgoc(level, p);
                    }
                }
            }
            case 4 -> {
                level.sendParticles(new DustParticleOptions(0xFFD600, 1.2f), x, y + 1.5, z, 6, 3, 1, 3, 0);
                level.sendParticles(ParticleTypes.FLAME, x, y + 0.1, z, 3, 2, 0, 2, 0.01);
            }
            default -> {
                if (rockets && tod >= 12000) {
                    rockets(level, p, 6, 55);
                    if (tod >= 13500 && tod <= 23500) {
                        rockets(level, p, 6, 55);
                    }
                    if (tod >= 17000 && tod <= 19000) {
                        rockets(level, p, 12, 55);
                    }
                }
                if (tod >= 12000) {
                    burst(level, x, y + 18, z, 12, 6, 60);
                }
                if (tod >= 18000 && tod < 18020 && p.connection != null) {
                    p.connection.send(new net.minecraft.network.protocol.game.ClientboundSetTitleTextPacket(
                            Component.literal("GIAO THỪA").withStyle(ChatFormatting.RED, ChatFormatting.BOLD)));
                    p.connection.send(new net.minecraft.network.protocol.game.ClientboundSetSubtitleTextPacket(
                            Component.literal("Chúc mừng năm mới!").withStyle(ChatFormatting.YELLOW)));
                    level.playSound(null, p.blockPosition(), SoundEvents.NOTE_BLOCK_BASEDRUM.value(), SoundSource.MASTER, 1.0f, 0.6f);
                }
            }
        }
    }

    /** Pháo nổ trên trời bằng hạt (không phải thực thể). */
    private static void burst(ServerLevel level, double x, double y, double z, double spreadXZ, double spreadY, int n) {
        level.sendParticles(ParticleTypes.FIREWORK, x, y, z, n, spreadXZ, spreadY, spreadXZ, 0.15);
        level.sendParticles(new DustParticleOptions(0xFF1A1A, 2.0f), x, y, z, 40, spreadXZ * 0.7, spreadY * 0.7, spreadXZ * 0.7, 0);
        level.sendParticles(new DustParticleOptions(0xFFD900, 2.0f), x, y + 1, z, 40, spreadXZ * 0.7, spreadY * 0.7, spreadXZ * 0.7, 0);
        level.playSound(null, BlockPos.containing(x, y - 10, z), SoundEvents.FIREWORK_ROCKET_BLAST, SoundSource.AMBIENT, 0.5f, 1.0f);
        level.playSound(null, BlockPos.containing(x, y - 10, z), SoundEvents.FIREWORK_ROCKET_TWINKLE, SoundSource.AMBIENT, 0.5f, 1.0f);
    }

    private static final int[][] STYLES = {
        // {hình: 0 bi lớn / 1 sao, màu 1, màu 2, màu mờ dần}
        {0, 0xFF0000, 0xFF0000, 0xFFD000},
        {1, 0xFFD000, 0xFFD000, 0xFF0000},
        {0, 0xFFFFFF, 0x5555FF, 0x5555FF},
        {1, 0x00FF00, 0xFFFF00, 0x00FF00},
        {0, 0xFF00FF, 0xFF0000, 0xFF00FF},
        {1, 0x0000FF, 0x00FFFF, 0x0000FF},
    };

    /** Thả `attempts` quả pháo hoa thật quanh người chơi, mỗi quả có xác suất `percent`. */
    private static void rockets(ServerLevel level, ServerPlayer p, int attempts, int percent) {
        for (int i = 0; i < attempts; i++) {
            if (level.getRandom().nextInt(100) >= percent) {
                continue;
            }
            int x = (int) p.getX() + level.getRandom().nextInt(61) - 30;
            int z = (int) p.getZ() + level.getRandom().nextInt(61) - 30;
            if (!level.hasChunkAt(new BlockPos(x, 64, z))) {
                continue;
            }
            int y = level.getHeight(Heightmap.Types.MOTION_BLOCKING, x, z);
            int[] st = STYLES[level.getRandom().nextInt(STYLES.length)];
            ItemStack rocket = new ItemStack(Items.FIREWORK_ROCKET);
            rocket.set(DataComponents.FIREWORKS, new Fireworks(2, List.of(new FireworkExplosion(
                    st[0] == 0 ? FireworkExplosion.Shape.LARGE_BALL : FireworkExplosion.Shape.STAR,
                    IntList.of(st[1], st[2]), IntList.of(st[3]), true, true))));
            level.addFreshEntity(new FireworkRocketEntity(level, x + 0.5, y, z + 0.5, rocket));
        }
    }

    /** Thỏ ngọc Trung Thu (thỏ trắng phát sáng) xuất hiện gần người chơi. */
    private static void thoNgoc(ServerLevel level, ServerPlayer p) {
        BlockPos at = p.blockPosition().offset(4, 0, 4);
        if (!level.getBlockState(at).isAir() || !level.getBlockState(at.above()).isAir()) {
            return;
        }
        if (!level.getEntitiesOfClass(net.minecraft.world.entity.animal.rabbit.Rabbit.class, p.getBoundingBox().inflate(40),
                r -> r.entityTags().contains("vn_tho")).isEmpty()) {
            return;
        }
        Fx.runServer(level.getServer(), String.format(
                "execute in minecraft:overworld run summon minecraft:rabbit %d %d %d "
                        + "{variant:\"white\",Tags:[\"vn_tho\"],CustomName:{text:\"Thỏ ngọc\",color:\"light_purple\"},"
                        + "CustomNameVisible:1b,Glowing:1b,PersistenceRequired:1b,Invulnerable:1b}",
                at.getX(), at.getY(), at.getZ()));
    }

    // ---- trống Trung Thu (4 nhịp mỗi giây) ----

    static void drums(MinecraftServer server, int beat) {
        for (ServerPlayer p : server.getPlayerList().getPlayers()) {
            if (p.isSpectator() || !(p.level() instanceof ServerLevel sl) || sl.dimension() != Level.OVERWORLD) {
                continue;
            }
            BlockPos pos = p.blockPosition();
            switch (beat) {
                case 0 -> {
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_BASEDRUM, 2.0f, 0.55f);
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_HAT, 1.0f, 1.3f);
                }
                case 1 -> {
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_SNARE, 1.2f, 1.0f);
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_BASEDRUM, 2.0f, 0.65f);
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_BASS, 1.5f, 0.5f);
                }
                case 2 -> {
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_BASEDRUM, 2.0f, 0.55f);
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_HAT, 1.0f, 1.3f);
                }
                default -> {
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_SNARE, 1.2f, 1.2f);
                    drum(sl, pos, SoundEvents.NOTE_BLOCK_HAT, 1.0f, 1.5f);
                }
            }
        }
    }

    private static void drum(ServerLevel level, BlockPos pos, Holder<SoundEvent> s, float vol, float pitch) {
        level.playSound(null, pos, s.value(), SoundSource.NEUTRAL, vol, pitch);
    }

    // ---- hiển thị lịch (khối Lịch, lệnh /lich) ----

    private static MutableComponent c(String text, ChatFormatting color, boolean bold) {
        MutableComponent m = Component.literal(text).withStyle(color);
        return bold ? m.withStyle(ChatFormatting.BOLD) : m;
    }

    private static MutableComponent days(int n) {
        return Component.empty().append(c("còn ", ChatFormatting.WHITE, false))
                .append(c(String.valueOf(n), ChatFormatting.YELLOW, false))
                .append(c(" ngày", ChatFormatting.WHITE, false));
    }

    static void info(MinecraftServer s, ServerPlayer p) {
        int fest = current(s);
        int se = Cal.season(s);
        p.sendSystemMessage(Component.empty().append(c("═══ ", ChatFormatting.RED, false))
                .append(c("LỊCH VIỆT NAM", ChatFormatting.GOLD, true)).append(c(" ═══", ChatFormatting.RED, false)));
        p.sendSystemMessage(Component.empty().append(c("Hôm nay: ", ChatFormatting.WHITE, false))
                .append(c(WEEKDAYS[(int) Math.floorMod(Cal.day(s), 7L)], ChatFormatting.YELLOW, true))
                .append(c(" · ngày ", ChatFormatting.WHITE, false))
                .append(c(String.valueOf(Cal.dayOfSeason(s)), ChatFormatting.YELLOW, false))
                .append(c("/30 · mùa ", ChatFormatting.WHITE, false))
                .append(c(Cal.SEASONS[se], ChatFormatting.YELLOW, true))
                .append(c(" · năm ", ChatFormatting.WHITE, false))
                .append(c(String.valueOf(Cal.year(s)), ChatFormatting.YELLOW, false)));
        if (forced > 0) {
            p.sendSystemMessage(c("(Đang bật chế độ thử lễ hội. Tắt: /lehoi tat)", ChatFormatting.LIGHT_PURPLE, false));
        }
        boolean any = false;
        int best = 9999;
        Ev bestEv = null;
        int[] left = new int[EVENTS.length];
        for (int i = 0; i < EVENTS.length; i++) {
            Ev e = EVENTS[i];
            left[i] = until(s, e);
            boolean on = e.fest() > 0 && fest == e.fest();
            if (on || left[i] == 0) {
                p.sendSystemMessage(Component.empty()
                        .append(c(on ? "★ Hôm nay là ngày lễ: " : "★ Hôm nay là ngày: ", ChatFormatting.LIGHT_PURPLE, true))
                        .append(c(e.name(), e.color(), true)).append(c("!", ChatFormatting.LIGHT_PURPLE, true)));
                any = true;
            }
            if (!on && left[i] >= 1 && left[i] < best) {
                best = left[i];
                bestEv = e;
            }
        }
        if (!any) {
            p.sendSystemMessage(c("Hôm nay là một ngày thường, chưa có lễ hội.", ChatFormatting.GRAY, false));
        }
        if (fest >= 1) {
            p.sendSystemMessage(c("Quà lễ hội tự vào túi; chưa nhận thì gõ /quale.", ChatFormatting.YELLOW, false));
        }
        if (bestEv != null) {
            p.sendSystemMessage(Component.empty().append(c("Sắp tới: ", ChatFormatting.WHITE, true))
                    .append(c(bestEv.name(), bestEv.color(), true))
                    .append(c(" (" + bestEv.where() + ") — ", ChatFormatting.WHITE, false)).append(days(best)));
        }
        p.sendSystemMessage(c("Các ngày lễ trong năm:", ChatFormatting.GOLD, false));
        for (int i = 0; i < EVENTS.length; i++) {
            Ev e = EVENTS[i];
            boolean on = e.fest() > 0 && fest == e.fest();
            MutableComponent line = Component.empty().append(c("  ▸ " + e.name(), e.color(), false))
                    .append(c(" (" + e.where() + "): ", ChatFormatting.GRAY, false));
            if (on) {
                line.append(c("đang diễn ra!", ChatFormatting.LIGHT_PURPLE, true));
            } else if (left[i] == 0) {
                line.append(c("hôm nay!", ChatFormatting.LIGHT_PURPLE, true));
            } else {
                line.append(days(left[i]));
            }
            p.sendSystemMessage(line);
        }
        p.sendSystemMessage(c("Ngày tính theo lịch trong game: mỗi mùa 30 ngày, một năm 4 mùa.", ChatFormatting.GRAY, false));
    }
}
