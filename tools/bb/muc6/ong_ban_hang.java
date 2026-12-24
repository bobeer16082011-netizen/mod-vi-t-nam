// Made with Blockbench 5.2.4
// Exported for Minecraft version 1.17 or later with Mojang mappings
// Paste this class into your mod and generate all required imports


public class ong_ban_hang<T extends Entity> extends EntityModel<T> {
	// This layer location should be baked with EntityRendererProvider.Context in the entity renderer and passed into this model's constructor
	public static final ModelLayerLocation LAYER_LOCATION = new ModelLayerLocation(new ResourceLocation("modid", "ong_ban_hang"), "main");
	private final ModelPart body;
	private final ModelPart pole;
	private final ModelPart basket_right;
	private final ModelPart basket_left;
	private final ModelPart head;
	private final ModelPart right_arm;
	private final ModelPart left_arm;
	private final ModelPart right_leg;
	private final ModelPart left_leg;

	public ong_ban_hang(ModelPart root) {
		this.body = root.getChild("body");
		this.pole = this.body.getChild("pole");
		this.basket_right = this.pole.getChild("basket_right");
		this.basket_left = this.pole.getChild("basket_left");
		this.head = root.getChild("head");
		this.right_arm = root.getChild("right_arm");
		this.left_arm = root.getChild("left_arm");
		this.right_leg = root.getChild("right_leg");
		this.left_leg = root.getChild("left_leg");
	}

	public static LayerDefinition createBodyLayer() {
		MeshDefinition meshdefinition = new MeshDefinition();
		PartDefinition partdefinition = meshdefinition.getRoot();

		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(40, 0).addBox(-4.0F, 0.0F, -3.0F, 8.0F, 12.0F, 6.0F, new CubeDeformation(0.0F))
		.texOffs(68, 0).addBox(-4.0F, 0.0F, -3.0F, 8.0F, 14.0F, 6.0F, new CubeDeformation(0.35F))
		.texOffs(0, 36).addBox(-4.0F, -1.0F, -3.0F, 8.0F, 3.0F, 6.0F, new CubeDeformation(0.6F))
		.texOffs(28, 36).addBox(-2.0F, 2.0F, -4.4F, 3.0F, 5.0F, 1.0F, new CubeDeformation(-0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));

		PartDefinition pole = body.addOrReplaceChild("pole", CubeListBuilder.create().texOffs(0, 82).addBox(-14.0F, -1.0F, -0.5F, 28.0F, 1.0F, 1.0F, new CubeDeformation(-0.02F)), PartPose.offset(0.0F, 0.0F, 4.5F));

		PartDefinition basket_right = pole.addOrReplaceChild("basket_right", CubeListBuilder.create().texOffs(60, 82).addBox(2.0F, 0.0F, -0.5F, 1.0F, 11.0F, 1.0F, new CubeDeformation(-0.35F))
		.texOffs(60, 82).addBox(-3.0F, 0.0F, -0.5F, 1.0F, 11.0F, 1.0F, new CubeDeformation(-0.35F))
		.texOffs(0, 86).addBox(-3.0F, 11.0F, -3.5F, 6.0F, 5.0F, 7.0F, new CubeDeformation(0.0F))
		.texOffs(28, 86).addBox(-3.0F, 10.0F, -3.5F, 6.0F, 2.0F, 7.0F, new CubeDeformation(0.4F))
		.texOffs(56, 100).addBox(-2.0F, 8.0F, -2.5F, 4.0F, 2.0F, 3.0F, new CubeDeformation(-0.02F))
		.texOffs(72, 86).addBox(-2.0F, 8.0F, 0.5F, 3.0F, 2.0F, 2.0F, new CubeDeformation(-0.04F)), PartPose.offset(13.0F, 0.0F, 0.0F));

		PartDefinition basket_left = pole.addOrReplaceChild("basket_left", CubeListBuilder.create().texOffs(60, 82).addBox(2.0F, 0.0F, -0.5F, 1.0F, 11.0F, 1.0F, new CubeDeformation(-0.35F))
		.texOffs(60, 82).addBox(-3.0F, 0.0F, -0.5F, 1.0F, 11.0F, 1.0F, new CubeDeformation(-0.35F))
		.texOffs(0, 86).mirror().addBox(-3.0F, 11.0F, -3.5F, 6.0F, 5.0F, 7.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(28, 86).mirror().addBox(-3.0F, 10.0F, -3.5F, 6.0F, 2.0F, 7.0F, new CubeDeformation(0.4F)).mirror(false)
		.texOffs(88, 86).addBox(0.0F, 8.0F, -2.5F, 2.0F, 2.0F, 2.0F, new CubeDeformation(-0.02F))
		.texOffs(96, 86).addBox(-2.0F, 9.0F, -1.5F, 2.0F, 1.0F, 2.0F, new CubeDeformation(-0.04F))
		.texOffs(104, 86).addBox(0.0F, 9.0F, 0.5F, 2.0F, 1.0F, 2.0F, new CubeDeformation(-0.04F))
		.texOffs(112, 86).addBox(-2.0F, 8.0F, 0.5F, 2.0F, 2.0F, 2.0F, new CubeDeformation(-0.02F)), PartPose.offset(-13.0F, 0.0F, 0.0F));

		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(0, 0).addBox(-4.0F, -10.0F, -4.0F, 8.0F, 10.0F, 8.0F, new CubeDeformation(0.0F))
		.texOffs(32, 0).addBox(-1.0F, -5.0F, -6.0F, 2.0F, 4.0F, 2.0F, new CubeDeformation(-0.02F))
		.texOffs(0, 46).addBox(-8.0F, -9.0F, -8.0F, 16.0F, 1.0F, 16.0F, new CubeDeformation(-0.02F))
		.texOffs(64, 46).addBox(-6.0F, -11.0F, -6.0F, 12.0F, 2.0F, 12.0F, new CubeDeformation(-0.02F))
		.texOffs(0, 63).addBox(-4.0F, -13.0F, -4.0F, 8.0F, 2.0F, 8.0F, new CubeDeformation(-0.02F))
		.texOffs(32, 63).addBox(-2.0F, -15.0F, -2.0F, 4.0F, 2.0F, 4.0F, new CubeDeformation(-0.02F)), PartPose.offset(0.0F, 0.0F, 0.0F));

		PartDefinition right_arm = partdefinition.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(96, 0).addBox(-1.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offset(5.0F, 2.0F, 0.0F));

		PartDefinition left_arm = partdefinition.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(96, 0).mirror().addBox(-3.0F, -2.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(-5.0F, 2.0F, 0.0F));

		PartDefinition right_leg = partdefinition.addOrReplaceChild("right_leg", CubeListBuilder.create().texOffs(112, 0).addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offset(2.0F, 12.0F, 0.0F));

		PartDefinition left_leg = partdefinition.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(112, 0).mirror().addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(-2.0F, 12.0F, 0.0F));

		return LayerDefinition.create(meshdefinition, 128, 128);
	}

	@Override
	public void setupAnim(Entity entity, float limbSwing, float limbSwingAmount, float ageInTicks, float netHeadYaw, float headPitch) {

	}

	@Override
	public void renderToBuffer(PoseStack poseStack, VertexConsumer vertexConsumer, int packedLight, int packedOverlay, float red, float green, float blue, float alpha) {
		body.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		head.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		right_arm.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		left_arm.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		right_leg.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		left_leg.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
	}
}