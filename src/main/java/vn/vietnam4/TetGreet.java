package vn.vietnam4;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.entity.ai.memory.MemoryModuleType;
import net.minecraft.world.entity.ai.memory.WalkTarget;
import net.minecraft.world.entity.npc.villager.AbstractVillager;
import net.minecraft.world.entity.npc.villager.Villager;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.phys.AABB;

/**
 * Bánh kẹo, mứt Tết thu hút dân làng: ai cầm trên tay hay bày đĩa còn đầy thì dân làng quanh đó tìm đến,
 * chúc Tết và mừng tuổi bao lì xì (dịp Tết tối đa 5 bao một ngày, ngày thường 1 bao).
 */
final class TetGreet {
    static final Set<String> SWEETS = Set.of("mut_tet", "mut_dua", "mut_gung", "mut_bi", "mut_sen", "banh_com", "keo_lac",
            "keo_me_xung", "banh_dau_xanh", "hat_huong_duong");
    private static final String[] WISHES = {
        "Chúc mừng năm mới! Vạn sự như ý nhé!",
        "Năm mới an khang thịnh vượng!",
        "Chúc nhà mình phúc lộc đầy nhà!",
        "Sang năm mới sức khỏe dồi dào nhé!",
        "Bánh mứt thơm quá! Chúc bác ăn Tết vui vẻ!",
    };
    /** dân làng + người chơi: được chào lại sau 1 phút. */
    private static final Map<String, Integer> GREETED = new HashMap<>();
    /** dân làng + người chơi: ngày đã mừng tuổi. */
    private static final Map<String, Long> GAVE = new HashMap<>();
    /** người chơi: {ngày, số bao đã nhận}. */
    private static final Map<UUID, long[]> TODAY = new HashMap<>();

    private TetGreet() {}

    static boolean isSweetTray(Block b) {
        for (String id : SWEETS) {
            if (b == DecorBlocks.BLOCKS.get(id + "_dat")) {
                return true;
            }
        }
        return false;
    }

    private static boolean holdsSweet(ServerPlayer p) {
        String a = ViItems.idOf(p.getMainHandItem());
        String b = ViItems.idOf(p.getOffhandItem());
        return (a != null && SWEETS.contains(a)) || (b != null && SWEETS.contains(b));
    }

    /** Gọi mỗi 2 giây cho từng người chơi, kèm vị trí các đĩa bánh mứt còn đầy quanh đó. */
    static void visit(ServerLevel level, ServerPlayer p, List<BlockPos> trays, int now) {
        if (holdsSweet(p)) {
            draw(level, p, p.blockPosition(), 3.0, now);
        }
        int n = 0;
        for (BlockPos t : trays) {
            if (p.distanceToSqr(t.getX() + 0.5, t.getY() + 0.5, t.getZ() + 0.5) <= 144.0) {
                draw(level, p, t, 2.8, now);
                if (++n >= 3) {
                    break;
                }
            }
        }
    }

    private static void draw(ServerLevel level, ServerPlayer p, BlockPos at, double reach, int now) {
        List<AbstractVillager> vs = level.getEntitiesOfClass(AbstractVillager.class, new AABB(at).inflate(10.0, 4.0, 10.0),
                v -> !v.isNoAi() && !v.isSleeping() && !v.entityTags().contains("vn_odo") && !v.entityTags().contains("vn_thuong"));
        int called = 0;
        for (AbstractVillager v : vs) {
            double d = v.distanceToSqr(at.getX() + 0.5, at.getY(), at.getZ() + 0.5);
            if (d <= reach * reach) {
                greet(level, p, v, now);
            } else if (called < 4) {
                called++;
                if (v instanceof Villager villager) {
                    villager.getBrain().setMemory(MemoryModuleType.WALK_TARGET, new WalkTarget(at, 0.6f, 2));
                } else {
                    v.getNavigation().moveTo(at.getX() + 0.5, at.getY(), at.getZ() + 0.5, 0.6);
                }
            }
        }
    }

    private static void greet(ServerLevel level, ServerPlayer p, AbstractVillager v, int now) {
        String key = v.getUUID() + "/" + p.getUUID();
        Integer next = GREETED.get(key);
        if (next != null && next > now) {
            return;
        }
        GREETED.put(key, now + 1200);
        v.getLookControl().setLookAt(p, 30.0f, 30.0f);
        Fx.particles(level, ParticleTypes.HEART, v.getX(), v.getY() + 2.1, v.getZ(), 4, 0.3, 0.0);
        Fx.sound(level, v.blockPosition(), SoundEvents.VILLAGER_YES, 1.0f, 1.0f);
        Fx.bar(p, "Dân làng: \"" + WISHES[level.getRandom().nextInt(WISHES.length)] + "\"", ChatFormatting.GOLD);
        long day = Cal.day(level.getServer());
        long[] got = TODAY.computeIfAbsent(p.getUUID(), k -> new long[] {day, 0});
        if (got[0] != day) {
            got[0] = day;
            got[1] = 0;
        }
        int limit = Fest.current(level.getServer()) == 1 ? 5 : 1;
        Long last = GAVE.get(key);
        if (v.isBaby() || got[1] >= limit || (last != null && last == day)) {
            return;
        }
        got[1]++;
        GAVE.put(key, day);
        LiXiItem.give(p, ViItems.stack("li_xi", 1));
        PhucLoc.add(level, p, 1);
        Fx.say(p, "Dân làng ghé chúc Tết và mừng tuổi bạn một bao lì xì đỏ!", ChatFormatting.GOLD);
    }
}
