package vn.vietnam4;

import java.util.List;

import net.fabricmc.fabric.api.object.builder.v1.block.entity.FabricBlockEntityTypeBuilder;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.phys.AABB;

/**
 * Đồ treo đung đưa: võng, lồng đèn, đuôi câu đối và chữ Phúc Lộc Thọ. Không lưu dữ liệu gì; máy người chơi
 * giữ biên độ đung đưa ở đây để hình khối và người nằm võng lắc cùng một nhịp.
 *
 * DONG = phần đung đưa do máy người chơi vẽ. false = cả mô hình đứng yên trong khối (đồ đặt từ bản cũ,
 * chưa có BlockEntity; sẽ tự chuyển sang đung đưa sau một lúc).
 */
public class SwayBlockEntity extends BlockEntity {
    public static final BooleanProperty DONG = BooleanProperty.create("dong");
    public static BlockEntityType<SwayBlockEntity> TYPE;

    /** Một vòng đung đưa của võng tính theo tick. */
    private static final float HAMMOCK_PERIOD = 48.0f;
    private static final float HAMMOCK_SWING = 12.0f;

    private float amp;
    private float lastAmp;

    public SwayBlockEntity(BlockPos pos, BlockState state) {
        super(TYPE, pos, state);
    }

    static void register(Block... blocks) {
        TYPE = Registry.register(BuiltInRegistries.BLOCK_ENTITY_TYPE, VietNam.id("dung_dua"),
                FabricBlockEntityTypeBuilder.<SwayBlockEntity>create(SwayBlockEntity::new, blocks).build());
    }

    /** Chỉ chạy ở máy người chơi. */
    void clientTick(Level level, BlockPos pos, BlockState state) {
        lastAmp = amp;
        Block block = state.getBlock();
        if (block instanceof HammockBlock) {
            // có người nằm: lắc to dần; đứng dậy: chậm dần rồi dừng
            amp = HammockBlock.hasRider(level, pos) ? amp + (1.0f - amp) * 0.12f : amp * 0.965f;
            if (amp < 0.01f) {
                amp = 0.0f;
            }
        } else if (block instanceof ScrollBlock) {
            float wind = level.isThundering() ? 9.0f : level.isRaining() ? 6.0f : 2.0f;
            List<LivingEntity> near = level.getEntitiesOfClass(LivingEntity.class, new AABB(pos).inflate(0.9),
                    e -> Math.abs(e.getX() - e.xo) + Math.abs(e.getZ() - e.zo) > 0.03);
            amp = !near.isEmpty() ? Math.max(amp, 11.0f) : amp + (wind - amp) * 0.06f;
        } else {
            float wind = level.isRaining() || level.isThundering() ? 4.0f : 2.5f;
            amp += (wind - amp) * 0.05f;
        }
    }

    private float amp(float partialTick) {
        return lastAmp + (amp - lastAmp) * partialTick;
    }

    private float time(float partialTick) {
        return level == null ? 0.0f : (level.getGameTime() % 24000L) + partialTick;
    }

    private int phase() {
        return Math.floorMod(worldPosition.getX() * 7 + worldPosition.getZ() * 13, 40);
    }

    /** Góc lắc ngang của võng quanh trục nối hai đầu (độ). */
    public float hammockAngle(float partialTick) {
        return HAMMOCK_SWING * amp(partialTick)
                * (float) Math.sin(time(partialTick) * (2.0 * Math.PI / HAMMOCK_PERIOD));
    }

    /** Lồng đèn: góc trước sau và góc trái phải (độ). */
    public float lanternAngleX(float partialTick) {
        return amp(partialTick) * (float) Math.sin((time(partialTick) + phase()) * 0.085);
    }

    public float lanternAngleZ(float partialTick) {
        return amp(partialTick) * 0.7f * (float) Math.sin((time(partialTick) + phase()) * 0.061 + 1.7);
    }

    /** Đuôi giấy: hai sóng chồng lên nhau cho ra cảm giác gió giật. */
    public float scrollAngle(float partialTick) {
        float t = time(partialTick) + phase();
        return amp(partialTick) * (0.7f * (float) Math.sin(t * 0.19) + 0.3f * (float) Math.sin(t * 0.47));
    }
}
