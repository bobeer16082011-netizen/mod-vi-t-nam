package vn.vietnam4;

import java.util.List;
import java.util.Locale;
import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.tags.TagKey;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Rổ tre: cầm rau quả bấm để bỏ vào (hiện 3D trong rổ, tối đa 12), tay không bấm để lấy ra. */
public class BasketBlock extends DecorBlock {
    static final TagKey<Item> PRODUCE = TagKey.create(Registries.ITEM, VietNam.id("ro_tre_produce"));
    private static final String TAG = "vn_ro";
    /** Chỗ nằm của từng quả (px trong ô): đáy 7, giữa 4, đỉnh 1. */
    private static final double[][] SPOTS = {
        {8, 3.2, 8}, {5, 3.2, 8}, {11, 3.2, 8}, {6.5, 3.2, 5}, {9.5, 3.2, 5}, {6.5, 3.2, 11}, {9.5, 3.2, 11},
        {6.5, 4.8, 7}, {9.5, 4.8, 7}, {6.5, 4.8, 9.5}, {9.5, 4.8, 9.5}, {8, 6.4, 8}};

    public BasketBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
    }

    private static List<Entity> contents(Level level, BlockPos pos) {
        return level.getEntities((Entity) null, new AABB(pos), e -> e.entityTags().contains(TAG));
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        if (stack.isEmpty() || !stack.is(PRODUCE)) {
            return super.useItemOn(stack, state, level, pos, player, hand, hit);
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        List<Entity> in = contents(sl, pos);
        int spot = 0;
        while (spot < SPOTS.length) {
            String t = TAG + "_" + spot;
            if (in.stream().noneMatch(e -> e.entityTags().contains(t))) {
                break;
            }
            spot++;
        }
        if (spot == SPOTS.length) {
            Fx.bar(player, "Rổ đầy rồi", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        double[] p = SPOTS[spot];
        Fx.runServer(sl.getServer(), String.format(Locale.ROOT,
                "execute in %s run summon minecraft:item_display %.4f %.4f %.4f {Tags:[\"%s\",\"%s_%d\"],"
                        + "Rotation:[%df,0f],transformation:{left_rotation:[0.5373f,0f,0f,0.8434f],"
                        + "right_rotation:[0f,0f,0f,1f],scale:[0.42f,0.42f,0.42f],translation:[0f,0f,0f]},"
                        + "item:{id:\"%s\",count:1}}",
                sl.dimension().identifier(), pos.getX() + p[0] / 16, pos.getY() + p[1] / 16, pos.getZ() + p[2] / 16,
                TAG, TAG, spot, spot * 77 % 360, BuiltInRegistries.ITEM.getKey(stack.getItem())));
        if (!player.isCreative()) {
            stack.shrink(1);
        }
        Fx.sound(sl, pos, SoundEvents.ITEM_FRAME_ADD_ITEM, 1.0f, 1.0f);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!player.getMainHandItem().isEmpty()) {
            return InteractionResult.PASS;
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        Entity top = null;
        int best = -1;
        for (Entity e : contents(sl, pos)) {
            for (int i = best + 1; i < SPOTS.length; i++) {
                if (e.entityTags().contains(TAG + "_" + i)) {
                    top = e;
                    best = i;
                }
            }
        }
        if (top == null) {
            return InteractionResult.PASS;
        }
        player.setItemInHand(InteractionHand.MAIN_HAND, top.getSlot(0).get().copy());
        top.discard();
        Fx.sound(sl, pos, SoundEvents.ITEM_FRAME_REMOVE_ITEM, 1.0f, 1.0f);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected void affectNeighborsAfterRemoval(BlockState state, ServerLevel level, BlockPos pos, boolean movedByPiston) {
        super.affectNeighborsAfterRemoval(state, level, pos, movedByPiston);
        if (!level.getBlockState(pos).is(this)) {
            for (Entity e : contents(level, pos)) {
                popResource(level, pos, e.getSlot(0).get().copy());
                e.discard();
            }
        }
    }
}
