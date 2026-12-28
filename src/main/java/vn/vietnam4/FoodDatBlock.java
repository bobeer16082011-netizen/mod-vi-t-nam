package vn.vietnam4;

import java.util.EnumMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ItemParticleOption;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.util.RandomSource;
import net.minecraft.tags.TagKey;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SlabBlock;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.level.block.state.properties.SlabType;
import net.minecraft.world.level.redstone.Orientation;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;
import net.minecraft.world.item.component.CustomModelData;

import vn.vietnam4.item.BatComItem;
import vn.vietnam4.item.DoiDuaItem;

/**
 * Món ăn bày trên bàn (xxx_dat), 3 phần ăn. BITES 0 (đầy) -> 1 -> 2 -> 3 (đĩa trống).
 * DROP hạ thấp món cho khít mặt bàn: 0 khối đầy, 1 bàn trà, 2 mâm cơm, 3 phản/chõng/bộ bàn ghế đơn/slab, 4 bàn gỗ/bàn tre.
 * <ul>
 *   <li>Khung chạm và khung chọn thu nhỏ theo phần còn lại (đã tính sẵn lúc khởi tạo, không tính lại mỗi tick).</li>
 *   <li>Mất mặt bàn bên dưới thì rơi: còn nguyên rơi thành vật phẩm, đã ăn dở vỡ vụn và rơi lại cái bát.</li>
 *   <li>Chuột phải bằng đôi đũa: gắp một phần lên Bát cơm ở tay kia (tối đa 3 miếng), không có bát thì ăn luôn.</li>
 *   <li>Chuột phải: dao cắt miếng mang đi, tay không hoặc cầm đũa thì ăn (đũa x1.25), Shift + chuột phải
 *       vào đĩa trống thì thu bát về túi.</li>
 *   <li>Mỗi lần ăn quét hộp 7x3x7 quanh bàn: đủ 4 món khác nhau còn phần và đang ngồi ghế thì được buff "Mâm Cỗ Sum Vầy".</li>
 * </ul>
 */
public class FoodDatBlock extends DecorBlock {
    public static final IntegerProperty BITES = IntegerProperty.create("bites", 0, 3);
    static final IntegerProperty BITES4 = IntegerProperty.create("bites", 0, 4);
    public static final IntegerProperty DROP = IntegerProperty.create("drop", 0, 4);
    static final double[] DROP_PX = {0.0, 5.3, 10.5, 8.0, 1.5};
    /** Dao: tag vn4:dao gồm dao của Farmer's Delight, Kaleidoscope Cookery và kiếm (chạy cả khi không có hai mod đó). */
    static final TagKey<Item> KNIVES = TagKey.create(Registries.ITEM, VietNam.id("dao"));
    private static final double PLATE_H = 2.0 / 16.0;

    private final String dishId;
    /** Khung theo hướng; chỉ số = drop * 4 + bites. */
    private final Map<Direction, VoxelShape[]> shapeCache = new EnumMap<>(Direction.class);

