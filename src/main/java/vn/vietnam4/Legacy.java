package vn.vietnam4;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;

import net.minecraft.core.BlockPos;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.block.Blocks;

/**
 * Dọn đồ của các bản cũ (datapack): thực thể trang trí/bàn chế tạo/ghế cũ, khối sáng/rào chắn đi kèm
 * và các bảng điểm. Chạy bằng /vn4 donsach (cần quyền quản trị).
 */
final class Legacy {
    /** Thẻ của thực thể cũ (các bản datapack). Không gồm Ông đồ/Ông bán hàng/Lân hiện tại. */
    private static final Set<String> OLD_TAGS = Set.of("vn_decor", "vn_table", "vn_table_d", "vn_tablev", "vn_tablev_d",
            "vn_seat", "vn_cui", "vn_solid", "vn_lit", "vn_decor_d", "vn_hit");
    private static final String[] OBJECTIVES = {"vn4use", "vn4hit", "vn4hitt", "vn4hitc", "vn4", "vn4gift", "vn4put", "viet",
        "sotay", "lich", "chetao", "lixi", "quale", "decor", "lehoi", "vn4dmg", "vn4dmg0", "vn4pot", "vn4sleep"};

    private Legacy() {}

    /** Trả về số thực thể đã xóa. */
    static int cleanup(MinecraftServer server) {
        int n = 0;
        for (ServerLevel level : server.getAllLevels()) {
            List<Entity> kill = new ArrayList<>();
            for (Entity e : level.getAllEntities()) {
                for (String t : e.entityTags()) {
                    if (OLD_TAGS.contains(t)) {
                        kill.add(e);
                        break;
                    }
                }
            }
            for (Entity e : kill) {
                BlockPos pos = e.blockPosition();
                var tags = e.entityTags();
                if (tags.contains("vn_table")) {
                    level.setBlock(pos, Blocks.AIR.defaultBlockState(), 3);
                }
                if ((tags.contains("vn_cui") && level.getBlockState(pos).is(Blocks.LIGHT))
                        || (tags.contains("vn_solid") && level.getBlockState(pos).is(Blocks.BARRIER))) {
                    level.setBlock(pos, Blocks.AIR.defaultBlockState(), 3);
                }
                if (tags.contains("vn_lit") && level.getBlockState(pos.above()).is(Blocks.LIGHT)) {
                    level.setBlock(pos.above(), Blocks.AIR.defaultBlockState(), 3);
                }
                e.discard();
                n++;
            }
        }
        for (String o : OBJECTIVES) {
            var sb = server.getScoreboard();
            var obj = sb.getObjective(o);
            if (obj != null) {
                sb.removeObjective(obj);
            }
        }
        return n;
    }
}
