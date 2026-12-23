package vn.vietnam4.client;

import net.minecraft.client.renderer.blockentity.state.BlockEntityRenderState;
import net.minecraft.core.Direction;

/** Dữ liệu một khung hình của lá cờ. */
public class CoDatRenderState extends BlockEntityRenderState {
    boolean flying;
    boolean rain;
    boolean thunder;
    float time;
    Direction facing = Direction.NORTH;
}
