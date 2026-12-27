package vn.vietnam4;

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
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Bàn thờ: thắp nhang bằng bật lửa (cháy 150 giây), chuột phải khi nhang cháy để cầu may (Vận may 5 phút). */
public class AltarBlock extends TwoPartBlock {
    public static final BooleanProperty LIT = BooleanProperty.create("lit");
    private static final int BURN_TICKS = 150 * 20;

    public AltarBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes, shapes, shapes, false);
        this.registerDefaultState(this.defaultBlockState().setValue(LIT, false));
    }

    /** Bàn thờ dài 2 ô theo chiều ngang: nửa HEAD nằm bên cạnh, theo chiều kim đồng hồ từ mặt trước. */
    @Override
    Direction toHead(BlockState state) {
        return state.getValue(FACING).getClockWise();
    }

    /** Toạ độ x, z của bát hương (giữa hai nửa). */
    private double[] middle(BlockPos pos, BlockState state) {
        double x = pos.getX() + 0.5;
        double z = pos.getZ() + 0.5;
        if (state.getValue(PART) != Part.SINGLE) {
            Direction d = state.getValue(PART) == Part.FOOT ? toHead(state) : toHead(state).getOpposite();
            x += d.getStepX() * 0.5;
            z += d.getStepZ() * 0.5;
        }
        return new double[] {x, z};
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(LIT);
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        if (stack.getItem() instanceof CarpItem) {
            return InteractionResult.PASS;
        }
        if (stack.getItem() != Items.FLINT_AND_STEEL) {
            return InteractionResult.TRY_WITH_EMPTY_HAND;
        }
        if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
            return InteractionResult.SUCCESS;
        }
        if (state.getValue(LIT)) {
            Fx.bar(player, "Nhang đang cháy rồi", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        for (BlockPos p : new BlockPos[] {pos, otherPos(pos, state)}) {
            BlockState s = sl.getBlockState(p);
            if (s.is(this)) {
                sl.setBlock(p, s.setValue(LIT, true), 3);
                sl.scheduleTick(p, this, BURN_TICKS);
            }
        }
        Fx.sound(sl, pos, SoundEvents.FLINTANDSTEEL_USE, 1.0f, 1.0f);
        Fx.particles(sl, ParticleTypes.SMOKE, middle(pos, state)[0], pos.getY() + 1.2, middle(pos, state)[1], 8, 0.05, 0.01);
        bless(sl, sp, pos);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
            return InteractionResult.SUCCESS;
        }
        if (!state.getValue(LIT)) {
            Fx.bar(player, "Cầm bật lửa chuột phải vào bàn thờ để thắp nhang cầu may", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        bless(sl, sp, pos);
        return InteractionResult.SUCCESS_SERVER;
    }

    private static void bless(ServerLevel sl, ServerPlayer sp, BlockPos pos) {
        if (!Cooldowns.use(sl, sp, "altar", 60)) {
            return;
        }
        sp.addEffect(new MobEffectInstance(MobEffects.LUCK, 6000, 0));
        Fx.sound(sl, pos, SoundEvents.NOTE_BLOCK_CHIME, 1.0f, 0.8f);
        Fx.particles(sl, ParticleTypes.END_ROD, pos.getX() + 0.5, pos.getY() + 1.2, pos.getZ() + 0.5, 8, 0.3, 0.01);
        Fx.bar(sp, "Bạn thắp nén hương cầu may: được Vận may 5 phút", ChatFormatting.GOLD);
        if (Zones.hasOffering(sl, pos)) {
            Fx.say(sp, "Mâm ngũ quả đã bày: Gia Tiên Phù Hộ cả nhà trong 16 ô quanh bàn thờ (Vận may, quái vật bớt lảng vảng).",
                    ChatFormatting.GOLD);
        } else {
            Fx.say(sp, "Bày thêm mâm ngũ quả cạnh bàn thờ để có Gia Tiên Phù Hộ cả nhà.", ChatFormatting.GRAY);
        }
    }

    /** Hết giờ: nhang tàn. */
    @Override
    protected void tick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (state.getValue(LIT)) {
            level.setBlock(pos, state.setValue(LIT, false), 3);
            Fx.particles(level, ParticleTypes.SMOKE, middle(pos, state)[0], pos.getY() + 1.2, middle(pos, state)[1], 10, 0.05, 0.01);
        }
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (state.getValue(LIT) && state.getValue(PART) != Part.HEAD && random.nextInt(4) == 0) {
            level.addParticle(ParticleTypes.SMOKE, middle(pos, state)[0], pos.getY() + 1.2, middle(pos, state)[1],
                    0.0, 0.01, 0.0);
        }
    }
}
