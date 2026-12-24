// Made with Blockbench 5.2.4
// Exported for Minecraft version 1.17 or later with Mojang mappings
// Paste this class into your mod and generate all required imports


public class mua_lan<T extends Entity> extends EntityModel<T> {
	// This layer location should be baked with EntityRendererProvider.Context in the entity renderer and passed into this model's constructor
	public static final ModelLayerLocation LAYER_LOCATION = new ModelLayerLocation(new ResourceLocation("modid", "mua_lan"), "main");
	private final ModelPart body;
	private final ModelPart head;
	private final ModelPart jaw;
	private final ModelPart tail;
	private final ModelPart leg_front_right;
	private final ModelPart leg_front_left;
	private final ModelPart leg_back_right;
	private final ModelPart leg_back_left;

	public mua_lan(ModelPart root) {
		this.body = root.getChild("body");
		this.head = root.getChild("head");
		this.jaw = this.head.getChild("jaw");
		this.tail = root.getChild("tail");
		this.leg_front_right = root.getChild("leg_front_right");
		this.leg_front_left = root.getChild("leg_front_left");
		this.leg_back_right = root.getChild("leg_back_right");
		this.leg_back_left = root.getChild("leg_back_left");
	}

	public static LayerDefinition createBodyLayer() {
		MeshDefinition meshdefinition = new MeshDefinition();
		PartDefinition partdefinition = meshdefinition.getRoot();

		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(48, 0).addBox(-6.0F, -6.0F, -6.0F, 12.0F, 10.0F, 16.0F, new CubeDeformation(0.0F))
		.texOffs(0, 58).addBox(6.2F, 4.0F, -6.0F, 0.0F, 3.0F, 16.0F, new CubeDeformation(0.0F))
		.texOffs(0, 58).mirror().addBox(-6.2F, 4.0F, -6.0F, 0.0F, 3.0F, 16.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(0.0F, 8.0F, 4.0F));

		PartDefinition head = partdefinition.addOrReplaceChild("head", CubeListBuilder.create().texOffs(0, 0).addBox(-7.0F, -9.0F, -11.0F, 14.0F, 11.0F, 10.0F, new CubeDeformation(0.0F))
		.texOffs(104, 0).addBox(-1.0F, -12.0F, -8.0F, 2.0F, 3.0F, 2.0F, new CubeDeformation(0.0F))
		.texOffs(84, 26).addBox(2.0F, -7.0F, -12.0F, 4.0F, 4.0F, 2.0F, new CubeDeformation(0.0F))
		.texOffs(84, 26).mirror().addBox(-6.0F, -7.0F, -12.0F, 4.0F, 4.0F, 2.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(98, 26).addBox(2.0F, -9.0F, -12.0F, 5.0F, 2.0F, 2.0F, new CubeDeformation(0.05F))
		.texOffs(98, 26).mirror().addBox(-7.0F, -9.0F, -12.0F, 5.0F, 2.0F, 2.0F, new CubeDeformation(0.05F)).mirror(false)
		.texOffs(112, 26).addBox(6.0F, -9.0F, -5.0F, 3.0F, 4.0F, 1.0F, new CubeDeformation(0.0F))
		.texOffs(112, 26).mirror().addBox(-9.0F, -9.0F, -5.0F, 3.0F, 4.0F, 1.0F, new CubeDeformation(0.0F)).mirror(false)
		.texOffs(44, 26).addBox(-5.0F, -3.0F, -14.0F, 10.0F, 4.0F, 3.0F, new CubeDeformation(-0.02F))
		.texOffs(72, 26).addBox(-2.0F, -4.0F, -15.0F, 4.0F, 2.0F, 1.0F, new CubeDeformation(0.02F))
		.texOffs(0, 40).addBox(-9.0F, -11.0F, -2.0F, 18.0F, 16.0F, 0.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 5.0F, -1.0F));

		PartDefinition jaw = head.addOrReplaceChild("jaw", CubeListBuilder.create().texOffs(0, 26).addBox(-6.0F, 1.0F, -10.0F, 12.0F, 3.0F, 10.0F, new CubeDeformation(0.0F))
		.texOffs(38, 40).addBox(-6.0F, 4.0F, -10.0F, 12.0F, 5.0F, 0.0F, new CubeDeformation(0.0F)), PartPose.offset(0.0F, 1.0F, -2.0F));

		PartDefinition tail = partdefinition.addOrReplaceChild("tail", CubeListBuilder.create().texOffs(64, 40).addBox(-2.0F, -2.0F, 0.0F, 4.0F, 4.0F, 6.0F, new CubeDeformation(0.0F))
		.texOffs(86, 40).addBox(-3.0F, -3.0F, 5.0F, 6.0F, 6.0F, 3.0F, new CubeDeformation(0.05F)), PartPose.offset(0.0F, 6.0F, 14.0F));

		PartDefinition leg_front_right = partdefinition.addOrReplaceChild("leg_front_right", CubeListBuilder.create().texOffs(34, 58).addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offset(3.5F, 12.0F, 1.0F));

		PartDefinition leg_front_left = partdefinition.addOrReplaceChild("leg_front_left", CubeListBuilder.create().texOffs(34, 58).mirror().addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(-3.5F, 12.0F, 1.0F));

		PartDefinition leg_back_right = partdefinition.addOrReplaceChild("leg_back_right", CubeListBuilder.create().texOffs(34, 58).addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)), PartPose.offset(3.5F, 12.0F, 11.0F));

		PartDefinition leg_back_left = partdefinition.addOrReplaceChild("leg_back_left", CubeListBuilder.create().texOffs(34, 58).mirror().addBox(-2.0F, 0.0F, -2.0F, 4.0F, 12.0F, 4.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(-3.5F, 12.0F, 11.0F));

		return LayerDefinition.create(meshdefinition, 128, 128);
	}

	@Override
	public void setupAnim(Entity entity, float limbSwing, float limbSwingAmount, float ageInTicks, float netHeadYaw, float headPitch) {

	}

	@Override
	public void renderToBuffer(PoseStack poseStack, VertexConsumer vertexConsumer, int packedLight, int packedOverlay, float red, float green, float blue, float alpha) {
		body.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		head.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		tail.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		leg_front_right.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		leg_front_left.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		leg_back_right.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
		leg_back_left.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
	}
}