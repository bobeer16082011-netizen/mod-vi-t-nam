package vn.vietnam4;

import java.util.EnumMap;
import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Bó củi: cầm bật lửa hoặc cục lửa chuột phải để nhóm lửa. Cháy 150 giây (sáng mức 13),
 * 10 giây cuối báo "Lửa sắp tàn", rồi thành tro; nhóm lại được.
 * STATE: 0 củi mới, 1 đang cháy, 3 sắp tàn (vẫn cháy), 2 tro.
 * LIT (thuộc tính chuẩn như bếp lò, lửa trại) = đang cháy: nồi Farmer's Delight / Kaleidoscope Cookery
 * đặt lên trên đọc thuộc tính này để biết có nhiệt hay không.
 * BRICKS = đã kê ba cục gạch đỏ (trái, phải, sau; cầm 4 viên gạch hoặc 1 khối gạch chuột phải); chỉ bếp có gạch
 * mới đặt được Nồi nấu lớn. Nồi nấu, nồi đất, niêu cá đặt trên bếp nằm thấp xuống lấn vào ô của bếp,
 * nên bếp nhận cả cú bấm vào phần dưới của nồi rồi chuyển lên cho nồi.
 */
public class CuiBlock extends DecorBlock {
    public static final IntegerProperty STATE = IntegerProperty.create("state", 0, 3);
    public static final BooleanProperty LIT = BlockStateProperties.LIT;
    public static final BooleanProperty BRICKS = BooleanProperty.create("bricks");
    private Map<Direction, VoxelShape> brickShapes;
    private static final int BURN_TICKS = 3000;
    private static final int WARN_TICKS = 200;

