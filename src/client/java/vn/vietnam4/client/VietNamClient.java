package vn.vietnam4.client;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.BlockEntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.ModelLayerRegistry;

import vn.vietnam4.CaChep;
import vn.vietnam4.FlagBlock;

public class VietNamClient implements ClientModInitializer {
	@Override
	public void onInitializeClient() {
		BlockEntityRendererRegistry.register(FlagBlock.TYPE, context -> new CoDatRenderer());
		ModelLayerRegistry.registerModelLayer(CarpModel.LAYER, CarpModel::createBodyLayer);
		ModelLayerRegistry.registerModelLayer(TaoModel.LAYER, TaoModel::createBodyLayer);
		EntityRendererRegistry.register(CaChep.RITUAL, CarpRiseRenderer::new);
		BlockEntityRendererRegistry.register(CaChep.BOWL_BE, CarpBowlRenderer::new);
	}
}
