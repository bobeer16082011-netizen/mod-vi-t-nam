package vn.vietnam4;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;

/**
 * Món ăn nấu chín. Cầm trên tay chuột phải vào không khí để ăn như thường; chuột phải vào mặt trên
 * bàn (ban_go, ban_tre, ban_tra) hay mâm cơm để đặt món xuống, hoặc Shift + chuột phải vào mặt trên
 * của bất kỳ khối nào. Món đặt xuống ăn được từng phần (FoodDatBlock).
 */
public class DishItem extends Item {
    private final String dishId;

    public DishItem(Item.Properties props, String dishId) {
        super(props);
        this.dishId = dishId;
    }

    /** Độ hạ thấp món theo loại bàn (0, 1, 2); -1 nếu không phải bàn. */
    private static int tableDrop(BlockState s) {
        Block b = s.getBlock();
        if (b == DecorBlocks.BLOCKS.get("ban_go") || b == DecorBlocks.BLOCKS.get("ban_tre")) {
            return 0;
        }
        if (b == DecorBlocks.BLOCKS.get("ban_tra")) {
            return 1;
        }
        if (b == DecorBlocks.BLOCKS.get("mam_com")) {
            return 2;
        }
        return -1;
    }

    @Override
    public InteractionResult useOn(UseOnContext ctx) {
        if (ctx.getClickedFace() != Direction.UP) {
            return InteractionResult.PASS;
        }
        Level level = ctx.getLevel();
        BlockPos below = ctx.getClickedPos();
        int drop = tableDrop(level.getBlockState(below));
        if (drop < 0) {
            if (!ctx.isSecondaryUseActive()) {
                return InteractionResult.PASS;
            }
            drop = 0;
        }
        BlockPos target = below.above();
        if (!level.getBlockState(target).isAir()) {
            return InteractionResult.PASS;
        }
        Block block = DecorBlocks.BLOCKS.get(dishId + "_dat");
        if (block == null) {
            return InteractionResult.PASS;
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        BlockState st = block.defaultBlockState()
                .setValue(DecorBlock.FACING, ctx.getHorizontalDirection().getOpposite())
                .setValue(FoodDatBlock.DROP, drop);
        sl.setBlock(target, st, 3);
        Fx.sound(sl, target, SoundEvents.WOOD_PLACE, 0.8f, 1.2f);
        Player player = ctx.getPlayer();
        if (player != null) {
            ctx.getItemInHand().consume(1, player);
            Fx.bar(player, "Đã bày món lên · chuột phải để ăn từng phần", ChatFormatting.YELLOW);
        }
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    public ItemStack finishUsingItem(ItemStack stack, Level level, LivingEntity entity) {
        if (entity instanceof ServerPlayer sp) {
            Banquet.record(sp, dishId);
        }
        ItemStack rest = super.finishUsingItem(stack, level, entity);
        Candy.extra(entity, dishId);
        return rest;
    }
}
