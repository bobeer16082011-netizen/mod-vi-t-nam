package vn.vietnam4;

import java.util.ArrayList;
import java.util.List;

import net.minecraft.ChatFormatting;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntitySpawnReason;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/**
 * Chỗ ngồi. Khối không có thực thể; chỉ khi có người ngồi mới sinh ra một "ghế" vô hình
 * (item_display, không phải sinh vật sống nên không hiện thanh máu) và xoá ngay khi người đó đứng dậy.
 */
final class Seats {
    static final String TAG = "vn_seat";

    private Seats() {}

    /** Người này đang ngồi trên một chỗ ngồi của mod (ghế, ghế đẩu, chõng, võng...). */
    static boolean isSeated(Entity rider) {
        Entity v = rider.getVehicle();
        return v != null && v.entityTags().contains(TAG);
    }

    static boolean occupied(ServerLevel level, Vec3 at) {
        AABB box = new AABB(at.x - 0.3, at.y - 0.3, at.z - 0.3, at.x + 0.3, at.y + 0.3, at.z + 0.3);
        return !level.getEntities((Entity) null, box, e -> e.entityTags().contains(TAG)).isEmpty();
    }

    /** Cho một thực thể ngồi vào chỗ này. Trả về ghế, hoặc null nếu không ngồi được. */
    static Entity sit(ServerLevel level, Entity rider, Vec3 at) {
        if (rider.isPassenger()) {
            return null;
        }
        EntityType<?> type = BuiltInRegistries.ENTITY_TYPE.getValue(Identifier.withDefaultNamespace("item_display"));
        Entity seat = type.create(level, EntitySpawnReason.TRIGGERED);
        if (seat == null) {
            return null;
        }
        seat.snapTo(at.x, at.y, at.z, 0.0f, 0.0f);
        seat.setNoGravity(true);
        seat.setSilent(true);
        seat.addTag(TAG);
        level.addFreshEntity(seat);
        if (!rider.startRiding(seat)) {
            seat.discard();
            return null;
        }
        return seat;
    }

    /** Người chơi ngồi vào chỗ này (có báo tin). true nếu ngồi được. */
    static boolean ride(ServerLevel level, Player p, Vec3 at, String okMessage) {
        if (p.isPassenger()) {
            return false;
        }
        if (occupied(level, at)) {
            Fx.bar(p, "Chỗ này có người ngồi rồi.", ChatFormatting.GRAY);
            return false;
        }
        if (sit(level, p, at) == null) {
            return false;
        }
        Fx.bar(p, okMessage, ChatFormatting.GRAY);
        return true;
    }

    /** Xoá ghế ở chỗ này (khi khối bị phá), người ngồi tự rơi xuống. */
    static void discardAt(ServerLevel level, Vec3 at) {
        AABB box = new AABB(at.x - 0.35, at.y - 0.35, at.z - 0.35, at.x + 0.35, at.y + 0.35, at.z + 0.35);
        for (Entity e : level.getEntities((Entity) null, box, x -> x.entityTags().contains(TAG))) {
            e.discard();
        }
    }

    static int count(MinecraftServer server) {
        int n = 0;
        for (ServerLevel level : server.getAllLevels()) {
            for (Entity e : level.getAllEntities()) {
                if (e.entityTags().contains(TAG)) {
                    n++;
                }
            }
        }
        return n;
    }

    /** Mỗi giây: xoá ghế không còn ai ngồi (kể cả ghế sót lại sau khi tắt máy chủ). */
    static void sweep(MinecraftServer server) {
        for (ServerLevel level : server.getAllLevels()) {
            List<Entity> dead = new ArrayList<>();
            for (Entity e : level.getAllEntities()) {
                if (e.entityTags().contains(TAG) && e.getPassengers().isEmpty() && e.tickCount > 10) {
                    dead.add(e);
                }
            }
            for (Entity e : dead) {
                e.discard();
            }
        }
    }
}
