package vn.vietnam4;

import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.tags.ItemTags;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Nồi nấu (noi_nau), nồi đất (noi_dat) và nồi lẩu (noi_lau), hoàn toàn bằng khối Java, không thực thể.
 * Trạng thái nồi: DISH = món đang nấu (0 = trống), READY = đã chín chờ lấy, PORTIONS = số phần.
 * Nồi nấu: cầm món sống (xxx_song) chuột phải vào nồi trống để nấu. Nồi đất: cầm 1 cá = cá kho, 2 cá = nồi lẩu.
 */
public class PotBlock extends DecorBlock {
    public enum Kind { NAU, DAT, LAU }

    public static final IntegerProperty DISH = IntegerProperty.create("dish", 0, 28);
    public static final BooleanProperty READY = BooleanProperty.create("ready");
    public static final IntegerProperty PORTIONS = IntegerProperty.create("portions", 0, 8);

    private static final int LAU_PORTIONS = 6;

    final Kind kind;

    public PotBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes, Kind kind) {
        super(props, shapes);
        this.kind = kind;
        this.registerDefaultState(this.defaultBlockState().setValue(DISH, 0).setValue(READY, false)
                .setValue(PORTIONS, kind == Kind.LAU ? LAU_PORTIONS : 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(DISH, READY, PORTIONS);
    }

    private boolean holdsDish(BlockState s) {
        return kind != Kind.LAU && s.getValue(DISH) > 0;
    }

    // ---- bấm vào nồi ----

    private static boolean isFish(ItemStack stack) {
        return stack.is(h -> h.is(ItemTags.FISHES));
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player,
                                          InteractionHand hand, BlockHitResult hit) {
        if (kind == Kind.DAT && state.getValue(DISH) == 0 && isFish(stack)) {
            if (!(level instanceof ServerLevel sl)) {
                return InteractionResult.SUCCESS;
            }
            boolean free = player.hasInfiniteMaterials();
            if (stack.getCount() >= 2) {
                if (!free) {
                    stack.shrink(2);
                }
                toHotpot(sl, pos, state, player);
            } else {
                if (!free) {
                    stack.shrink(1);
                }
                startKho(sl, pos, state, player);
            }
            return InteractionResult.SUCCESS_SERVER;
        }
        // cầm nồi đất bấm lên nắp nồi nấu: để trò chơi đặt nồi đất lên
        if (kind == Kind.NAU && hit.getDirection() == Direction.UP
                && stack.getItem() instanceof BlockItem bi && bi.getBlock() instanceof ClayPotBlock) {
            return InteractionResult.PASS;
        }
        if (kind == Kind.NAU && state.getValue(DISH) == 0) {
            if (ViItems.isFried(stack)) {
                Fx.bar(player, "Món chiên: dùng chảo (Farmer's Delight, Kaleidoscope), lửa trại hoặc lò, không nấu ở nồi", ChatFormatting.GOLD);
                return InteractionResult.SUCCESS;
            }
            Dishes.Dish d = ViItems.rawDish(stack);
            if (d != null) {
                if (!(level instanceof ServerLevel sl)) {
                    return InteractionResult.SUCCESS;
                }
                if (level.getBlockState(pos.above()).getBlock() instanceof ClayPotBlock) {
                    Fx.bar(player, "Nhấc nồi đất trên nắp xuống trước đã", ChatFormatting.RED);
                    return InteractionResult.SUCCESS_SERVER;
                }
                cookRaw(sl, pos, state, player, stack, d);
                return InteractionResult.SUCCESS_SERVER;
            }
        }
        return InteractionResult.TRY_WITH_EMPTY_HAND;
    }

    /** Cầm món sống bấm vào nồi trống: nấu cả chồng (tối đa 8 phần), món theo mùa phải đúng mùa. */
    private void cookRaw(ServerLevel level, BlockPos pos, BlockState state, Player player, ItemStack stack, Dishes.Dish d) {
        int want = Dishes.seasonOf(d.id());
        if (want >= 0 && Cal.season(level.getServer()) != want) {
            Fx.say(player, d.name() + " là món theo mùa, chỉ nấu được vào mùa " + Cal.SEASONS[want]
                    + " (lịch mùa của mod, xem bằng /lich).", ChatFormatting.RED);
            Fx.sound(level, pos, SoundEvents.VILLAGER_NO, 1.0f, 1.0f);
            return;
        }
        int n = Math.min(stack.getCount(), 8);
        if (!player.hasInfiniteMaterials()) {
            stack.shrink(n);
        }
        begin(level, pos, state, d, n);
        Fx.say(player, "Bạn cho " + n + " phần " + d.name() + " vào nồi, chín sau " + Heat.secs(level, pos, d) + " giây"
                + (Heat.under(level, pos) ? " (có lửa bên dưới nên nhanh gấp đôi)." : "."), ChatFormatting.YELLOW);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl) || !(player instanceof ServerPlayer sp)) {
            return InteractionResult.SUCCESS;
        }
        if (kind == Kind.LAU) {
            eatHotpot(sl, sp, pos, state);
            return InteractionResult.SUCCESS_SERVER;
        }
        if (state.getValue(DISH) == 0) {
            if (kind == Kind.NAU) {
                Fx.bar(sp, "Cầm món SỐNG (chế ở bàn chế tạo) trên tay rồi chuột phải vào nồi để nấu, tối đa 8 phần", ChatFormatting.GOLD);
            } else {
                Fx.bar(sp, "Cầm 1 con cá bất kỳ trên tay để kho Cá kho tộ, hoặc cầm 2 con để làm Nồi lẩu", ChatFormatting.GOLD);
            }
        } else if (!state.getValue(READY)) {
            Fx.bar(sp, "Món đang nấu, đợi một lát nhé...", ChatFormatting.GRAY);
        } else {
            collect(sl, sp, pos, state);
        }
        return InteractionResult.SUCCESS_SERVER;
    }

    // ---- nấu xong, lấy món ----

    @Override
    protected void tick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (!holdsDish(state) || state.getValue(READY)) {
            return;
        }
        level.setBlock(pos, state.setValue(READY, true), 3);
        Fx.sound(level, pos, SoundEvents.NOTE_BLOCK_BELL, 1.0f, 1.2f);
        Fx.particles(level, ParticleTypes.HAPPY_VILLAGER, pos.getX() + 0.5, pos.getY() + 1.2, pos.getZ() + 0.5, 8, 0.3, 0.0);
        for (ServerPlayer p : level.players()) {
            if (p.distanceToSqr(pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5) <= 100.0) {
                Fx.say(p, "Món đã chín! Chuột phải vào nồi để lấy món.", ChatFormatting.GREEN);
            }
        }
    }

    private void collect(ServerLevel level, ServerPlayer sp, BlockPos pos, BlockState state) {
        Dishes.Dish d = Dishes.byIdx(state.getValue(DISH));
        int n = Math.max(1, state.getValue(PORTIONS));
        level.setBlock(pos, state.setValue(DISH, 0).setValue(READY, false).setValue(PORTIONS, 0), 3);
        if (d == null) {
            return;
        }
        Fx.say(sp, "Bạn nhận được " + n + " phần " + d.name() + ". Chúc ngon miệng!", ChatFormatting.GREEN);
        LiXiItem.give(sp, ViItems.stack(d.id(), n));
        Fx.sound(level, pos, SoundEvents.NOTE_BLOCK_CHIME, 1.0f, 1.2f);
    }

    /** Bắt đầu nấu một món ở nồi này. */
    static void begin(ServerLevel level, BlockPos pos, BlockState state, Dishes.Dish d, int n) {
        level.setBlock(pos, state.setValue(DISH, d.idx()).setValue(READY, false).setValue(PORTIONS, n), 3);
        level.scheduleTick(pos, state.getBlock(), Heat.secs(level, pos, d) * 20);
        Fx.sound(level, pos, SoundEvents.BREWING_STAND_BREW, 1.0f, 1.0f);
        Fx.particles(level, ParticleTypes.CLOUD, pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 0.5, 8, 0.2, 0.02);
    }

    private void startKho(ServerLevel level, BlockPos pos, BlockState state, Player p) {
        begin(level, pos, state, Dishes.byId("ca_kho"), 1);
        Fx.say(p, "Bạn bỏ 1 con cá vào Nồi đất để kho Cá kho tộ, chín sau " + Heat.secs(level, pos, Dishes.byId("ca_kho")) + " giây.", ChatFormatting.YELLOW);
    }

    private void toHotpot(ServerLevel level, BlockPos pos, BlockState state, Player p) {
        Block lau = DecorBlocks.BLOCKS.get("noi_lau");
        level.setBlock(pos, ClayPotBlock.carry(state, lau.defaultBlockState().setValue(FACING, state.getValue(FACING))), 3);
        Fx.sound(level, pos, SoundEvents.BREWING_STAND_BREW, 1.0f, 1.0f);
        Fx.particles(level, ParticleTypes.CLOUD, pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 0.5, 10, 0.25, 0.02);
        Fx.say(p, "Bạn bỏ 2 con cá vào Nồi đất: thành Nồi lẩu (6 suất). Chuột phải để ăn.", ChatFormatting.GOLD);
    }

    private void eatHotpot(ServerLevel level, ServerPlayer sp, BlockPos pos, BlockState state) {
        int left = state.getValue(PORTIONS);
        if (left <= 0) {
            emptyHotpot(level, pos, state);
            return;
        }
        if (!Cooldowns.use(level, sp, "lau", 3)) {
            return;
        }
        left--;
        sp.addEffect(new MobEffectInstance(MobEffects.SATURATION, 20, 0));
        sp.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 80, 0));
        Fx.sound(level, pos, SoundEvents.GENERIC_EAT, 1.0f, 1.0f);
        sp.removeEffect(MobEffects.SLOWNESS);
        int shared = 0;
        for (ServerPlayer o : level.players()) {
            if (o != sp && shared < 3 && o.distanceToSqr(pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5) <= 25.0) {
                o.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 60, 0));
                o.removeEffect(MobEffects.SLOWNESS);
                shared++;
            }
        }
        Fx.bar(sp, shared > 0 ? "Cả bàn quây quần bên nồi lẩu: " + shared + " người cùng ấm bụng · còn " + left + " suất"
                : "Bạn ăn lẩu nóng hổi · còn " + left + " suất", ChatFormatting.GOLD);
        if (left <= 0) {
            emptyHotpot(level, pos, state);
            Fx.say(sp, "Nồi lẩu đã hết sạch, nồi trở lại thành Nồi đất.", ChatFormatting.GRAY);
        } else {
            level.setBlock(pos, state.setValue(PORTIONS, left), 3);
        }
    }

    /** Lẩu hết: trở lại nồi đất nếu đang ở trên bếp, không thì nồi rơi thành vật phẩm. */
    private void emptyHotpot(ServerLevel level, BlockPos pos, BlockState state) {
        Block pot = DecorBlocks.BLOCKS.get("noi_dat");
        BlockState next = ClayPotBlock.carry(state, pot.defaultBlockState().setValue(FACING, state.getValue(FACING)));
        if (next.canSurvive(level, pos)) {
            level.setBlock(pos, next, 3);
        } else {
            level.removeBlock(pos, false);
            Block.popResource(level, pos, new ItemStack(DecorBlocks.ITEM_BY_ID.get("noi_dat")));
        }
    }

    // ---- phá nồi, hiệu ứng ----

    @Override
    protected float getDestroyProgress(BlockState state, Player player, BlockGetter level, BlockPos pos) {
        if (holdsDish(state)) {
            return 0.0f;
        }
        return super.getDestroyProgress(state, player, level, pos);
    }

    @Override
    protected void attack(BlockState state, Level level, BlockPos pos, Player player) {
        if (holdsDish(state) && !level.isClientSide() && !player.isCreative()) {
            Fx.bar(player, "Nồi đang có món bên trong: nấu xong và lấy món ra rồi mới nhặt nồi được", ChatFormatting.RED);
        }
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        boolean steam = kind == Kind.LAU ? state.getValue(PORTIONS) > 0 : holdsDish(state) && !state.getValue(READY);
        if (steam && random.nextInt(3) == 0) {
            level.addParticle(ParticleTypes.CLOUD,
                    pos.getX() + 0.3 + random.nextDouble() * 0.4, pos.getY() + 0.95, pos.getZ() + 0.3 + random.nextDouble() * 0.4,
                    0.0, 0.02, 0.0);
        }
    }
}
