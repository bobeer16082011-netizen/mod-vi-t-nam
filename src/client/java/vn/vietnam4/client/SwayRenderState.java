package vn.vietnam4.client;

import net.minecraft.client.renderer.blockentity.state.BlockEntityRenderState;
import net.minecraft.core.Direction;

public class SwayRenderState extends BlockEntityRenderState {
    public enum Kind {
        HAMMOCK, LANTERN, SCROLL
    }

    /** null = không vẽ gì (cả mô hình đang nằm trong khối). */
    public String part;
    public Kind kind;
    public Direction facing = Direction.NORTH;
    public float angleX;
    public float angleZ;
    /** Độ cao trục xoay (px). */
    public float pivotY;
    /** Võng: toạ độ x (px, hướng bắc) của hai chỗ buộc dây. */
    public float left;
    public float right;
}
