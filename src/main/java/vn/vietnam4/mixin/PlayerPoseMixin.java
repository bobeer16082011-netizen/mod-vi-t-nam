package vn.vietnam4.mixin;

import net.minecraft.world.entity.Pose;
import net.minecraft.world.entity.player.Player;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

import vn.vietnam4.HammockBlock;

/** Người đang ngồi trên ghế của võng thì ở tư thế nằm (mọi người cùng máy chủ đều thấy). */
@Mixin(Player.class)
public abstract class PlayerPoseMixin {
    // chen vao dau updatePlayerPose: ham goc bo qua neu hinh hop dung cham san hay cot buoc vong
    @Inject(method = "updatePlayerPose", at = @At("HEAD"), cancellable = true)
    private void vn4$lieOnHammock(CallbackInfo ci) {
        Player self = (Player) (Object) this;
        if (HammockBlock.hammockUnder(self) != null) {
            self.setPose(Pose.SLEEPING);
            ci.cancel();
        }
    }
}
