package vn.vietnam4;

import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.TagKey;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;

/**
 * Nguồn nhiệt dưới nồi. Nồi của mod vẫn nấu được ở mọi chỗ, nhưng đặt trên lửa trại, bó củi đang cháy,
 * bếp Farmer's Delight / Kaleidoscope Cookery thì chín nhanh gấp đôi.
 * Danh sách nằm ở tag khối {@code vn4:nguon_nhiet}; khối có thuộc tính LIT thì phải đang cháy mới tính.
 */
final class Heat {
    static final TagKey<Block> NGUON_NHIET = TagKey.create(Registries.BLOCK, VietNam.id("nguon_nhiet"));

    private Heat() {}

    static boolean under(ServerLevel level, BlockPos pos) {
        BlockState below = level.getBlockState(pos.below());
        if (!below.is(NGUON_NHIET)) {
            return false;
        }
        return below.getOptionalValue(BlockStateProperties.LIT).orElse(true);
    }

    /** Số giây nấu thật của món d ở vị trí pos (có nhiệt bên dưới thì một nửa, tối thiểu 3 giây). */
    static int secs(ServerLevel level, BlockPos pos, Dishes.Dish d) {
        return under(level, pos) ? Math.max(3, d.secs() / 2) : d.secs();
    }
}
