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
import net.minecraft.world.InteractionResult;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Đồ trang trí chuột phải có lợi ích nhỏ: trà, mâm cơm, thỏ ngọc, trống ếch. */
public class PerkBlock extends DecorBlock {
    public enum Kind { TEA, MEAL, RABBIT, DRUM }

    private final Kind kind;

    public PerkBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, Kind kind) {
        super(props, shapes);
        this.kind = kind;
    }

    /** Ấm trà đặt cạnh bếp đang cháy thì trà luôn nóng: hồi máu lâu gấp đôi. */
    private static boolean warm(Level level, BlockPos pos) {
        for (Direction d : Direction.Plane.HORIZONTAL) {
            BlockState s = level.getBlockState(pos.relative(d));
            if (s.is(Heat.NGUON_NHIET) && s.getOptionalValue(BlockStateProperties.LIT).orElse(true)) {
                return true;
            }
        }
        return false;
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (kind == Kind.TEA && random.nextInt(6) == 0 && warm(level, pos)) {
            level.addParticle(ParticleTypes.WHITE_SMOKE, pos.getX() + 0.5, pos.getY() + 0.6, pos.getZ() + 0.5, 0.0, 0.02, 0.0);
        }
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
            return InteractionResult.SUCCESS;
        }
        double x = pos.getX() + 0.5;
        double z = pos.getZ() + 0.5;
        switch (kind) {
            case TEA -> {
                if (Cooldowns.use(sl, sp, "tea", 20)) {
                    sp.addEffect(new MobEffectInstance(MobEffects.REGENERATION, warm(sl, pos) ? 400 : 200, 0));
                    sp.removeEffect(MobEffects.MINING_FATIGUE);
                    sp.removeEffect(MobEffects.NAUSEA);
                    sp.removeEffect(MobEffects.SLOWNESS);
                    Candy.tea(sp);
                    Fx.sound(sl, pos, SoundEvents.GENERIC_DRINK, 1.0f, 1.0f);
                    Fx.particles(sl, ParticleTypes.WHITE_SMOKE, x, pos.getY() + 1.1, z, 5, 0.1, 0.01);
                    Fx.particles(sl, ParticleTypes.HAPPY_VILLAGER, x, pos.getY() + 1.0, z, 4, 0.3, 0.0);
                    Fx.bar(sp, "Bạn nhấp ngụm trà nóng: hồi máu, hết mệt mỏi. Ăn mứt Tết ngay để Thưởng Trà Đón Xuân", ChatFormatting.GREEN);
                }
            }
            case MEAL -> {
                if (Cooldowns.use(sl, sp, "meal", 90)) {
                    sp.addEffect(new MobEffectInstance(MobEffects.SATURATION, 20, 0));
                    Fx.sound(sl, pos, SoundEvents.GENERIC_EAT, 1.0f, 1.0f);
                    Fx.bar(sp, "Bạn ăn cơm với gia đình: no bụng", ChatFormatting.YELLOW);
                }
            }
            case RABBIT -> {
                if (Cooldowns.use(sl, sp, "rabbit", 30)) {
                    sp.addEffect(new MobEffectInstance(MobEffects.JUMP_BOOST, 400, 1));
                    Fx.sound(sl, pos, SoundEvents.RABBIT_AMBIENT, 1.0f, 1.4f);
                    Fx.particles(sl, ParticleTypes.HEART, x, pos.getY() + 1.6, z, 5, 0.3, 0.0);
                    Fx.bar(sp, "Thỏ ngọc chúc bạn nhảy cao, may mắn đêm rằm: Nhảy cao 20 giây", ChatFormatting.LIGHT_PURPLE);
                }
            }
            case DRUM -> {
                Fx.sound(sl, pos, SoundEvents.NOTE_BLOCK_BASEDRUM, 3.0f, 0.7f);
                Fx.sound(sl, pos, SoundEvents.NOTE_BLOCK_BASS, 2.5f, 0.5f);
                Fx.particles(sl, ParticleTypes.NOTE, x, pos.getY() + 1.2, z, 3, 0.4, 0.0);
                Zones.shake(sl, pos);
                NpcActs.drum(sl, pos);
            }
        }
        return InteractionResult.SUCCESS_SERVER;
    }
}
