package vn.vietnam4;

import java.util.Map;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.SimpleMenuProvider;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.inventory.ContainerLevelAccess;
import net.minecraft.world.inventory.CraftingMenu;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Bàn chế tạo Việt Nam: chuột phải mở bảng chế tạo 3x3 (mọi công thức Việt Nam đều ở đây). */
public class TableBlock extends DecorBlock {
    public TableBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel)) {
            return InteractionResult.SUCCESS;
        }
        player.openMenu(provider(level, pos));
        return InteractionResult.SUCCESS_SERVER;
    }

    /** Bảng chế tạo gắn với khối này: còn mở khi khối còn đó và người chơi trong tầm 8 ô. */
    static SimpleMenuProvider provider(Level level, BlockPos pos) {
        return new SimpleMenuProvider((id, inv, p) -> new CraftingMenu(id, inv, ContainerLevelAccess.create(level, pos)) {
            @Override
            public boolean stillValid(Player pl) {
                return level.getBlockState(pos).getBlock() instanceof TableBlock
                        && pl.distanceToSqr(pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5) <= 64.0;
            }
        }, Component.translatable("block.vn4.ban_che_tao"));
    }
}
