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
import net.minecraft.util.Mth;

import vn.vietnam4.VietNam;

/** Ông Táo (dựng trong Blockbench), luôn ở tư thế ngồi trên lưng cá, tay vẫy chào. */
public class TaoModel extends EntityModel<CarpRiseState> {
	public static final ModelLayerLocation LAYER = new ModelLayerLocation(VietNam.id("ong_tao"), "main");
	private final ModelPart head;
	private final ModelPart rightArm;
	private final ModelPart leftArm;
	private final ModelPart rightLeg;
	private final ModelPart leftLeg;

	public TaoModel(ModelPart root) {
		super(root);
		this.head = root.getChild("head");
		this.rightArm = root.getChild("right_arm");
		this.leftArm = root.getChild("left_arm");
		this.rightLeg = root.getChild("right_leg");
		this.leftLeg = root.getChild("left_leg");
	}

	public static LayerDefinition createBodyLayer() {
		MeshDefinition meshdefinition = new MeshDefinition();
		PartDefinition partdefinition = meshdefinition.getRoot();

		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(40, 0).addBox(-4.0F, 0.0F, -3.0F, 8.0F, 12.0F, 6.0F, new CubeDeformation(0.0F))
		.texOffs(68, 0).addBox(-4.0F, 0.0F, -3.0F, 8.0F, 18.0F, 6.0F, new CubeDeformation(0.4F))
		.texOffs(0, 30).addBox(-4.0F, 8.0F, -3.0F, 8.0F, 2.0F, 6.0F, new CubeDeformation(0.75F)), PartPose.offset(0.0F, 0.0F, 0.0F));

		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(0, 0).addBox(-4.0F, -10.0F, -4.0F, 8.0F, 10.0F, 8.0F, new CubeDeformation(0.0F))
		.texOffs(32, 0).addBox(-1.0F, -5.0F, -6.0F, 2.0F, 4.0F, 2.0F, new CubeDeformation(-0.02F))
		.texOffs(0, 40).addBox(-4.0F, -12.0F, -4.0F, 8.0F, 4.0F, 8.0F, new CubeDeformation(0.45F))
		.texOffs(32, 40).addBox(-3.0F, -15.0F, 0.0F, 6.0F, 3.0F, 4.0F, new CubeDeformation(-0.02F))
		.texOffs(54, 40).addBox(4.0F, -11.0F, 3.0F, 8.0F, 2.0F, 1.0F, new CubeDeformation(-0.2F))
		.texOffs(54, 40).mirror().addBox(-12.0F, -11.0F, 3.0F, 8.0F, 2.0F, 1.0F, new CubeDeformation(-0.2F)).mirror(false)
		.texOffs(72, 40).addBox(-3.0F, -1.0F, -5.0F, 6.0F, 7.0F, 1.0F, new CubeDeformation(-0.02F))
		.texOffs(86, 40).addBox(-2.0F, 6.0F, -5.0F, 4.0F, 4.0F, 1.0F, new CubeDeformation(-0.04F))
		.texOffs(96, 40).addBox(1.0F, -2.0F, -5.0F, 3.0F, 1.0F, 1.0F, new CubeDeformation(-0.02F))
		.texOffs(96, 40).mirror().addBox(-4.0F, -2.0F, -5.0F, 3.0F, 1.0F, 1.0F, new CubeDeformation(-0.02F)).mirror(false), PartPose.offset(0.0F, 0.0F, 0.0F));

		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(96, 0).addBox(-1.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(32, 30).addBox(-1.0F, 4.0F, -3.0F, 5.0F, 4.0F, 6.0F, new CubeDeformation(-0.02F))
		.texOffs(56, 30).addBox(-1.0F, 5.0F, -4.0F, 2.0F, 8.0F, 1.0F, new CubeDeformation(-0.05F)), PartPose.offset(5.0F, 2.0F, 0.0F));

		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(96, 0).mirror().addBox(-3.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(32, 30).mirror().addBox(-4.0F, 4.0F, -3.0F, 5.0F, 4.0F, 6.0F, new CubeDeformation(-0.02F)).mirror(false), PartPose.offset(-5.0F, 2.0F, 0.0F));

		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(112, 0).addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offset(2.0F, 12.0F, 0.0F));

		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(112, 0).mirror().addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(-2.0F, 12.0F, 0.0F));

		return LayerDefinition.create(meshdefinition, 128, 64);
	}

	@Override
	public void setupAnim(CarpRiseState state) {
		super.setupAnim(state);
		float t = state.ageInTicks;
		this.rightLeg.xRot = -1.4F;
		this.rightLeg.yRot = -0.35F;
		this.leftLeg.xRot = -1.4F;
		this.leftLeg.yRot = 0.35F;
		this.rightArm.xRot = -0.9F;
		this.leftArm.zRot = 2.3F + Mth.sin(t * 0.35F) * 0.3F;
		this.head.xRot = Mth.sin(t * 0.12F) * 0.08F;
		this.head.yRot = Mth.sin(t * 0.07F) * 0.25F;
	}
}
