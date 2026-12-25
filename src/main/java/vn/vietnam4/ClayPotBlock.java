package vn.vietnam4;

import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.TagKey;
import net.minecraft.util.RandomSource;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.level.redstone.Orientation;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Nồi đất và nồi lẩu (cùng một cái nồi đất). ON_FIREWOOD = đang đứng trên bó củi: hiện thêm kiềng sắt
 * chống xuống củi và lửa liếm đáy nồi. Nồi đất chỉ đặt được lên bếp (tag vn4:be_noi_dat).
 */
public class ClayPotBlock extends PotBlock {
    public static final BooleanProperty ON_FIREWOOD = BooleanProperty.create("on_firewood");
    /** Đứng trên nắp Nồi nấu lớn: 0 không, 1 nồi lớn đặt cao, 2 nồi lớn hạ thấp trên bếp củi. */
    public static final IntegerProperty PERCH = IntegerProperty.create("perch", 0, 2);
    private static final VoxelShape ON_POT = Block.box(2.0, -0.8, 2.0, 14.0, 7.2, 14.0);
    private static final VoxelShape ON_LOW_POT = Block.box(2.0, -8.8, 2.0, 14.0, -0.8, 14.0);
    static final TagKey<Block> BE_NOI_DAT = TagKey.create(Registries.BLOCK, VietNam.id("be_noi_dat"));
    static final String CAN_BEP = "Nồi đất cần đặt trên bếp củi hoặc bếp nấu!";
    private static final VoxelShape ON_TABLE = Block.box(2.0, 0.0, 2.0, 14.0, 8.0, 14.0);
    private static final VoxelShape ON_FIRE = Block.box(2.0, -9.8, 2.0, 14.0, 3.2, 14.0);

    public ClayPotBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, Kind kind) {
        super(props, shapes, kind);
        this.registerDefaultState(this.defaultBlockState().setValue(ON_FIREWOOD, false).setValue(PERCH, 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(ON_FIREWOOD, PERCH);
    }

    private static boolean isFirewood(BlockState below) {
        return below.getBlock() instanceof CuiBlock;
    }

    private static int perchOn(BlockState below) {
        return below.getBlock() instanceof BigPotBlock ? (below.getValue(BigPotBlock.ON_CUI) ? 2 : 1) : 0;
    }

    private boolean supported(LevelReader level, BlockPos pos) {
        return kind != Kind.DAT || level.getBlockState(pos.below()).is(BE_NOI_DAT);
    }

    /** Đổi loại nồi (nồi đất ↔ nồi lẩu) mà vẫn giữ kiềng. */
    static BlockState carry(BlockState from, BlockState to) {
        if (from.hasProperty(ON_FIREWOOD) && to.hasProperty(ON_FIREWOOD)) {
            return to.setValue(ON_FIREWOOD, from.getValue(ON_FIREWOOD)).setValue(PERCH, from.getValue(PERCH));
        }
        return to;
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        BlockPos pos = ctx.getClickedPos();
        if (!supported(ctx.getLevel(), pos)) {
            if (ctx.getPlayer() instanceof ServerPlayer sp) {
                Fx.bar(sp, CAN_BEP, ChatFormatting.RED);
            }
            return null;
        }
        BlockState below = ctx.getLevel().getBlockState(pos.below());
        if (below.getBlock() instanceof BigPotBlock && below.getValue(DISH) > 0) {
            if (ctx.getPlayer() instanceof ServerPlayer sp) {
                Fx.bar(sp, "Nồi nấu đang có món, lấy món ra rồi mới đặt được nồi đất lên nắp", ChatFormatting.RED);
            }
            return null;
        }
        return super.getStateForPlacement(ctx)
                .setValue(ON_FIREWOOD, isFirewood(below))
                .setValue(PERCH, perchOn(below));
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        return supported(level, pos);
    }

    @Override
    protected void neighborChanged(BlockState state, Level level, BlockPos pos, Block block, Orientation orientation,
                                   boolean movedByPiston) {
        super.neighborChanged(state, level, pos, block, orientation, movedByPiston);
        if (!(level instanceof ServerLevel sl)) {
            return;
        }
        if (!supported(sl, pos)) {
            popOff(sl, pos, state);
            return;
        }
        BlockState below = sl.getBlockState(pos.below());
        BlockState next = state.setValue(ON_FIREWOOD, isFirewood(below)).setValue(PERCH, perchOn(below));
        if (next != state) {
            sl.setBlock(pos, next, 3);
        }
    }

    /** Mất bếp: nồi rơi thành vật phẩm, món bên trong rơi theo (chín thì ra món, đang kho thì trả cá). */
    private void popOff(ServerLevel level, BlockPos pos, BlockState state) {
        if (state.getValue(DISH) > 0) {
            Dishes.Dish d = Dishes.byIdx(state.getValue(DISH));
            if (state.getValue(READY) && d != null) {
                Block.popResource(level, pos, ViItems.stack(d.id(), Math.max(1, state.getValue(PORTIONS))));
            } else {
                Block.popResource(level, pos, new ItemStack(Items.COD));
            }
        }
        Block.popResource(level, pos, new ItemStack(DecorBlocks.ITEM_BY_ID.get("noi_dat")));
        level.destroyBlock(pos, false);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        if (state.getValue(ON_FIREWOOD)) {
            return ON_FIRE;
        }
        return switch (state.getValue(PERCH)) {
            case 1 -> ON_POT;
            case 2 -> ON_LOW_POT;
            default -> ON_TABLE;
        };
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        boolean fire = state.getValue(ON_FIREWOOD);
        boolean steam = kind == Kind.LAU ? state.getValue(PORTIONS) > 0 : state.getValue(DISH) > 0;
        if (steam && random.nextInt(3) == 0) {
            level.addParticle(ParticleTypes.WHITE_SMOKE, pos.getX() + 0.35 + random.nextDouble() * 0.3,
                    pos.getY() + (fire ? 0.15 : 0.45 - (state.getValue(PERCH) == 2 ? 0.55 : 0.0)), pos.getZ() + 0.35 + random.nextDouble() * 0.3, 0.0, 0.03, 0.0);
        }
        BlockState below = level.getBlockState(pos.below());
        if (!fire || !isFirewood(below) || !CuiBlock.burning(below)) {
            return;
        }
        for (int i = 0; i < 2; i++) {
            level.addParticle(ParticleTypes.SMALL_FLAME, pos.getX() + 0.3 + random.nextDouble() * 0.4,
                    pos.getY() - 0.36, pos.getZ() + 0.3 + random.nextDouble() * 0.4, 0.0, 0.004, 0.0);
        }
        if (random.nextInt(4) == 0) {
            double side = random.nextBoolean() ? 0.1 : 0.9;
            level.addParticle(ParticleTypes.SMOKE, pos.getX() + side, pos.getY() - 0.2,
                    pos.getZ() + random.nextDouble(), 0.0, 0.05, 0.0);
        }
    }
}
