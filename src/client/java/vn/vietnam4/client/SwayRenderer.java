package vn.vietnam4.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;

import net.minecraft.client.renderer.SubmitNodeCollector;
import net.minecraft.client.renderer.blockentity.BlockEntityRenderer;
import net.minecraft.client.renderer.blockentity.state.BlockEntityRenderState;
import net.minecraft.client.renderer.feature.ModelFeatureRenderer;
import net.minecraft.client.renderer.state.level.CameraRenderState;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.Vec3;

import vn.vietnam4.HammockBlock;
import vn.vietnam4.LanternBlock;
import vn.vietnam4.ScrollBlock;
import vn.vietnam4.SwayBlockEntity;

/** Vẽ phần đung đưa của võng, lồng đèn và đuôi câu đối. Phần đứng yên (cột, giá treo, nẹp trên) nằm trong khối. */
public class SwayRenderer implements BlockEntityRenderer<SwayBlockEntity, SwayRenderState> {
    /** Toạ độ x (px) hai đầu dây trong mô hình võng gốc (buộc vào cột tre). */
    private static final float POST_LEFT = -12.8f;
    private static final float POST_RIGHT = 28.8f;

    @Override
    public SwayRenderState createRenderState() {
        return new SwayRenderState();
    }

    @Override
    public void extractRenderState(SwayBlockEntity be, SwayRenderState state, float partialTick, Vec3 camera,
                                   ModelFeatureRenderer.CrumblingOverlay crumbling) {
        BlockEntityRenderState.extractBase(be, state, crumbling);
        state.part = null;
        BlockState block = be.getBlockState();
        Level level = be.getLevel();
        if (level == null || !block.hasProperty(SwayBlockEntity.DONG) || !block.getValue(SwayBlockEntity.DONG)) {
            return;
        }
        String id = BuiltInRegistries.BLOCK.getKey(block.getBlock()).getPath();
        BlockPos pos = be.getBlockPos();
        state.facing = block.getValue(HammockBlock.FACING);
        state.angleZ = 0.0f;
        if (block.getBlock() instanceof HammockBlock) {
            state.kind = SwayRenderState.Kind.HAMMOCK;
            state.part = id;
            state.angleX = be.hammockAngle(partialTick);
            state.pivotY = 15.0f;
            int left = HammockBlock.tie(level, pos, state.facing.getCounterClockWise());
            int right = HammockBlock.tie(level, pos, state.facing.getClockWise());
            state.left = left == 1 ? -3.5f : left == 2 ? -16.0f : POST_LEFT;
            state.right = right == 1 ? 19.5f : right == 2 ? 32.0f : POST_RIGHT;
        } else if (block.getBlock() instanceof LanternBlock) {
            state.kind = SwayRenderState.Kind.LANTERN;
            state.part = "long_den_than";
            state.angleX = be.lanternAngleX(partialTick);
            state.angleZ = be.lanternAngleZ(partialTick);
            state.pivotY = 15.2f;
        } else if (block.getBlock() instanceof ScrollBlock) {
            state.kind = SwayRenderState.Kind.SCROLL;
            state.part = id + "_duoi";
            state.angleX = be.scrollAngle(partialTick);
            state.pivotY = id.equals("cau_doi") ? 10.0f : 11.0f;
        }
    }

    @Override
    public void submit(SwayRenderState state, PoseStack pose, SubmitNodeCollector collector, CameraRenderState camera) {
        if (state.part == null) {
            return;
        }
        int turns = turns(state.facing);
        float xBase = 0.0f;
        float xScale = 1.0f;
        int light = state.lightCoords;
        pose.pushPose();
        pose.translate(0.5f, 0.0f, 0.5f);
        pose.rotateDegrees(Axis.YP, -90.0f * turns);
        pose.translate(-0.5f, 0.0f, -0.5f);
        pose.translate(0.5f, state.pivotY / 16.0f, 0.5f);
        pose.rotateDegrees(Axis.XP, state.angleX);
        if (state.angleZ != 0.0f) {
            pose.rotateDegrees(Axis.ZP, state.angleZ);
        }
        pose.translate(-0.5f, -state.pivotY / 16.0f, -0.5f);
        if (state.kind == SwayRenderState.Kind.HAMMOCK) {
            xScale = (state.right - state.left) / (POST_RIGHT - POST_LEFT);
            xBase = state.left - POST_LEFT * xScale;
        } else if (state.kind == SwayRenderState.Kind.LANTERN) {
            // đèn tự sáng: sáng khối tối đa, giữ nguyên sáng trời
            light = (light & 0xFFFF0000) | 0x00F0;
        }
        PartModel.get(state.part).submit(pose, collector, light, xBase, xScale);
        pose.popPose();
    }

    /** Số lần xoay 90 độ theo chiều kim đồng hồ so với mô hình hướng bắc. */
    private static int turns(Direction facing) {
        return switch (facing) {
            case EAST -> 1;
            case SOUTH -> 2;
            case WEST -> 3;
            default -> 0;
        };
    }
}
