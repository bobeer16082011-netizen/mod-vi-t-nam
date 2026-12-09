package vn.vietnam4;

import net.minecraft.server.MinecraftServer;

/**
 * Lịch riêng của mod: mỗi mùa 30 ngày game, một năm 4 mùa (120 ngày), tính từ đồng hồ thế giới.
 * (Đây là bản Java của cal_own trong datapack cũ.)
 */
final class Cal {
    static final String[] SEASONS = {"Xuân", "Hạ", "Thu", "Đông"};

    private Cal() {}

    static long ticks(MinecraftServer server) {
        return server.overworld().getOverworldClockTime();
    }

    /** Số ngày game đã trôi qua kể từ đầu (0, 1, 2...). */
    static long day(MinecraftServer server) {
        return Math.floorDiv(ticks(server), 24000L);
    }

    /** Giờ trong ngày game, 0..23999 (0 = 6 giờ sáng). */
    static int timeOfDay(MinecraftServer server) {
        return (int) Math.floorMod(ticks(server), 24000L);
    }

    /** Mùa hiện tại: 0 xuân, 1 hạ, 2 thu, 3 đông. */
    static int season(MinecraftServer server) {
        return (int) Math.floorMod(Math.floorDiv(day(server), 30L), 4L);
    }

    /** Ngày trong mùa, 1..30. */
    static int dayOfSeason(MinecraftServer server) {
        return (int) Math.floorMod(day(server), 30L) + 1;
    }

    /** Năm thứ mấy, bắt đầu từ 1. */
    static long year(MinecraftServer server) {
        return Math.floorDiv(day(server), 120L) + 1;
    }
}
