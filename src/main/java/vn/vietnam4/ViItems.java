package vn.vietnam4;

import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import com.google.gson.JsonElement;
import com.google.gson.JsonParser;
import com.mojang.serialization.JsonOps;

import it.unimi.dsi.fastutil.ints.IntList;
import net.minecraft.ChatFormatting;
import net.minecraft.core.Holder;
import net.minecraft.core.Registry;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.Style;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.FireworkRocketItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.ItemUseAnimation;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.component.Consumable;
import net.minecraft.world.item.component.FireworkExplosion;
import net.minecraft.world.item.component.Fireworks;
import net.minecraft.world.item.component.ItemLore;
import net.minecraft.world.item.component.WrittenBookContent;
import net.minecraft.world.item.consume_effects.ApplyStatusEffectsConsumeEffect;

import vn.vietnam4.item.BatComItem;
import vn.vietnam4.item.DoiDuaItem;

/**
 * Các vật phẩm Java (nguyên liệu, món ăn, sách, lì xì...). Dữ liệu từng món nằm trong ItemData.java
 * (do tools/gen_items.py sinh ra); ở đây chỉ đổi dữ liệu thành vật phẩm thật.
 */
public final class ViItems {
    public static final List<Item> ITEMS = new ArrayList<>();
    public static final Map<String, Item> BY_ID = new HashMap<>();

    /** Hình 3D của NPC (Ông đồ, Ông bán hàng, Lân) và chiếu: chỉ dùng làm mô hình trong item display. */
    static final String[] PROPS = {"chieu",
        "npc_odo", "npc_odo_1", "npc_odo_2", "npc_odo_3",
        "npc_thuong", "npc_thuong_1", "npc_thuong_2", "npc_thuong_3",
        "lan_dance", "lan_dance_1", "lan_dance_2", "lan_dance_3",
        "lan_nhac", "lan_nhac_1", "lan_nhac_2", "lan_nhac_3",
        "lan_dia", "lan_dia_1", "lan_dia_2", "lan_dia_3"};

    private ViItems() {}

    static void init() {
        for (ItemData.Def d : ItemData.LIST) {
            Identifier id = VietNam.id(d.id());
            ResourceKey<Item> key = ResourceKey.create(Registries.ITEM, id);
            Item.Properties p = new Item.Properties().setId(key).useItemDescriptionPrefix();
            p.component(DataComponents.ITEM_NAME,
                    Component.translatable("item.vn4." + d.id()).withStyle(ChatFormatting.valueOf(d.color())));
            if (d.lore().length > 0) {
                List<Component> lore = new ArrayList<>();
                int firstDark = d.lore().length - d.dark();
                for (int i = 0; i < d.lore().length; i++) {
                    ChatFormatting c = i >= firstDark ? ChatFormatting.DARK_GRAY : ChatFormatting.GRAY;
                    lore.add(Component.literal(d.lore()[i]).withStyle(Style.EMPTY.withColor(c).withItalic(false)));
                }
                p.component(DataComponents.LORE, new ItemLore(lore));
            }
            if (d.nutrition() >= 0) {
                p.food(new FoodProperties(d.nutrition(), d.saturation(), d.always()), consumable(d));
            }
            if (d.glint()) {
                p.component(DataComponents.ENCHANTMENT_GLINT_OVERRIDE, true);
            }
            if (d.stack() > 0) {
                p.stacksTo(d.stack());
            }
            if (d.head()) {
                p.equippable(EquipmentSlot.HEAD);
            }
            Item item = switch (d.kind()) {
                case "book" -> new VnBookItem(p.component(DataComponents.WRITTEN_BOOK_CONTENT, loadBook(d.id())));
                case "firework" -> new FireworkRocketItem(p.component(DataComponents.FIREWORKS, new Fireworks(2,
                        List.of(new FireworkExplosion(FireworkExplosion.Shape.LARGE_BALL,
                                IntList.of(16711680, 16766720), IntList.of(16766720), true, true)))));
                case "lixi" -> new LiXiItem(p);
                case "doidua" -> new DoiDuaItem(p);
                case "batcom" -> new BatComItem(p.usingConvertsTo(Items.BOWL));
                case "chen" -> new Item(p.usingConvertsTo(BY_ID.get("chen_trong")));
                default -> d.id().equals("ca_chep") ? new CarpItem(p)
                        // niêu cá kho không ăn thẳng từ tay (nutrition -1) nhưng vẫn đặt xuống được
                        : d.id().equals("ca_kho") || d.nutrition() >= 0 && !d.id().endsWith("_mieng")
                                && FoodDatBlock.isDish(d.id() + "_dat") ? new DishItem(p, d.id()) : new Item(p);
            };
            Registry.register(BuiltInRegistries.ITEM, id, item);
            ITEMS.add(item);
            BY_ID.put(d.id(), item);
        }
        for (String id : PROPS) {
            // đạo cụ cho hình 3D của khách ghé thăm: không hiện trong thẻ sáng tạo
            Identifier pid = VietNam.id(id);
            ResourceKey<Item> pkey = ResourceKey.create(Registries.ITEM, pid);
            Item item = Registry.register(BuiltInRegistries.ITEM, pid, new Item(new Item.Properties().setId(pkey).useItemDescriptionPrefix()));
            BY_ID.put(id, item);
        }
        VietNam.LOGGER.info("Da dang ky {} vat pham Java", ITEMS.size());
    }

