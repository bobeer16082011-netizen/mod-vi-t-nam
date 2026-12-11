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

/** Bộ bàn ghế: bốn ghế đẩu quanh bàn, ngồi vào ghế còn trống gần người chơi nhất. */
public class StoolBlock extends DecorBlock {
    private static final double OFFSET = 0.3125;
    private static final double HEIGHT = 0.45;

    public StoolBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
    }

    @Override
    List<Vec3> seatSpots(BlockPos pos, BlockState state) {
        double x = pos.getX() + 0.5;
        double y = pos.getY() + HEIGHT;
        double z = pos.getZ() + 0.5;
        return List.of(new Vec3(x + OFFSET, y, z), new Vec3(x - OFFSET, y, z),
                new Vec3(x, y, z + OFFSET), new Vec3(x, y, z - OFFSET));
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        List<Vec3> free = new ArrayList<>();
        for (Vec3 s : seatSpots(pos, state)) {
            if (!Seats.occupied(sl, s)) {
                free.add(s);
            }
        }
        if (free.isEmpty()) {
            Fx.bar(player, "Các ghế đều có người ngồi rồi.", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        Vec3 me = player.position();
        Vec3 best = free.get(0);
        for (Vec3 s : free) {
            if (s.distanceToSqr(me) < best.distanceToSqr(me)) {
                best = s;
            }
        }
        Seats.ride(sl, player, best, "Bạn đang ngồi ghế đẩu · nhấn Shift để đứng dậy");
        return InteractionResult.SUCCESS_SERVER;
    }
}
