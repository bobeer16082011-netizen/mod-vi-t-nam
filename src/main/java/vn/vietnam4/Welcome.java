package vn.vietnam4;

import net.minecraft.ChatFormatting;
import net.minecraft.server.level.ServerPlayer;

/** Lần đầu vào thế giới: tặng Bàn chế tạo Việt Nam và chào mừng. */
final class Welcome {
    private Welcome() {}

    static void greet(ServerPlayer p) {
        p.addTag("vn_welcome4");
        LiXiItem.give(p, ViItems.stack("ban_che_tao", 1));
        Fx.say(p, "Chào mừng! Bạn nhận được Bàn chế tạo Việt Nam: chuột phải xuống đất để đặt, rồi chuột phải vào bàn để "
                + "chế tạo (công thức Việt Nam chỉ chế được ở bàn này, hoặc khi cầm Sách Công Thức ở tay trái). Gõ /viet để xem hướng dẫn nhanh.",
                ChatFormatting.WHITE);
    }
}
