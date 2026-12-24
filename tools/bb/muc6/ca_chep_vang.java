// Made with Blockbench 5.2.4
// Exported for Minecraft version 1.17 or later with Mojang mappings
// Paste this class into your mod and generate all required imports


public class ca_chep_vang<T extends Entity> extends EntityModel<T> {
	// This layer location should be baked with EntityRendererProvider.Context in the entity renderer and passed into this model's constructor
	public static final ModelLayerLocation LAYER_LOCATION = new ModelLayerLocation(new ResourceLocation("modid", "ca_chep_vang"), "main");
	private final ModelPart body;
	private final ModelPart head;
	private final ModelPart whisker_left;
	private final ModelPart whisker_right;
	private final ModelPart tail;
	private final ModelPart tail_fin;
	private final ModelPart fin_left;
	private final ModelPart fin_right;

	public ca_chep_vang(ModelPart root) {
		this.body = root.getChild("body");
		this.head = this.body.getChild("head");
		this.whisker_left = this.head.getChild("whisker_left");
		this.whisker_right = this.head.getChild("whisker_right");
		this.tail = this.body.getChild("tail");
		this.tail_fin = this.tail.getChild("tail_fin");
		this.fin_left = this.body.getChild("fin_left");
		this.fin_right = this.body.getChild("fin_right");
	}

	public static LayerDefinition createBodyLayer() {
		MeshDefinition meshdefinition = new MeshDefinition();
		PartDefinition partdefinition = meshdefinition.getRoot();

		PartDefinition body = partdefinition.addOrReplaceChild("body", CubeListBuilder.create().texOffs(0, 0).addBox(-4.0F, -4.0F, -6.0F, 8.0F, 9.0F, 14.0F, new CubeDeformation(0.0F))
		.texOffs(20, 24).addBox(0.0F, -9.0F, -4.0F, 0.0F, 5.0F, 10.0F, new CubeDeformation(0.0F))
		.texOffs(58, 30).addBox(0.0F, 5.0F, 4.0F, 0.0F, 2.0F, 4.0F, new CubeDeformation(0.0F))
		.texOffs(42, 30).addBox(-6.0F, 5.0F, 1.0F, 4.0F, 0.0F, 3.0F, new CubeDeformation(0.0F))
		.texOffs(42, 30).mirror().addBox(2.0F, 5.0F, 1.0F, 4.0F, 0.0F, 3.0F, new CubeDeformation(0.0F)).mirror(false), PartPose.offset(0.0F, 15.0F, 0.0F));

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
	public void setupAnim(Entity entity, float limbSwing, float limbSwingAmount, float ageInTicks, float netHeadYaw, float headPitch) {

	}

	@Override
	public void renderToBuffer(PoseStack poseStack, VertexConsumer vertexConsumer, int packedLight, int packedOverlay, float red, float green, float blue, float alpha) {
		body.render(poseStack, vertexConsumer, packedLight, packedOverlay, red, green, blue, alpha);
	}
}