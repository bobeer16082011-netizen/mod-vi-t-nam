package vn.vietnam4;

import java.util.List;
import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Võng: mỗi đầu võng có một cột. Nếu khối bên cạnh (ở chỗ cột đứng) là khúc gỗ thì
 * cột bên đó biến mất, võng buộc thẳng vào gỗ. Phá gỗ đi thì cột hiện lại.
 * Nằm võng: ban ngày chỉ nằm nghỉ, ban đêm ngủ được (Sleepers).
 */
public class HammockBlock extends DecorBlock {
    public static final BooleanProperty POST_L = BooleanProperty.create("post_l");
    public static final BooleanProperty POST_R = BooleanProperty.create("post_r");
    private static final double HEIGHT = 0.8;

    public HammockBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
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

    private static Vec3 spot(BlockPos pos) {
        return new Vec3(pos.getX() + 0.5, pos.getY() + HEIGHT, pos.getZ() + 0.5);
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
        boolean night = sl.isDarkOutside();
        String msg = night ? "Bạn nằm võng · nhấn Shift để dậy" : "Bạn nằm võng nghỉ · ban đêm sẽ ngủ được · nhấn Shift để dậy";
        if (Seats.ride(sl, player, spot(pos), msg) && night && player instanceof ServerPlayer sp) {
            Sleepers.begin(sp);
        }
        return InteractionResult.SUCCESS_SERVER;
    }
}
