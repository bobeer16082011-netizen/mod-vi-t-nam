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

/** Ghế một chỗ ngồi (ghế đẩu, ghế tựa). */
public class SeatBlock extends DecorBlock {
    private final double height;

    public SeatBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, double height) {
        super(props, shapes);
        this.height = height;
    }

    private Vec3 spot(BlockPos pos) {
        return new Vec3(pos.getX() + 0.5, pos.getY() + height, pos.getZ() + 0.5);
    }

    @Override
    List<Vec3> seatSpots(BlockPos pos, BlockState state) {
        return List.of(spot(pos));
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        Seats.ride(sl, player, spot(pos), "Bạn đang ngồi · nhấn Shift để đứng dậy");
        return InteractionResult.SUCCESS_SERVER;
    }
}
