package vn.vietnam4;

import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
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

/** Đèn dầu: bật lửa (flint and steel) chuột phải để thắp, tay không chuột phải để thổi tắt. Sáng mức 14. */
public class LampBlock extends DecorBlock {
    public static final BooleanProperty LIT = BooleanProperty.create("lit");

    public LampBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
        this.registerDefaultState(this.defaultBlockState().setValue(LIT, false));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(LIT);
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        if (stack.getItem() != Items.FLINT_AND_STEEL) {
            return InteractionResult.TRY_WITH_EMPTY_HAND;
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (state.getValue(LIT)) {
            Fx.bar(player, "Đèn đã sáng rồi. Tay không chuột phải để thổi tắt", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        sl.setBlock(pos, state.setValue(LIT, true), 3);
        Fx.sound(sl, pos, SoundEvents.FLINTANDSTEEL_USE, 1.0f, 1.0f);
        Fx.particles(sl, ParticleTypes.FLAME, pos.getX() + 0.5, pos.getY() + 0.8, pos.getZ() + 0.5, 8, 0.1, 0.01);
        Fx.bar(player, "Đèn dầu đã thắp sáng", ChatFormatting.GOLD);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (!player.getMainHandItem().isEmpty()) {
            // cầm vật khác: nhường cho việc đặt khối/dùng vật như bình thường
            return InteractionResult.PASS;
        }
        if (state.getValue(LIT)) {
            sl.setBlock(pos, state.setValue(LIT, false), 3);
            Fx.sound(sl, pos, SoundEvents.FIRE_EXTINGUISH, 0.6f, 1.0f);
            Fx.particles(sl, ParticleTypes.SMOKE, pos.getX() + 0.5, pos.getY() + 0.8, pos.getZ() + 0.5, 6, 0.1, 0.01);
            Fx.bar(player, "Bạn đã thổi tắt đèn", ChatFormatting.GRAY);
        } else {
            Fx.bar(player, "Dùng bật lửa (flint and steel) chuột phải vào đèn để thắp sáng", ChatFormatting.GOLD);
        }
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (state.getValue(LIT) && random.nextInt(6) == 0) {
            level.addParticle(ParticleTypes.SMALL_FLAME, pos.getX() + 0.5, pos.getY() + 0.78, pos.getZ() + 0.5, 0.0, 0.0, 0.0);
        }
    }
}
