package vn.vietnam4.client;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.BlockEntityRendererRegistry;

import vn.vietnam4.FlagBlock;

public class VietNamClient implements ClientModInitializer {
	@Override
	public void onInitializeClient() {
		BlockEntityRendererRegistry.register(FlagBlock.TYPE, context -> new CoDatRenderer());
	}
}
