package vn.vietnam4;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Optional;

import net.fabricmc.fabric.api.event.player.UseEntityCallback;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.BlockTags;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Display;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.trading.ItemCost;
import net.minecraft.world.item.trading.Merchant;
import net.minecraft.world.item.trading.MerchantOffer;
import net.minecraft.world.item.trading.MerchantOffers;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;

/**
 * Ba nhóm khách ghé thăm (bản Java của odo/thuong/lan trong datapack cũ):
 * Ông đồ (bán chữ, câu đối, cây mai/đào), Ông bán hàng (đồ trang trí) và Đoàn múa lân (xin lộc).
 * Mỗi nhóm là một dân làng vô hình đứng yên (hoặc một thực thể tương tác) cùng vài hình 3D (item display);
 * hình được tạo bằng lệnh /summon chạy từ Java, hoạt hình đổi mô hình mỗi 5 tick.
 */
final class Npcs {
    static final int ODO = 1;
    static final int THUONG = 2;
    static final int LAN = 3;

    /** 0: hôm nay không đến, 1: đến cả ngày, 2: chỉ ban ngày. */
    static int odoState = 0;
    static boolean thuongToday = false;

    private static long lastDay = Long.MIN_VALUE;
    private static int lanCool = 0;
    private static final List<Display.ItemDisplay> FIGS = new ArrayList<>();

    private Npcs() {}

