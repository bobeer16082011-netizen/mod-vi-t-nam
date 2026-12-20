package vn.vietnam4;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.entity.npc.villager.AbstractVillager;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;

/**
 * Vùng ảnh hưởng quanh người chơi, quét mỗi 2 giây quanh từng người (không lưu gì vào thế giới):
 * - Bàn thờ đang cháy nhang + mâm ngũ quả bày cạnh: "Gia Tiên Phù Hộ" trong 16 ô (Vận may, quái vật mới sinh bị đuổi bớt).
 * - Cờ Tổ Quốc trong 8 ô: chạy nhanh, hết Bóng tối/Buồn nôn.
 * - Khay mứt đầy đặt trên bàn có dân làng ghé: dân làng mừng tuổi bao lì xì cho người chơi gần đó.
 */
final class Zones {
    private static final int RANGE = 16;
    private static final Map<Long, Integer> TRAY_NEXT = new HashMap<>();
    private static final Map<String, Integer> DUE = new HashMap<>();

    private Zones() {}

    static void tick(MinecraftServer server) {
        int now = server.getTickCount();
        if (now % 40 != 0) {
            return;
        }
        for (ServerLevel level : server.getAllLevels()) {
            for (ServerPlayer p : level.players()) {
                if (!p.isSpectator()) {
                    scan(level, p, now);
                }
            }
        }
    }

    /** true nếu đã đến lúc báo lại cho người chơi (tránh báo liên tục). */
    private static boolean due(ServerPlayer p, String key, int now, int every) {
        String k = p.getUUID() + "/" + key;
        Integer next = DUE.get(k);
        if (next != null && next > now) {
            return false;
        }
        DUE.put(k, now + every);
        return true;
    }

    private static void scan(ServerLevel level, ServerPlayer p, int now) {
        Block altar = DecorBlocks.BLOCKS.get("ban_tho");
        Block flag = DecorBlocks.BLOCKS.get("co_dat");
        Block tray = DecorBlocks.BLOCKS.get("mut_tet_dat");
        if (altar == null || flag == null || tray == null) {
            return;
        }
        BlockPos c = p.blockPosition();
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        List<BlockPos> altars = new ArrayList<>();
        List<BlockPos> trays = new ArrayList<>();
        boolean flagNear = false;
        for (int dx = -RANGE; dx <= RANGE; dx++) {
            for (int dz = -RANGE; dz <= RANGE; dz++) {
                for (int dy = -6; dy <= 8; dy++) {
                    m.set(c.getX() + dx, c.getY() + dy, c.getZ() + dz);
                    BlockState s = level.getBlockState(m);
                    if (s.isAir()) {
                        continue;
                    }
                    Block b = s.getBlock();
                    if (b == altar) {
                        if (s.getValue(AltarBlock.LIT) && hasOffering(level, m)
                                && p.distanceToSqr(m.getX() + 0.5, m.getY() + 0.5, m.getZ() + 0.5) <= RANGE * RANGE) {
                            altars.add(m.immutable());
                        }
                    } else if (b == flag) {
                        if (dx * dx + dz * dz <= 64) {
                            flagNear = true;
                        }
                    } else if (b == tray && s.getValue(FoodDatBlock.BITES) == 0) {
                        trays.add(m.immutable());
                    }
                }
            }
        }
        if (!altars.isEmpty()) {
            p.addEffect(new MobEffectInstance(MobEffects.LUCK, 140, 0, true, true));
            if (due(p, "gia_tien", now, 6000)) {
                Fx.say(p, "Gia Tiên Phù Hộ: nhang đang cháy, mâm ngũ quả đã bày. Bạn được Vận may, quái vật bớt lảng vảng quanh nhà.",
                        ChatFormatting.GOLD);
            }
            for (BlockPos a : altars) {
                Fx.particles(level, ParticleTypes.END_ROD, a.getX() + 0.5, a.getY() + 2.0, a.getZ() + 0.5, 2, 0.2, 0.01);
                calm(level, a);
            }
        }
        if (flagNear) {
            p.addEffect(new MobEffectInstance(MobEffects.SPEED, 100, 0, true, false));
            p.removeEffect(MobEffects.DARKNESS);
            p.removeEffect(MobEffects.NAUSEA);
            if (due(p, "co", now, 6000)) {
                Fx.bar(p, "Cờ Tổ Quốc tung bay: tinh thần phấn chấn, bước chân nhẹ hơn", ChatFormatting.RED);
            }
        }
        for (BlockPos t : trays) {
            greet(level, p, t, now);
        }
    }

