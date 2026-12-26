package vn.vietnam4.client.mixin;

import net.minecraft.client.renderer.entity.HumanoidMobRenderer;
import net.minecraft.client.renderer.entity.state.HumanoidRenderState;
import net.minecraft.client.renderer.item.ItemModelResolver;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

import vn.vietnam4.HammockBlock;

/** Người nằm võng không vẽ tư thế ngồi (chân duỗi thẳng). */
@Mixin(HumanoidMobRenderer.class)
public abstract class HumanoidStateMixin {
    @Inject(method = "extractHumanoidRenderState", at = @At("TAIL"))
    private static void vn4$flat(LivingEntity entity, HumanoidRenderState state, float partialTick,
                                 ItemModelResolver resolver, CallbackInfo ci) {
        if (entity instanceof Player && HammockBlock.hammockUnder(entity) != null) {
            state.isPassenger = false;
        }
    }
}
