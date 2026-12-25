package vn.vietnam4;

import java.util.concurrent.ThreadLocalRandom;

import net.fabricmc.fabric.api.loot.v3.LootTableEvents;
import net.fabricmc.fabric.api.object.builder.v1.block.entity.FabricBlockEntityTypeBuilder;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.tags.ItemTags;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.storage.loot.BuiltInLootTables;

/**
 * Cá chép tiễn Ông Táo: chậu sứ cá bơi (ca_chep_dat), lễ lúc chiều tối (cá chép vàng chở ông Táo bay lên)
 * và câu được cá chép.
 */
public final class CaChep {
    public static Block BOWL;
    public static BlockEntityType<CarpBowlBlockEntity> BOWL_BE;
    public static EntityType<CarpRiseEntity> RITUAL;

    private static final float FISHING_CHANCE = 0.15f;

    private CaChep() {}

    static void init() {
        Identifier id = VietNam.id("ca_chep_dat");
        ResourceKey<Block> bkey = ResourceKey.create(Registries.BLOCK, id);
        BOWL = Registry.register(BuiltInRegistries.BLOCK, id, new CarpBowlBlock(
                BlockBehaviour.Properties.of().setId(bkey).strength(0.4f).sound(SoundType.STONE).noOcclusion(),
                DecorBlocks.shapes(3.7, 0.0, 3.7, 12.3, 5.0, 12.3),
                DecorBlocks.shapes(5.6, -6.5, 1.6, 10.4, -3.75, 6.4)));
        BOWL_BE = Registry.register(BuiltInRegistries.BLOCK_ENTITY_TYPE, id,
                FabricBlockEntityTypeBuilder.<CarpBowlBlockEntity>create(CarpBowlBlockEntity::new, BOWL).build());
        Identifier rid = VietNam.id("ca_chep_vang");
        ResourceKey<EntityType<?>> ekey = ResourceKey.create(Registries.ENTITY_TYPE, rid);
        RITUAL = Registry.register(BuiltInRegistries.ENTITY_TYPE, ekey,
                EntityType.Builder.<CarpRiseEntity>of(CarpRiseEntity::new, MobCategory.MISC)
                        .sized(1.2f, 1.2f).clientTrackingRange(8).noUpdateInterval().noSave().noLootTable().fireImmune()
                        .build(ekey));
        LootTableEvents.MODIFY_DROPS.register((table, context, drops) -> {
            if (!table.is(BuiltInLootTables.FISHING) || drops.stream().noneMatch(s -> s.is(h -> h.is(ItemTags.FISHES)))) {
                return;
            }
            if (ThreadLocalRandom.current().nextFloat() < FISHING_CHANCE) {
                drops.clear();
                drops.add(ViItems.stack("ca_chep", 1));
            }
        });
    }

    /** Trạng thái chậu cá khi đặt ở pos: trên bàn thờ, trên mặt bàn thấp thì hạ xuống cho khít. */
    static BlockState bowlState(Level level, BlockPos pos, Direction facing) {
        BlockState below = level.getBlockState(pos.below());
        boolean altar = below.getBlock() instanceof AltarBlock;
        int drop = altar ? 0 : Math.max(0, FoodDatBlock.dropFor(below));
        return BOWL.defaultBlockState().setValue(DecorBlock.FACING, facing)
                .setValue(CarpBowlBlock.ON_ALTAR, altar).setValue(FoodDatBlock.DROP, drop);
    }

    /** Chiều tối làm lễ được khi chậu ở ngoài trời, hoặc cạnh bàn thờ / bếp củi đang cháy. */
    static boolean openPlace(ServerLevel level, BlockPos pos) {
        if (level.canSeeSky(pos)) {
            return true;
        }
        for (BlockPos p : BlockPos.betweenClosed(pos.offset(-4, -2, -4), pos.offset(4, 2, 4))) {
            BlockState s = level.getBlockState(p);
            if (s.getBlock() instanceof AltarBlock || s.getBlock() instanceof CuiBlock && CuiBlock.burning(s)) {
                return true;
            }
        }
        return false;
    }

    /** Bắt đầu lễ: cá rời chậu hóa thành cá chép vàng chở ông Táo về trời. */
    static boolean startRitual(ServerLevel level, BlockPos pos, BlockState state) {
        CarpRiseEntity carp = new CarpRiseEntity(RITUAL, level);
        carp.begin(pos);
        if (!level.addFreshEntity(carp)) {
            return false;
        }
        level.setBlock(pos, state.setValue(CarpBowlBlock.FISH, false), 3);
        Fx.sound(level, pos, SoundEvents.PLAYER_SPLASH, 1.0f, 1.3f);
        Fx.sound(level, pos, SoundEvents.PLAYER_LEVELUP, 2.0f, 0.6f);
        for (ServerPlayer p : level.players()) {
            if (p.distanceToSqr(pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5) <= 48 * 48) {
                Fx.say(p, "Cá chép hóa rồng! Ông Táo cưỡi cá chép vàng về trời báo việc trong nhà.", ChatFormatting.GOLD);
            }
        }
        return true;
    }
}
