package vn.vietnam4.client;

import net.minecraft.client.renderer.blockentity.state.BlockEntityRenderState;
import net.minecraft.client.renderer.entity.state.EntityRenderState;

public class CarpBowlState extends BlockEntityRenderState {
	public boolean fish;
	public boolean onAltar;
	public float sink;
	public float facing;
	public final EntityRenderState swim = new EntityRenderState();
}
