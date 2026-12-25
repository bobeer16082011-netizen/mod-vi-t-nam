package vn.vietnam4;

import java.util.EnumMap;
import java.util.List;
import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Khối trang trí thật của Java: không có thực thể nào đi kèm, quay được 4 hướng
 * (mặt trước, y=0, hướng về phía người đặt). Các khối có chức năng kế thừa lớp này.
 */
public class DecorBlock extends HorizontalDirectionalBlock {
    final Map<Direction, VoxelShape> shapes;

    public DecorBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props);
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

    /** Cầm món ăn, hoặc cầm khối bấm vào mặt bàn: bỏ qua thao tác của bàn để đặt đồ lên bàn. */
    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        if (stack.getItem() instanceof DishItem || (stack.getItem() instanceof BlockItem || stack.getItem() instanceof CarpItem)
                && hit.getDirection() == Direction.UP && FoodDatBlock.dropFor(state) >= 0) {
            return InteractionResult.PASS;
        }
        return InteractionResult.TRY_WITH_EMPTY_HAND;
    }

    /** Các chỗ ngồi của khối (rỗng nếu không phải chỗ ngồi). */
    List<Vec3> seatSpots(BlockPos pos, BlockState state) {
        return List.of();
    }

    @Override
    protected void affectNeighborsAfterRemoval(BlockState state, ServerLevel level, BlockPos pos, boolean movedByPiston) {
        super.affectNeighborsAfterRemoval(state, level, pos, movedByPiston);
        // đổi trạng thái (vd. võng ẩn/hiện cột) không phải là bị phá: khối còn thì chỗ ngồi còn
        if (!level.getBlockState(pos).is(this)) {
            for (Vec3 spot : seatSpots(pos, state)) {
                Seats.discardAt(level, spot);
            }
        }
    }

    /** Giống thứ tự của trò chơi: thử dùng vật trên tay, không được thì dùng tay không. Dùng cho thử nghiệm. */
    final InteractionResult interact(BlockState state, Level level, BlockPos pos, Player player,
                                     InteractionHand hand, ItemStack stack, BlockHitResult hit) {
        InteractionResult r = useItemOn(stack, state, level, pos, player, hand, hit);
        if (r == InteractionResult.TRY_WITH_EMPTY_HAND) {
            r = useWithoutItem(state, level, pos, player, hit);
        }
        return r;
    }
}
