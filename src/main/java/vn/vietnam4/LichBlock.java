package vn.vietnam4;

import java.util.ArrayList;
import java.util.Map;

import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Lịch treo tường: chuột phải xem hôm nay là ngày mấy và các lễ hội sắp tới. Mỗi ngày game xé được
 * một tờ: nhận một câu chúc Tết ngẫu nhiên và 1 điểm Phúc Lộc.
 */
public class LichBlock extends DecorBlock {
    private static final String TAG_PREFIX = "vn4_lich_";
    private static final String[] GREETINGS = {
        "Chúc mừng năm mới! An khang thịnh vượng, vạn sự như ý.",
        "Năm mới phát tài phát lộc, tiền vào như nước!",
        "Xuân sang vui khoẻ, cả nhà bình an.",
        "Cung chúc tân xuân: sức khoẻ dồi dào, làm gì cũng thành.",
        "Tết đến xuân về, mong bạn gặp nhiều may mắn.",
        "Chúc bạn một năm mới cày cuốc bội thu, mỏ nào cũng ra kim cương!",
        "Vạn sự như ý, tỷ sự như mơ, triệu triệu bất ngờ, không ngờ cũng đến.",
        "Năm mới bình an, gia đình êm ấm, hạnh phúc tràn đầy.",
        "Lộc xuân đầy nhà, phúc đức đầy cửa.",
        "Chúc bạn xây nhà to, nuôi bò khoẻ, chẳng lo creeper ghé chơi.",
        "Mai vàng nở rộ, đào hồng thắm sắc, chúc bạn an vui cả năm.",
        "Tân niên hạnh phúc, tân xuân thành công, tân lộc dồi dào.",
        "Ăn Tết thật no, ngủ Tết thật ngon, năm mới thật vui.",
        "Chúc bạn năm mới tiền đầy túi, gạo đầy bồ, tình đầy tim.",
        "Cầu cho mưa thuận gió hòa, mùa màng tươi tốt.",
        "Xuân đến muôn hoa nở, chúc bạn muôn điều lành.",
        "Chúc bạn năm mới bước chân đến đâu, may mắn theo đến đó.",
        "Một tờ lịch bóc đi, một ngày may mắn lại đến.",
        "Sum vầy bên gia đình, đầm ấm bên bếp lửa hồng: chúc bạn Tết thật trọn vẹn.",
        "Nhà đầy lộc xuân, vườn đầy hoa trái, đời đầy niềm vui."
    };
    private static final java.util.Random RNG = new java.util.Random();

    public LichBlock(BlockBehaviour.Properties props, Map<Direction, VoxelShape> shapes) {
        super(props, shapes);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level instanceof ServerLevel sl)) {
            return InteractionResult.SUCCESS;
        }
        if (player instanceof ServerPlayer sp) {
            Fx.sound(sl, pos, SoundEvents.BOOK_PAGE_TURN, 1.0f, 1.0f);
            tear(sl, sp);
            Fest.info(sl.getServer(), sp);
        }
        return InteractionResult.SUCCESS_SERVER;
    }

    /** Xé tờ lịch hôm nay (mỗi người mỗi ngày game một lần; ghi nhớ bằng thẻ trên người chơi nên không mất khi thoát game). */
    static boolean tear(ServerLevel sl, ServerPlayer sp) {
        String today = TAG_PREFIX + Cal.day(sl.getServer());
        if (sp.entityTags().contains(today)) {
            Fx.bar(sp, "Hôm nay bạn đã xé tờ lịch rồi, mai xé tiếp nhé.", ChatFormatting.GRAY);
            return false;
        }
        for (String t : new ArrayList<>(sp.entityTags())) {
            if (t.startsWith(TAG_PREFIX)) {
                sp.removeTag(t);
            }
        }
        sp.addTag(today);
        Fx.say(sp, "Tờ lịch hôm nay: " + GREETINGS[RNG.nextInt(GREETINGS.length)], ChatFormatting.GOLD);
        PhucLoc.add(sl, sp, 1);
        Fx.bar(sp, "+1 điểm Phúc Lộc", ChatFormatting.YELLOW);
        return true;
    }
}