    /** Quanh bàn thờ có mâm ngũ quả (trong 2 ô ngang, từ 1 ô dưới đến 2 ô trên). */
    static boolean hasOffering(Level level, BlockPos pos) {
        Block mam = DecorBlocks.BLOCKS.get("mam_ngu_qua");
        if (mam == null) {
            return false;
        }
        BlockPos.MutableBlockPos q = new BlockPos.MutableBlockPos();
        for (int dx = -2; dx <= 2; dx++) {
            for (int dz = -2; dz <= 2; dz++) {
                for (int dy = -1; dy <= 2; dy++) {
                    q.set(pos.getX() + dx, pos.getY() + dy, pos.getZ() + dz);
                    if (level.getBlockState(q).getBlock() == mam) {
                        return true;
                    }
                }
            }
        }
        return false;
    }

    /** Quái vật vừa sinh ra gần bàn thờ ấm hương bị đuổi bớt (không đụng quái đã đặt tên hay giữ lâu dài). */
    private static void calm(ServerLevel level, BlockPos a) {
        for (Mob mob : level.getEntitiesOfClass(Mob.class, new AABB(a).inflate(RANGE))) {
            if (mob.getType().getCategory() == MobCategory.MONSTER && mob.tickCount < 120
                    && !mob.isPersistenceRequired() && level.getRandom().nextInt(100) < 70) {
                mob.discard();
            }
        }
    }

    /** Khay mứt đầy trên bàn: dân làng ghé xơi mứt và mừng tuổi người chơi gần đó. */
    private static void greet(ServerLevel level, ServerPlayer p, BlockPos t, int now) {
        Block below = level.getBlockState(t.below()).getBlock();
        if (below != DecorBlocks.BLOCKS.get("ban_tra") && below != DecorBlocks.BLOCKS.get("ban_go")
                && below != DecorBlocks.BLOCKS.get("ban_tre")) {
            return;
        }
        Integer next = TRAY_NEXT.get(t.asLong());
        if (next != null && next > now) {
            return;
        }
        if (p.distanceToSqr(t.getX() + 0.5, t.getY() + 0.5, t.getZ() + 0.5) > 144.0) {
            return;
        }
        List<AbstractVillager> vs = level.getEntitiesOfClass(AbstractVillager.class, new AABB(t).inflate(5.0));
        if (vs.isEmpty()) {
            return;
        }
        TRAY_NEXT.put(t.asLong(), now + 2400);
        AbstractVillager v = vs.get(0);
        Fx.particles(level, ParticleTypes.HEART, v.getX(), v.getY() + 2.0, v.getZ(), 5, 0.3, 0.0);
        Fx.particles(level, ParticleTypes.HAPPY_VILLAGER, v.getX(), v.getY() + 1.6, v.getZ(), 6, 0.4, 0.0);
        Fx.sound(level, t, SoundEvents.VILLAGER_YES, 1.0f, 1.0f);
        LiXiItem.give(p, ViItems.stack("li_xi", 1));
        PhucLoc.add(level, p, 1);
        Fx.say(p, "Dân làng ghé chơi, thấy khay mứt đầy liền xơi một miếng và mừng tuổi bạn một bao lì xì đỏ!", ChatFormatting.GOLD);
    }

    /** Đánh trống: hoa đào, hoa mai trong 8 ô rung rinh rụng cánh. */
    static void shake(ServerLevel level, BlockPos pos) {
        BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
        for (int dx = -8; dx <= 8; dx++) {
            for (int dz = -8; dz <= 8; dz++) {
                for (int dy = -3; dy <= 5; dy++) {
                    m.set(pos.getX() + dx, pos.getY() + dy, pos.getZ() + dz);
                    if (level.getBlockState(m).getBlock() instanceof BlossomBlock bb) {
                        bb.burst(level, m);
                    }
                }
            }
        }
    }
}