    static void init() {
        UseEntityCallback.EVENT.register((player, world, hand, entity, hit) -> {
            if (hand != InteractionHand.MAIN_HAND || !(world instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
                return InteractionResult.PASS;
            }
            var tags = entity.entityTags();
            ItemStack held = sp.getItemInHand(hand);
            if (tags.contains("vn_odo")) {
                // cầm giấy: ông viết tặng (mỗi ngày một lần); còn lại mở hàng
                if (!NpcActs.askCalligraphy(sl, sp, entity, held)) {
                    Shops.open(sp, entity, ODO);
                }
                return InteractionResult.SUCCESS;
            }
            if (tags.contains("vn_thuong")) {
                NpcActs.offerTea(sl, sp, held);
                Shops.open(sp, entity, THUONG);
                return InteractionResult.SUCCESS;
            }
            if (tags.contains("vn_lan")) {
                if ("li_xi".equals(ViItems.idOf(held)) && !NpcActs.dancing(entity)) {
                    if (!sp.hasInfiniteMaterials()) {
                        held.shrink(1);
                    }
                    Fx.say(sp, "Lân ngậm bao lì xì, gật đầu cảm ơn rồi múa!", ChatFormatting.GOLD);
                    NpcActs.startDance(sl, entity);
                } else {
                    lanClick(sl, sp);
                }
                return InteractionResult.SUCCESS;
            }
            return InteractionResult.PASS;
        });
    }

    // ---- nhịp ----

    /** Mỗi tick (t = 0..19 trong giây): hoạt hình + nhịp trống múa lân. */
    static void tick(MinecraftServer server, int t) {
        if (t % 2 == 0) {
            NpcActs.move(server.overworld());
        }
        if (t % 5 != 0) {
            return;
        }
        int f = t / 5;
        FIGS.removeIf(Display.ItemDisplay::isRemoved);
        for (Display.ItemDisplay d : FIGS) {
            String base = figBase(d);
            if (base != null) {
                d.getSlot(0).set(ViItems.stack(f == 0 ? base : base + "_" + f, 1));
            }
        }
        ServerLevel ow = server.overworld();
        for (Entity e : ow.getAllEntities()) {
            if (e.entityTags().contains("vn_lan")) {
                beat(ow, e, f);
            }
        }
    }

    /** Thử nghiệm: số hình đang theo dõi, cộng 1000 nếu hình đầu tiên đọc được vật phẩm hợp lệ. */
    static int figureFrame() {
        int n = FIGS.size();
        for (Display.ItemDisplay d : FIGS) {
            ItemStack s = d.getSlot(0).get();
            if (s.isEmpty() || ViItems.idOf(s) == null) {
                return -n;
            }
        }
        return n;
    }

    private static String figBase(Display.ItemDisplay d) {
        var tags = d.entityTags();
        if (tags.contains("vn_fig_odo")) {
            return "npc_odo";
        }
        if (tags.contains("vn_fig_thuong")) {
            return "npc_thuong";
        }
        if (tags.contains("vn_fig_lan")) {
            return "lan_dance";
        }
        if (tags.contains("vn_fig_lan2")) {
            return "lan_nhac";
        }
        if (tags.contains("vn_fig_dia")) {
            return "lan_dia";
        }
        return null;
    }

    private static void beat(ServerLevel ow, Entity lan, int f) {
        BlockPos pos = BlockPos.containing(lan.getX(), lan.getY() + 1.0, lan.getZ());
        switch (f) {
            case 0 -> {
                ow.playSound(null, pos, SoundEvents.NOTE_BLOCK_BASEDRUM.value(), SoundSource.NEUTRAL, 4.0f, 0.55f);
                ow.playSound(null, pos, SoundEvents.NOTE_BLOCK_HAT.value(), SoundSource.NEUTRAL, 3.0f, 1.3f);
            }
            case 1 -> ow.playSound(null, pos, SoundEvents.NOTE_BLOCK_SNARE.value(), SoundSource.NEUTRAL, 3.0f, 1.0f);
            case 2 -> {
                ow.playSound(null, pos, SoundEvents.NOTE_BLOCK_BASEDRUM.value(), SoundSource.NEUTRAL, 3.0f, 0.6f);
                ow.sendParticles(ParticleTypes.FIREWORK, lan.getX(), lan.getY() + 2.3, lan.getZ(), 3, 0.9, 0.3, 0.9, 0.03);
            }
            default -> {
                ow.playSound(null, pos, SoundEvents.NOTE_BLOCK_SNARE.value(), SoundSource.NEUTRAL, 3.0f, 1.2f);
                ow.playSound(null, pos, SoundEvents.NOTE_BLOCK_HAT.value(), SoundSource.NEUTRAL, 3.0f, 1.5f);
            }
        }
    }

    /** Mỗi giây: ngày mới, ai đến, ai đi, dọn rác. */
    static void second(MinecraftServer server) {
        ServerLevel ow = server.overworld();
        long day = Cal.day(server);
        if (day != lastDay) {
            lastDay = day;
            newDay(server, ow);
        }
        int fest = Fest.current(server);
        int tod = Cal.timeOfDay(server);

        List<Entity> odo = new ArrayList<>();
        List<Entity> thuong = new ArrayList<>();
        List<Entity> lan = new ArrayList<>();
        List<Entity> odoD = new ArrayList<>();
        List<Entity> thuongD = new ArrayList<>();
        List<Entity> lanD = new ArrayList<>();
        FIGS.clear();
        for (Entity e : ow.getAllEntities()) {
            var tags = e.entityTags();
            if (tags.isEmpty()) {
                continue;
            }
            if (tags.contains("vn_odo")) {
                odo.add(e);
            } else if (tags.contains("vn_thuong")) {
                thuong.add(e);
            } else if (tags.contains("vn_lan")) {
                lan.add(e);
            } else if (tags.contains("vn_odo_d")) {
                odoD.add(e);
            } else if (tags.contains("vn_thuong_d")) {
                thuongD.add(e);
            } else if (tags.contains("vn_lan_d")) {
                lanD.add(e);
            }
            if (e instanceof Display.ItemDisplay d && tags.contains("vn_fig")) {
                FIGS.add(d);
            }
        }

        List<ServerPlayer> players = new ArrayList<>();
        for (ServerPlayer p : ow.players()) {
            if (!p.isSpectator()) {
                players.add(p);
            }
        }

        // Ông đồ
        boolean wantOdo = odoState == 1 || fest == 1 || fest == 5 || (odoState == 2 && tod >= 1000 && tod <= 11999);
        if (wantOdo) {
            for (ServerPlayer p : players) {
                if (!near(odo, p, 96)) {
                    tryArrive(ow, p, ODO, 35);
                }
            }
        }
        if (odoState == 2 && tod >= 12000 && !odo.isEmpty() && fest != 1 && fest != 5) {
            leaveAll(ow, ODO);
        }
        // Ông bán hàng
        if (thuongToday && tod >= 1000 && tod <= 11999) {
            for (ServerPlayer p : players) {
                if (!near(thuong, p, 96)) {
                    tryArrive(ow, p, THUONG, 25);
                }
            }
        }
        if (thuongToday && tod >= 12000 && !thuong.isEmpty()) {
            leaveAll(ow, THUONG);
        }
        // Đoàn múa lân
        if (lanCool > 0) {
            lanCool--;
        }
        boolean wantLan = (fest == 1 && tod >= 1000 && tod <= 11999) || (fest == 3 && tod >= 12000 && tod <= 18000)
                || (fest == 5 && tod >= 13000 && tod <= 23000);
        if (wantLan && lanCool == 0) {
            for (ServerPlayer p : players) {
                if (!near(lan, p, 96)) {
                    tryArrive(ow, p, LAN, 30);
                }
            }
        }
        for (Entity e : lan) {
            // thời gian còn lại (giây) nằm ngay trong thẻ vn_life_N của thực thể, nên không mất khi khởi động lại
            int life = 0;
            String old = null;
            for (String t : e.entityTags()) {
                if (t.startsWith("vn_life_")) {
                    old = t;
                    try {
                        life = Integer.parseInt(t.substring(8));
                    } catch (NumberFormatException ex) {
                        life = 0;
                    }
                    break;
                }
            }
            if (old != null) {
                e.removeTag(old);
            }
            if (life <= 1) {
                lanBye(ow, e);
            } else {
                e.addTag("vn_life_" + (life - 1));
            }
        }
        // hình không còn chủ thì xóa (chủ có thể đang đi dạo hay đang múa nên tính rộng ra)
        orphans(odoD, odo, 8);
        orphans(thuongD, thuong, 8);
        orphans(lanD, lan, 10);
        NpcActs.collect(odo, odoD, thuong, thuongD, lan, lanD);
    }

    private static void orphans(List<Entity> displays, List<Entity> owners, double r) {
        for (Entity d : displays) {
            boolean ok = false;
            for (Entity o : owners) {
                if (!o.isRemoved() && o.distanceToSqr(d) <= r * r) {
                    ok = true;
                    break;
                }
            }
            if (!ok) {
                d.discard();
            }
        }
    }

    private static boolean near(List<Entity> list, Entity p, double r) {
        for (Entity e : list) {
            if (!e.isRemoved() && e.distanceToSqr(p) < r * r) {
                return true;
            }
        }
        return false;
    }

    private static void newDay(MinecraftServer server, ServerLevel ow) {
        odoState = 0;
        if (ow.getRandom().nextInt(100) < 25) {
            odoState = 2;
        }
        int season = Cal.season(server);
        int d = Cal.dayOfSeason(server);
        if (season == 3 && 30 - d <= 5) {
            odoState = 1;
        }
        if (season == 0 && d <= 3) {
            odoState = 1;
        }
        if (odoState != 1) {
            leaveAll(ow, ODO);
        }
        thuongToday = ow.getRandom().nextInt(100) < 33;
        leaveAll(ow, THUONG);
    }

    // ---- đến / đi ----

    private static void tryArrive(ServerLevel level, ServerPlayer p, int kind, int percent) {
        if (level.getRandom().nextInt(100) >= percent || !level.canSeeSky(p.blockPosition())) {
            return;
        }
        for (int i = 0; i < 10; i++) {
            double ang = level.getRandom().nextDouble() * Math.PI * 2;
            double dist = 6 + level.getRandom().nextInt(7);
            int x = (int) Math.floor(p.getX() + Math.cos(ang) * dist);
            int z = (int) Math.floor(p.getZ() + Math.sin(ang) * dist);
            if (trySpawnAt(level, p, kind, x, z)) {
                return;
            }
        }
    }

    /** Gọi ngay trước mặt người chơi (để thử). Trả false nếu không có chỗ. */
    static boolean summonFront(ServerLevel level, ServerPlayer p, int kind) {
        double yaw = Math.toRadians(p.getYRot());
        double fx = -Math.sin(yaw);
        double fz = Math.cos(yaw);
        double lx = Math.cos(yaw);
        double lz = Math.sin(yaw);
        int[] fwd = {3, 4, 2, 5};
        int[] lat = {0, 2, -2};
        for (int f : fwd) {
            for (int l : lat) {
                int x = (int) Math.floor(p.getX() + fx * f + lx * l);
                int z = (int) Math.floor(p.getZ() + fz * f + lz * l);
                if (trySpawnAt(level, p, kind, x, z)) {
                    return true;
                }
            }
        }
        return false;
    }

    private static boolean trySpawnAt(ServerLevel level, ServerPlayer p, int kind, int x, int z) {
        if (!level.hasChunkAt(new BlockPos(x, 64, z))) {
            return false;
        }
        int y = level.getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, x, z);
        if (!standable(level, new BlockPos(x, y, z))) {
            return false;
        }
        double yaw = Math.toDegrees(Math.atan2(-(p.getX() - (x + 0.5)), p.getZ() - (z + 0.5)));
        spawn(level, kind, x + 0.5, y, z + 0.5, (float) yaw);
        for (ServerPlayer q : level.players()) {
            if (q.distanceToSqr(x, y, z) <= 48 * 48) {
                switch (kind) {
                    case ODO -> Fx.say(q, "Ông đồ đã đến ngồi viết chữ. Chuột phải vào ông để mua chữ Phúc, Lộc, Thọ, câu đối, "
                            + "bàn thờ, cây mai, cây đào...", ChatFormatting.GOLD);
                    case THUONG -> Fx.say(q, "Ông bán hàng đã ghé qua. Chuột phải vào ông để mua rổ tre, bàn ghế, võng, đèn...",
                            ChatFormatting.GREEN);
                    default -> Fx.say(q, "Đoàn múa lân đã đến! Nghe tiếng trống, chuột phải vào Lân để xin lộc đầu năm.",
                            ChatFormatting.GOLD);
                }
            }
        }
        level.sendParticles(ParticleTypes.HAPPY_VILLAGER, x + 0.5, y + 1, z + 0.5, 12, 0.4, 0.6, 0.4, 0);
        level.playSound(null, new BlockPos(x, y, z), SoundEvents.VILLAGER_CELEBRATE, SoundSource.NEUTRAL, 1.0f, 1.0f);
        if (kind == LAN) {
            lanCool = 900;
        }
        return true;
    }