    public FoodDatBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, String blockId) {
        super(props, shapes);
        this.dishId = blockId.substring(0, blockId.length() - 4);
        this.registerDefaultState(this.defaultBlockState().setValue(bites(), 0).setValue(DROP, 0));
        for (Map.Entry<Direction, VoxelShape> e : shapes.entrySet()) {
            shapeCache.put(e.getKey(), buildShapes(e.getValue(), max()));
        }
    }

    /** Nồi cá kho: 4 suất thay vì 3, ăn vơi dần nhưng nồi giữ nguyên hình. */
    static final class Kho extends FoodDatBlock {
        Kho(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, String blockId) {
            super(props, shapes, blockId);
        }
    }

    IntegerProperty bites() {
        return this instanceof Kho || this instanceof Drink ? BITES4 : BITES;
    }

    int max() {
        return this instanceof Kho || this instanceof Drink ? 4 : 3;
    }

    /** Ly nước thủy tinh: 4 ngụm, mực nước vơi 4 nấc, ly cạn còn đá tan. */
    static class Drink extends FoodDatBlock {
        Drink(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, String blockId) {
            super(props, shapes, blockId);
        }
    }

    /** Cà phê phin: mới đặt xuống thì phin nhỏ giọt 10 giây rồi mới uống được. */
    static final class Coffee extends Drink {
        static final BooleanProperty DRIP = BooleanProperty.create("drip");

        Coffee(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, String blockId) {
            super(props, shapes, blockId);
            this.registerDefaultState(this.defaultBlockState().setValue(DRIP, false));
        }

        @Override
        protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
            super.createBlockStateDefinition(builder);
            builder.add(DRIP);
        }

        @Override
        protected void onPlace(BlockState state, Level level, BlockPos pos, BlockState old, boolean movedByPiston) {
            if (!old.is(this) && !level.isClientSide() && state.getValue(bites()) == 0) {
                level.setBlock(pos, state.setValue(DRIP, true), 3);
                level.scheduleTick(pos, this, 200);
            }
        }

        @Override
        protected void tick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
            if (state.getValue(DRIP)) {
                level.setBlock(pos, state.setValue(DRIP, false), 3);
                Fx.sound(level, pos, SoundEvents.DECORATED_POT_INSERT, 0.7f, 1.4f);
            }
        }

        @Override
        public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
            if (state.getValue(DRIP)) {
                double y = pos.getY() + 0.62 - DROP_PX[state.getValue(DROP)] / 16.0;
                level.addParticle(ParticleTypes.FALLING_HONEY, pos.getX() + 0.5, y, pos.getZ() + 0.5, 0.0, 0.0, 0.0);
            }
        }

        @Override
        protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player,
                                                   BlockHitResult hit) {
            if (state.getValue(DRIP)) {
                if (!level.isClientSide()) {
                    Fx.bar(player, "Phin đang nhỏ giọt, chờ một chút", ChatFormatting.GRAY);
                }
                return InteractionResult.SUCCESS;
            }
            return super.useWithoutItem(state, level, pos, player, hit);
        }
    }

    /** Thu nhỏ khung theo số phần đã ăn (đứng giữa, thấp dần tới mặt đĩa) rồi hạ theo DROP. */
    private VoxelShape[] buildShapes(VoxelShape base, int max) {
        AABB b = base.bounds();
        double cx = (b.minX + b.maxX) / 2.0;
        double cz = (b.minZ + b.maxZ) / 2.0;
        double hx = (b.maxX - b.minX) / 2.0;
        double hz = (b.maxZ - b.minZ) / 2.0;
        double plateTop = Math.min(b.maxY, b.minY + PLATE_H);
        boolean pot = this instanceof Kho || this instanceof Drink;
        VoxelShape[] out = new VoxelShape[DROP_PX.length * (max + 1)];
        for (int drop = 0; drop < DROP_PX.length; drop++) {
            double dy = DROP_PX[drop] / 16.0;
            for (int n = 0; n <= max; n++) {
                double left = pot ? 1.0 : (max - n) / (double) max;
                double wide = pot || n >= max ? 1.0 : 1.0 - 0.12 * n;
                double top = plateTop + (b.maxY - plateTop) * left;
                out[drop * (max + 1) + n] = Shapes.box(cx - hx * wide, b.minY - dy, cz - hz * wide,
                        cx + hx * wide, top - dy, cz + hz * wide);
            }
        }
        return out;
    }

    /** Khối xxx_dat là món ăn (không tính nồi đất noi_dat và cờ co_dat). */
    static boolean isDish(String decorId) {
        return decorId.endsWith("_dat") && !decorId.equals("noi_dat") && !decorId.equals("co_dat");
    }

    String dishId() {
        return dishId;
    }

    /** Độ hạ thấp món theo mặt bên dưới (0..4); -1 nếu không phải mặt bàn. */
    static int dropFor(BlockState s) {
        Block b = s.getBlock();
        if (b == DecorBlocks.BLOCKS.get("ban_go") || b == DecorBlocks.BLOCKS.get("ban_tre")) {
            return 4;
        }
        if (b == DecorBlocks.BLOCKS.get("ban_tra")) {
            return 1;
        }
        if (b == DecorBlocks.BLOCKS.get("phan_go") || b == DecorBlocks.BLOCKS.get("choung_tre")) {
            return 3;
        }
        if (b == DecorBlocks.BLOCKS.get("mam_com")) {
            return 2;
        }
        if (b == DecorBlocks.BLOCKS.get("bo_ban_ghe")) {
            // bản 1 ô là bàn thấp; bản 2 ô thì chỉ nửa bàn mới đặt món được
            return switch (s.getValue(TwoPartBlock.PART)) {
                case SINGLE -> 1;
                case HEAD -> 4;
                case FOOT -> -1;
            };
        }
        if (b instanceof SlabBlock && s.hasProperty(BlockStateProperties.SLAB_TYPE)
                && s.getValue(BlockStateProperties.SLAB_TYPE) == SlabType.BOTTOM) {
            return 3;
        }
        return -1;
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(bites(), DROP);
    }

    /** Đặt cái bày sẵn lên mặt bàn thấp thì tự hạ xuống cho khít, không để món lơ lửng. */
    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        BlockState st = super.getStateForPlacement(ctx);
        BlockPos at = ctx.getClickedPos();
        BlockState below = ctx.getLevel().getBlockState(at.below());
        int drop = this instanceof Kho && below.getBlock() instanceof CuiBlock ? 3 : dropFor(below);
        return st.setValue(DROP, Math.max(0, drop));
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return shapeCache.get(state.getValue(FACING))[state.getValue(DROP) * (max() + 1) + state.getValue(bites())];
    }

    // ---- vật lý: cần có mặt bàn bên dưới ----

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        BlockPos below = pos.below();
        BlockState b = level.getBlockState(below);
        return !b.isAir() && b.getFluidState().isEmpty() && !b.getCollisionShape(level, below).isEmpty();
    }

    @Override
    protected void neighborChanged(BlockState state, Level level, BlockPos pos, Block block, Orientation orientation,
                                   boolean movedByPiston) {
        super.neighborChanged(state, level, pos, block, orientation, movedByPiston);
        if (level instanceof ServerLevel sl && !state.canSurvive(sl, pos)) {
            collapse(sl, pos, state);
        }
    }

    /** Mất mặt bàn: còn nguyên thì rơi thành vật phẩm, ăn dở thì vỡ vụn và rơi lại cái bát. */
    private void collapse(ServerLevel sl, BlockPos pos, BlockState state) {
        if (state.getValue(bites()) == 0) {
            sl.destroyBlock(pos, true);
            return;
        }
        double y = pos.getY() + 0.25 - DROP_PX[state.getValue(DROP)] / 16.0;
        Fx.particles(sl, new ItemParticleOption(ParticleTypes.ITEM, this.asItem()), pos.getX() + 0.5, y, pos.getZ() + 0.5, 8, 0.15, 0.05);
        FeastFoodProperties f = FeastFoodProperties.of(dishId);
        Block.popResource(sl, pos, new ItemStack(f.containerItem().get()));
        sl.destroyBlock(pos, false);
    }

    // ---- tương tác ----

    static boolean isChopsticks(ItemStack s) {
        Block b = DecorBlocks.BLOCKS.get("bat_dua");
        return !s.isEmpty() && (s.getItem() instanceof DoiDuaItem || b != null && s.getItem() == b.asItem());
    }

    private static ItemData.Def def(String id) {
        for (ItemData.Def x : ItemData.LIST) {
            if (x.id().equals(id)) {
                return x;
            }
        }
        return null;
    }

    private boolean isDrink() {
        ItemData.Def d = def(dishId);
        return d != null && d.anim().equals("drink");
    }

    /** Hiệu ứng riêng của một phần món (chưa tính độ no); mult > 1 khi ăn bằng đũa. */
    private static void serving(ServerLevel sl, ServerPlayer sp, String dishId, float mult) {
        for (FeastFoodProperties.Eff e : FeastFoodProperties.of(dishId).effects()) {
            if (sl.getRandom().nextFloat() < e.chance()) {
                MobEffectInstance i = e.effect().get();
                sp.addEffect(new MobEffectInstance(i.getEffect(), Math.round(i.getDuration() * mult), i.getAmplifier()));
            }
        }
        Candy.extra(sp, dishId);
        Banquet.record(sp, dishId);
    }

    /** Ăn xong bát cơm: nhận tác dụng của các miếng trên cơm và buff Cơm Nhà Đầm Ấm. */
    public static void homeMeal(ServerPlayer sp, List<String> pieces) {
        if (!(sp.level() instanceof ServerLevel sl)) {
            return;
        }
        int food = 4;
        for (String id : pieces) {
            serving(sl, sp, id, 1.25f);
            food += FeastFoodProperties.of(id).nutritionPerServing();
        }
        sp.addEffect(new MobEffectInstance(MobEffects.SATURATION, food, 0, false, false));
        sp.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 0));
        Fx.say(sp, "Cơm Nhà Đầm Ấm!", ChatFormatting.GOLD);
    }

    /** Gắp bằng đũa: lên cơm nếu tay kia là Bát cơm, không thì ăn luôn. */
    private InteractionResult pinch(ItemStack sticks, ItemStack bowl, BlockState state, ServerLevel sl, BlockPos pos,
                                    ServerPlayer sp, BlockHitResult hit) {
        if (sp.getCooldowns().isOnCooldown(sticks)) {
            return InteractionResult.SUCCESS_SERVER;
        }
        if (bowl.getItem() instanceof BatComItem && BatComItem.PINCHABLE.contains(dishId)) {
            if (!BatComItem.addPiece(bowl, dishId)) {
                Fx.bar(sp, "Bát đã đầy 3 miếng, ăn cơm đi đã", ChatFormatting.GRAY);
                return InteractionResult.SUCCESS_SERVER;
            }
            int bites = state.getValue(bites()) + 1;
            sl.setBlock(pos, state.setValue(bites(), bites), 3);
            Fx.sound(sl, pos, SoundEvents.WOOD_PLACE, 0.5f, 1.8f);
            Fx.sound(sl, pos, SoundEvents.WOOD_HIT, 0.6f, 2.0f);
            sp.getCooldowns().addCooldown(bowl, 12);
            Fx.bar(sp, bites >= max() ? "Gắp nốt miếng cuối lên cơm" : "Bạn gắp một miếng lên cơm", ChatFormatting.YELLOW);
        } else {
            if (!sp.canEat(FeastFoodProperties.of(dishId).alwaysEdible())) {
                Fx.bar(sp, "Bạn đang no, ăn thêm không nổi", ChatFormatting.GRAY);
                return InteractionResult.SUCCESS_SERVER;
            }
            useWithoutItem(state, sl, pos, sp, hit);
        }
        // đũa hiện miếng đang gắp trong lúc chờ
        sticks.set(DataComponents.CUSTOM_MODEL_DATA, new CustomModelData(List.of(), List.of(), List.of(dishId), List.of()));
        sp.getCooldowns().addCooldown(sticks, 12);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        if (stack.getItem() instanceof DishItem) {
            return InteractionResult.PASS;
        }
        if (dishId.equals("ruou_nep") && "chen_trong".equals(ViItems.idOf(stack)) && state.getValue(bites()) < max()) {
            if (level instanceof ServerLevel sl && player instanceof ServerPlayer sp) {
                sl.setBlock(pos, state.setValue(bites(), state.getValue(bites()) + 1), 3);
                Fx.sound(sl, pos, SoundEvents.BOTTLE_FILL, 0.7f, 1.3f);
                stack.consume(1, sp);
                LiXiItem.give(sp, ViItems.stack("chen_ruou", 1));
            }
            return InteractionResult.SUCCESS;
        }
        boolean sticks = stack.getItem() instanceof DoiDuaItem;
        boolean bowlWithSticks = stack.getItem() instanceof BatComItem && player.getOffhandItem().getItem() instanceof DoiDuaItem;
        if ((sticks || bowlWithSticks) && state.getValue(bites()) < max() && !isDrink()) {
            if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
                return InteractionResult.SUCCESS;
            }
            ItemStack chop = sticks ? stack : player.getOffhandItem();
            ItemStack bowl = !sticks ? stack : hand == InteractionHand.MAIN_HAND ? player.getOffhandItem() : player.getMainHandItem();
            return pinch(chop, bowl, state, sl, pos, sp, hit);
        }
        if (stack.is(KNIVES) && state.getValue(bites()) < max()) {
            return slice(stack, state, level, pos, player, hand);
        }
        return InteractionResult.TRY_WITH_EMPTY_HAND;
    }

    /** Nhánh 1: dao cắt một phần ra miếng mang đi. */
    private InteractionResult slice(ItemStack knife, BlockState state, Level level, BlockPos pos, Player player,
                                    InteractionHand hand) {
        FeastFoodProperties f = FeastFoodProperties.of(dishId);
        if (f.sliceItem() == null) {
            Fx.bar(player, "Món này không cắt miếng được, chuột phải để ăn", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        Item slice = f.sliceItem().get();
        if (slice == null) {
            return InteractionResult.TRY_WITH_EMPTY_HAND;
        }
        sl.setBlock(pos, state.setValue(bites(), state.getValue(bites()) + 1), 3);
        knife.hurtAndBreak(1, player, hand);
        Fx.sound(sl, pos, SoundEvents.SHEEP_SHEAR, 0.8f, 1.2f);
        Block.popResource(sl, pos, new ItemStack(slice));
        Fx.bar(player, "Bạn cắt một miếng mang đi", ChatFormatting.YELLOW);
        return InteractionResult.SUCCESS_SERVER;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
            return InteractionResult.SUCCESS;
        }
        int bites = state.getValue(bites());
        FeastFoodProperties f = FeastFoodProperties.of(dishId);
        if (bites >= max()) {
            // nhánh 3: dọn bàn, Shift + chuột phải thu bát về túi
            if (!sp.isSecondaryUseActive()) {
                Fx.bar(sp, isDrink() ? "Ly đã cạn · Shift + chuột phải để dọn ly" : "Đĩa đã trống · Shift + chuột phải để thu bát",
                        ChatFormatting.GRAY);
                return InteractionResult.SUCCESS_SERVER;
            }
            sl.removeBlock(pos, false);
            Fx.sound(sl, pos, SoundEvents.WOOD_PLACE, 0.6f, 1.0f);
            LiXiItem.give(sp, new ItemStack(f.containerItem().get()));
            Fx.bar(sp, "Bạn đã dọn đĩa trống", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        // nhánh 2: thưởng thức tại bàn
        if (!sp.canEat(f.alwaysEdible())) {
            Fx.bar(sp, "Bạn đang no, ăn thêm không nổi", ChatFormatting.GRAY);
            return InteractionResult.SUCCESS_SERVER;
        }
        boolean chop = isChopsticks(sp.getMainHandItem()) || isChopsticks(sp.getOffhandItem());
        float mult = chop ? 1.25f : 1.0f;
        sp.addEffect(new MobEffectInstance(MobEffects.SATURATION, Math.max(2, Math.round(f.nutritionPerServing() * mult)), 0, false, false));
        serving(sl, sp, dishId, mult);
        boolean drink = isDrink();
        Fx.sound(sl, pos, drink ? SoundEvents.GENERIC_DRINK : SoundEvents.GENERIC_EAT, 0.9f, 1.0f);
        if (chop) {
            Fx.sound(sl, pos, SoundEvents.WOOD_PLACE, 0.5f, 1.8f);
        }
        double y = pos.getY() + 0.25 - DROP_PX[state.getValue(DROP)] / 16.0;
        Fx.particles(sl, new ItemParticleOption(ParticleTypes.ITEM, this.asItem()), pos.getX() + 0.5, y, pos.getZ() + 0.5,
                6 + sl.getRandom().nextInt(3), 0.12, 0.04);
        Fx.particles(sl, ParticleTypes.HAPPY_VILLAGER, pos.getX() + 0.5, y + 0.35, pos.getZ() + 0.5, 3, 0.2, 0.0);
        BlockState next = state.setValue(bites(), bites + 1);
        sl.setBlock(pos, next, 3);
        String done = drink ? "Bạn uống cạn ly · Shift + chuột phải để dọn ly" : "Bạn ăn hết món · Shift + chuột phải để thu bát";
        Fx.bar(sp, bites + 1 >= max() ? done : (drink ? "Bạn uống một ngụm (" : "Bạn ăn một phần (") + (bites + 1) + "/" + max() + ")"
                + (chop && !drink ? " bằng đũa" : ""), ChatFormatting.YELLOW);
        feastSynergy(sl, sp, pos);
        return InteractionResult.SUCCESS_SERVER;
    }

    // ---- cộng hưởng mâm cỗ: chỉ quét đúng một lần lúc người chơi cắn miếng ăn ----

    private static void feastSynergy(ServerLevel level, ServerPlayer sp, BlockPos center) {
        if (!Seats.isSeated(sp)) {
            return;
        }
        Set<String> dishes = new HashSet<>();
        BlockPos.betweenClosedStream(center.offset(-3, -1, -3), center.offset(3, 1, 3)).forEach(p -> {
            BlockState s = level.getBlockState(p);
            if (s.getBlock() instanceof FoodDatBlock fb && s.getValue(fb.bites()) < fb.max()) {
                dishes.add(fb.dishId);
            }
        });
        if (dishes.size() < 4 || !Cooldowns.use(level, sp, "mam_co", 60)) {
            return;
        }
        sp.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 600, 0));
        sp.addEffect(new MobEffectInstance(MobEffects.LUCK, 3600, 0));
        sp.addEffect(new MobEffectInstance(MobEffects.SATURATION, 100, 0));
        double cx = center.getX() + 0.5;
        double cz = center.getZ() + 0.5;
        for (int i = 0; i < 16; i++) {
            double a = Math.PI * 2.0 * i / 16.0;
            double x = cx + Math.cos(a) * 2.0;
            double z = cz + Math.sin(a) * 2.0;
            Fx.particles(level, ParticleTypes.HAPPY_VILLAGER, x, center.getY() + 0.8, z, 1, 0.05, 0.0);
            Fx.particles(level, ParticleTypes.WAX_ON, x, center.getY() + 0.5, z, 1, 0.1, 0.0);
        }
        Fx.say(sp, "Mâm Cỗ Sum Vầy! Ngồi quanh mâm đủ " + dishes.size() + " món: hồi máu, may mắn và no bụng.", ChatFormatting.GOLD);
    }
}
