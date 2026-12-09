package vn.vietnam4;

import net.minecraft.ChatFormatting;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;

/** Bao lì xì: chuột phải để mở, nhận thưởng ngẫu nhiên. */
final class LiXiItem extends Item {
    LiXiItem(Item.Properties props) {
        super(props);
    }

    @Override
    public InteractionResult use(Level level, Player player, InteractionHand hand) {
        if (level instanceof ServerLevel sl && player instanceof ServerPlayer sp) {
            if (!player.hasInfiniteMaterials()) {
                player.getItemInHand(hand).shrink(1);
            }
            open(sl, sp);
        }
        return InteractionResult.SUCCESS;
    }

    /** Thưởng của một bao lì xì (dùng cả cho quà lễ). */
    static void open(ServerLevel level, ServerPlayer p) {
        int r = level.getRandom().nextInt(100) + 1;
        if (r <= 45) {
            give(p, new ItemStack(Items.EMERALD, 2));
        } else if (r <= 70) {
            give(p, new ItemStack(Items.GOLD_INGOT, 2));
        } else if (r <= 88) {
            give(p, new ItemStack(Items.DIAMOND, 1));
        } else if (r <= 98) {
            give(p, new ItemStack(Items.GOLDEN_APPLE, 1));
        } else {
            give(p, new ItemStack(Items.ENCHANTED_GOLDEN_APPLE, 1));
        }
        give(p, new ItemStack(Items.EXPERIENCE_BOTTLE, 2));
        Fx.say(p, "Chúc mừng năm mới! Phát tài phát lộc!", ChatFormatting.YELLOW);
        level.playSound(null, p.blockPosition(), SoundEvents.PLAYER_LEVELUP, SoundSource.PLAYERS, 1.0f, 1.3f);
        Fx.particles(level, ParticleTypes.TOTEM_OF_UNDYING, p.getX(), p.getY() + 1.0, p.getZ(), 20, 0.4, 0.3);
    }

    /** Cho đồ vào túi, đầy thì thả xuống chân. */
    static void give(ServerPlayer p, ItemStack s) {
        if (s.isEmpty()) {
            return;
        }
        if (!p.getInventory().add(s) && !s.isEmpty()) {
            p.level().addFreshEntity(new ItemEntity(p.level(), p.getX(), p.getY(), p.getZ(), s));
        }
    }
}