    private static boolean standable(ServerLevel level, BlockPos feet) {
        BlockState ground = level.getBlockState(feet.below());
        if (ground.canBeReplaced() && !ground.is(Blocks.SNOW)) {
            return false;
        }
        if (ground.is(BlockTags.LEAVES) || ground.is(Blocks.CACTUS) || ground.is(Blocks.MAGMA_BLOCK)) {
            return false;
        }
        if (!level.getFluidState(feet).isEmpty()) {
            return false;
        }
        return level.getBlockState(feet.above()).isAir();
    }

    private static String num(double v) {
        return String.format(Locale.ROOT, "%.3f", v);
    }

    private static void run(ServerLevel level, String cmd) {
        Fx.runServer(level.getServer(), "execute in minecraft:overworld run " + cmd);
    }

    private static String display(String tags, String id, double x, double y, double z, float yaw, double scale, double ty) {
        return String.format(Locale.ROOT,
                "summon minecraft:item_display %s %s %s {Rotation:[%sf,0f],Tags:[%s],teleport_duration:3,item_display:\"none\","
                        + "transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[%sf,%sf,%sf],"
                        + "translation:[0f,%sf,0f]},item:{id:\"vn4:%s\",count:1}}",
                num(x), num(y), num(z), num(yaw), tags, num(scale), num(scale), num(scale), num(ty), id);
    }

