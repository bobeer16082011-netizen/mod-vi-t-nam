package vn.vietnam4;

import java.util.HashMap;
import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Món ăn đặt trên bàn (xxx_dat). Chuột phải ăn một phần: BITES 0 (đầy) -> 1 -> 2 -> 3 (còn đĩa trống);
 * chuột phải đĩa trống để dọn. DROP hạ thấp món cho vừa mặt bàn thấp (bàn trà, mâm cơm).
 */
public class FoodDatBlock extends DecorBlock {
    public static final IntegerProperty BITES = IntegerProperty.create("bites", 0, 3);
    public static final IntegerProperty DROP = IntegerProperty.create("drop", 0, 2);
    static final double[] DROP_PX = {0.0, 5.3, 10.5};

    private static final Map<String, ItemData.Def> DEFS = new HashMap<>();

    private final String dishId;

    public FoodDatBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, String blockId) {
        super(props, shapes);
        this.dishId = blockId.substring(0, blockId.length() - 4);
        this.registerDefaultState(this.defaultBlockState().setValue(BITES, 0).setValue(DROP, 0));
    }

    /** Khối xxx_dat là món ăn (không tính nồi đất noi_dat và cờ co_dat). */
    static boolean isDish(String decorId) {
        return decorId.endsWith("_dat") && !decorId.equals("noi_dat") && !decorId.equals("co_dat");
    }

    private static ItemData.Def def(String id) {
        if (DEFS.isEmpty()) {
            for (ItemData.Def d : ItemData.LIST) {
                DEFS.put(d.id(), d);
            }
        }
        return DEFS.get(id);
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(BITES, DROP);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        VoxelShape s = super.getShape(state, level, pos, ctx);
        int d = state.getValue(DROP);
        return d == 0 ? s : s.move(0.0, -DROP_PX[d] / 16.0, 0.0);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
            return InteractionResult.SUCCESS;
        }
        int bites = state.getValue(BITES);
        if (bites >= 3) {
            sl.removeBlock(pos, false);
            Fx.sound(sl, pos, SoundEvents.WOOD_PLACE, 0.6f, 1.0f);
            Fx.bar(sp, "Bạn đã dọn đĩa trống", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        ItemData.Def d = def(dishId);
        int nutrition = d != null && d.nutrition() >= 0 ? d.nutrition() : 8;
        int part = Math.max(2, (nutrition + 2) / 3);
        sp.addEffect(new MobEffectInstance(MobEffects.SATURATION, part, 0, false, false));
        if (d != null && !d.effects().isEmpty()) {
            ViItems.applyEffects(sp, d.effects());
        }
        Candy.extra(sp, dishId);
        boolean drink = d != null && d.anim().equals("drink");
        Fx.sound(sl, pos, drink ? SoundEvents.GENERIC_DRINK : SoundEvents.GENERIC_EAT, 0.9f, 1.0f);
        Fx.particles(sl, ParticleTypes.HAPPY_VILLAGER, pos.getX() + 0.5, pos.getY() + 0.6, pos.getZ() + 0.5, 3, 0.2, 0.0);
        sl.setBlock(pos, state.setValue(BITES, bites + 1), 3);
        Fx.bar(sp, bites + 1 >= 3 ? "Bạn ăn hết món · chuột phải để dọn đĩa" : "Bạn ăn một phần (" + (bites + 1) + "/3)",
                ChatFormatting.YELLOW);
        Banquet.record(sp, dishId);
        return InteractionResult.SUCCESS_SERVER;
    }
}
