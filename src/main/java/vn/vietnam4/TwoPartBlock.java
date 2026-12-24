package vn.vietnam4;

import java.util.Locale;
import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.util.RandomSource;
import net.minecraft.util.StringRepresentable;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Đồ nội thất 2 ô: dài (FOOT gần người đặt, HEAD ở xa như giường) hoặc cao (FOOT dưới, HEAD trên).
 * SINGLE là khối 1 ô đã đặt từ bản cũ (hoặc đặt bằng lệnh), giữ nguyên ngoại hình và cách dùng cũ.
 * Phá một nửa thì nửa kia mất theo; chỉ rơi đúng một vật phẩm.
 */
public class TwoPartBlock extends DecorBlock {
    public enum Part implements StringRepresentable {
        SINGLE, FOOT, HEAD;

        @Override
        public String getSerializedName() {
            return name().toLowerCase(Locale.ROOT);
        }
    }

    public static final EnumProperty<Part> PART = EnumProperty.create("part", Part.class);

    private final Map<Direction, VoxelShape> foot;
    private final Map<Direction, VoxelShape> head;
    private final boolean tall;

    public TwoPartBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes,
                        Map<Direction, VoxelShape> foot, Map<Direction, VoxelShape> head, boolean tall) {
        super(props, shapes);
        this.foot = foot;
        this.head = head;
        this.tall = tall;
        this.registerDefaultState(this.defaultBlockState().setValue(PART, Part.SINGLE));
    }

    /** Hướng từ nửa FOOT sang nửa HEAD. */
    Direction toHead(BlockState state) {
        return tall ? Direction.UP : state.getValue(FACING).getOpposite();
    }

    BlockPos headPos(BlockPos pos, BlockState state) {
        return state.getValue(PART) == Part.FOOT ? pos.relative(toHead(state)) : pos;
    }

    /** Vị trí nửa còn lại (chính nó nếu là khối 1 ô). */
    BlockPos otherPos(BlockPos pos, BlockState state) {
        return switch (state.getValue(PART)) {
            case SINGLE -> pos;
            case FOOT -> pos.relative(toHead(state));
            case HEAD -> pos.relative(toHead(state).getOpposite());
        };
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(PART);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        BlockState st = super.getStateForPlacement(ctx);
        Level level = ctx.getLevel();
        BlockPos other = ctx.getClickedPos().relative(toHead(st));
        if (!level.getBlockState(other).canBeReplaced(ctx) || !level.getWorldBorder().isWithinBounds(other)) {
            return null;
        }
        return st.setValue(PART, Part.FOOT);
    }

    @Override
    public void setPlacedBy(Level level, BlockPos pos, BlockState state, LivingEntity placer, ItemStack stack) {
        super.setPlacedBy(level, pos, state, placer, stack);
        if (state.getValue(PART) == Part.FOOT) {
            level.setBlock(pos.relative(toHead(state)), state.setValue(PART, Part.HEAD), 3);
        }
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos,
                                     Direction direction, BlockPos neighborPos, BlockState neighbor, RandomSource random) {
        Part part = state.getValue(PART);
        if (part != Part.SINGLE && neighborPos.equals(otherPos(pos, state))
                && !(neighbor.is(this) && neighbor.getValue(PART) != part && neighbor.getValue(PART) != Part.SINGLE)) {
            return Blocks.AIR.defaultBlockState();
        }
        return super.updateShape(state, level, ticks, pos, direction, neighborPos, neighbor, random);
    }

    @Override
    public BlockState playerWillDestroy(Level level, BlockPos pos, BlockState state, Player player) {
        // sáng tạo phá nửa HEAD: xoá luôn nửa FOOT để không rơi vật phẩm
        if (!level.isClientSide() && player.isCreative() && state.getValue(PART) == Part.HEAD) {
            BlockPos other = otherPos(pos, state);
            BlockState o = level.getBlockState(other);
            if (o.is(this) && o.getValue(PART) == Part.FOOT) {
                level.setBlock(other, Blocks.AIR.defaultBlockState(), 35);
            }
        }
        return super.playerWillDestroy(level, pos, state, player);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        Direction f = state.getValue(FACING);
        return switch (state.getValue(PART)) {
            case SINGLE -> shapes.get(f);
            case FOOT -> foot.get(f);
            case HEAD -> head.get(f);
        };
    }
}
