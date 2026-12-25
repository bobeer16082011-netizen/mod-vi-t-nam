package vn.vietnam4.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;

import net.minecraft.client.renderer.SubmitNodeCollector;
import net.minecraft.client.renderer.blockentity.BlockEntityRenderer;
import net.minecraft.client.renderer.blockentity.BlockEntityRendererProvider;
import net.minecraft.client.renderer.blockentity.state.BlockEntityRenderState;
import net.minecraft.client.renderer.entity.state.EntityRenderState;
import net.minecraft.client.renderer.feature.ModelFeatureRenderer;
import net.minecraft.client.renderer.state.level.CameraRenderState;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.core.Direction;
import net.minecraft.resources.Identifier;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.Vec3;

import vn.vietnam4.CarpBowlBlock;
import vn.vietnam4.CarpBowlBlockEntity;
import vn.vietnam4.VietNam;

/** Vẽ con cá chép nhỏ bơi vòng trong chậu. */
public class CarpBowlRenderer implements BlockEntityRenderer<CarpBowlBlockEntity, CarpBowlState> {
	private static final Identifier CARP = VietNam.id("textures/entity/ca_chep_vang.png");
	private static final float SCALE = 0.14F;

	private final CarpModel<EntityRenderState> carp;

	public CarpBowlRenderer(BlockEntityRendererProvider.Context context) {
		this.carp = new CarpModel<>(context.bakeLayer(CarpModel.LAYER));
	}

	@Override
	public CarpBowlState createRenderState() {
		return new CarpBowlState();
	}

	@Override
	public void extractRenderState(CarpBowlBlockEntity be, CarpBowlState state, float partialTick, Vec3 camera,
								   ModelFeatureRenderer.CrumblingOverlay crumbling) {
		BlockEntityRenderState.extractBase(be, state, crumbling);
		BlockState block = be.getBlockState();
		state.fish = block.hasProperty(CarpBowlBlock.FISH) && block.getValue(CarpBowlBlock.FISH);
		if (!state.fish) {
			return;
		}
		state.onAltar = block.getValue(CarpBowlBlock.ON_ALTAR);
		state.sink = CarpBowlBlock.sink(block);
		Direction facing = block.getValue(CarpBowlBlock.FACING);
		state.facing = facing == Direction.EAST ? 90.0F : facing == Direction.SOUTH ? 180.0F : facing == Direction.WEST ? 270.0F : 0.0F;
		Level level = be.getLevel();
		if (level != null) {
			state.swim.ageInTicks = (level.getGameTime() % 24000L) + partialTick;
		}
	}

	@Override
	public void submit(CarpBowlState state, PoseStack pose, SubmitNodeCollector collector, CameraRenderState camera) {
		if (!state.fish) {
			return;
		}
		pose.pushPose();
		if (state.onAltar) {
			// khớp với mô hình ca_chep_dat_altar: thu nhỏ 0.55, lùi ra mép trước bàn thờ, hạ 6.5 điểm ảnh
			pose.translate(0.5F, 0.0F, 0.5F);
			pose.mulPose(Axis.YP.rotationDegrees(-state.facing));
			pose.translate(0.0F, -6.5F / 16.0F, -4.0F / 16.0F);
			pose.scale(0.55F, 0.55F, 0.55F);
			pose.translate(-0.5F, 0.0F, -0.5F);
		} else {
			pose.translate(0.0F, -state.sink, 0.0F);
		}
		float a = state.swim.ageInTicks * 0.07F;
		float r = 1.5F / 16.0F;
		pose.translate(0.5F + (float) Math.sin(a) * r, 3.6F / 16.0F - 0.5625F * SCALE, 0.5F + (float) Math.cos(a) * r);
		pose.mulPose(Axis.YP.rotationDegrees((float) Math.toDegrees(a) - 90.0F));
		pose.scale(-SCALE, -SCALE, SCALE);
		pose.translate(0.0F, -1.501F, 0.0F);
		collector.submitModel(this.carp, state.swim, pose, CARP, state.lightCoords, OverlayTexture.NO_OVERLAY, 0);
		pose.popPose();
	}
}
