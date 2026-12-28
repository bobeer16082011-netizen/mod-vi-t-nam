package vn.vietnam4;

import java.util.ArrayList;
import java.util.EnumMap;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import net.minecraft.core.Direction;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Đăng ký các khối trang trí thật (danh sách nằm trong Decor.java do tools/gen_decor.py sinh). */
public final class DecorBlocks {
    public static final List<Item> ITEMS = new ArrayList<>();
    /** id → khối, để các khối khác (vd. nồi lẩu thành nồi đất) tìm nhau. */
    public static final Map<String, Block> BLOCKS = new HashMap<>();
    /** id → vật phẩm khối (để quà lễ hội, cửa hàng... cho khối như vật phẩm thường). */
    public static final Map<String, Item> ITEM_BY_ID = new HashMap<>();

    private DecorBlocks() {}

    private static BlockBehaviour.Properties base(ResourceKey<Block> key) {
        return BlockBehaviour.Properties.of().setId(key).strength(0.6f).sound(SoundType.WOOD).noOcclusion();
    }

    private static Block make(Decor.Entry e, ResourceKey<Block> key) {
        Map<Direction, VoxelShape> sh = shapes(e);
        BlockBehaviour.Properties props = base(key);
        return switch (e.id()) {
            case "ghe_dau" -> new SeatBlock(props, sh, 0.56);
            case "ghe_dau_tre" -> new SeatBlock(props, sh, 0.72);
            case "ghe_tua" -> new SeatBlock(props, sh, 0.65);
            case "ghe_tre" -> new SeatBlock(props, sh, 0.6);
            case "bo_ban_ghe" -> new BanGheBlock(props, sh, shapes(2, 0, 2, 14, 16, 14), shapes(0, 0, 0, 16, 15, 16));
            case "ghe_dai" -> new BenchBlock(props, sh, 0.62);
            case "choung_tre" -> new NapBlock(props, sh, shapes(0, 0, 0, 16, 8, 16), shapes(0, 0, 0, 16, 8, 16), 0.5);
            case "phan_go" -> new NapBlock(props, sh, shapes(0, 0, 0, 16, 8, 16), shapes(0, 0, 0, 16, 8, 16), 0.5);
            case "lu_gom" -> new LuGomBlock(props, sh);
            case "bat_dua" -> new TrayBlock.Plain(props, sh);
            case "am_chen" -> new TrayBlock.Tea(props, sh);
            case "vong", "vong_xanh", "vong_hoa", "vong_la", "vong_luoi" -> new HammockBlock(props, sh);
            case "den_dau" -> new LampBlock(props.lightLevel(s -> s.getValue(LampBlock.LIT) ? 14 : 0), sh);
            case "ban_tho" -> new AltarBlock(props, sh);
            case "ban_tre" -> new TableJoinBlock(props, sh);
            case "ro_tre" -> new BasketBlock(props, sh);
            case "ban_tra" -> new PerkBlock(props, sh, PerkBlock.Kind.TEA);
            case "mam_com" -> new PerkBlock(props, sh, PerkBlock.Kind.MEAL);
            case "tho_ngoc" -> new PerkBlock(props, sh, PerkBlock.Kind.RABBIT);
            case "trong_ech" -> new PerkBlock(props, sh, PerkBlock.Kind.DRUM);
            case "cay_dao", "canh_dao" -> new BlossomBlock(props, sh, true);
            case "cay_mai", "canh_mai" -> new BlossomBlock(props, sh, false);
            case "noi_nau" -> new BigPotBlock(props, sh);
            case "noi_dat" -> new ClayPotBlock(props, sh, PotBlock.Kind.DAT);
            case "noi_lau" -> new ClayPotBlock(props, sh, PotBlock.Kind.LAU);
            case "ban_che_tao" -> new TableBlock(props, sh);
            case "lich" -> new LichBlock(props, sh);
            case "cui" -> new CuiBlock(props.lightLevel(s -> CuiBlock.burning(s) ? 13 : 0).dynamicShape(), sh);
            case "co_dat" -> new FlagBlock(props, sh);
            case "cau_doi", "chu_phuc", "chu_loc", "chu_tho" -> new ScrollBlock(props, sh);
            case "long_den" -> new LanternBlock(props.lightLevel(s -> 13), sh);
            case "ca_kho_dat" -> new FoodDatBlock.Kho(props, sh, e.id());
            case "ca_phe_dat" -> new FoodDatBlock.Coffee(props, sh, e.id());
            case "nuoc_mia_dat", "che_ba_mau_dat", "suong_sao_dat", "ruou_nep_dat" -> new FoodDatBlock.Drink(props, sh, e.id());
            default -> FoodDatBlock.isDish(e.id()) ? new FoodDatBlock(props, sh, e.id()) : new DecorBlock(props, sh);
        };
    }