    private static String label(String group, String crew, String text, String color, double x, double y, double z) {
        return String.format(Locale.ROOT,
                "summon minecraft:text_display %s %s %s {Tags:[\"vn_%s_d\",\"%s\",\"vn_move\",\"vn_lbl\"],teleport_duration:3,"
                        + "billboard:\"center\",background:0,shadow:1b,"
                        + "text:{text:\"%s\",color:\"%s\",bold:true},transformation:{left_rotation:[0f,0f,0f,1f],"
                        + "right_rotation:[0f,0f,0f,1f],scale:[1.3f,1.3f,1.3f],translation:[0f,0f,0f]}}",
                num(x), num(y), num(z), group, crew, text, color);
    }

    /** Tạo nhóm NPC tại vị trí (x, y, z) quay mặt theo yaw. Không kiểm tra chỗ đứng (dùng cho thử nghiệm). */
    static void spawn(ServerLevel level, int kind, double x, double y, double z, float yaw) {
        double rad = Math.toRadians(yaw);
        double fx = -Math.sin(rad);
        double fz = Math.cos(rad);
        double lx = Math.cos(rad);
        double lz = Math.sin(rad);
        // mỗi lần gọi là một nhóm riêng: thẻ nhóm để dời hình theo người, thẻ chỗ đứng để biết đường về
        String crew = "vn_g_" + Integer.toHexString(level.getRandom().nextInt(Integer.MAX_VALUE));
        String home = NpcActs.homeTag(x, y, z, yaw);
        String move = "\"" + crew + "\",\"vn_move\",";
        if (kind == LAN) {
            run(level, String.format(Locale.ROOT,
                    "summon minecraft:interaction %s %s %s {Tags:[\"vn_lan\",\"vn_life_180\",\"%s\",\"%s\"],width:2.6f,height:2.8f,response:1b}",
                    num(x), num(y), num(z), crew, home));
            run(level, display(move + "\"vn_lan_d\",\"vn_fig\",\"vn_fig_lan\"", "lan_dance", x, y, z, yaw, 1.45, 1.45));
            run(level, label("lan", crew, "Đoàn múa lân", "gold", x, y + 3.3, z));
            run(level, display("\"vn_lan_d\",\"vn_fig\",\"vn_fig_lan2\"", "lan_nhac",
                    x + lx * 2.9 + fx * -0.2, y, z + lz * 2.9 + fz * -0.2, yaw, 0.9375, 0.9961));
            // Ông Địa bụng phệ cầm quạt mo múa dẫn lân ở bên kia
            run(level, display(move + "\"vn_lan_d\",\"vn_fig\",\"vn_fig_dia\"", "lan_dia",
                    x - lx * 2.4 + fx * 0.6, y, z - lz * 2.4 + fz * 0.6, yaw, 0.9375, 1.084));
            return;
        }
        boolean odo = kind == ODO;
        String tag = odo ? "vn_odo" : "vn_thuong";
        String name = odo ? "Ông đồ" : "Ông bán hàng";
        String color = odo ? "gold" : "green";
        run(level, String.format(Locale.ROOT,
                "summon minecraft:villager %s %s %s {Rotation:[%sf,0f],Tags:[\"%s\",\"%s\",\"%s\"],NoAI:1b,Silent:1b,PersistenceRequired:1b,"
                        + "Xp:0,VillagerData:{type:\"minecraft:plains\",profession:\"minecraft:none\",level:1},"
                        + "active_effects:[{id:\"minecraft:invisibility\",amplifier:0b,duration:-1,show_particles:0b,show_icon:0b}],"
                        + "Invulnerable:1b,CustomName:{text:\"%s\",color:\"%s\"},attributes:[{id:\"minecraft:scale\",base:1.3d}]}",
                num(x), num(y), num(z), num(yaw), tag, crew, home, name, color));
        String dtag = "\"" + tag + "_d\"";
        run(level, display(dtag, "chieu", x, y + 0.5, z, yaw, 1.0, 0));
        run(level, display(move + dtag + ",\"vn_fig\",\"vn_fig_" + (odo ? "odo" : "thuong") + "\"",
                odo ? "npc_odo" : "npc_thuong", x, y, z, yaw, 0.9375, odo ? 1.0591 : 1.142));
        run(level, label(odo ? "odo" : "thuong", crew, name, color, x, y + 2.55, z));
        double side = odo ? 1.3 : 1.8;
        run(level, display(dtag, odo ? "chu_phuc" : "am_chen", x + lx * side + fx * 0.3, y + 0.5, z + lz * side + fz * 0.3, yaw, 1.0, 0));
        run(level, display(dtag, odo ? "chu_loc" : "ro_tre", x - lx * side + fx * 0.3, y + 0.5, z - lz * side + fz * 0.3, yaw, 1.0, 0));
        // sạp hàng: chỉ là hình trưng bày nên không đè lên khối của người chơi, khách về là dọn sạch
        if (odo) {
            run(level, display(dtag, "ban_tra", x - lx * 1.5 - fx * 0.3, y + 0.5, z - lz * 1.5 - fz * 0.3, yaw, 1.0, 0));
            run(level, display(dtag, "cau_doi", x - fx * 0.9, y + 1.2, z - fz * 0.9, yaw, 1.6, 0));
        } else {
            double sx = x - lx * 0.6 - fx * 1.2;
            double sz = z - lz * 0.6 - fz * 1.2;
            run(level, display(dtag, "choung_tre", sx, y + 0.5, sz, yaw, 1.0, 0));
            run(level, display(dtag, "mut_tet_dat", sx, y + 1.0, sz, yaw, 1.0, 0));
        }
    }

