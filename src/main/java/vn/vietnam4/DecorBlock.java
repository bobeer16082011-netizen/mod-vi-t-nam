package vn.vietnam4;

import java.util.EnumMap;
import java.util.Map;

import net.minecraft.commands.CommandSourceStack;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Khối trang trí quay được 4 hướng; mặt trước (bắc, y=0) hướng về phía người đặt. */
public class DecorBlock extends HorizontalDirectionalBlock {
    private final Map<Direction, VoxelShape> shapes;
    /** Mã món; datapack dùng nó để lo chức năng (ngồi, nấu ăn, đặt đồ lên bàn...). */
    private final String bridgeId;
    /** true: khối trong suốt, datapack vẫn vẽ hình bằng item_display (đồ có hình động). */
    private final boolean display;

    public DecorBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, String bridgeId, boolean display) {
        super(props);
        this.bridgeId = bridgeId;
        this.display = display;
        this.shapes = new EnumMap<>(shapes);
        this.registerDefaultState(this.stateDefinition.any().setValue(FACING, Direction.NORTH));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(FACING);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return this.defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return shapes.get(state.getValue(FACING));
    }

    private static int yaw(Direction d) {
        return switch (d) {
            case EAST -> 90;
            case SOUTH -> 180;
            case WEST -> 270;
            default -> 0;
        };
    }

    @Override
    protected void onPlace(BlockState state, Level level, BlockPos pos, BlockState oldState, boolean movedByPiston) {
        super.onPlace(state, level, pos, oldState, movedByPiston);
        if (bridgeId != null && level instanceof ServerLevel sl && !oldState.is(this)) {
            run(sl, pos, "function vn4:jb/" + (display ? "placed_d" : "placed") + " {id:\"" + bridgeId + "\",yaw:\"" + yaw(state.getValue(FACING)) + "\"}");
        }
    }

    @Override
    protected void affectNeighborsAfterRemoval(BlockState state, ServerLevel level, BlockPos pos, boolean movedByPiston) {
        super.affectNeighborsAfterRemoval(state, level, pos, movedByPiston);
        // đổi trạng thái (vd. võng hiện/ẩn cột) không phải là bị phá: khối vẫn còn thì giữ thực thể
        if (bridgeId != null && !level.getBlockState(pos).is(this)) {
            run(level, pos, "function vn4:jb/removed");
        }
    }

    /** Chạy một lệnh của datapack tại vị trí khối. */
    private static void run(ServerLevel level, BlockPos pos, String command) {
        MinecraftServer server = level.getServer();
        CommandSourceStack src = server.createCommandSourceStack()
                .withLevel(level)
                .withPosition(Vec3.atLowerCornerOf(pos))
                .withSuppressedOutput();
        server.getCommands().performPrefixedCommand(src, command);
    }
}
