package vn.vietnam4;

import java.util.EnumMap;
import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.redstone.Orientation;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Ấm chén, bát đũa: đặt lên bàn thấp thì tự hạ xuống cho khít mặt bàn như món ăn; mất bàn thì rơi ra. */
final class TrayBlock {
    private TrayBlock() {}

    private static Map<Direction, VoxelShape[]> lowered(Map<Direction, VoxelShape> shapes) {
        Map<Direction, VoxelShape[]> out = new EnumMap<>(Direction.class);
        shapes.forEach((d, shape) -> {
            VoxelShape[] all = new VoxelShape[FoodDatBlock.DROP_PX.length];
            for (int i = 0; i < all.length; i++) {
                all[i] = shape.move(0.0, -FoodDatBlock.DROP_PX[i] / 16.0, 0.0);
            }
            out.put(d, all);
        });
        return out;
    }

    private static BlockState place(BlockState st, BlockPlaceContext ctx) {
        int drop = FoodDatBlock.dropFor(ctx.getLevel().getBlockState(ctx.getClickedPos().below()));
        return st.setValue(FoodDatBlock.DROP, Math.max(0, drop));
    }

    private static void check(BlockState state, Level level, BlockPos pos) {
        int drop = state.getValue(FoodDatBlock.DROP);
        if (drop > 0 && level instanceof ServerLevel sl
                && FoodDatBlock.dropFor(sl.getBlockState(pos.below())) != drop) {
            sl.destroyBlock(pos, true);
        }
    }

    static final class Plain extends DecorBlock {
        private final Map<Direction, VoxelShape[]> low;

        Plain(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
            super(props, shapes);
            this.low = lowered(shapes);
            this.registerDefaultState(this.defaultBlockState().setValue(FoodDatBlock.DROP, 0));
        }

        @Override
        protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
            super.createBlockStateDefinition(builder);
            builder.add(FoodDatBlock.DROP);
        }

        @Override
        public BlockState getStateForPlacement(BlockPlaceContext ctx) {
            return place(super.getStateForPlacement(ctx), ctx);
        }

        @Override
        protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
            return low.get(state.getValue(FACING))[state.getValue(FoodDatBlock.DROP)];
        }

        @Override
        protected void neighborChanged(BlockState state, Level level, BlockPos pos, Block block, Orientation orientation,
                                       boolean movedByPiston) {
            super.neighborChanged(state, level, pos, block, orientation, movedByPiston);
            check(state, level, pos);
        }
    }

    static final class Tea extends PerkBlock {
        private final Map<Direction, VoxelShape[]> low;

        /** Cầm chén trống chuột phải vào ấm: rót được chén trà. */
        @Override
        protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                              InteractionHand hand, BlockHitResult hit) {
            if (!"chen_trong".equals(ViItems.idOf(stack))) {
                return InteractionResult.TRY_WITH_EMPTY_HAND;
            }
            if (level instanceof ServerLevel sl && player instanceof ServerPlayer sp
                    && !sp.getCooldowns().isOnCooldown(stack)) {
                sp.getCooldowns().addCooldown(stack, 30);
                Fx.sound(sl, pos, SoundEvents.BOTTLE_FILL, 0.6f, 1.6f);
                Fx.particles(sl, ParticleTypes.CLOUD, pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5, 3, 0.1, 0.01);
                stack.consume(1, sp);
                LiXiItem.give(sp, ViItems.stack("chen_tra", 1));
            }
            return InteractionResult.SUCCESS;
        }

        Tea(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
            super(props, shapes, Kind.TEA);
            this.low = lowered(shapes);
            this.registerDefaultState(this.defaultBlockState().setValue(FoodDatBlock.DROP, 0));
        }

        @Override
        protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
            super.createBlockStateDefinition(builder);
            builder.add(FoodDatBlock.DROP);
        }

        @Override
        public BlockState getStateForPlacement(BlockPlaceContext ctx) {
            return place(super.getStateForPlacement(ctx), ctx);
        }

        @Override
        protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
            return low.get(state.getValue(FACING))[state.getValue(FoodDatBlock.DROP)];
        }

        @Override
        protected void neighborChanged(BlockState state, Level level, BlockPos pos, Block block, Orientation orientation,
                                       boolean movedByPiston) {
            super.neighborChanged(state, level, pos, block, orientation, movedByPiston);
            check(state, level, pos);
        }
    }
}