    private static void bye(ServerLevel level, Entity e, String msg, ChatFormatting color) {
        level.sendParticles(ParticleTypes.POOF, e.getX(), e.getY() + 1, e.getZ(), 15, 0.3, 0.6, 0.3, 0.05);
        for (ServerPlayer p : level.players()) {
            if (p.distanceToSqr(e) <= 40 * 40) {
                Fx.say(p, msg, color);
            }
        }
        e.discard();
    }

    private static void lanBye(ServerLevel level, Entity e) {
        level.sendParticles(ParticleTypes.POOF, e.getX(), e.getY() + 1, e.getZ(), 20, 0.6, 0.8, 0.6, 0.05);
        level.playSound(null, e.blockPosition(), SoundEvents.VILLAGER_CELEBRATE, SoundSource.NEUTRAL, 1.0f, 1.0f);
        for (ServerPlayer p : level.players()) {
            if (p.distanceToSqr(e) <= 48 * 48) {
                Fx.say(p, "Đoàn múa lân đã chào mọi người rồi đi biểu diễn nơi khác. Chúc năm mới an khang!", ChatFormatting.GOLD);
            }
        }
        e.discard();
    }

    /** Mời nhóm khách ra về (kèm hình). */
    static void leaveAll(ServerLevel level, int kind) {
        String main = kind == ODO ? "vn_odo" : kind == THUONG ? "vn_thuong" : "vn_lan";
        String disp = main + "_d";
        List<Entity> all = new ArrayList<>();
        for (Entity e : level.getAllEntities()) {
            if (e.entityTags().contains(main) || e.entityTags().contains(disp)) {
                all.add(e);
            }
        }
        for (Entity e : all) {
            if (e.entityTags().contains(main)) {
                switch (kind) {
                    case ODO -> bye(level, e, "Ông đồ đã thu dọn bút mực ra về.", ChatFormatting.GOLD);
                    case THUONG -> bye(level, e, "Ông bán hàng đã gánh hàng đi nơi khác.", ChatFormatting.GREEN);
                    default -> lanBye(level, e);
                }
            } else {
                e.discard();
            }
        }
    }

