package vn.vietnam4;

import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;

/** Đếm thời gian cá ở trong chậu; chiều tối (11500..13500) thì làm lễ tiễn ông Táo. */
public class CarpBowlBlockEntity extends BlockEntity {
    private static final int DUSK_FROM = 11500;
    private static final int DUSK_TO = 13500;
    /** Cá phải ở trong chậu ít nhất 5 giây để người chơi kịp nhìn. */
    private static final int WAIT = 100;

    private int age;

    public CarpBowlBlockEntity(BlockPos pos, BlockState state) {
        super(CaChep.BOWL_BE, pos, state);
    }

    static void serverTick(ServerLevel level, BlockPos pos, BlockState state, CarpBowlBlockEntity be) {
        if (!state.getValue(CarpBowlBlock.FISH)) {
            be.age = 0;
            return;
        }
        be.age++;
        if (be.age % 10 != 0) {
            return;
        }
        int tod = Cal.timeOfDay(level.getServer());
        if (tod < DUSK_FROM || tod > DUSK_TO || !CaChep.openPlace(level, pos)) {
            return;
        }
        double y = pos.getY() + 0.4 - (state.getValue(CarpBowlBlock.ON_ALTAR) ? 6.5 / 16.0 : CarpBowlBlock.sink(state));
        Fx.particles(level, ParticleTypes.WAX_ON, pos.getX() + 0.5, y, pos.getZ() + 0.5, 5, 0.25, 0.01);
        if (be.age >= WAIT) {
            CaChep.startRitual(level, pos, state);
        }
    }
}
