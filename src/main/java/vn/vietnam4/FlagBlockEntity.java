package vn.vietnam4;

import net.minecraft.core.BlockPos;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;

/** Không lưu dữ liệu gì: chỉ để phía máy người chơi vẽ lá cờ đang bay. */
public class FlagBlockEntity extends BlockEntity {
    public FlagBlockEntity(BlockPos pos, BlockState state) {
        super(FlagBlock.TYPE, pos, state);
    }
}
