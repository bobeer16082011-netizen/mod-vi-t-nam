package vn.vietnam4;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import net.minecraft.ChatFormatting;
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

/** Ghế dài, phản, chõng: hai chỗ ngồi cạnh nhau, ngồi vào chỗ còn trống gần người chơi nhất. */
public class BenchBlock extends DecorBlock {
    private static final double SPREAD = 0.25;
    private final double height;

    public BenchBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, double height) {
        super(props, shapes);
        this.height = height;
    }

    /** Hai chỗ ngồi cạnh nhau theo bề ngang của khối. */
    static List<Vec3> spots(BlockPos pos, Direction facing, double height) {
        double x = pos.getX() + 0.5;
        double y = pos.getY() + height;
        double z = pos.getZ() + 0.5;
        if (facing == Direction.NORTH || facing == Direction.SOUTH) {
            return List.of(new Vec3(x - SPREAD, y, z), new Vec3(x + SPREAD, y, z));
        }
        return List.of(new Vec3(x, y, z - SPREAD), new Vec3(x, y, z + SPREAD));
    }

    /** Ngồi vào chỗ còn trống gần người chơi nhất. */
    static void sitNearest(ServerLevel level, Player player, List<Vec3> spots, String message) {
        List<Vec3> free = new ArrayList<>();
        for (Vec3 s : spots) {
            if (!Seats.occupied(level, s)) {
                free.add(s);
            }
        }
        if (free.isEmpty()) {
            Fx.bar(player, "Chỗ ngồi đã có người rồi.", ChatFormatting.GRAY);
            return;
        }
        Vec3 me = player.position();
        Vec3 best = free.get(0);
        for (Vec3 s : free) {
            if (s.distanceToSqr(me) < best.distanceToSqr(me)) {
                best = s;
            }
        }
        Seats.ride(level, player, best, message);
    }

    @Override
    List<Vec3> seatSpots(BlockPos pos, BlockState state) {
        return spots(pos, state.getValue(FACING), height);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        sitNearest(sl, player, seatSpots(pos, state), "Bạn đang ngồi · nhấn Shift để đứng dậy");
        return InteractionResult.SUCCESS_SERVER;
    }
}
