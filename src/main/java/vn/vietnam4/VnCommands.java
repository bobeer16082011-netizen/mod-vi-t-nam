package vn.vietnam4;

import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.builder.LiteralArgumentBuilder;
import com.mojang.brigadier.exceptions.CommandSyntaxException;

import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.entity.FakePlayer;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.coordinates.BlockPosArgument;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.ChatFormatting;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.ClickEvent;
import net.minecraft.network.chat.HoverEvent;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.network.chat.Style;
import net.minecraft.server.MinecraftServer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.context.UseOnContext;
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
            root.then(Commands.literal("donsach").executes(c -> {
                int n = Legacy.cleanup(c.getSource().getServer());
                c.getSource().sendSuccess(() -> Component.literal("Đã dọn " + n + " thực thể của bản datapack cũ và các bảng điểm cũ."), true);
                return n;
            }));
            root.then(Commands.literal("phaohoa")
                    .then(Commands.literal("bat").executes(c -> phaoHoa(c.getSource(), true)))
                    .then(Commands.literal("tat").executes(c -> phaoHoa(c.getSource(), false))));
            dispatcher.register(root);

            registerPlayerCommands(dispatcher);

            if (Boolean.getBoolean("vn4.test")) {
                registerTests(dispatcher);
            }
        });
    }

    // ---- lệnh cho người chơi (thay cho các /trigger của datapack cũ) ----

    @FunctionalInterface
    private interface PlayerAction {
        void run(ServerLevel level, ServerPlayer p) throws CommandSyntaxException;
    }

    private static com.mojang.brigadier.Command<CommandSourceStack> player(PlayerAction a) {
        return c -> {
            ServerPlayer p = c.getSource().getPlayerOrException();
            a.run(c.getSource().getLevel(), p);
            return 1;
        };
    }

    private static void both(com.mojang.brigadier.CommandDispatcher<CommandSourceStack> d, String name,
                             com.mojang.brigadier.Command<CommandSourceStack> cmd) {
        d.register(Commands.literal(name).executes(cmd));
    }

    private static void registerPlayerCommands(com.mojang.brigadier.CommandDispatcher<CommandSourceStack> d) {
        d.register(Commands.literal("viet").executes(player((lv, p) -> menu(p))));
        both(d, "lich", player((lv, p) -> {
            Fx.sound(lv, p.blockPosition(), SoundEvents.BOOK_PAGE_TURN, 1.0f, 1.0f);
            Fest.info(lv.getServer(), p);
        }));
        both(d, "quale", player((lv, p) -> Fest.claim(p, lv.getServer())));
        both(d, "lixi", player((lv, p) -> openLiXi(lv, p)));
        both(d, "sotay", player((lv, p) -> LiXiItem.give(p, ViItems.stack("so_tay", 1))));
        both(d, "sachct", player((lv, p) -> {
            LiXiItem.give(p, ViItems.stack("sach_ct", 1));
            Fx.bar(p, "Đã nhận Sách Công Thức Việt Nam", ChatFormatting.GOLD);
        }));
        both(d, "chetao", player((lv, p) -> {
            LiXiItem.give(p, ViItems.stack("ban_che_tao", 1));
            Fx.bar(p, "Đã nhận Bàn chế tạo Việt Nam: đặt xuống rồi chuột phải để chế tạo", ChatFormatting.GOLD);
        }));
        d.register(Commands.literal("lehoi")
                .then(Commands.argument("so", IntegerArgumentType.integer(1, 5)).executes(c -> {
                    int n = IntegerArgumentType.getInteger(c, "so");
                    Fest.force(c.getSource().getServer(), n);
                    c.getSource().sendSuccess(() -> Component.literal("Đã bật lễ hội thử cho mọi người. Quà sẽ phát trong vài giây. "
                            + "Tắt: /lehoi tat"), false);
                    return 1;
                }))
                .then(Commands.literal("tat").executes(c -> {
                    Fest.forced = 0;
                    c.getSource().sendSuccess(() -> Component.literal("Đã tắt lễ hội thử."), false);
                    return 1;
                }))
                .executes(c -> {
                    c.getSource().sendSuccess(() -> Component.literal("Thử lễ hội: /lehoi 1 (Tết) 2 (Đoan Ngọ) 3 (Trung Thu) "
                            + "4 (Ông Táo) 5 (Giao thừa). Tắt: /lehoi tat"), false);
                    return 1;
                }));
        npcCommand(d, "odo", Npcs.ODO, "Ông đồ");
        npcCommand(d, "thuong", Npcs.THUONG, "Ông bán hàng");
        npcCommand(d, "lan", Npcs.LAN, "Đoàn múa lân");
    }

    private static void npcCommand(com.mojang.brigadier.CommandDispatcher<CommandSourceStack> d, String name, int kind, String who) {
        d.register(Commands.literal(name)
                .then(Commands.literal("ve").executes(player((lv, p) -> {
                    Npcs.leaveAll(lv, kind);
                    Fx.say(p, "Đã mời " + who + " ra về.", ChatFormatting.WHITE);
                })))
                .executes(player((lv, p) -> {
                    if (Npcs.count(lv, kind) > 0) {
                        Fx.say(p, who + " đang ở đâu đó gần đây rồi (nhìn quanh), hoặc gõ /" + name + " ve để mời ra về.",
                                ChatFormatting.GRAY);
                    } else if (!Npcs.summonFront(lv, p, kind)) {
                        Fx.say(p, "Không tìm được chỗ trống gần bạn. Hãy ra chỗ thoáng hơn rồi thử lại.", ChatFormatting.GRAY);
                    }
                })));
    }

    private static void openLiXi(ServerLevel lv, ServerPlayer p) {
        for (ItemStack s : p.getInventory().getNonEquipmentItems()) {
            if ("li_xi".equals(ViItems.idOf(s))) {
                s.shrink(1);
                LiXiItem.open(lv, p);
                return;
            }
        }
        Fx.say(p, "Bạn không có bao lì xì nào. Lì xì nhận được vào dịp Tết (hoặc /lehoi 1 để thử).", ChatFormatting.GRAY);
    }

    private static MutableComponent entry(String text, String cmd, String hover) {
        return Component.literal("  ▸ " + text).withStyle(Style.EMPTY.withColor(ChatFormatting.YELLOW)
                .withClickEvent(new ClickEvent.RunCommand(cmd))
                .withHoverEvent(new HoverEvent.ShowText(Component.literal(hover))));
    }

    private static void menu(ServerPlayer p) {
        p.sendSystemMessage(Component.empty().append(Component.literal("═══ ").withStyle(ChatFormatting.RED))
                .append(Component.literal("VIỆT NAM").withStyle(ChatFormatting.GOLD, ChatFormatting.BOLD))
                .append(Component.literal(" ═══").withStyle(ChatFormatting.RED)));
        p.sendSystemMessage(entry("Nhận thêm Bàn chế tạo Việt Nam", "/chetao",
                "Đặt xuống, chuột phải để chế tạo. Công thức Việt Nam chỉ chế được ở bàn này, hoặc khi cầm Sách Công Thức ở tay trái"));
        p.sendSystemMessage(entry("Lịch lễ hội (còn bao nhiêu ngày)", "/lich", "Xem hôm nay và các lễ hội sắp tới"));
        p.sendSystemMessage(entry("Nhận quà lễ hội hôm nay", "/quale", "Nếu hôm nay có lễ hội mà chưa nhận quà"));
        p.sendSystemMessage(entry("Mở bao lì xì trong túi", "/lixi", "Mở một bao lì xì (cũng có thể chuột phải)"));
        p.sendSystemMessage(entry("Sổ tay Việt Nam (nhận sách)", "/sotay", "Sách giới thiệu đất nước, lịch sử, văn hóa"));
        p.sendSystemMessage(entry("Sách công thức (có hình)", "/sachct", "Mọi công thức, giá hàng, đồ trang trí"));
        p.sendSystemMessage(entry("Thử lễ hội ngay (Trung Thu)", "/lehoi 3",
                "Ép lễ hội để thử quà và pháo hoa: /lehoi 1..5. Tắt: /lehoi tat"));
        p.sendSystemMessage(entry("Gọi Ông đồ đến ngay (thử)", "/odo", "Ông đồ bán chữ Phúc, Lộc, Thọ, câu đối. Bình thường ông tự đến gần Tết"));
        p.sendSystemMessage(entry("Mời Ông đồ ra về", "/odo ve", "Xóa Ông đồ đang ở gần"));
        p.sendSystemMessage(entry("Gọi Ông bán hàng đến ngay (thử)", "/thuong", "Bán rổ, bàn, ghế, võng... Bình thường ông tự ghé khoảng 1 ngày trong 3"));
        p.sendSystemMessage(entry("Mời Ông bán hàng ra về", "/thuong ve", "Xóa Ông bán hàng đang ở gần"));
        p.sendSystemMessage(entry("Gọi Đoàn múa lân đến ngay (thử)", "/lan", "Lân, trống múa 3 phút. Bình thường đoàn tự đến dịp Tết, Trung Thu, Giao thừa"));
        p.sendSystemMessage(entry("Mời Đoàn múa lân ra về", "/lan ve", "Xóa Đoàn múa lân đang ở gần"));
    }

    /** Thử khóa công thức bằng người chơi giả: đặt sẵn kết quả vào ô 0 rồi gọi CraftLock.check. Trả 1 nếu đúng mong đợi. */
    private static int testCraftLock(CommandSourceStack src, int mode) {
        ServerLevel lv = src.getLevel();
        FakePlayer fp = FakePlayer.get(lv);
        net.minecraft.world.inventory.AbstractContainerMenu menu = switch (mode) {
            case 0, 1, 5 -> fp.inventoryMenu;
            case 2 -> new TableBlock.VnMenu(71, fp.getInventory(), lv, BlockPos.ZERO);
            default -> new net.minecraft.world.inventory.CraftingMenu(72, fp.getInventory(),
                    net.minecraft.world.inventory.ContainerLevelAccess.create(lv, BlockPos.ZERO));
        };
        fp.containerMenu = menu;
        fp.setItemInHand(InteractionHand.OFF_HAND, mode == 1 || mode == 4 ? ViItems.stack(CraftLock.BOOK, 1) : ItemStack.EMPTY);
        ItemStack result = mode == 5 ? new ItemStack(Items.STICK) : ViItems.stack("goi_dem", 1);
        menu.getSlot(0).set(result);
        boolean cleared = CraftLock.check(fp, 1000000 + mode * 100);
        boolean kept = !menu.getSlot(0).getItem().isEmpty();
        fp.containerMenu = fp.inventoryMenu;
        fp.setItemInHand(InteractionHand.OFF_HAND, ItemStack.EMPTY);
        fp.inventoryMenu.getSlot(0).set(ItemStack.EMPTY);
        boolean mustClear = mode == 0 || mode == 3;
        VietNam.LOGGER.info("TEST craftlock mode={} cleared={} kept={}", mode, cleared, kept);
        return (mustClear ? cleared && !kept : !cleared && kept) ? 1 : 0;
    }

    private static int phaoHoa(CommandSourceStack src, boolean on) {
        Fest.rockets = on;
        src.sendSuccess(() -> Component.literal(on ? "Đã bật pháo hoa lễ hội." : "Đã tắt pháo hoa lễ hội."), false);
        return 1;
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
                .then(Commands.literal("put")
                        .then(Commands.argument("x", IntegerArgumentType.integer())
                                .then(Commands.argument("y", IntegerArgumentType.integer())
                                        .then(Commands.argument("z", IntegerArgumentType.integer())
                                                .then(Commands.argument("id", StringArgumentType.word())
                                                        .executes(c -> testPut(c.getSource(),
                                                                new BlockPos(IntegerArgumentType.getInteger(c, "x"),
                                                                        IntegerArgumentType.getInteger(c, "y"),
                                                                        IntegerArgumentType.getInteger(c, "z")),
                                                                StringArgumentType.getString(c, "id"))))))))
                .then(Commands.literal("sleep")
                        .then(Commands.argument("x", IntegerArgumentType.integer())
                                .then(Commands.argument("y", IntegerArgumentType.integer())
                                        .then(Commands.argument("z", IntegerArgumentType.integer())
                                                .executes(c -> testSleep(c.getSource(),
                                                        new BlockPos(IntegerArgumentType.getInteger(c, "x"),
                                                                IntegerArgumentType.getInteger(c, "y"),
                                                                IntegerArgumentType.getInteger(c, "z"))))))))
                .then(Commands.literal("carp")
                        .then(Commands.argument("pos", BlockPosArgument.blockPos())
                                .executes(c -> testCarp(c.getSource(), BlockPosArgument.getLoadedBlockPos(c, "pos")))))
                .then(Commands.literal("ritual")
                        .then(Commands.argument("pos", BlockPosArgument.blockPos())
                                .executes(c -> testRitual(c.getSource(), BlockPosArgument.getLoadedBlockPos(c, "pos")))))
                .then(Commands.literal("sleeping").executes(c -> testSleeping(c.getSource())))
                .then(Commands.literal("seats").executes(c -> Seats.count(c.getSource().getServer())))
                .then(Commands.literal("itemcheck").executes(c -> testItems()))
                .then(Commands.literal("npc")
                        .then(Commands.argument("kind", IntegerArgumentType.integer(1, 3))
                                .executes(c -> testNpc(c.getSource(), IntegerArgumentType.getInteger(c, "kind")))))
                .then(Commands.literal("shop")
                        .then(Commands.argument("kind", IntegerArgumentType.integer(1, 2))
                                .executes(c -> Npcs.Shops.offers(IntegerArgumentType.getInteger(c, "kind")).size())))
                .then(Commands.literal("lanclick").executes(c -> testLanClick(c.getSource())))
                .then(Commands.literal("gift")
                        .then(Commands.argument("fest", IntegerArgumentType.integer(1, 5))
                                .executes(c -> testGift(c.getSource(), IntegerArgumentType.getInteger(c, "fest")))))
                .then(Commands.literal("until")
                        .then(Commands.argument("i", IntegerArgumentType.integer(0, 10))
                                .executes(c -> Fest.until(c.getSource().getServer(), Fest.EVENTS[IntegerArgumentType.getInteger(c, "i")]))))
                .then(Commands.literal("info").executes(c -> testInfo(c.getSource())))
                .then(Commands.literal("light")
                        .then(Commands.argument("pos", BlockPosArgument.blockPos()).executes(c -> c.getSource().getLevel()
                                .getBlockState(BlockPosArgument.getLoadedBlockPos(c, "pos")).getLightEmission())))
                .then(Commands.literal("menu").then(Commands.argument("pos", BlockPosArgument.blockPos()).executes(c -> {
                    // người chơi giả của Fabric không mở được bảng thật, nên kiểm tra phần tạo bảng
                    ServerLevel lv = c.getSource().getLevel();
                    BlockPos mp = BlockPosArgument.getLoadedBlockPos(c, "pos");
                    FakePlayer fp = FakePlayer.get(lv);
                    fp.snapTo(mp.getX() + 0.5, mp.getY() + 1.0, mp.getZ() + 3.5);
                    var m = TableBlock.provider(lv, mp).createMenu(1, fp.getInventory(), fp);
                    return m instanceof net.minecraft.world.inventory.CraftingMenu && m.stillValid(fp) ? 1 : 0;
                })))
                .then(Commands.literal("craftlock")
                        .then(Commands.argument("mode", IntegerArgumentType.integer(0, 5))
                                .executes(c -> testCraftLock(c.getSource(), IntegerArgumentType.getInteger(c, "mode")))))
                .then(Commands.literal("npccount")
                        .then(Commands.argument("kind", IntegerArgumentType.integer(1, 3))
                                .executes(c -> Npcs.count(c.getSource().getLevel(), IntegerArgumentType.getInteger(c, "kind")))))
                .then(Commands.literal("leave")
                        .then(Commands.argument("kind", IntegerArgumentType.integer(1, 3)).executes(c -> {
                            Npcs.leaveAll(c.getSource().getLevel(), IntegerArgumentType.getInteger(c, "kind"));
                            return 1;
                        })))
                .then(Commands.literal("figs").executes(c -> Npcs.figureFrame()))
                .then(Commands.literal("dance").executes(c -> NpcActs.drum(c.getSource().getLevel(),
                        BlockPos.containing(c.getSource().getPosition()))))
                .then(Commands.literal("welcome").executes(c -> {
                    FakePlayer fp = FakePlayer.get(c.getSource().getLevel());
                    fp.getInventory().clearContent();
                    Welcome.greet(fp);
                    return testCount(c.getSource(), "ban_che_tao");
                }))
                .then(Commands.literal("ambient").executes(c -> testAmbient(c.getSource())))
                .then(Commands.literal("fest").executes(c -> Fest.current(c.getSource().getServer())))
                .then(Commands.literal("lixi").executes(c -> testLixi(c.getSource())))
                .then(Commands.literal("count")
                        .then(Commands.argument("id", StringArgumentType.word())
                                .executes(c -> testCount(c.getSource(), StringArgumentType.getString(c, "id")))))
                .then(Commands.literal("dish")
                        .then(Commands.argument("pos", BlockPosArgument.blockPos())
                                .then(Commands.argument("id", StringArgumentType.word())
                                        .executes(c -> testDish(c.getSource(), BlockPosArgument.getLoadedBlockPos(c, "pos"),
                                                StringArgumentType.getString(c, "id"))))))
                .then(Commands.literal("nap")
                        .then(Commands.argument("pos", BlockPosArgument.blockPos())
                                .executes(c -> testNap(c.getSource(), BlockPosArgument.getLoadedBlockPos(c, "pos")))))
                .then(Commands.literal("randtick")
                        .then(Commands.argument("pos", BlockPosArgument.blockPos()).executes(c -> c.getSource().getLevel()
                                .getBlockState(BlockPosArgument.getLoadedBlockPos(c, "pos")).isRandomlyTicking() ? 1 : 0)))
                .then(Commands.literal("lichtear").executes(c -> testLichTear(c.getSource())))
                .then(Commands.literal("sitpig").executes(c -> testSitPig(c.getSource()))));
    }

    /** Dùng khối bằng người chơi giả: mode none | flint | fish1 | fish2. Trả 1 nếu khối nhận thao tác. */
    private static int testUse(CommandSourceStack src, BlockPos pos, String mode) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.snapTo(pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 3.5);
        ItemStack stack = switch (mode) {
            case "flint" -> new ItemStack(Items.FLINT_AND_STEEL);
            case "torch" -> new ItemStack(Items.TORCH);
            case "apple" -> new ItemStack(Items.APPLE, 3);
            case "fish1" -> new ItemStack(Items.COD, 1);
            case "fish2" -> new ItemStack(Items.COD, 2);
            case "rawpho" -> ViItems.stack("pho_song", 3);
            case "carp" -> ViItems.stack("ca_chep", 1);
            case "rawsuong" -> ViItems.stack("suong_sao_song", 1);
            case "knife" -> new ItemStack(Items.IRON_SWORD);
            case "chopsticks" -> new ItemStack(DecorBlocks.BLOCKS.get("bat_dua").asItem());
            case "brick" -> new ItemStack(Items.BRICK, 4);
            case "brick2" -> new ItemStack(Items.BRICK, 2);
            default -> ItemStack.EMPTY;
        };
        fp.setItemInHand(InteractionHand.MAIN_HAND, stack);
        fp.setShiftKeyDown(mode.equals("shift"));
        fp.getFoodData().setFoodLevel(10);
        BlockState state = level.getBlockState(pos);
        if (!(state.getBlock() instanceof DecorBlock b)) {
            return 0;
        }
        BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(pos), Direction.UP, pos, false);
        InteractionResult r = b.interact(state, level, pos, fp, InteractionHand.MAIN_HAND, stack, hit);
        return r.consumesAction() ? 1 : 0;
    }

    /** Đặt khối trang trí (id) lên mặt trên khối ở pos như người chơi. Trả 1 nếu đặt được, 0 nếu bị từ chối. */
    private static int testPut(CommandSourceStack src, BlockPos pos, String id) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.snapTo(pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 3.5);
        fp.stopRiding();
        if (!DecorBlocks.ITEM_BY_ID.containsKey(id)) {
            return 0;
        }
        ItemStack stack = new ItemStack(DecorBlocks.ITEM_BY_ID.get(id));
        fp.setItemInHand(InteractionHand.MAIN_HAND, stack);
        BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(pos).add(0.0, 0.5, 0.0), Direction.UP, pos, false);
        stack.useOn(new UseOnContext(fp, InteractionHand.MAIN_HAND, hit));
        return level.getBlockState(pos.above()).is(DecorBlocks.BLOCKS.get(id)) ? 1 : 0;
    }

    /** Cầm cá chép bấm mặt trên khối ở pos. Trả 1 nếu chậu cá hiện ra. */
    private static int testCarp(CommandSourceStack src, BlockPos pos) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.snapTo(pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 3.5);
        fp.setShiftKeyDown(false);
        ItemStack stack = ViItems.stack("ca_chep", 1);
        fp.setItemInHand(InteractionHand.MAIN_HAND, stack);
        BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(pos).add(0.0, 0.5, 0.0), Direction.UP, pos, false);
        stack.useOn(new UseOnContext(fp, InteractionHand.MAIN_HAND, hit));
        return level.getBlockState(pos.above()).is(CaChep.BOWL) ? 1 : 0;
    }

    /** Làm lễ ngay (không chờ chiều tối) ở chậu cá tại pos. */
    private static int testRitual(CommandSourceStack src, BlockPos pos) {
        BlockState state = src.getLevel().getBlockState(pos);
        if (!state.is(CaChep.BOWL) || !state.getValue(CarpBowlBlock.FISH)) {
            return 0;
        }
        return CaChep.startRitual(src.getLevel(), pos, state) ? 1 : 0;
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

    /** Tạo nhóm NPC ngay tại chỗ (không kiểm tra chỗ đứng); trả số thực thể của nhóm. */
    private static int testNpc(CommandSourceStack src, int kind) {
        ServerLevel level = src.getLevel();
        Vec3 at = src.getPosition();
        Npcs.spawn(level, kind, Math.floor(at.x) + 0.5, Math.floor(at.y), Math.floor(at.z) + 0.5, 0.0f);
        int n = Npcs.count(level, kind);
        VietNam.LOGGER.info("TEST npc kind={} tai={} {} {} dem={}", kind, at.x, at.y, at.z, n);
        return n;
    }

    /** Người chơi giả bấm vào Lân: nhận 1 lì xì. */
    private static int testLanClick(CommandSourceStack src) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.getInventory().clearContent();
        Npcs.lanClick(level, fp);
        return testCount(src, "li_xi");
    }

    /** Phát quà lễ hội cho người chơi giả; trả số ô túi có đồ. */
    private static int testGift(CommandSourceStack src, int fest) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.getInventory().clearContent();
        Fest.gift(fp, fest, 424242L + fest);
        return fp.getInventory().getNonEquipmentItems().stream().mapToInt(s -> s.isEmpty() ? 0 : 1).sum();
    }

    /** Chạy thử mọi hiệu ứng lễ hội (hạt, pháo, thỏ, trống) quanh người chơi giả. Không được ném lỗi. */
    private static int testAmbient(CommandSourceStack src) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.snapTo(8.5, 101.0, 8.5);
        int n = 0;
        for (int fest = 1; fest <= 5; fest++) {
            for (int tod : new int[] {1000, 13000, 18010}) {
                Fest.ambient(level, fp, fest, tod);
                n++;
            }
        }
        for (int beat = 0; beat < 4; beat++) {
            Fest.drums(src.getServer(), beat);
        }
        return n;
    }

    private static int testInfo(CommandSourceStack src) {
        FakePlayer fp = FakePlayer.get(src.getLevel());
        Fest.info(src.getServer(), fp);
        return 1;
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

    /** Đặt món ăn (id) lên khối ở pos bằng người chơi giả. 0: không đặt được; 1 + độ hạ thấp nếu đặt được. */
    private static int testDish(CommandSourceStack src, BlockPos pos, String id) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.snapTo(pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 3.5);
        fp.stopRiding();
        ItemStack stack = ViItems.stack(id, 1);
        if (stack.isEmpty() || !(stack.getItem() instanceof DishItem)) {
            return 0;
        }
        fp.setItemInHand(InteractionHand.MAIN_HAND, stack);
        BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(pos).add(0.0, 0.5, 0.0), Direction.UP, pos, false);
        InteractionResult r = stack.useOn(new UseOnContext(fp, InteractionHand.MAIN_HAND, hit));
        BlockState up = level.getBlockState(pos.above());
        if (!r.consumesAction() || !(up.getBlock() instanceof FoodDatBlock)) {
            return 0;
        }
        return 1 + up.getValue(FoodDatBlock.DROP);
    }

    /**
     * Nằm ngủ trưa trên chõng/phản bằng người chơi giả. Trả cờ: +1 đang có đúng 1 người ngủ trưa, +10 có gối cạnh,
     * +100 người chơi đã lên ghế, +1000 khối nhận thao tác. Có gối thì đúng là 1111, không gối là 1100; -1 nếu không phải chõng/phản.
     */
    private static int testNap(CommandSourceStack src, BlockPos pos) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.snapTo(pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 3.5);
        fp.removeVehicle();
        for (int i = 0; i < 70; i++) {
            fp.baseTick();
        }
        BlockState state = level.getBlockState(pos);
        if (!(state.getBlock() instanceof NapBlock b)) {
            return -1;
        }
        BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(pos), Direction.UP, pos, false);
        InteractionResult r = b.interact(state, level, pos, fp, InteractionHand.MAIN_HAND, ItemStack.EMPTY, hit);
        int flags = (Naps.count() == 1 ? 1 : 0) + (NapBlock.hasPillow(level, pos) ? 10 : 0)
                + (fp.isPassenger() ? 100 : 0) + (r.consumesAction() ? 1000 : 0);
        fp.removeVehicle();
        Seats.discardAt(level, new Vec3(pos.getX() + 0.5, pos.getY() + 0.62, pos.getZ() + 0.5));
        Seats.discardAt(level, new Vec3(pos.getX() + 0.5, pos.getY() + 0.53, pos.getZ() + 0.5));
        return flags;
    }

    /**
     * Chõng/phản 2 ô ban đêm: người chơi giả bấm vào (trả 1 nếu khối nhận), rồi thả một con heo nằm ngủ ở nửa HEAD
     * để testSleeping kiểm tra sau vài tick (người chơi giả không tự ngủ được). -1 nếu không phải chõng/phản.
     */
    private static int testSleep(CommandSourceStack src, BlockPos pos) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        fp.snapTo(pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 3.5);
        fp.removeVehicle();
        BlockState state = level.getBlockState(pos);
        if (!(state.getBlock() instanceof NapBlock b)) {
            return -1;
        }
        BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(pos), Direction.UP, pos, false);
        InteractionResult r = b.interact(state, level, pos, fp, InteractionHand.MAIN_HAND, ItemStack.EMPTY, hit);
        BlockPos head = b.headPos(pos, state);
        net.minecraft.world.entity.EntityType<?> type = net.minecraft.core.registries.BuiltInRegistries.ENTITY_TYPE
                .getValue(net.minecraft.resources.Identifier.withDefaultNamespace("pig"));
        if (!(type.create(level, net.minecraft.world.entity.EntitySpawnReason.TRIGGERED)
                instanceof net.minecraft.world.entity.Mob pig)) {
            return -2;
        }
        pig.snapTo(head.getX() + 0.5, head.getY() + 1.0, head.getZ() + 0.5, 0.0f, 0.0f);
        pig.setNoAi(true);
        pig.addTag("t_sleep");
        level.addFreshEntity(pig);
        // nhịp đầu tiên của sinh vật đánh thức mọi giường không phải của game, nên chạy trước rồi mới cho ngủ
        pig.baseTick();
        pig.startSleeping(head);
        return r.consumesAction() ? 1 : 0;
    }

    /** Con heo của testSleep sau vài tick: +1 còn đang ngủ (khối được coi là giường), +10 quay đầu đúng hướng. */
    private static int testSleeping(CommandSourceStack src) {
        for (Entity e : src.getLevel().getAllEntities()) {
            if (e.entityTags().contains("t_sleep") && e instanceof net.minecraft.world.entity.LivingEntity pig) {
                int flags = pig.isSleeping() ? 1 : 0;
                if (pig.getBedOrientation() == Direction.SOUTH) {
                    flags += 10;
                }
                pig.discard();
                return flags;
            }
        }
        return -1;
    }

    /** Xé lịch hai lần liền: lần đầu xé được (10), lần hai thì không (0), cộng 100 nếu bảng điểm Phúc Lộc đã có. */
    private static int testLichTear(CommandSourceStack src) {
        ServerLevel level = src.getLevel();
        FakePlayer fp = FakePlayer.get(level);
        int a = LichBlock.tear(level, fp) ? 10 : 0;
        int b = LichBlock.tear(level, fp) ? 1 : 0;
        int c = src.getServer().getScoreboard().getObjective(PhucLoc.OBJ) != null ? 100 : 0;
        return a + b + c;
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
