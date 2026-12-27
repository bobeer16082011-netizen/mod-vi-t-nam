package vn.vietnam4;

import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.util.RandomSource;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Bàn tre: đặt cạnh nhau thì liền mặt, viền và chân chỉ còn ở mép ngoài. */
public class TableJoinBlock extends DecorBlock {
    public TableJoinBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
        BlockState s = this.defaultBlockState();
        for (Direction d : Direction.Plane.HORIZONTAL) {
            s = s.setValue(side(d), false);
        }
        this.registerDefaultState(s);
    }

    private static BooleanProperty side(Direction d) {
        return switch (d) {
            case EAST -> BlockStateProperties.EAST;
            case SOUTH -> BlockStateProperties.SOUTH;
            case WEST -> BlockStateProperties.WEST;
            default -> BlockStateProperties.NORTH;
        };
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(BlockStateProperties.NORTH, BlockStateProperties.EAST, BlockStateProperties.SOUTH,
                BlockStateProperties.WEST);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        BlockState s = super.getStateForPlacement(ctx);
        for (Direction d : Direction.Plane.HORIZONTAL) {
            s = s.setValue(side(d), ctx.getLevel().getBlockState(ctx.getClickedPos().relative(d)).is(this));
        }
        return s;
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos,
                                     Direction direction, BlockPos neighborPos, BlockState neighbor, RandomSource random) {
        if (direction.getAxis().isHorizontal()) {
            return state.setValue(side(direction), neighbor.is(this));
        }
        return super.updateShape(state, level, ticks, pos, direction, neighborPos, neighbor, random);
    }
}
