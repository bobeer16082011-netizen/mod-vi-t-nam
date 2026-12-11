package vn.vietnam4;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

import net.minecraft.ChatFormatting;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.inventory.AbstractContainerMenu;
import net.minecraft.world.inventory.CraftingMenu;
import net.minecraft.world.inventory.InventoryMenu;
import net.minecraft.world.inventory.Slot;
import net.minecraft.world.item.ItemStack;

/**
 * Khóa công thức Việt Nam vào Bàn chế tạo Việt Nam: ở bàn chế tạo thường hoặc lưới 2x2 trong túi đồ, nếu kết quả là
 * vật phẩm của mod thì ô kết quả bị xóa, trừ khi người chơi cầm Sách Công Thức ở tay trái.
 * Kiểm tra mỗi tick ở cuối tick máy chủ (không cần mixin).
 */
final class CraftLock {
    static final String BOOK = "sach_ct";
    private static final Map<UUID, Integer> LAST_MSG = new HashMap<>();

    private CraftLock() {}

    static void tick(MinecraftServer server) {
        int now = server.getTickCount();
        for (ServerPlayer p : server.getPlayerList().getPlayers()) {
            check(p, now);
        }
    }

    /** Người chơi đang cầm Sách Công Thức ở tay trái (tay phụ). */
    static boolean hasBook(Player p) {
        return BOOK.equals(ViItems.idOf(p.getOffhandItem()));
    }

    static boolean isModItem(ItemStack s) {
        if (s.isEmpty()) {
            return false;
        }
        Identifier k = BuiltInRegistries.ITEM.getKey(s.getItem());
        return k != null && VietNam.NS.equals(k.getNamespace());
    }

    /** Trả true nếu vừa xóa một kết quả bị khóa. */
    static boolean check(ServerPlayer p, int now) {
        AbstractContainerMenu m = p.containerMenu;
        if (m instanceof TableBlock.VnMenu) {
            return false;
        }
        if (!(m instanceof CraftingMenu) && !(m instanceof InventoryMenu)) {
            return false;
        }
        Slot result = m.getSlot(0);
        if (!isModItem(result.getItem()) || hasBook(p)) {
            return false;
        }
        result.set(ItemStack.EMPTY);
        Integer last = LAST_MSG.get(p.getUUID());
        if (last == null || now - last >= 40) {
            LAST_MSG.put(p.getUUID(), now);
            Fx.bar(p, "Công thức Việt Nam cần Bàn chế tạo Việt Nam, hoặc cầm Sách Công Thức ở tay trái",
                    ChatFormatting.GOLD);
        }
        return true;
    }
}
