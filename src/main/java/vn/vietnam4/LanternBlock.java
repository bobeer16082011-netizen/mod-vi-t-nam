package vn.vietnam4;

import java.util.EnumMap;
import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.util.StringRepresentable;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityTicker;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Lồng đèn lụa: không bao giờ lơ lửng. MOUNT = floor (đứng trên cột gỗ chữ L), wall (tay đỡ gỗ từ tường,
 * FACING là hướng quay ra khỏi tường), ceiling (xích treo trần). Mất chỗ tựa thì đèn rơi thành vật phẩm.
 */
public class LanternBlock extends DecorBlock implements EntityBlock {
    public enum Mount implements StringRepresentable {
        FLOOR("floor"), WALL("wall"), CEILING("ceiling");

        private final String name;

        Mount(String name) {
            this.name = name;
        }

        @Override
        public String getSerializedName() {
            return name;
        }
    }

    public static final EnumProperty<Mount> MOUNT = EnumProperty.create("mount", Mount.class);
    private static final VoxelShape BODY = Block.box(3.0, 2.0, 3.0, 13.0, 13.4, 13.0);
    private final Map<Direction, VoxelShape> wall = new EnumMap<>(Direction.class);
    private final Map<Direction, VoxelShape> floor = new EnumMap<>(Direction.class);
    private final VoxelShape ceiling = Shapes.or(BODY, Block.box(6.5, 13.4, 6.5, 9.5, 16.0, 9.5));

    public LanternBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props.randomTicks(), shapes);
        this.registerDefaultState(this.defaultBlockState().setValue(MOUNT, Mount.FLOOR).setValue(SwayBlockEntity.DONG, false));
        // tay đỡ chạy từ giữa đèn ra phía sau (ngược hướng mặt trước)
        wall.put(Direction.NORTH, Shapes.or(BODY, Block.box(7.0, 13.4, 6.0, 9.0, 16.0, 16.0)));
        wall.put(Direction.SOUTH, Shapes.or(BODY, Block.box(7.0, 13.4, 0.0, 9.0, 16.0, 10.0)));
        wall.put(Direction.EAST, Shapes.or(BODY, Block.box(0.0, 13.4, 7.0, 10.0, 16.0, 9.0)));
        wall.put(Direction.WEST, Shapes.or(BODY, Block.box(6.0, 13.4, 7.0, 16.0, 16.0, 9.0)));
        floor.put(Direction.NORTH, Shapes.or(wall.get(Direction.NORTH), Block.box(7.0, 0.0, 14.0, 9.0, 16.0, 16.0)));
        floor.put(Direction.SOUTH, Shapes.or(wall.get(Direction.SOUTH), Block.box(7.0, 0.0, 0.0, 9.0, 16.0, 2.0)));
        floor.put(Direction.EAST, Shapes.or(wall.get(Direction.EAST), Block.box(0.0, 0.0, 7.0, 2.0, 16.0, 9.0)));
        floor.put(Direction.WEST, Shapes.or(wall.get(Direction.WEST), Block.box(14.0, 0.0, 7.0, 16.0, 16.0, 9.0)));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(MOUNT, SwayBlockEntity.DONG);
    }

    private static Direction supportSide(BlockState state) {
        return switch (state.getValue(MOUNT)) {
            case CEILING -> Direction.UP;
            case FLOOR -> Direction.DOWN;
            case WALL -> state.getValue(FACING).getOpposite();
        };
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        Direction side = supportSide(state);
        return Block.canSupportCenter(level, pos.relative(side), side.getOpposite());
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        Direction face = ctx.getClickedFace();
        BlockState base = super.getStateForPlacement(ctx);
        BlockState first;
        if (face == Direction.DOWN) {
            first = base.setValue(MOUNT, Mount.CEILING);
        } else if (face == Direction.UP) {
            first = base.setValue(MOUNT, Mount.FLOOR);
        } else {
            first = base.setValue(MOUNT, Mount.WALL).setValue(FACING, face);
        }
        for (BlockState s : new BlockState[] {first, base.setValue(MOUNT, Mount.FLOOR), base.setValue(MOUNT, Mount.CEILING)}) {
            if (s.canSurvive(ctx.getLevel(), ctx.getClickedPos())) {
                return s.setValue(SwayBlockEntity.DONG, true);
            }
        }
        return null;
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos,
                                     Direction dir, BlockPos neighborPos, BlockState neighborState, RandomSource random) {
        if (dir == supportSide(state) && !state.canSurvive(level, pos)) {
            return Blocks.AIR.defaultBlockState();
        }
        return super.updateShape(state, level, ticks, pos, dir, neighborPos, neighborState, random);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return switch (state.getValue(MOUNT)) {
            case CEILING -> ceiling;
            case WALL -> wall.get(state.getValue(FACING));
            case FLOOR -> floor.get(state.getValue(FACING));
        };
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
