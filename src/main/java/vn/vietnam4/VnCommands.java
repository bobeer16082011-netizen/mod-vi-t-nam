package vn.vietnam4;

import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.builder.LiteralArgumentBuilder;

import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.entity.FakePlayer;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;

/**
 * Lệnh /vn4 (quyền quản trị): datapack gọi sang Java để nấu ăn và bật/tắt ngủ võng.
 * Lệnh /vn4test chỉ có khi chạy với -Dvn4.test=true (kiểm thử trên máy chủ).
 */
final class VnCommands {
    private static final int RANGE = 8;

    private VnCommands() {}

    static void init() {
        CommandRegistrationCallback.EVENT.register((dispatcher, ctx, selection) -> {
            LiteralArgumentBuilder<CommandSourceStack> root = Commands.literal("vn4")
                    .requires(Commands.hasPermission(Commands.LEVEL_GAMEMASTERS));
            root.then(Commands.literal("pot")
                    .then(Commands.literal("check")
                            .then(Commands.argument("dish", StringArgumentType.word())
                                    .executes(c -> potCheck(c.getSource(), StringArgumentType.getString(c, "dish")))))
                    .then(Commands.literal("begin")
                            .then(Commands.argument("dish", StringArgumentType.word())
                                    .then(Commands.argument("n", IntegerArgumentType.integer(1, 8))
                                            .executes(c -> potBegin(c.getSource(), StringArgumentType.getString(c, "dish"),
                                                    IntegerArgumentType.getInteger(c, "n")))))));
            root.then(Commands.literal("vongskip")
                    .then(Commands.literal("on").executes(c -> vongSkip(c.getSource(), true)))
                    .then(Commands.literal("off").executes(c -> vongSkip(c.getSource(), false))));
            dispatcher.register(root);

            if (Boolean.getBoolean("vn4.test")) {
                registerTests(dispatcher);
            }
        });
    }

    // ---- nấu ăn ----

    private record Scan(BlockPos idle, BlockPos busy, boolean busyReady) {}

    private static Scan scan(ServerLevel level, Vec3 at, Block block) {
        BlockPos c = BlockPos.containing(at);
        BlockPos idle = null;
        BlockPos busy = null;
        boolean busyReady = false;
        double bi = Double.MAX_VALUE;
        double bb = Double.MAX_VALUE;
        BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        for (int dx = -RANGE; dx <= RANGE; dx++) {
            for (int dy = -RANGE; dy <= RANGE; dy++) {
                for (int dz = -RANGE; dz <= RANGE; dz++) {
                    p.set(c.getX() + dx, c.getY() + dy, c.getZ() + dz);
                    BlockState s = level.getBlockState(p);
                    if (!s.is(block)) {
                        continue;
                    }
                    double d = at.distanceToSqr(p.getX() + 0.5, p.getY() + 0.5, p.getZ() + 0.5);
                    if (s.getValue(PotBlock.DISH) == 0) {
                        if (d < bi) {
                            bi = d;
                            idle = p.immutable();
                        }
                    } else if (d < bb) {
                        bb = d;
                        busy = p.immutable();
                        busyReady = s.getValue(PotBlock.READY);
                    }
                }
            }
        }
        return new Scan(idle, busy, busyReady);
    }

    private static Block potFor(Dishes.Dish d) {
        return DecorBlocks.BLOCKS.get(d.id().equals("ca_kho") ? "noi_dat" : "noi_nau");
    }

    /** Có nồi đúng loại, đang trống ở gần không? Trả 1 nếu có; nếu không thì báo người chơi và trả 0. */
    private static int potCheck(CommandSourceStack src, String dish) {
        Dishes.Dish d = Dishes.byId(dish);
        if (d == null) {
            return 0;
        }
        Scan s = scan(src.getLevel(), src.getPosition(), potFor(d));
        if (s.idle() != null) {
            return 1;
        }
        ServerPlayer p = src.getPlayer();
        if (p != null) {
            if (s.busy() == null) {
                String need = d.id().equals("ca_kho") ? "Nồi đất" : "Nồi nấu";
                Fx.say(p, "Không có " + need + " ở gần bạn (trong " + RANGE + " ô). Hãy đứng gần nồi rồi chọn món.", ChatFormatting.GRAY);
            } else if (s.busyReady()) {
                Fx.say(p, "Nồi đang có món đã chín. Hãy chuột phải vào nồi để lấy món ra trước.", ChatFormatting.GRAY);
            } else {
                Fx.say(p, "Nồi đang nấu món khác, hãy đợi món chín nhé.", ChatFormatting.GRAY);
            }
            Fx.sound(src.getLevel(), p.blockPosition(), SoundEvents.VILLAGER_NO, 1.0f, 1.0f);
        }
        return 0;
    }

    private static int potBegin(CommandSourceStack src, String dish, int n) {
        Dishes.Dish d = Dishes.byId(dish);
        if (d == null) {
            return 0;
        }
        ServerLevel level = src.getLevel();
        Scan s = scan(level, src.getPosition(), potFor(d));
        if (s.idle() == null) {
            return 0;
        }
        PotBlock.begin(level, s.idle(), level.getBlockState(s.idle()), d, n);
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
                .then(Commands.literal("seats").executes(c -> Seats.count(c.getSource().getServer())))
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
