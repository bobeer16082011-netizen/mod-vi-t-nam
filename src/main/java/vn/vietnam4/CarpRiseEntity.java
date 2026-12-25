package vn.vietnam4;

import java.util.List;

import it.unimi.dsi.fastutil.ints.IntList;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.projectile.FireworkRocketEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.component.FireworkExplosion;
import net.minecraft.world.item.component.Fireworks;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.storage.ValueInput;
import net.minecraft.world.level.storage.ValueOutput;
import net.minecraft.world.phys.Vec3;

/**
 * Cá chép vàng chở ông Táo: bay lên từ chậu rồi lượn xoắn ốc 40 khối và tan thành pháo sáng.
 * Đường bay là hàm của số tick nên máy khách tự tính, chuyển động mượt.
 */
public class CarpRiseEntity extends Entity {
    private static final int RISE = 40;
    private static final int DURATION = 220;
    private static final EntityDataAccessor<BlockPos> ORIGIN =
            SynchedEntityData.defineId(CarpRiseEntity.class, EntityDataSerializers.BLOCK_POS);

    public CarpRiseEntity(EntityType<? extends CarpRiseEntity> type, Level level) {
        super(type, level);
        this.noPhysics = true;
        this.setNoGravity(true);
    }

    void begin(BlockPos from) {
        this.entityData.set(ORIGIN, from);
        this.snapTo(from.getX() + 0.5, from.getY() + 0.2, from.getZ() + 0.5);
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder builder) {
        builder.define(ORIGIN, BlockPos.ZERO);
    }

    private Vec3 path(BlockPos o, int t) {
        double x = o.getX() + 0.5;
        double z = o.getZ() + 0.5;
        if (t <= RISE) {
            double k = t / (double) RISE;
            return new Vec3(x, o.getY() + 0.2 + 1.8 * k * k * (3.0 - 2.0 * k), z);
        }
        double n = t - RISE;
        double r = Math.min(3.0, n / 30.0);
        double a = n * 0.11;
        double h = 2.0 + 38.0 * Math.pow(n / (double) (DURATION - RISE), 1.5);
        return new Vec3(x + r * Math.sin(a), o.getY() + h, z + r * Math.cos(a));
    }

    @Override
    public void tick() {
        super.tick();
        BlockPos o = this.entityData.get(ORIGIN);
        if (o.equals(BlockPos.ZERO)) {
            return;
        }
        Vec3 now = path(o, this.tickCount);
        Vec3 next = path(o, this.tickCount + 2);
        this.setPos(now.x, now.y, now.z);
        double dx = next.x - now.x;
        double dy = next.y - now.y;
        double dz = next.z - now.z;
        double flat = Math.sqrt(dx * dx + dz * dz);
        if (flat > 0.02) {
            this.setYRot((float) Math.toDegrees(Math.atan2(-dx, dz)));
        }
        this.setXRot((float) -Math.min(50.0, Math.toDegrees(Math.atan2(dy, Math.max(flat, 0.05)))) * (this.tickCount > RISE ? 1.0f : 0.3f));
        if (level() instanceof ServerLevel sl) {
            effects(sl, o, now);
        }
    }

    private void effects(ServerLevel level, BlockPos o, Vec3 at) {
        if (this.tickCount % 2 == 0) {
            Fx.particles(level, ParticleTypes.END_ROD, at.x, at.y + 0.6, at.z, 2, 0.3, 0.01);
            Fx.particles(level, ParticleTypes.WAX_ON, at.x, at.y + 0.9, at.z, 4, 0.8, 0.02);
        }
        if (this.tickCount == RISE) {
            Fx.sound(level, this.blockPosition(), SoundEvents.FIREWORK_ROCKET_LAUNCH, 3.0f, 0.8f);
            Fx.particles(level, ParticleTypes.HAPPY_VILLAGER, at.x, at.y + 0.5, at.z, 24, 1.2, 0.0);
        }
        if (this.tickCount < DURATION) {
            return;
        }
        Fx.particles(level, ParticleTypes.FIREWORK, at.x, at.y + 1.0, at.z, 120, 0.4, 0.3);
        Fx.particles(level, ParticleTypes.END_ROD, at.x, at.y + 1.0, at.z, 60, 0.3, 0.25);
        Fx.sound(level, this.blockPosition(), SoundEvents.FIREWORK_ROCKET_LARGE_BLAST, 6.0f, 1.0f);
        Fx.sound(level, this.blockPosition(), SoundEvents.FIREWORK_ROCKET_TWINKLE, 6.0f, 1.0f);
        ItemStack rocket = new ItemStack(Items.FIREWORK_ROCKET);
        rocket.set(DataComponents.FIREWORKS, new Fireworks(0, List.of(new FireworkExplosion(
                FireworkExplosion.Shape.LARGE_BALL, IntList.of(16766720, 16711680), IntList.of(16777164), true, true))));
        level.addFreshEntity(new FireworkRocketEntity(level, at.x, at.y + 1.0, at.z, rocket));
        for (ServerPlayer p : level.players()) {
            double px = p.getX() - (o.getX() + 0.5);
            double pz = p.getZ() - (o.getZ() + 0.5);
            if (px * px + pz * pz <= 48 * 48) {
                p.addEffect(new MobEffectInstance(MobEffects.LUCK, 6000, 1));
                p.addEffect(new MobEffectInstance(MobEffects.FIRE_RESISTANCE, 6000, 0));
                Fx.say(p, "Táo Quân Phù Hộ: May mắn II và Kháng lửa trong 5 phút!", ChatFormatting.GOLD);
            }
        }
        this.discard();
    }

    @Override
    public boolean hurtServer(ServerLevel level, DamageSource source, float amount) {
        return false;
    }

    @Override
    protected void readAdditionalSaveData(ValueInput input) {}

    @Override
    protected void addAdditionalSaveData(ValueOutput output) {}
}
