package vn.vietnam4.client;

import net.fabricmc.fabric.api.client.rendering.v1.RenderStateDataKey;
import net.minecraft.core.Direction;

/** Dữ liệu kèm trạng thái vẽ người chơi khi nằm võng: hướng đầu, góc lắc, độ cao trục lắc. */
public record HammockSwing(Direction head, float angle, float pivot) {
    public static final RenderStateDataKey<HammockSwing> KEY = RenderStateDataKey.create(() -> "vn4:vong");
}
