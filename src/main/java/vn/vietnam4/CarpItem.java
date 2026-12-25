package vn.vietnam4;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;

/** Cá chép cầm tay: chuột phải để đặt chậu cá xuống đất, lên bàn hoặc bàn thờ. */
public class CarpItem extends Item {
    public CarpItem(Item.Properties props) {
        super(props);
    }

    @Override
    public InteractionResult useOn(UseOnContext ctx) {
        Level level = ctx.getLevel();
        BlockPlaceContext place = new BlockPlaceContext(ctx);
        BlockPos pos = place.getClickedPos();
        if (!place.canPlace()) {
            return InteractionResult.PASS;
        }
        BlockState st = CaChep.bowlState(level, pos, ctx.getHorizontalDirection().getOpposite());
        if (!st.canSurvive(level, pos)) {
            return InteractionResult.PASS;
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        sl.setBlock(pos, st, 3);
        Fx.sound(sl, pos, SoundEvents.PLAYER_SPLASH, 0.6f, 1.6f);
        Player player = ctx.getPlayer();
        if (player != null) {
            ctx.getItemInHand().consume(1, player);
            Fx.bar(player, "Đã đặt chậu cá chép · chiều tối cá sẽ chở ông Táo về trời", ChatFormatting.GOLD);
        }
        return InteractionResult.SUCCESS_SERVER;
    }
}
