package vn.vietnam4.client;

import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeDeformation;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.client.renderer.entity.state.EntityRenderState;
import net.minecraft.util.Mth;

import vn.vietnam4.VietNam;

/** Cá chép vàng (dựng trong Blockbench): dùng cho cá trong chậu và cá chép chở ông Táo. */
public class CarpModel<S extends EntityRenderState> extends EntityModel<S> {
	public static final ModelLayerLocation LAYER = new ModelLayerLocation(VietNam.id("ca_chep_vang"), "main");
	private final ModelPart dorsal;
	private final ModelPart tail;
	private final ModelPart tailFin;
	private final ModelPart finLeft;
	private final ModelPart finRight;
	private final ModelPart whiskerLeft;
	private final ModelPart whiskerRight;

	public CarpModel(ModelPart root) {
		super(root);
		ModelPart body = root.getChild("body");
		ModelPart head = body.getChild("head");
		this.dorsal = body.getChild("dorsal");
		this.whiskerLeft = head.getChild("whisker_left");
		this.whiskerRight = head.getChild("whisker_right");
		this.tail = body.getChild("tail");
		this.tailFin = this.tail.getChild("tail_fin");
		this.finLeft = body.getChild("fin_left");
		this.finRight = body.getChild("fin_right");
	}

	public static LayerDefinition createBodyLayer() {
		MeshDefinition meshdefinition = new MeshDefinition();
		PartDefinition partdefinition = meshdefinition.getRoot();

		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(0, 0).addBox(-4.0F, -4.0F, -6.0F, 8.0F, 9.0F, 14.0F, new CubeDeformation(0.0F))
		.texOffs(58, 30).addBox(0.0F, 5.0F, 4.0F, 0.0F, 2.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(42, 30).addBox(-6.0F, 5.0F, 1.0F, 4.0F, 0.0F, 3.0F, new CubeDeformation(0.0F))
		.texOffs(42, 30).mirror().addBox(2.0F, 5.0F, 1.0F, 4.0F, 0.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(0.0F, 15.0F, 0.0F));

		body.addOrReplaceChild("dorsal", CubeListBuilder.create().texOffs(20, 24).addBox(0.0F, -9.0F, -4.0F, 0.0F, 5.0F, 10.0F, new CubeDeformation(0.0F)), PartPose.ZERO);

		PartDefinition head = body.addOrReplaceChild("head", CubeListBuilder.create().texOffs(44, 0).addBox(-3.0F, -4.0F, -6.0F, 6.0F, 8.0F, 6.0F, new CubeDeformation(0.0F))
		.texOffs(68, 0).addBox(-2.0F, 0.0F, -7.0F, 4.0F, 3.0F, 1.0F, new CubeDeformation(0.0F))
		.texOffs(80, 0).addBox(-3.5F, -2.0F, -4.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.0F))
		.texOffs(80, 0).mirror().addBox(2.5F, -2.0F, -4.0F, 1.0F, 2.0F, 2.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(82, 24).addBox(-2.0F, 3.0F, -8.0F, 1.0F, 1.0F, 3.0F, new CubeDeformation(-0.3F))
		.texOffs(82, 24).mirror().addBox(1.0F, 3.0F, -8.0F, 1.0F, 1.0F, 3.0F, new CubeDeformation(-0.3F)).mirror(false), PartPose.offset(0.0F, 1.0F, -6.0F));

		PartDefinition whisker_left = head.addOrReplaceChild("whisker_left", CubeListBuilder.create().texOffs(66, 24).addBox(-0.5F, -0.5F, -6.0F, 1.0F, 1.0F, 6.0F, new CubeDeformation(-0.3F)), PartPose.offsetAndRotation(-3.0F, 1.0F, -5.0F, 0.3491F, 0.6109F, 0.0F));

		PartDefinition whisker_right = head.addOrReplaceChild("whisker_right", CubeListBuilder.create().texOffs(66, 24).mirror().addBox(-0.5F, -0.5F, -6.0F, 1.0F, 1.0F, 6.0F, new CubeDeformation(-0.3F)).mirror(false), PartPose.offsetAndRotation(3.0F, 1.0F, -5.0F, 0.3491F, -0.6109F, 0.0F));

		PartDefinition tail = body.addOrReplaceChild("tail", CubeListBuilder.create().texOffs(68, 6).addBox(-2.0F, -3.0F, 0.0F, 4.0F, 6.0F, 6.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 8.0F));

		PartDefinition tail_fin = tail.addOrReplaceChild("tail_fin", CubeListBuilder.create().texOffs(0, 24).addBox(0.0F, -7.0F, -1.0F, 0.0F, 14.0F, 9.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 0.0F, 6.0F));

		PartDefinition fin_left = body.addOrReplaceChild("fin_left", CubeListBuilder.create().texOffs(42, 24).addBox(-6.0F, 0.0F, 0.0F, 6.0F, 0.0F, 5.0F, new CubeDeformation(0.0F)), PartPose.offsetAndRotation(-4.0F, 3.0F, -4.0F, 0.0F, 0.3927F, -0.3927F));

		PartDefinition fin_right = body.addOrReplaceChild("fin_right", CubeListBuilder.create().texOffs(42, 24).mirror().addBox(0.0F, 0.0F, 0.0F, 6.0F, 0.0F, 5.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offsetAndRotation(4.0F, 3.0F, -4.0F, 0.0F, -0.3927F, 0.3927F));

		return LayerDefinition.create(meshdefinition, 128, 64);
	}

	@Override
	public void setupAnim(S state) {
		super.setupAnim(state);
		float t = state.ageInTicks * 0.45F;
		// đang chở ông Táo thì giấu vây lưng để không xuyên qua áo
		this.dorsal.visible = !(state instanceof CarpRiseState);
		this.tail.yRot += Mth.sin(t) * 0.35F;
		this.tailFin.yRot += Mth.sin(t - 1.0F) * 0.4F;
		this.finLeft.zRot += Mth.sin(t * 0.8F) * 0.3F;
		this.finRight.zRot -= Mth.sin(t * 0.8F) * 0.3F;
		this.whiskerLeft.yRot += Mth.sin(t * 0.5F) * 0.15F;
		this.whiskerRight.yRot -= Mth.sin(t * 0.5F) * 0.15F;
	}
}
