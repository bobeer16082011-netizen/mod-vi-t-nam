package vn.vietnam4.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;

import net.minecraft.client.renderer.SubmitNodeCollector;
import net.minecraft.client.renderer.entity.EntityRenderer;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.state.level.CameraRenderState;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.resources.Identifier;

import vn.vietnam4.CarpRiseEntity;
import vn.vietnam4.VietNam;

/** Vẽ cá chép vàng và ông Táo cưỡi trên lưng, sáng rực; lúc mới rời chậu thì lớn dần. */
public class CarpRiseRenderer extends EntityRenderer<CarpRiseEntity, CarpRiseState> {
	private static final Identifier CARP = VietNam.id("textures/entity/ca_chep_vang.png");
	private static final Identifier TAO = VietNam.id("textures/entity/ong_tao.png");
	private static final int FULL_BRIGHT = 0xF000F0;

	private final CarpModel<CarpRiseState> carp;
	private final TaoModel tao;

	public CarpRiseRenderer(EntityRendererProvider.Context context) {
		super(context);
		this.carp = new CarpModel<>(context.bakeLayer(CarpModel.LAYER));
		this.tao = new TaoModel(context.bakeLayer(TaoModel.LAYER));
	}

	@Override
	public CarpRiseState createRenderState() {
		return new CarpRiseState();
	}

	@Override
	public void extractRenderState(CarpRiseEntity entity, CarpRiseState state, float partialTick) {
		super.extractRenderState(entity, state, partialTick);
		state.yRot = entity.getYRot(partialTick);
		state.xRot = entity.getXRot(partialTick);
	}

	@Override
	protected boolean affectedByCulling(CarpRiseEntity entity) {
		return false;
	}

	@Override
	public void submit(CarpRiseState state, PoseStack pose, SubmitNodeCollector collector, CameraRenderState camera) {
		float grow = 0.3F + 0.7F * Math.min(1.0F, state.ageInTicks / 40.0F);
		pose.pushPose();
		pose.translate(0.0F, 0.9F * grow, 0.0F);
		pose.mulPose(Axis.YP.rotationDegrees(180.0F - state.yRot));
		pose.mulPose(Axis.XP.rotationDegrees(-state.xRot));
		pose.translate(0.0F, -0.9F * grow, 0.0F);

		pose.pushPose();
		float cs = 1.6F * grow;
		pose.scale(-cs, -cs, cs);
		pose.translate(0.0F, -1.501F, 0.0F);
		collector.submitModel(this.carp, state, pose, CARP, FULL_BRIGHT, OverlayTexture.NO_OVERLAY, state.outlineColor);
		pose.popPose();

		pose.pushPose();
		float ts = 0.85F * grow;
		pose.translate(0.0F, 0.6F * grow, 0.1F * grow);
		pose.scale(-ts, -ts, ts);
		pose.translate(0.0F, -1.501F, 0.0F);
		collector.submitModel(this.tao, state, pose, TAO, FULL_BRIGHT, OverlayTexture.NO_OVERLAY, state.outlineColor);
		pose.popPose();

		pose.popPose();
		super.submit(state, pose, collector, camera);
	}
}
