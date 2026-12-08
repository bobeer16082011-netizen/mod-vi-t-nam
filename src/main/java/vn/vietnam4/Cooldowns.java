package vn.vietnam4;

import java.util.HashMap;
import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;

/** Thời gian chờ giữa hai lần dùng (tính theo tick máy chủ, mất khi tắt máy chủ). */
final class Cooldowns {
    private static final Map<String, Integer> UNTIL = new HashMap<>();

    private Cooldowns() {}

    /** true: dùng được và bắt đầu tính chờ; false: còn chờ (đã báo người chơi). */
    static boolean use(ServerLevel level, ServerPlayer p, String key, int seconds) {
        int now = level.getServer().getTickCount();
        String k = p.getUUID() + "/" + key;
        Integer until = UNTIL.get(k);
        if (until != null && until > now) {
            int left = (until - now + 19) / 20;
            Fx.bar(p, "Bạn vừa dùng rồi, đợi thêm " + left + " giây nữa nhé.", ChatFormatting.GRAY);
            return false;
        }
        UNTIL.put(k, now + seconds * 20);
        return true;
    }
}
