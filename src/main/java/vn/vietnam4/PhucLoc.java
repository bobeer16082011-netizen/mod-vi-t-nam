package vn.vietnam4;

import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;

/** Điểm Phúc Lộc của người chơi, lưu bằng bảng điểm vn4_phucloc (xem bằng /scoreboard players get). */
final class PhucLoc {
    static final String OBJ = "vn4_phucloc";

    private PhucLoc() {}

    static void add(ServerLevel level, ServerPlayer p, int n) {
        MinecraftServer server = level.getServer();
        if (server.getScoreboard().getObjective(OBJ) == null) {
            Fx.runServer(server, "scoreboard objectives add " + OBJ + " dummy \"Phúc Lộc\"");
        }
        Fx.runAs(level, p, "scoreboard players add @s " + OBJ + " " + n);
    }
}
