package vn.vietnam4;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.resources.Identifier;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class VietNam implements ModInitializer {
	public static final String MOD_ID = "vietnam4";
	public static final String NS = "vn4";
	public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

	@Override
	public void onInitialize() {
		ViItems.init();
		DecorBlocks.init();
		CaChep.init();
		VnCommands.init();
		Npcs.init();
		NapBlock.registerSleepEvents();
		ServerTickEvents.END_SERVER_TICK.register(Sleepers::tick);
		ServerTickEvents.END_SERVER_TICK.register(Fest::tick);
		ServerTickEvents.END_SERVER_TICK.register(Zones::tick);
		ServerTickEvents.END_SERVER_TICK.register(CraftLock::tick);
		LOGGER.info("Viet Nam (Java) da nap - toan bo bang Java, khong con ham datapack.");
	}

	public static Identifier id(String path) {
		return Identifier.fromNamespaceAndPath(NS, path);
	}
}
