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
import net.minecraft.world.entity.Display;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityTicker;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Võng. Mỗi đầu tự chọn chỗ buộc: nếu khối bên cạnh (hoặc cách một ô trống) là gỗ, tường, hàng rào hay mặt
 * khối đặc thì cột tre bên đó biến mất, dây buộc thẳng vào đó; không có gì thì dựng cột tre.
 * Bấm vào để nằm: người chơi nằm ngửa trên võng và võng đung đưa; ban ngày chỉ nghỉ, ban đêm ngủ được.
 */
public class HammockBlock extends DecorBlock implements EntityBlock {
    public static final BooleanProperty POST_L = BooleanProperty.create("post_l");
    public static final BooleanProperty POST_R = BooleanProperty.create("post_r");
    /** Chiều cao chỗ nằm so với đáy khối. */
    public static final double SEAT_Y = 0.58;
    /** Lệch về phía đầu võng để đầu và chân người cân hai bên. */
    private static final double HEAD_OFFSET = 0.48;
    private static final VoxelShape SHAPE = Block.box(0.0, 6.0, 0.0, 16.0, 15.0, 16.0);

    public HammockBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props.randomTicks(), shapes);
        this.registerDefaultState(this.defaultBlockState().setValue(POST_L, true).setValue(POST_R, true)
                .setValue(SwayBlockEntity.DONG, false));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(POST_L, POST_R, SwayBlockEntity.DONG);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        BlockState s = super.getStateForPlacement(ctx);
        return s == null ? null
                : withPosts(s.setValue(SwayBlockEntity.DONG, true), ctx.getLevel(), ctx.getClickedPos());
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos,
                                     Direction dir, BlockPos neighborPos, BlockState neighborState, RandomSource random) {
        BlockState s = super.updateShape(state, level, ticks, pos, dir, neighborPos, neighborState, random);
        return withPosts(s, level, pos);
    }

    /** Khối ở đây có buộc dây võng vào được không (nhìn từ phía võng). */
    private static boolean anchor(LevelReader level, BlockPos at, Direction toward) {
        BlockState s = level.getBlockState(at);
        return s.is(BlockTags.LOGS) || s.is(BlockTags.WALLS) || s.is(BlockTags.FENCES) || s.isFaceSturdy(level, at, toward);
    }

    /** 1 = buộc vào khối ngay bên cạnh, 2 = buộc vào khối cách một ô, 0 = dùng cột tre. */
    public static int tie(LevelReader level, BlockPos pos, Direction side) {
        BlockPos next = pos.relative(side);
        if (anchor(level, next, side.getOpposite())) {
            return 1;
        }
        return level.getBlockState(next).canBeReplaced() && anchor(level, pos.relative(side, 2), side.getOpposite()) ? 2 : 0;
    }

    private static BlockState withPosts(BlockState s, LevelReader level, BlockPos pos) {
        Direction f = s.getValue(FACING);
        return s.setValue(POST_L, tie(level, pos, f.getCounterClockWise()) == 0)
                .setValue(POST_R, tie(level, pos, f.getClockWise()) == 0);
    }

    /** Đầu người nằm quay về phía này. */
    public static Direction headSide(BlockState state) {
        return state.getValue(FACING).getClockWise();
    }

    private static Vec3 spot(BlockPos pos, BlockState state) {
        Direction head = headSide(state);
        return new Vec3(pos.getX() + 0.5 + head.getStepX() * HEAD_OFFSET, pos.getY() + SEAT_Y,
                pos.getZ() + 0.5 + head.getStepZ() * HEAD_OFFSET);
    }

    /** Vị trí võng mà thực thể này đang nằm, hoặc null. Dùng được ở cả máy chủ và máy người chơi. */
    public static BlockPos hammockUnder(Entity e) {
        Entity v = e.getVehicle();
        if (!(v instanceof Display.ItemDisplay)) {
            return null;
        }
        BlockPos pos = v.blockPosition();
        return v.level().getBlockState(pos).getBlock() instanceof HammockBlock ? pos : null;
    }

    static boolean hasRider(Level level, BlockPos pos) {
        return !level.getEntitiesOfClass(LivingEntity.class, new AABB(pos).inflate(0.6),
                e -> pos.equals(hammockUnder(e))).isEmpty();
    }

    @Override
    List<Vec3> seatSpots(BlockPos pos, BlockState state) {
        return List.of(spot(pos, state));
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return SHAPE;
    }

    /** Vải võng không chặn người đi qua (và đứng dậy không bị đẩy). */
    @Override
    protected VoxelShape getCollisionShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return Shapes.empty();
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (!state.getValue(SwayBlockEntity.DONG)) {
            state = state.setValue(SwayBlockEntity.DONG, true);
            sl.setBlock(pos, state, 3);
        }
        boolean night = sl.isDarkOutside();
        String msg = night ? "Bạn nằm võng · nhấn Shift để dậy" : "Bạn nằm võng nghỉ · ban đêm sẽ ngủ được · nhấn Shift để dậy";
        if (Seats.ride(sl, player, spot(pos, state), msg) && night && player instanceof ServerPlayer sp) {
            Sleepers.begin(sp);
        }
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new SwayBlockEntity(pos, state);
    }

    /** Máy người chơi: tính độ đung đưa. Máy chủ: mỗi giây xem lại chỗ buộc (khối cách một ô không báo tin). */
    @Override
    public <T extends BlockEntity> BlockEntityTicker<T> getTicker(Level level, BlockState state, BlockEntityType<T> type) {
        if ((BlockEntityType<?>) type != SwayBlockEntity.TYPE) {
            return null;
        }
        if (level.isClientSide()) {
            return (l, p, s, be) -> ((SwayBlockEntity) be).clientTick(l, p, s);
        }
        return (l, p, s, be) -> {
            if (l.getGameTime() % 20L == 0L) {
                BlockState now = withPosts(s, l, p);
                if (now != s) {
                    l.setBlock(p, now, 3);
                }
            }
        };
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
