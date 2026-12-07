package vn.vietnam4;

import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.RandomSource;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Võng: mỗi đầu võng có một cột. Nếu khối bên cạnh (ở chỗ cột đứng) là khúc gỗ thì
 * cột bên đó biến mất, võng buộc thẳng vào gỗ. Phá gỗ đi thì cột hiện lại.
 * Trái/phải tính theo mô hình (trái = hướng -x của mô hình khi quay bắc).
 */
public class HammockBlock extends DecorBlock {
    public static final BooleanProperty POST_L = BooleanProperty.create("post_l");
    public static final BooleanProperty POST_R = BooleanProperty.create("post_r");

    public HammockBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, String bridgeId) {
        super(props, shapes, bridgeId, false);
        this.registerDefaultState(this.defaultBlockState().setValue(POST_L, true).setValue(POST_R, true));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(POST_L, POST_R);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        BlockState s = super.getStateForPlacement(ctx);
        return s == null ? null : withPosts(s, ctx.getLevel(), ctx.getClickedPos());
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos,
                                     Direction dir, BlockPos neighborPos, BlockState neighborState, RandomSource random) {
        BlockState s = super.updateShape(state, level, ticks, pos, dir, neighborPos, neighborState, random);
        return withPosts(s, level, pos);
    }

    private static BlockState withPosts(BlockState s, LevelReader level, BlockPos pos) {
        Direction f = s.getValue(FACING);
        boolean left = !level.getBlockState(pos.relative(f.getCounterClockWise())).is(BlockTags.LOGS);
        boolean right = !level.getBlockState(pos.relative(f.getClockWise())).is(BlockTags.LOGS);
        return s.setValue(POST_L, left).setValue(POST_R, right);
    }
}
