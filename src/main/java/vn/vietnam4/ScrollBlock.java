package vn.vietnam4;

import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityTicker;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Câu đối và chữ Phúc, Lộc, Thọ: đuôi giấy lay khi có gió hoặc có người đi ngang. */
public class ScrollBlock extends DecorBlock implements EntityBlock {
    public ScrollBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props.randomTicks(), shapes);
        this.registerDefaultState(this.defaultBlockState().setValue(SwayBlockEntity.DONG, false));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(SwayBlockEntity.DONG);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return super.getStateForPlacement(ctx).setValue(SwayBlockEntity.DONG, true);
    }

    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new SwayBlockEntity(pos, state);
    }

    @Override
    public <T extends BlockEntity> BlockEntityTicker<T> getTicker(Level level, BlockState state, BlockEntityType<T> type) {
        if ((BlockEntityType<?>) type != SwayBlockEntity.TYPE || !level.isClientSide()) {
            return null;
        }
        return (l, p, s, be) -> ((SwayBlockEntity) be).clientTick(l, p, s);
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return !state.getValue(SwayBlockEntity.DONG);
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (!state.getValue(SwayBlockEntity.DONG)) {
            level.setBlock(pos, state.setValue(SwayBlockEntity.DONG, true), 3);
        }
    }
}