    public CuiBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
        this.registerDefaultState(this.defaultBlockState().setValue(STATE, 0).setValue(LIT, false).setValue(BRICKS, false));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(STATE, LIT, BRICKS);
    }

    /** Ba cục gạch (trái, phải, sau) theo hướng của bếp. */
    private VoxelShape brickShape(Direction facing) {
        if (brickShapes == null) {
            Map<Direction, VoxelShape> left = DecorBlocks.shapes(0.35, 0, 4.8, 3.55, 8, 11.2);
            Map<Direction, VoxelShape> right = DecorBlocks.shapes(12.45, 0, 4.8, 15.65, 8, 11.2);
            Map<Direction, VoxelShape> back = DecorBlocks.shapes(4.8, 0, 12.45, 11.2, 8, 15.65);
            Map<Direction, VoxelShape> all = new EnumMap<>(Direction.class);
            for (Direction d : left.keySet()) {
                all.put(d, Shapes.or(left.get(d), right.get(d), back.get(d)));
            }
            brickShapes = all;
        }
        return brickShapes.get(facing);
    }

    static boolean burning(BlockState s) {
        int v = s.getValue(STATE);
        return v == 1 || v == 3;
    }

    /** Đổi STATE và giữ LIT khớp với việc đang cháy. */
    static BlockState withState(BlockState s, int v) {
        return s.setValue(STATE, v).setValue(LIT, v == 1 || v == 3);
    }

    // ---- nồi đang nằm trên bếp ----

    /** Phần nồi ở ô trên thò xuống ô của bếp (null nếu ô trên không phải thứ nằm thấp trên bếp). */
    private static VoxelShape sunk(BlockState up) {
        Block b = up.getBlock();
        if (b instanceof BigPotBlock && up.getValue(BigPotBlock.ON_CUI)) {
            return Block.box(0.5, 8, 0.5, 15.5, 16, 15.5);
        }
        if (b instanceof ClayPotBlock && up.getValue(ClayPotBlock.ON_FIREWOOD)) {
            return Block.box(2, 8, 2, 14, 16, 14);
        }
        if (b instanceof FoodDatBlock.Kho && up.getValue(FoodDatBlock.DROP) == 3) {
            return Block.box(3.5, 8, 3.5, 12.5, 14, 12.5);
        }
        return null;
    }

    /** Nồi trên bếp đang có món: chưa được dỡ bếp. */
    private static boolean busyPot(BlockState up) {
        return up.getBlock() instanceof PotBlock p && p.kind != PotBlock.Kind.LAU && up.getValue(PotBlock.DISH) > 0;
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        VoxelShape shape = super.getShape(state, level, pos, ctx);
        if (state.getValue(BRICKS)) {
            shape = Shapes.or(shape, brickShape(state.getValue(FACING)));
        }
        VoxelShape pot = sunk(level.getBlockState(pos.above()));
        return pot == null ? shape : Shapes.or(shape, pot);
    }

    @Override
    protected float getDestroyProgress(BlockState state, Player player, BlockGetter level, BlockPos pos) {
        if (busyPot(level.getBlockState(pos.above()))) {
            return 0.0f;
        }
        return super.getDestroyProgress(state, player, level, pos);
    }

    @Override
    protected void affectNeighborsAfterRemoval(BlockState state, ServerLevel level, BlockPos pos, boolean movedByPiston) {
        super.affectNeighborsAfterRemoval(state, level, pos, movedByPiston);
        if (state.getValue(BRICKS) && !level.getBlockState(pos).is(this)) {
            Block.popResource(level, pos, new ItemStack(Items.BRICK, 4));
        }
    }

    private InteractionResult addBricks(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player) {
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        int need = stack.getItem() == Items.BRICK ? 4 : 1;
        if (!player.hasInfiniteMaterials()) {
            if (stack.getCount() < need) {
                Fx.bar(player, "Cần 4 viên gạch đỏ để kê bếp", ChatFormatting.RED);
                return InteractionResult.SUCCESS_SERVER;
            }
            stack.shrink(need);
        }
        sl.setBlock(pos, state.setValue(BRICKS, true), 3);
        Fx.sound(sl, pos, SoundEvents.STONE_PLACE, 1.0f, 1.0f);
        Fx.bar(player, "Đã kê ba cục gạch · giờ đặt được Nồi nấu lớn", ChatFormatting.GOLD);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        boolean flint = stack.getItem() == Items.FLINT_AND_STEEL;
        boolean charge = stack.getItem() == Items.FIRE_CHARGE;
        if (!state.getValue(BRICKS) && (stack.getItem() == Items.BRICK || stack.getItem() == Items.BRICKS)) {
            return addBricks(stack, state, level, pos, player);
        }
        if (!flint && !charge) {
            BlockState up = level.getBlockState(pos.above());
            // bấm vào nửa trên của ô bếp khi có nồi nằm thấp = bấm vào nồi
            if (sunk(up) != null && hit.getLocation().y - pos.getY() >= 0.5) {
                return ((DecorBlock) up.getBlock()).useItemOn(stack, up, level, pos.above(), player, hand, hit);
            }
            return InteractionResult.TRY_WITH_EMPTY_HAND;
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (burning(state)) {
            Fx.bar(player, "Củi đang cháy rồi", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        sl.setBlock(pos, withState(state, 1), 3);
        sl.scheduleTick(pos, this, BURN_TICKS - WARN_TICKS);
        if (flint) {
            stack.hurtAndBreak(1, player, hand);
            Fx.sound(sl, pos, SoundEvents.FLINTANDSTEEL_USE, 1.0f, 1.0f);
        } else {
            if (!player.hasInfiniteMaterials()) {
                stack.shrink(1);
            }
            Fx.sound(sl, pos, SoundEvents.FIRECHARGE_USE, 1.0f, 1.0f);
        }
        Fx.particles(sl, ParticleTypes.FLAME, pos.getX() + 0.5, pos.getY() + 0.4, pos.getZ() + 0.5, 10, 0.2, 0.02);
        Fx.bar(player, "Đã nhóm lửa", ChatFormatting.GOLD);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel)) {
            return InteractionResult.SUCCESS;
        }
        if (!player.getMainHandItem().isEmpty()) {
            return InteractionResult.PASS;
        }
        BlockState up = level.getBlockState(pos.above());
        if (sunk(up) != null && (burning(state) || hit.getLocation().y - pos.getY() >= 0.5)) {
            return ((DecorBlock) up.getBlock()).interact(up, level, pos.above(), player, InteractionHand.MAIN_HAND, ItemStack.EMPTY, hit);
        }
        switch (state.getValue(STATE)) {
            case 0 -> Fx.bar(player, "Cầm bật lửa (flint and steel) hoặc cục lửa chuột phải để nhóm lửa", ChatFormatting.GOLD);
            case 2 -> {
                if (busyPot(up)) {
                    Fx.bar(player, "Nồi đang có món: lấy món ra rồi mới hốt tro được", ChatFormatting.RED);
                } else if (player instanceof ServerPlayer sp && level instanceof ServerLevel sl) {
                    LiXiItem.give(sp, new ItemStack(Items.BONE_MEAL, 1 + sl.getRandom().nextInt(2)));
                    sl.removeBlock(pos, false);
                    Fx.sound(sl, pos, SoundEvents.FIRE_EXTINGUISH, 0.5f, 1.4f);
                    Fx.particles(sl, ParticleTypes.SMOKE, pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5, 6, 0.2, 0.02);
                    Fx.bar(player, "Bạn hốt tro bếp làm phân bón (bột xương) · rắc lên cây trồng", ChatFormatting.GRAY);
                }
            }
            default -> Fx.bar(player, "Củi đang cháy, sưởi ấm nhé", ChatFormatting.GOLD);
        }
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected void tick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        int v = state.getValue(STATE);
        if (v == 1) {
            level.setBlock(pos, withState(state, 3), 3);
            level.scheduleTick(pos, this, WARN_TICKS);
            for (Player p : level.players()) {
                if (p.distanceToSqr(pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5) <= 100.0) {
                    Fx.bar(p, "Lửa sắp tàn...", ChatFormatting.GRAY);
                }
            }
        } else if (v == 3) {
            level.setBlock(pos, withState(state, 2), 3);
            Fx.sound(level, pos, SoundEvents.FIRE_EXTINGUISH, 0.8f, 1.0f);
            Fx.particles(level, ParticleTypes.SMOKE, pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5, 12, 0.2, 0.02);
        }
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (!burning(state)) {
            return;
        }
        if (random.nextInt(3) == 0) {
            level.addParticle(ParticleTypes.SMALL_FLAME, pos.getX() + 0.3 + random.nextDouble() * 0.4,
                    pos.getY() + 0.45, pos.getZ() + 0.3 + random.nextDouble() * 0.4, 0.0, 0.01, 0.0);
        }
        if (random.nextInt(8) == 0) {
            level.addParticle(ParticleTypes.LAVA, pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5, 0.0, 0.0, 0.0);
        }
        if (random.nextInt(5) == 0) {
            level.addParticle(ParticleTypes.SMOKE, pos.getX() + 0.5, pos.getY() + 0.6, pos.getZ() + 0.5, 0.0, 0.03, 0.0);
        }
        if (random.nextInt(40) == 0) {
            level.playLocalSound(pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5, SoundEvents.CAMPFIRE_CRACKLE,
                    net.minecraft.sounds.SoundSource.BLOCKS, 0.8f, 1.0f, false);
        }
    }
}
