package vn.vietnam4;

import java.util.Map;

import net.fabricmc.fabric.api.object.builder.v1.block.entity.FabricBlockEntityTypeBuilder;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Cờ đỏ sao vàng cắm đế. BAY = lá cờ do máy người chơi vẽ và bay theo gió; false = lá cờ đứng yên trong mô hình
 * (cờ đặt từ bản cũ, sẽ tự chuyển sang bay sau một lúc).
 */
public class FlagBlock extends DecorBlock implements EntityBlock {
    public static final BooleanProperty BAY = BooleanProperty.create("bay");
    public static BlockEntityType<FlagBlockEntity> TYPE;

    public FlagBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props.randomTicks(), shapes);
        this.registerDefaultState(this.defaultBlockState().setValue(BAY, false));
    }

    static void register(Block flag) {
        TYPE = Registry.register(BuiltInRegistries.BLOCK_ENTITY_TYPE, VietNam.id("co_dat"),
                FabricBlockEntityTypeBuilder.<FlagBlockEntity>create(FlagBlockEntity::new, flag).build());
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(BAY);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return super.getStateForPlacement(ctx).setValue(BAY, true);
    }

    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new FlagBlockEntity(pos, state);
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return !state.getValue(BAY);
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (!state.getValue(BAY)) {
            level.setBlock(pos, state.setValue(BAY, true), 3);
        }
    }
}
