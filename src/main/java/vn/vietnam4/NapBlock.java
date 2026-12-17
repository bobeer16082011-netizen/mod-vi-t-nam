package vn.vietnam4;

import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Chõng tre, phản gỗ: có gối đệm (goi_dem) ở cạnh hoặc phía trên thì chuột phải để nằm ngủ trưa
 * (hồi máu, tỉnh táo lại); không có gối thì ngồi như ghế dài.
 */
public class NapBlock extends BenchBlock {
    private static final Direction[] SIDES = {Direction.NORTH, Direction.EAST, Direction.SOUTH, Direction.WEST};
    private final double lieHeight;

    public NapBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, double height) {
        super(props, shapes, height);
        this.lieHeight = height;
    }

    static boolean hasPillow(Level level, BlockPos pos) {
        Block pillow = DecorBlocks.BLOCKS.get("goi_dem");
        if (pillow == null) {
            return false;
        }
        if (level.getBlockState(pos.above()).is(pillow)) {
            return true;
        }
        for (Direction d : SIDES) {
            if (level.getBlockState(pos.relative(d)).is(pillow)) {
                return true;
            }
        }
        return false;
    }

    private Vec3 lieSpot(BlockPos pos) {
        return new Vec3(pos.getX() + 0.5, pos.getY() + lieHeight, pos.getZ() + 0.5);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!hasPillow(level, pos)) {
            return super.useWithoutItem(state, level, pos, player, hit);
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (Seats.ride(sl, player, lieSpot(pos), "Bạn nằm nghỉ trên gối đệm · Shift để dậy") && player instanceof ServerPlayer sp) {
            Naps.begin(sp);
        }
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected void affectNeighborsAfterRemoval(BlockState state, ServerLevel level, BlockPos pos, boolean movedByPiston) {
        super.affectNeighborsAfterRemoval(state, level, pos, movedByPiston);
        if (!level.getBlockState(pos).is(this)) {
            Seats.discardAt(level, lieSpot(pos));
        }
    }
}
