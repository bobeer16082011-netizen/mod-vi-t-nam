package vn.vietnam4;

import java.util.List;
import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Bộ bàn ghế 2 ô: nửa FOOT là ghế tre, nửa HEAD là bàn tre bày được món.
 * Bản 1 ô cũ giữ bốn ghế đẩu quanh bàn.
 */
public class BanGheBlock extends TwoPartBlock {
    private static final double STOOL_OFFSET = 8.5 / 16;
    private static final double STOOL_HEIGHT = 0.45;
    private static final double CHAIR_HEIGHT = 0.56;

    public BanGheBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes,
                       Map<Direction, VoxelShape> foot, Map<Direction, VoxelShape> head) {
        super(props, shapes, foot, head, false);
    }

    @Override
    List<Vec3> seatSpots(BlockPos pos, BlockState state) {
        double x = pos.getX() + 0.5;
        double z = pos.getZ() + 0.5;
        return switch (state.getValue(PART)) {
            case FOOT -> List.of(new Vec3(x, pos.getY() + CHAIR_HEIGHT, z));
            case HEAD -> List.of();
            case SINGLE -> {
                double y = pos.getY() + STOOL_HEIGHT;
                yield List.of(new Vec3(x + STOOL_OFFSET, y, z), new Vec3(x - STOOL_OFFSET, y, z),
                        new Vec3(x, y, z + STOOL_OFFSET), new Vec3(x, y, z - STOOL_OFFSET));
            }
        };
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (state.getValue(PART) == Part.HEAD) {
            return InteractionResult.PASS;
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        BenchBlock.sitNearest(sl, player, seatSpots(pos, state), "Bạn đang ngồi · nhấn Shift để đứng dậy");
        return InteractionResult.SUCCESS_SERVER;
    }
}