    /** Đếm thực thể của nhóm (dùng cho thử nghiệm): phần chính + hình. */
    static int count(ServerLevel level, int kind) {
        String main = kind == ODO ? "vn_odo" : kind == THUONG ? "vn_thuong" : "vn_lan";
        int n = 0;
        for (Entity e : level.getAllEntities()) {
            if (e.entityTags().contains(main) || e.entityTags().contains(main + "_d")) {
                n++;
            }
        }
        return n;
    }

    // ---- múa lân: bấm vào Lân ----

    static void lanClick(ServerLevel level, ServerPlayer p) {
        if (!Cooldowns.use(level, p, "lan", 60)) {
            return;
        }
        LiXiItem.give(p, ViItems.stack("li_xi", 1));
        p.addEffect(new MobEffectInstance(MobEffects.LUCK, 180 * 20, 0));
        level.playSound(null, p.blockPosition(), SoundEvents.PLAYER_LEVELUP, SoundSource.PLAYERS, 1.0f, 1.2f);
        level.sendParticles(ParticleTypes.HAPPY_VILLAGER, p.getX(), p.getY() + 1.5, p.getZ(), 12, 0.4, 0.5, 0.4, 0);
        Fx.say(p, "Lân há miệng nhả lộc: bạn nhận được một bao lì xì và Vận may 3 phút!", ChatFormatting.GOLD);
    }