    public static void init() {
        for (Decor.Entry e : Decor.LIST) {
            Identifier id = VietNam.id(e.id());
            ResourceKey<Block> bkey = ResourceKey.create(Registries.BLOCK, id);
            ResourceKey<Item> ikey = ResourceKey.create(Registries.ITEM, id);
            Block block = Registry.register(BuiltInRegistries.BLOCK, id, make(e, bkey));
            BLOCKS.put(e.id(), block);
            Item item = Registry.register(BuiltInRegistries.ITEM, id,
                    new BlockItem(block, new Item.Properties().setId(ikey).useBlockDescriptionPrefix()));
            ITEMS.add(item);
            ITEM_BY_ID.put(e.id(), item);
        }
        FlagBlock.register(BLOCKS.get("co_dat"));
        SwayBlockEntity.register(BLOCKS.values().stream()
                .filter(b -> b instanceof HammockBlock || b instanceof LanternBlock || b instanceof ScrollBlock)
                .toArray(Block[]::new));
        Identifier tabId = VietNam.id("decor");
        Registry.register(BuiltInRegistries.CREATIVE_MODE_TAB, tabId,
                CreativeModeTab.builder(CreativeModeTab.Row.TOP, 0)
                        .title(Component.translatable("itemGroup.vn4"))
                        .icon(() -> new ItemStack(ITEMS.get(0)))
                        .displayItems((params, output) -> {
                            for (Item i : ITEMS) {
                                output.accept(i);
                            }
                            for (Item i : ViItems.ITEMS) {
                                output.accept(i);
                            }
                        })
                        .build());
        VietNam.LOGGER.info("Da dang ky {} khoi trang tri that", ITEMS.size());
    }

    /** Hộp va chạm theo px (0..16), xoay theo hướng mặt trước. Hướng bắc = mô hình gốc. */
    private static Map<Direction, VoxelShape> shapes(Decor.Entry e) {
        return shapes(e.x0(), e.y0(), e.z0(), e.x1(), e.y1(), e.z1());
    }

    static Map<Direction, VoxelShape> shapes(double x0, double y0, double z0, double x1, double y1, double z1) {
        Map<Direction, VoxelShape> m = new EnumMap<>(Direction.class);
        m.put(Direction.NORTH, box(x0, z0, x1, z1, y0, y1, 0));
        m.put(Direction.EAST, box(x0, z0, x1, z1, y0, y1, 1));
        m.put(Direction.SOUTH, box(x0, z0, x1, z1, y0, y1, 2));
        m.put(Direction.WEST, box(x0, z0, x1, z1, y0, y1, 3));
        return m;
    }

    /** Xoay hộp (x0..x1, z0..z1) theo chiều kim đồng hồ nhìn từ trên xuống, k lần 90 độ, quanh tâm (8,8). */
    private static VoxelShape box(double x0, double z0, double x1, double z1, double y0, double y1, int k) {
        double ax = x0, az = z0, bx = x1, bz = z1;
        for (int i = 0; i < k; i++) {
            double nx0 = 16 - bz, nx1 = 16 - az, nz0 = ax, nz1 = bx;
            ax = nx0; bx = nx1; az = nz0; bz = nz1;
        }
        return Shapes.box(ax / 16.0, y0 / 16.0, az / 16.0, bx / 16.0, y1 / 16.0, bz / 16.0);
    }
}
