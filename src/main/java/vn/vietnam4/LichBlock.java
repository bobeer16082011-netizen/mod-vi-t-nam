package vn.vietnam4;

import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Lịch treo tường: chuột phải xem hôm nay là ngày mấy và các lễ hội sắp tới. */
public class LichBlock extends DecorBlock {
    public LichBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (player instanceof ServerPlayer sp) {
            Fx.sound(sl, pos, SoundEvents.BOOK_PAGE_TURN, 1.0f, 1.0f);
            Fest.info(sl.getServer(), sp);
        }
        return InteractionResult.SUCCESS_SERVER;
    }
}