    // ---- cửa hàng ----

    /** Bảng giao dịch của Ông đồ và Ông bán hàng (vật phẩm thật, thanh toán bằng ngọc lục bảo hoặc giấy + mực). */
    static final class Shops {
        record Trade(String result, String costA, int nA, String costB, int nB) {}

        static final Trade[] ODO_TRADES = {
            new Trade("chu_phuc", "paper", 2, "ink_sac", 1),
            new Trade("chu_loc", "paper", 2, "ink_sac", 1),
            new Trade("chu_tho", "paper", 2, "ink_sac", 1),
            new Trade("cau_doi", "paper", 2, "ink_sac", 1),
            new Trade("ban_tho", "emerald", 4, null, 0),
            new Trade("cay_mai", "emerald", 3, null, 0),
            new Trade("cay_dao", "emerald", 3, null, 0),
            new Trade("canh_mai", "emerald", 2, null, 0),
            new Trade("canh_dao", "emerald", 2, null, 0),
            new Trade("mam_ngu_qua", "emerald", 2, null, 0),
            new Trade("lich", "emerald", 1, null, 0),
        };
        static final Trade[] THUONG_TRADES = {
            new Trade("la_dong", "emerald", 1, null, 0),
            new Trade("dau_xanh", "emerald", 1, null, 0),
            new Trade("ro_tre", "emerald", 1, null, 0),
            new Trade("am_chen", "emerald", 1, null, 0),
            new Trade("den_dau", "emerald", 1, null, 0),
            new Trade("ghe_dau", "emerald", 1, null, 0),
            new Trade("trong_ech", "emerald", 2, null, 0),
            new Trade("ban_tra", "emerald", 2, null, 0),
            new Trade("mam_com", "emerald", 2, null, 0),
            new Trade("bo_ban_ghe", "emerald", 3, null, 0),
            new Trade("ghe_tua", "emerald", 2, null, 0),
            new Trade("ghe_dau_tre", "emerald", 1, null, 0),
            new Trade("ghe_tre", "emerald", 2, null, 0),
            new Trade("ban_go", "emerald", 2, null, 0),
            new Trade("ban_tre", "emerald", 2, null, 0),
            new Trade("ghe_dai", "emerald", 2, null, 0),
            new Trade("phan_go", "emerald", 3, null, 0),
            new Trade("choung_tre", "emerald", 3, null, 0),
            new Trade("goi_dem", "emerald", 1, null, 0),
            new Trade("binh_gom", "emerald", 1, null, 0),
            new Trade("lu_gom", "emerald", 1, null, 0),
            new Trade("chau_cay", "emerald", 2, null, 0),
            new Trade("bat_dua", "emerald", 1, null, 0),
            new Trade("vong", "emerald", 3, null, 0),
            new Trade("vong_xanh", "emerald", 3, null, 0),
            new Trade("vong_hoa", "emerald", 3, null, 0),
            new Trade("vong_la", "emerald", 3, null, 0),
            new Trade("vong_luoi", "emerald", 3, null, 0),
            // bánh kẹo Tết, cá chép, đũa, bát cơm
            new Trade("mut_dua", "emerald", 2, null, 0),
            new Trade("mut_gung", "emerald", 2, null, 0),
            new Trade("mut_bi", "emerald", 2, null, 0),
            new Trade("mut_sen", "emerald", 2, null, 0),
            new Trade("mut_tet", "emerald", 2, null, 0),
            new Trade("hat_huong_duong", "emerald", 2, null, 0),
            new Trade("banh_com", "emerald", 2, null, 0),
            new Trade("keo_lac", "emerald", 2, null, 0),
            new Trade("keo_me_xung", "emerald", 2, null, 0),
            new Trade("banh_dau_xanh", "emerald", 2, null, 0),
            new Trade("ca_chep", "emerald", 2, null, 0),
            new Trade("doi_dua", "emerald", 2, null, 0),
            new Trade("bat_com", "emerald", 2, null, 0),
        };

