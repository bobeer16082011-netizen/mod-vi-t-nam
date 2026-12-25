package vn.vietnam4;

import java.util.EnumMap;
import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityTicker;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.redstone.Orientation;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Chậu sứ men lam thả cá chép. FISH = còn cá; con cá bơi do máy khách vẽ. */
public class CarpBowlBlock extends DecorBlock implements EntityBlock {
    public static final BooleanProperty FISH = BooleanProperty.create("fish");
    public static final BooleanProperty ON_ALTAR = BooleanProperty.create("on_altar");

    private final Map<Direction, VoxelShape> altarShapes;

    public CarpBowlBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, Map<Direction, VoxelShape> altar) {
        super(props, shapes);
        this.altarShapes = new EnumMap<>(altar);
        this.registerDefaultState(this.defaultBlockState().setValue(FISH, true).setValue(ON_ALTAR, false)
                .setValue(FoodDatBlock.DROP, 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(FISH, ON_ALTAR, FoodDatBlock.DROP);
    }

    /** Độ hạ thấp của chậu (đơn vị khối) theo mặt bàn bên dưới. */
    public static float sink(BlockState state) {
        return (float) (FoodDatBlock.DROP_PX[state.getValue(FoodDatBlock.DROP)] / 16.0);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        if (state.getValue(ON_ALTAR)) {
            return altarShapes.get(state.getValue(FACING));
        }
        return shapes.get(state.getValue(FACING)).move(0.0, -sink(state), 0.0);
    }

    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new CarpBowlBlockEntity(pos, state);
    }

    @Override
    @SuppressWarnings("unchecked")
    public <T extends BlockEntity> BlockEntityTicker<T> getTicker(Level level, BlockState state, BlockEntityType<T> type) {
        if (level.isClientSide() || (BlockEntityType<?>) type != CaChep.BOWL_BE) {
            return null;
        }
        return (l, p, s, be) -> CarpBowlBlockEntity.serverTick((ServerLevel) l, p, s, (CarpBowlBlockEntity) be);
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        BlockPos below = pos.below();
        BlockState b = level.getBlockState(below);
        return !b.isAir() && b.getFluidState().isEmpty() && !b.getCollisionShape(level, below).isEmpty();
    }

    @Override
    protected void neighborChanged(BlockState state, Level level, BlockPos pos, Block block, Orientation orientation,
                                   boolean movedByPiston) {
        super.neighborChanged(state, level, pos, block, orientation, movedByPiston);
        if (level instanceof ServerLevel sl && !state.canSurvive(sl, pos)) {
            sl.destroyBlock(pos, true);
        }
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        if (!(stack.getItem() instanceof CarpItem)) {
            return InteractionResult.TRY_WITH_EMPTY_HAND;
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (state.getValue(FISH)) {
            Fx.bar(player, "Chậu đã có cá rồi", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        sl.setBlock(pos, state.setValue(FISH, true), 3);
        stack.consume(1, player);
        Fx.sound(sl, pos, SoundEvents.PLAYER_SPLASH, 0.6f, 1.6f);
        Fx.bar(player, "Đã thả cá chép vào chậu", ChatFormatting.GOLD);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
            return InteractionResult.SUCCESS;
        }
        if (sp.isSecondaryUseActive()) {
            LiXiItem.give(sp, state.getValue(FISH) ? ViItems.stack("ca_chep", 1) : new ItemStack(Items.BOWL));
            sl.removeBlock(pos, false);
            Fx.sound(sl, pos, SoundEvents.PLAYER_SPLASH, 0.5f, 1.8f);
            return InteractionResult.SUCCESS_SERVER;
        }
        Fx.bar(sp, state.getValue(FISH)
                ? "Chiều tối, cá chép sẽ chở ông Táo về trời · Shift + chuột phải để cất"
                : "Chậu trống · cầm cá chép chuột phải để thả vào", ChatFormatting.GOLD);
        return InteractionResult.SUCCESS_SERVER;
    }
}
