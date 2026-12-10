package vn.vietnam4;

import net.minecraft.ChatFormatting;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Holder;
import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.network.chat.Component;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

/** Tiện ích nhỏ: tin nhắn, âm thanh, hạt, chạy lệnh. */
final class Fx {
    private Fx() {}

    /** Dòng chữ trên thanh hành động (phía trên thanh công cụ). */
    static void bar(Player p, String text, ChatFormatting color) {
        if (p instanceof ServerPlayer sp) {
            sp.sendOverlayMessage(Component.literal(text).withStyle(color));
        }
    }

    /** Tin trong khung chat, có tiền tố [Việt Nam]. */
    static void say(Player p, String text, ChatFormatting color) {
        if (p instanceof ServerPlayer sp) {
            Component prefix = Component.literal("[Việt Nam] ").withStyle(ChatFormatting.RED, ChatFormatting.BOLD);
            Component body = Component.literal(text).withStyle(color);
            sp.sendSystemMessage(Component.empty().append(prefix).append(body));
        }
    }

    static void sound(Level level, BlockPos pos, SoundEvent s, float volume, float pitch) {
        level.playSound(null, pos, s, SoundSource.BLOCKS, volume, pitch);
    }

    static void sound(Level level, BlockPos pos, Holder<SoundEvent> s, float volume, float pitch) {
        level.playSound(null, pos, s.value(), SoundSource.BLOCKS, volume, pitch);
    }

    static void particles(ServerLevel level, ParticleOptions type, double x, double y, double z, int n, double spread, double speed) {
        level.sendParticles(type, x, y, z, n, spread, spread, spread, speed);
    }

    /** Chạy một lệnh với người chơi là @s. */
    static void runAs(ServerLevel level, ServerPlayer p, String command) {
        MinecraftServer server = level.getServer();
        CommandSourceStack src = server.createCommandSourceStack()
                .withLevel(level)
                .withEntity(p)
                .withPosition(new Vec3(p.getX(), p.getY(), p.getZ()))
                .withSuppressedOutput();
        server.getCommands().performPrefixedCommand(src, command);
    }

    /** Chạy một lệnh với quyền máy chủ (không có người chơi). */
    static void runServer(MinecraftServer server, String command) {
        try {
            server.getCommands().getDispatcher().execute(command, server.createCommandSourceStack().withSuppressedOutput());
        } catch (com.mojang.brigadier.exceptions.CommandSyntaxException e) {
            VietNam.LOGGER.error("Lenh noi bo loi: {} -> {}", command, e.getMessage());
        }
    }
}