        /** Số món mỗi lần mua. */
        static int count(String id) {
            return switch (id) {
                case "la_dong", "dau_xanh" -> 8;
                case "mut_dua", "mut_gung", "mut_bi", "mut_sen", "mut_tet", "banh_com", "keo_lac", "keo_me_xung",
                        "banh_dau_xanh" -> 4;
                case "hat_huong_duong" -> 8;
                default -> 1;
            };
        }

        private Shops() {}

        private static Item cost(String id) {
            return switch (id) {
                case "paper" -> Items.PAPER;
                case "ink_sac" -> Items.INK_SAC;
                default -> Items.EMERALD;
            };
        }

        static MerchantOffers offers(int kind) {
            MerchantOffers list = new MerchantOffers();
            for (Trade t : kind == ODO ? ODO_TRADES : THUONG_TRADES) {
                ItemStack result = ViItems.stack(t.result(), count(t.result()));
                if (result.isEmpty()) {
                    VietNam.LOGGER.error("Cua hang thieu vat pham: {}", t.result());
                    continue;
                }
                Optional<ItemCost> b = t.costB() == null ? Optional.empty()
                        : Optional.of(new ItemCost(cost(t.costB()), t.nB()));
                list.add(new MerchantOffer(new ItemCost(cost(t.costA()), t.nA()), b, result, 1_000_000, 0, 0.0f));
            }
            return list;
        }

        static void open(ServerPlayer p, Entity npc, int kind) {
            MerchantOffers list = offers(kind);
            if (kind == THUONG && NpcActs.hasTea(p)) {
                for (MerchantOffer o : list) {
                    o.addToSpecialPriceDiff(-1); // giá 1 ngọc thì không giảm thêm được
                }
            }
            ShopMerchant m = new ShopMerchant(npc, list);
            m.setTradingPlayer(p);
            Component title = kind == ODO
                    ? Component.literal("Ông đồ").withStyle(ChatFormatting.GOLD, ChatFormatting.BOLD)
                    : Component.literal("Ông bán hàng").withStyle(ChatFormatting.GREEN, ChatFormatting.BOLD);
            m.openTradingScreen(p, title, 1);
        }
    }

    /** Người bán: bảng giao dịch của riêng nhóm NPC, đứng xa quá 12 ô thì đóng. */
    static final class ShopMerchant implements Merchant {
        private final Entity npc;
        private MerchantOffers offers;
        private Player trading;

        ShopMerchant(Entity npc, MerchantOffers offers) {
            this.npc = npc;
            this.offers = offers;
        }

        @Override
        public void setTradingPlayer(Player player) {
            this.trading = player;
        }

        @Override
        public Player getTradingPlayer() {
            return trading;
        }

        @Override
        public MerchantOffers getOffers() {
            return offers;
        }

        @Override
        public void overrideOffers(MerchantOffers o) {
            this.offers = o;
        }

        @Override
        public void notifyTrade(MerchantOffer offer) {
            offer.increaseUses();
        }

        @Override
        public void notifyTradeUpdated(ItemStack stack) {}

        @Override
        public int getVillagerXp() {
            return 0;
        }

        @Override
        public void overrideXp(int xp) {}

        @Override
        public boolean showProgressBar() {
            return false;
        }

        @Override
        public SoundEvent getNotifyTradeSound() {
            return SoundEvents.VILLAGER_YES;
        }

        @Override
        public boolean isClientSide() {
            return false;
        }

        @Override
        public boolean stillValid(Player player) {
            return trading == player && !npc.isRemoved() && player.distanceToSqr(npc) <= 144.0;
        }
    }
}
