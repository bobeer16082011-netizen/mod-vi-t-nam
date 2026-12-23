package vn.vietnam4.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;

import net.minecraft.client.renderer.SubmitNodeCollector;
import net.minecraft.client.renderer.blockentity.BlockEntityRenderer;
import net.minecraft.client.renderer.blockentity.state.BlockEntityRenderState;
import net.minecraft.client.renderer.feature.ModelFeatureRenderer;
import net.minecraft.client.renderer.rendertype.RenderTypes;
import net.minecraft.client.renderer.state.level.CameraRenderState;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.Vec3;

import vn.vietnam4.FlagBlock;
import vn.vietnam4.FlagBlockEntity;
import vn.vietnam4.VietNam;

/**
 * Vẽ lá cờ 4 đoạn uốn theo sóng sin từ cán ra đuôi. Trời mưa thì gió mạnh hơn, có sấm thì mạnh nhất.
 * Ảnh lá cờ trải liền qua các đoạn nên ngôi sao không bị đứt.
 */
public class CoDatRenderer implements BlockEntityRenderer<FlagBlockEntity, CoDatRenderState> {
    private static final int SEGMENTS = 4;
    private static final float POLE_X = 8.8f;
    private static final float WIDTH = 6.8f;
    private static final float Y0 = 8.4f;
    private static final float Y1 = 14.6f;
    private static final float HALF = 0.3f;

    @Override
    public CoDatRenderState createRenderState() {
        return new CoDatRenderState();
    }

    @Override
    public void extractRenderState(FlagBlockEntity be, CoDatRenderState state, float partialTick, Vec3 camera,
                                   ModelFeatureRenderer.CrumblingOverlay crumbling) {
        BlockEntityRenderState.extractBase(be, state, crumbling);
        BlockState block = be.getBlockState();
        state.flying = block.hasProperty(FlagBlock.BAY) && block.getValue(FlagBlock.BAY);
        if (!state.flying) {
            return;
        }
        state.facing = block.getValue(FlagBlock.FACING);
        Level level = be.getLevel();
        BlockPos pos = be.getBlockPos();
        if (level != null) {
            state.time = (level.getGameTime() % 24000L) + partialTick + (pos.getX() * 7 + pos.getZ() * 13) % 40;
            state.rain = level.isRaining();
            state.thunder = level.isThundering();
        }
    }

