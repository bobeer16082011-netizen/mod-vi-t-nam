package vn.vietnam4;

import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.builder.LiteralArgumentBuilder;

import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.entity.FakePlayer;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;

/**
 * Lệnh /vn4 (quyền quản trị): bật/tắt ngủ võng.
 * Lệnh /vn4test chỉ có khi chạy với -Dvn4.test=true (kiểm thử trên máy chủ).
 */
final class VnCommands {
    private VnCommands() {}

    static void init() {
        CommandRegistrationCallback.EVENT.register((dispatcher, ctx, selection) -> {
            LiteralArgumentBuilder<CommandSourceStack> root = Commands.literal("vn4")
                    .requires(Commands.hasPermission(Commands.LEVEL_GAMEMASTERS));
            root.then(Commands.literal("vongskip")
                    .then(Commands.literal("on").executes(c -> vongSkip(c.getSource(), true)))
                    .then(Commands.literal("off").executes(c -> vongSkip(c.getSource(), false))));
            dispatcher.register(root);

            if (Boolean.getBoolean("vn4.test")) {
                registerTests(dispatcher);
            }
        });
    }

    private static int vongSkip(CommandSourceStack src, boolean on) {
        Sleepers.skipNight = on;
        src.sendSuccess(() -> Component.literal(on
                ? "Đã bật: mọi người cùng nằm võng ban đêm thì qua đêm."
                : "Đã tắt: nằm võng ban đêm không qua đêm."), false);
        return 1;
    }

    // ---- thử nghiệm trên máy chủ (chỉ với -Dvn4.test=true) ----

    private static void registerTests(com.mojang.brigadier.CommandDispatcher<CommandSourceStack> dispatcher) {
        dispatcher.register(Commands.literal("vn4test")
                .requires(Commands.hasPermission(Commands.LEVEL_GAMEMASTERS))
                .then(Commands.literal("use")
                        .then(Commands.argument("x", IntegerArgumentType.integer())
                                .then(Commands.argument("y", IntegerArgumentType.integer())
                                        .then(Commands.argument("z", IntegerArgumentType.integer())
                                                .then(Commands.argument("mode", StringArgumentType.word())
                                                        .executes(c -> testUse(c.getSource(),
                                                                new BlockPos(IntegerArgumentType.getInteger(c, "x"),
                                                                        IntegerArgumentType.getInteger(c, "y"),
                                                                        IntegerArgumentType.getInteger(c, "z")),
                                                                StringArgumentType.getString(c, "mode"))))))))
                .then(Commands.literal("seats").executes(c -> Seats.count(c.getSource().getServer())))
                .then(Commands.literal("itemcheck").executes(c -> testItems()))
                .then(Commands.literal("lixi").executes(c -> testLixi(c.getSource())))
                .then(Commands.literal("count")
                        .then(Commands.argument("id", StringArgumentType.word())
                                .executes(c -> testCount(c.getSource(), StringArgumentType.getString(c, "id")))))
                .then(Commands.literal("sitpig").executes(c -> testSitPig(c.getSource()))));
    }

    /** Dùng khối bằng người chơi giả: mode none | flint | fish1 | fish2. Trả 1 nếu khối nhận thao tác. */
    private static int testUse(CommandSourceStack src, BlockPos pos, String mode) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.snapTo(pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 3.5);
        ItemStack stack = switch (mode) {
            case "flint" -> new ItemStack(Items.FLINT_AND_STEEL);
            case "fish1" -> new ItemStack(Items.COD, 1);
            case "fish2" -> new ItemStack(Items.COD, 2);
            case "rawpho" -> ViItems.stack("pho_song", 3);
            case "rawsuong" -> ViItems.stack("suong_sao_song", 1);
            default -> ItemStack.EMPTY;
        };
        fp.setItemInHand(InteractionHand.MAIN_HAND, stack);
        BlockState state = level.getBlockState(pos);
        if (!(state.getBlock() instanceof DecorBlock b)) {
            return 0;
        }
        BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(pos), Direction.UP, pos, false);
        InteractionResult r = b.interact(state, level, pos, fp, InteractionHand.MAIN_HAND, stack, hit);
        return r.consumesAction() ? 1 : 0;
    }

    /** Kiểm tra mọi vật phẩm Java đã đăng ký đúng. Trả số lỗi (0 là tốt). */
    private static int testItems() {
        int bad = 0;
        for (ItemData.Def d : ItemData.LIST) {
            ItemStack s = ViItems.stack(d.id(), 1);
            boolean ok = !s.isEmpty() && s.has(DataComponents.ITEM_NAME)
                    && (d.nutrition() < 0 || (s.has(DataComponents.FOOD) && s.has(DataComponents.CONSUMABLE)))
                    && (d.lore().length == 0 || s.has(DataComponents.LORE))
                    && (!d.kind().equals("book") || (s.has(DataComponents.WRITTEN_BOOK_CONTENT)
                            && s.get(DataComponents.WRITTEN_BOOK_CONTENT).pages().size() > 1))
                    && (!d.kind().equals("firework") || s.has(DataComponents.FIREWORKS));
            if (!ok) {
                VietNam.LOGGER.error("TEST vat pham loi: {}", d.id());
                bad++;
            }
        }
        return bad;
    }

    /** Mở một bao lì xì cho người chơi giả; trả số ô túi có đồ. */
    private static int testLixi(CommandSourceStack src) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.getInventory().clearContent();
        LiXiItem.open(level, fp);
        return fp.getInventory().getNonEquipmentItems().stream().mapToInt(s -> s.isEmpty() ? 0 : 1).sum();
    }

    /** Đếm vật phẩm vn4:<id> trong túi người chơi giả. */
    private static int testCount(CommandSourceStack src, String id) {
        FakePlayer fp = FakePlayer.get(src.getLevel());
        int n = 0;
        for (ItemStack s : fp.getInventory().getNonEquipmentItems()) {
            if (id.equals(ViItems.idOf(s))) {
                n += s.getCount();
            }
        }
        return n;
    }

    /** Cho con heo có thẻ t_pig ngồi vào chỗ ngay tại vị trí của nó. Trả số ghế hiện có. */
    private static int testSitPig(CommandSourceStack src) {
        ServerLevel level = src.getLevel();
        for (Entity e : level.getAllEntities()) {
            if (e.entityTags().contains("t_pig")) {
                Seats.sit(level, e, e.position());
                break;
            }
        }
        return Seats.count(src.getServer());
    }
}
