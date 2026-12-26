package vn.vietnam4.client.mixin;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;

import net.fabricmc.fabric.api.client.rendering.v1.FabricRenderState;
import net.minecraft.client.renderer.entity.LivingEntityRenderer;
import net.minecraft.client.renderer.entity.state.LivingEntityRenderState;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

import vn.vietnam4.HammockBlock;
import vn.vietnam4.SwayBlockEntity;
import vn.vietnam4.client.HammockSwing;

/** Vẽ người nằm võng: nằm ngửa dọc theo võng và lắc cùng nhịp với võng. */
@Mixin(LivingEntityRenderer.class)
public abstract class LivingEntityRendererMixin {
    @Inject(method = "extractRenderState(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/client/renderer/entity/state/LivingEntityRenderState;F)V",
            at = @At("TAIL"))
    private void vn4$hammock(LivingEntity entity, LivingEntityRenderState state, float partialTick, CallbackInfo ci) {
        HammockSwing swing = null;
        BlockPos pos = entity instanceof Player ? HammockBlock.hammockUnder(entity) : null;
        if (pos != null) {
            Direction head = HammockBlock.headSide(entity.level().getBlockState(pos));
            float angle = entity.level().getBlockEntity(pos) instanceof SwayBlockEntity be
                    ? be.hammockAngle(partialTick) : 0.0f;
            // trục treo võng nằm ở độ cao 15/16 khối
            swing = new HammockSwing(head, angle, (float) (15.0 / 16.0 - HammockBlock.SEAT_Y));
            state.bedOrientation = head;
            // trò chơi lùi người theo chiều cao mắt khi nằm; chọn số này để người nằm cân giữa võng
            state.eyeHeight = 1.45f;
        }
        // trạng thái vẽ được dùng lại cho thực thể khác nên luôn ghi đè
        ((FabricRenderState) state).setData(HammockSwing.KEY, swing);
    }

    @Inject(method = "setupRotations", at = @At("HEAD"))
    private void vn4$swing(LivingEntityRenderState state, PoseStack pose, float bodyRot, float scale, CallbackInfo ci) {
        HammockSwing swing = ((FabricRenderState) state).getData(HammockSwing.KEY);
        if (swing == null || scale == 0.0f) {
            return;
        }
        float pivot = swing.pivot() / scale;
        pose.translate(0.0f, pivot, 0.0f);
        switch (swing.head()) {
            case EAST -> pose.rotateDegrees(Axis.XP, swing.angle());
            case WEST -> pose.rotateDegrees(Axis.XP, -swing.angle());
            case SOUTH -> pose.rotateDegrees(Axis.ZP, swing.angle());
            default -> pose.rotateDegrees(Axis.ZP, -swing.angle());
        }
        pose.translate(0.0f, -pivot, 0.0f);
    }
}