    @Override
    public void submit(CoDatRenderState state, PoseStack pose, SubmitNodeCollector collector, CameraRenderState camera) {
        if (!state.flying) {
            return;
        }
        float amp = state.thunder ? 2.6f : state.rain ? 2.0f : 1.1f;
        float speed = state.thunder ? 0.55f : state.rain ? 0.42f : 0.22f;
        float[] x = new float[SEGMENTS + 1];
        float[] z = new float[SEGMENTS + 1];
        float[] sag = new float[SEGMENTS + 1];
        for (int i = 0; i <= SEGMENTS; i++) {
            float k = i / (float) SEGMENTS;
            x[i] = POLE_X + WIDTH * k;
            z[i] = 8.0f + amp * k * (float) Math.sin(state.time * speed - i * 1.25f);
            sag[i] = k * (0.45f + 0.35f * (float) Math.sin(state.time * speed * 0.8f - i * 0.9f));
        }
        int turns = switch (state.facing) {
            case EAST -> 1;
            case SOUTH -> 2;
            case WEST -> 3;
            default -> 0;
        };
        int light = state.lightCoords;
        collector.submitCustomGeometry(pose, RenderTypes.entityCutout(VietNam.id("textures/block/m/co_dat_s.png")), (p, vc) -> {
            for (int i = 0; i < SEGMENTS; i++) {
                float u0 = i / (float) SEGMENTS;
                float u1 = (i + 1) / (float) SEGMENTS;
                float dx = x[i + 1] - x[i];
                float dz = z[i + 1] - z[i];
                float len = (float) Math.sqrt(dx * dx + dz * dz);
                float nx = -dz / len;
                float nz = dx / len;
                // nếp gấp: đoạn nghiêng thì tối đi một chút
                int shade = 255 - (int) Math.min(60.0f, Math.abs(dz) * 45.0f);
                float t0 = Y1 - sag[i];
                float t1 = Y1 - sag[i + 1];
                float b0 = Y0 - sag[i];
                float b1 = Y0 - sag[i + 1];
                // mặt sau
                quad(vc, p, turns, light, shade, nx, 0.0f, nz,
                        x[i], t0, z[i] + HALF, u0, 0.0f,
                        x[i], b0, z[i] + HALF, u0, 1.0f,
                        x[i + 1], b1, z[i + 1] + HALF, u1, 1.0f,
                        x[i + 1], t1, z[i + 1] + HALF, u1, 0.0f);
                // mặt trước (ảnh lật lại để nhìn từ phía này vẫn liền mạch)
                quad(vc, p, turns, light, shade, -nx, 0.0f, -nz,
                        x[i + 1], t1, z[i + 1] - HALF, u1, 0.0f,
                        x[i + 1], b1, z[i + 1] - HALF, u1, 1.0f,
                        x[i], b0, z[i] - HALF, u0, 1.0f,
                        x[i], t0, z[i] - HALF, u0, 0.0f);
                // mép trên và mép dưới lấy màu đỏ ở góc ảnh
                quad(vc, p, turns, light, 235, 0.0f, 1.0f, 0.0f,
                        x[i], t0, z[i] - HALF, 0.02f, 0.02f,
                        x[i], t0, z[i] + HALF, 0.02f, 0.05f,
                        x[i + 1], t1, z[i + 1] + HALF, 0.05f, 0.05f,
                        x[i + 1], t1, z[i + 1] - HALF, 0.05f, 0.02f);
                quad(vc, p, turns, light, 170, 0.0f, -1.0f, 0.0f,
                        x[i], b0, z[i] + HALF, 0.02f, 0.02f,
                        x[i], b0, z[i] - HALF, 0.02f, 0.05f,
                        x[i + 1], b1, z[i + 1] - HALF, 0.05f, 0.05f,
                        x[i + 1], b1, z[i + 1] + HALF, 0.05f, 0.02f);
            }
            int e = SEGMENTS;
            quad(vc, p, turns, light, 210, 1.0f, 0.0f, 0.0f,
                    x[e], Y1 - sag[e], z[e] + HALF, 0.02f, 0.02f,
                    x[e], Y0 - sag[e], z[e] + HALF, 0.02f, 0.05f,
                    x[e], Y0 - sag[e], z[e] - HALF, 0.05f, 0.05f,
                    x[e], Y1 - sag[e], z[e] - HALF, 0.05f, 0.02f);
        });
    }

    /** Một mặt 4 đỉnh, toạ độ theo px của mô hình (hướng bắc), xoay theo hướng đặt khối. */
    private static void quad(VertexConsumer vc, PoseStack.Pose pose, int turns, int light, int shade,
                             float nx, float ny, float nz, float... v) {
        float rnx = nx;
        float rnz = nz;
        for (int r = 0; r < turns; r++) {
            float t = rnx;
            rnx = -rnz;
            rnz = t;
        }
        int color = 0xFF000000 | (shade << 16) | (shade << 8) | shade;
        for (int i = 0; i < 4; i++) {
            float px = v[i * 5] - 8.0f;
            float pz = v[i * 5 + 2] - 8.0f;
            for (int r = 0; r < turns; r++) {
                float t = px;
                px = -pz;
                pz = t;
            }
            vc.addVertex(pose, (px + 8.0f) / 16.0f, v[i * 5 + 1] / 16.0f, (pz + 8.0f) / 16.0f)
                    .setColor(color)
                    .setUv(v[i * 5 + 3], v[i * 5 + 4])
                    .setOverlay(OverlayTexture.NO_OVERLAY)
                    .setLight(light)
                    .setNormal(pose, rnx, ny, rnz);
        }
    }
}
