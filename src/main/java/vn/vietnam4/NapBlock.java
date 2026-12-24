package vn.vietnam4;

import java.util.List;
import java.util.Map;

import net.fabricmc.fabric.api.entity.event.v1.EntitySleepEvents;
import net.fabricmc.fabric.api.util.EventResult;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Chõng tre, phản gỗ dài 2 ô: ban đêm chuột phải là nằm ngủ như giường. Ban ngày (và bản 1 ô cũ):
 * có gối đệm (goi_dem) ở cạnh hoặc phía trên thì ngủ trưa, không có gối thì ngồi như ghế dài.
 */
public class NapBlock extends TwoPartBlock {
    private static final Direction[] SIDES = {Direction.NORTH, Direction.EAST, Direction.SOUTH, Direction.WEST};
    private final double lieHeight;

    public NapBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes,
                    Map<Direction, VoxelShape> foot, Map<Direction, VoxelShape> head, double height) {
        super(props, shapes, foot, head, false);
        this.lieHeight = height;
    }

    /** Cho phép ngủ thật trên chõng/phản 2 ô (đầu quay về phía HEAD). */
    static void registerSleepEvents() {
        EntitySleepEvents.ALLOW_BED.register((entity, pos, state, vanillaResult) ->
                state.getBlock() instanceof NapBlock && state.getValue(PART) != Part.SINGLE
                        ? EventResult.ALLOW : EventResult.PASS);
        EntitySleepEvents.MODIFY_SLEEPING_DIRECTION.register((entity, pos, direction) -> {
            BlockState s = entity.level().getBlockState(pos);
            return s.getBlock() instanceof NapBlock ? s.getValue(FACING).getOpposite() : direction;
        });
        EntitySleepEvents.SET_BED_OCCUPATION_STATE.register((entity, pos, state, occupied) ->
                state.getBlock() instanceof NapBlock);
    }

    static boolean hasPillow(Level level, BlockPos pos) {
        Block pillow = DecorBlocks.BLOCKS.get("goi_dem");
        if (pillow == null) {
            return false;
        }
        if (level.getBlockState(pos.above()).is(pillow)) {
            return true;
        }
        for (Direction d : SIDES) {
            if (level.getBlockState(pos.relative(d)).is(pillow)) {
                return true;
            }
        }
        return false;
    }

    private Vec3 lieSpot(BlockPos pos) {
        return new Vec3(pos.getX() + 0.5, pos.getY() + lieHeight, pos.getZ() + 0.5);
    }

    @Override
    List<Vec3> seatSpots(BlockPos pos, BlockState state) {
        return BenchBlock.spots(pos, state.getValue(FACING), lieHeight);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        boolean twoLong = state.getValue(PART) != Part.SINGLE;
        boolean night = level instanceof ServerLevel s && s.isDarkOutside();
        boolean pillow = hasPillow(level, pos) || twoLong && hasPillow(level, otherPos(pos, state));
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (twoLong && night && player instanceof ServerPlayer sp) {
            sleep(sl, sp, headPos(pos, state));
            return InteractionResult.SUCCESS_SERVER;
        }
        if (!pillow) {
            BenchBlock.sitNearest(sl, player, seatSpots(pos, state), "Bạn đang ngồi · nhấn Shift để đứng dậy");
        } else if (Seats.ride(sl, player, lieSpot(pos), "Bạn nằm nghỉ trên gối đệm · Shift để dậy")
                && player instanceof ServerPlayer sp) {
            Naps.begin(sp);
        }
        return InteractionResult.SUCCESS_SERVER;
    }

    private static void sleep(ServerLevel level, ServerPlayer sp, BlockPos head) {
        if (sp.isPassenger() || sp.isSleeping()) {
            return;
        }
        if (level.players().stream().anyMatch(p -> p.getSleepingPos().filter(head::equals).isPresent())) {
            Fx.bar(sp, "Chỗ này có người ngủ rồi.", ChatFormatting.GRAY);
            return;
        }
        if (sp.startSleeping(head)) {
            // máy khách không tự dời người vào khối không phải giường của game: gửi vị trí nằm cho người chơi
            sp.teleportTo(sp.getX(), sp.getY(), sp.getZ());
            level.updateSleepingPlayerList();
            Fx.bar(sp, "Chúc ngủ ngon", ChatFormatting.AQUA);
        }
    }

    @Override
    protected void affectNeighborsAfterRemoval(BlockState state, ServerLevel level, BlockPos pos, boolean movedByPiston) {
        super.affectNeighborsAfterRemoval(state, level, pos, movedByPiston);
        if (!level.getBlockState(pos).is(this)) {
            Seats.discardAt(level, lieSpot(pos));
        }
    }
}
