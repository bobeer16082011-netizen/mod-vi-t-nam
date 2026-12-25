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
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.redstone.Orientation;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Nồi nấu bánh chưng cao thành. Chỉ đặt được lên bó củi đã kê gạch (ON_CUI: nồi hạ thấp 8 px ngồi lên gạch)
 * hoặc bếp lò của Farmer's Delight / Kaleidoscope Cookery (tag vn4:bep_lo). Đang nấu thì mở vung,
 * nước sủi bọt và khói bếp bốc cao.
 * Nồi đã đặt dưới đất từ bản cũ vẫn giữ nguyên, chỉ đặt mới mới cần bếp.
 */
public class BigPotBlock extends PotBlock {
    public static final BooleanProperty ON_CUI = BooleanProperty.create("on_cui");
    static final TagKey<Block> BEP_LO = TagKey.create(Registries.BLOCK, VietNam.id("bep_lo"));
    static final String CAN_GACH = "Cần dùng gạch đỏ kê hai bên bếp củi trước khi đặt nồi lớn!";
    static final String CAN_BEP = "Nồi lớn phải đặt trên bếp củi đã kê gạch hoặc bếp lò!";
    private static final VoxelShape TALL = Block.box(0.5, 0.0, 0.5, 15.5, 15.4, 15.5);
    private static final VoxelShape LOW = Block.box(0.5, -8.0, 0.5, 15.5, 7.4, 15.5);

    public BigPotBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes, Kind.NAU);
        this.registerDefaultState(this.defaultBlockState().setValue(ON_CUI, false));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(ON_CUI);
    }

    static boolean brickStove(BlockState s) {
        return s.getBlock() instanceof CuiBlock && s.getValue(CuiBlock.BRICKS);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        BlockState below = ctx.getLevel().getBlockState(ctx.getClickedPos().below());
        if (!brickStove(below) && !below.is(BEP_LO)) {
            if (ctx.getPlayer() instanceof ServerPlayer sp) {
                Fx.bar(sp, below.getBlock() instanceof CuiBlock ? CAN_GACH : CAN_BEP, ChatFormatting.RED);
            }
            return null;
        }
        return super.getStateForPlacement(ctx).setValue(ON_CUI, brickStove(below));
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        BlockPos under = pos.below();
        BlockState below = level.getBlockState(under);
        return state.getValue(ON_CUI) ? brickStove(below) : !below.getCollisionShape(level, under).isEmpty();
    }

    @Override
    protected void onPlace(BlockState state, Level level, BlockPos pos, BlockState old, boolean movedByPiston) {
        super.onPlace(state, level, pos, old, movedByPiston);
        if (!level.isClientSide() && !state.getValue(ON_CUI) && brickStove(level.getBlockState(pos.below()))) {
            level.setBlock(pos, state.setValue(ON_CUI, true), 3);
        }
    }

    @Override
    protected void neighborChanged(BlockState state, Level level, BlockPos pos, Block block, Orientation orientation,
                                   boolean movedByPiston) {
        super.neighborChanged(state, level, pos, block, orientation, movedByPiston);
        if (!(level instanceof ServerLevel sl)) {
            return;
        }
        if (!state.getValue(ON_CUI) && brickStove(sl.getBlockState(pos.below()))) {
            sl.setBlock(pos, state.setValue(ON_CUI, true), 3);
        } else if (!canSurvive(state, sl, pos)) {
            popOff(sl, pos, state);
        }
    }

    /** Mất bếp: nồi rơi thành vật phẩm, món chín rơi ra món, đang nấu dở thì trả lại phần sống. */
    private void popOff(ServerLevel level, BlockPos pos, BlockState state) {
        if (state.getValue(DISH) > 0) {
            Dishes.Dish d = Dishes.byIdx(state.getValue(DISH));
            if (d != null) {
                String id = state.getValue(READY) ? d.id() : d.id() + "_song";
                Block.popResource(level, pos, ViItems.stack(id, Math.max(1, state.getValue(PORTIONS))));
            }
        }
        Block.popResource(level, pos, new ItemStack(DecorBlocks.ITEM_BY_ID.get("noi_nau")));
        level.destroyBlock(pos, false);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return state.getValue(ON_CUI) ? LOW : TALL;
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (state.getValue(DISH) == 0 || state.getValue(READY)) {
            return;
        }
        // mặt nước ở 11.5 px của nồi; nồi trên bếp củi thấp hơn 8 px
        double water = pos.getY() + (state.getValue(ON_CUI) ? 3.6 : 11.6) / 16.0;
        for (int i = 0; i < 5; i++) {
            level.addParticle(ParticleTypes.BUBBLE_POP, pos.getX() + 0.25 + random.nextDouble() * 0.5, water + 0.05,
                    pos.getZ() + 0.25 + random.nextDouble() * 0.5, 0.0, 0.01, 0.0);
            level.addParticle(ParticleTypes.WHITE_SMOKE, pos.getX() + 0.3 + random.nextDouble() * 0.4, water + 0.2,
                    pos.getZ() + 0.3 + random.nextDouble() * 0.4, 0.0, 0.05, 0.0);
        }
        for (int i = 0; i < 3; i++) {
            level.addParticle(ParticleTypes.CAMPFIRE_SIGNAL_SMOKE, pos.getX() + 0.4 + random.nextDouble() * 0.2,
                    water + 0.4 + i * 0.5, pos.getZ() + 0.4 + random.nextDouble() * 0.2, 0.0, 0.07, 0.0);
        }
    }
}
