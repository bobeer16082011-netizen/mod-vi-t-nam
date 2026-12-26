package vn.vietnam4.mixin;

import net.minecraft.world.entity.Pose;
import net.minecraft.world.entity.player.Player;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

import vn.vietnam4.HammockBlock;

/** Người đang ngồi trên ghế của võng thì ở tư thế nằm (mọi người cùng máy chủ đều thấy). */
@Mixin(Player.class)
public abstract class PlayerPoseMixin {
    @Inject(method = "getDesiredPose", at = @At("HEAD"), cancellable = true)
    private void vn4$lieOnHammock(CallbackInfoReturnable<Pose> cir) {
        if (HammockBlock.hammockUnder((Player) (Object) this) != null) {
            cir.setReturnValue(Pose.SLEEPING);
        }
    }
}
