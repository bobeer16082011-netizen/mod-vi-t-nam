package vn.vietnam4;

import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.DustParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Cây đào, cây mai và cành đào, cành mai: thỉnh thoảng rụng cánh hoa, rung rinh khi nghe trống đồng,
 * cầm bao lì xì chuột phải để treo lên cành lấy Phúc Lộc.
 */
public class BlossomBlock extends DecorBlock {
    private final boolean pink;

    public BlossomBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, boolean pink) {
        super(props, shapes);
        this.pink = pink;
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        if (!"li_xi".equals(ViItems.idOf(stack))) {
            return InteractionResult.TRY_WITH_EMPTY_HAND;
        }
        if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
            return InteractionResult.SUCCESS;
        }
        if (!player.hasInfiniteMaterials()) {
            stack.shrink(1);
        }
        PhucLoc.add(sl, sp, 2);
        burst(sl, pos);
        Fx.particles(sl, ParticleTypes.HEART, pos.getX() + 0.5, pos.getY() + 1.4, pos.getZ() + 0.5, 4, 0.3, 0.0);
        Fx.sound(sl, pos, SoundEvents.NOTE_BLOCK_CHIME, 1.0f, 1.3f);
        Fx.say(sp, "Bạn treo bao lì xì lên cành " + (pink ? "đào" : "mai") + ": Phúc Lộc +2. Năm mới phát tài!",
                ChatFormatting.GOLD);
        return InteractionResult.SUCCESS_SERVER;
    }

    /** Một đợt cánh hoa bay quanh khối. */
    void burst(ServerLevel level, BlockPos pos) {
        double x = pos.getX() + 0.5;
        double y = pos.getY() + 1.0;
        double z = pos.getZ() + 0.5;
        if (pink) {
            Fx.particles(level, ParticleTypes.CHERRY_LEAVES, x, y, z, 14, 0.7, 0.02);
        } else {
            Fx.particles(level, new DustParticleOptions(0xFFD93A, 1.0f), x, y, z, 14, 0.7, 0.0);
        }
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (random.nextInt(14) != 0) {
            return;
        }
        double x = pos.getX() + 0.5 + (random.nextDouble() - 0.5) * 1.2;
        double y = pos.getY() + 0.6 + random.nextDouble() * 0.9;
        double z = pos.getZ() + 0.5 + (random.nextDouble() - 0.5) * 1.2;
        if (pink) {
            level.addParticle(ParticleTypes.CHERRY_LEAVES, x, y, z, 0.0, -0.02, 0.0);
        } else {
            level.addParticle(new DustParticleOptions(0xFFD93A, 0.8f), x, y, z, 0.0, -0.03, 0.0);
        }
    }
}
