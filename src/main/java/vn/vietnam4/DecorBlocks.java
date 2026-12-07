package vn.vietnam4;

import java.util.ArrayList;
import java.util.EnumMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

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

    /** Các loại võng: có cột, cột biến mất khi buộc vào gỗ (xem HammockBlock). */
    private static final Set<String> HAMMOCKS = Set.of("vong", "vong_xanh", "vong_hoa", "vong_la", "vong_luoi");

    private DecorBlocks() {}

    public static void init() {
        for (Decor.Entry e : Decor.LIST) {
            Identifier id = VietNam.id(e.id());
            ResourceKey<Block> bkey = ResourceKey.create(Registries.BLOCK, id);
            ResourceKey<Item> ikey = ResourceKey.create(Registries.ITEM, id);
            BlockBehaviour.Properties props = BlockBehaviour.Properties.of()
                    .setId(bkey).strength(0.6f).sound(SoundType.WOOD).noOcclusion();
            Block block = Registry.register(BuiltInRegistries.BLOCK, id, HAMMOCKS.contains(e.id())
                    ? new HammockBlock(props, shapes(e), e.id())
                    : new DecorBlock(props, shapes(e), e.id(), e.mode() == 2));
            Item item = Registry.register(BuiltInRegistries.ITEM, id,
                    new BlockItem(block, new Item.Properties().setId(ikey).useBlockDescriptionPrefix()));
            ITEMS.add(item);
        }
        Identifier tabId = VietNam.id("decor");
        Registry.register(BuiltInRegistries.CREATIVE_MODE_TAB, tabId,
                CreativeModeTab.builder(CreativeModeTab.Row.TOP, 0)
                        .title(Component.translatable("itemGroup.vn4"))
                        .icon(() -> new ItemStack(ITEMS.get(0)))
                        .displayItems((params, output) -> {
                            for (Item i : ITEMS) {
                                output.accept(i);
                            }
                        })
                        .build());
        VietNam.LOGGER.info("Da dang ky {} khoi trang tri that", ITEMS.size());
    }

    /** Hộp va chạm theo px (0..16), xoay theo hướng mặt trước. Hướng bắc = mô hình gốc. */
    private static Map<Direction, VoxelShape> shapes(Decor.Entry e) {
        Map<Direction, VoxelShape> m = new EnumMap<>(Direction.class);
        m.put(Direction.NORTH, box(e.x0(), e.z0(), e.x1(), e.z1(), e.y0(), e.y1(), 0));
        m.put(Direction.EAST, box(e.x0(), e.z0(), e.x1(), e.z1(), e.y0(), e.y1(), 1));
        m.put(Direction.SOUTH, box(e.x0(), e.z0(), e.x1(), e.z1(), e.y0(), e.y1(), 2));
        m.put(Direction.WEST, box(e.x0(), e.z0(), e.x1(), e.z1(), e.y0(), e.y1(), 3));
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