    private static Consumable consumable(ItemData.Def d) {
        boolean drink = d.anim().equals("drink");
        Consumable.Builder b = Consumable.builder()
                .consumeSeconds(d.secs())
                .animation(drink ? ItemUseAnimation.DRINK : ItemUseAnimation.EAT);
        if (drink) {
            b.sound(SoundEvents.GENERIC_DRINK);
        }
        if (!d.effects().isEmpty()) {
            b.onConsume(new ApplyStatusEffectsConsumeEffect(effectList(d.effects())));
        }
        return b.build();
    }

    /** "speed:2400:0;haste:2400:0" -> danh sách hiệu ứng. */
    static List<MobEffectInstance> effectList(String spec) {
        List<MobEffectInstance> list = new ArrayList<>();
        for (String e : spec.split(";")) {
            String[] f = e.split(":");
            list.add(new MobEffectInstance(effect(f[0]), Integer.parseInt(f[1]), Integer.parseInt(f[2])));
        }
        return list;
    }

    /** Cho người chơi các hiệu ứng của một món (dùng khi ăn từng phần món đặt bàn). */
    static void applyEffects(Player p, String spec) {
        for (MobEffectInstance i : effectList(spec)) {
            p.addEffect(i);
        }
    }

    private static Holder<MobEffect> effect(String name) {
        return switch (name) {
            case "speed" -> MobEffects.SPEED;
            case "haste" -> MobEffects.HASTE;
            case "regeneration" -> MobEffects.REGENERATION;
            case "resistance" -> MobEffects.RESISTANCE;
            case "fire_resistance" -> MobEffects.FIRE_RESISTANCE;
            case "luck" -> MobEffects.LUCK;
            default -> throw new IllegalArgumentException("Hieu ung la: " + name);
        };
    }

    private static WrittenBookContent loadBook(String id) {
        try (InputStream in = ViItems.class.getResourceAsStream("/vn4_books/" + id + ".json")) {
            if (in == null) {
                throw new IllegalStateException("Thieu file sach vn4_books/" + id + ".json");
            }
            JsonElement j = JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8));
            return WrittenBookContent.CODEC.parse(JsonOps.INSTANCE, j)
                    .resultOrPartial(msg -> VietNam.LOGGER.error("Sach {} loi: {}", id, msg))
                    .orElseThrow(() -> new IllegalStateException("Khong doc duoc sach " + id));
        } catch (java.io.IOException e) {
            throw new IllegalStateException(e);
        }
    }

    // ---- tiện ích cho các khối / sự kiện khác ----

    public static ItemStack stack(String id, int n) {
        Item i = BY_ID.get(id);
        if (i == null) {
            i = DecorBlocks.ITEM_BY_ID.get(id);
        }
        return i == null ? ItemStack.EMPTY : new ItemStack(i, n);
    }

    /** id của vật phẩm vn4 (không có tiền tố), hoặc null nếu không phải vật phẩm của mod. */
    static String idOf(ItemStack s) {
        Identifier k = BuiltInRegistries.ITEM.getKey(s.getItem());
        return k != null && k.getNamespace().equals(VietNam.NS) ? k.getPath() : null;
    }

    /** Nếu là món SỐNG (xxx_song) của một món nấu được thì trả món đó. */
    /** Món chiên không nấu ở Nồi nấu mà chiên trên chảo, lửa trại hoặc lò. */
    static boolean isFried(ItemStack s) {
        String id = idOf(s);
        return "nem_ran_song".equals(id) || "banh_xeo_song".equals(id);
    }

    static Dishes.Dish rawDish(ItemStack s) {
        String id = idOf(s);
        if (id == null || !id.endsWith("_song") || isFried(s)) {
            return null;
        }
        return Dishes.byId(id.substring(0, id.length() - 5));
    }
}
