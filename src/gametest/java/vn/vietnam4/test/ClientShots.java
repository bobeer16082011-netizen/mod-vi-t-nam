package vn.vietnam4.test;

import net.fabricmc.fabric.api.client.gametest.v1.FabricClientGameTest;
import net.fabricmc.fabric.api.client.gametest.v1.context.ClientGameTestContext;
import net.fabricmc.fabric.api.client.gametest.v1.context.TestServerContext;
import net.fabricmc.fabric.api.client.gametest.v1.context.TestSingleplayerContext;
import net.minecraft.client.CameraType;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.Pose;
import net.minecraft.world.item.ItemStack;
import vn.vietnam4.item.BatComItem;

/** Chạy thử trong máy khách thật: dựng cảnh, thao tác như người chơi, chụp hình để kiểm bằng mắt. */
public class ClientShots implements FabricClientGameTest {
    private static final int KEY_F1 = 290;

    @Override
    public void runTest(ClientGameTestContext context) {
        System.setProperty("vn4.test", "true");
        try (TestSingleplayerContext world = context.worldBuilder().create()) {
            TestServerContext server = world.getServer();
            context.waitTicks(60);
            for (String c : new String[] {
                    "time of minecraft:overworld set day",
                    "weather clear",
                    "fill -10 99 -10 14 99 10 minecraft:smooth_stone",
                    "fill -10 100 -10 14 106 10 minecraft:air",
                    "gamemode creative @a",
                    "tp @a 0.5 100 4.5 180 20"}) {
                server.runCommand(c);
            }
            // cho tin nhan mo dan, don khach le hoi ra khoi ong kinh
            context.waitTicks(240);
            server.runCommand("vn4 donsach");
            context.getInput().pressKey(KEY_F1);
            hammock(context, server);
            decor(context, server);
            npcs(context, server);
            noiThat(context, server);
            comBat(context, server);
            doUong(context, server);
        }
    }

    private static void hammock(ClientGameTestContext context, TestServerContext server) {
        server.runCommand("setblock 0 100 0 vn4:vong[facing=north,dong=true]");
        server.runCommand("setblock -6 100 -2 minecraft:oak_log");
        server.runCommand("setblock -2 100 -2 minecraft:oak_log");
        server.runCommand("setblock -4 100 -2 vn4:vong_hoa[facing=north,dong=true]");
        server.runCommand("tp @a -1.5 101 3.5 180 22");
        context.waitTicks(60);
        context.takeScreenshot("01_vong_trong");

        // nằm võng bằng cách bấm chuột phải như người chơi
        server.runCommand("tp @a 0.5 100 2.2 180 32");
        context.waitTicks(20);
        context.getInput().pressKey(options -> options.keyUse);
        context.waitTicks(60);
        context.takeScreenshot("02_nam_goc_nhin_thu_nhat");
        context.runOnClient(mc -> {
            mc.options.setCameraType(CameraType.THIRD_PERSON_BACK);
            mc.player.setYRot(180.0f);
            mc.player.setXRot(30.0f);
        });
        context.waitTicks(20);
        context.takeScreenshot("03_nam_nhin_tu_ben");
        context.waitTicks(12);
        context.takeScreenshot("04_nam_nhin_tu_ben_nhip_sau");
        context.runOnClient(mc -> {
            mc.player.setYRot(90.0f);
            mc.player.setXRot(15.0f);
        });
        context.waitTicks(10);
        context.takeScreenshot("05_nam_nhin_doc_vong");
        String lying = server.computeOnServer(s -> {
            ServerPlayer p = s.getPlayerList().getPlayers().get(0);
            return (p.getPose() == Pose.SLEEPING && p.isPassenger() ? "DAT " : "HONG ") + p.getPose() + " " + p.position();
        });
        System.out.println("CLIENT_TEST_HAMMOCK_POSE " + lying);
        context.runOnClient(mc -> mc.options.setCameraType(CameraType.FIRST_PERSON));
        context.getInput().holdKeyFor(options -> options.keyShift, 10);
        context.waitTicks(20);
        String up = server.computeOnServer(s -> {
            ServerPlayer p = s.getPlayerList().getPlayers().get(0);
            return (p.isPassenger() || p.getPose() == Pose.SLEEPING ? "HONG " : "DAT ") + p.getPose();
        });
        System.out.println("CLIENT_TEST_HAMMOCK_UP " + up);
        if (!lying.startsWith("DAT") || !up.startsWith("DAT")) {
            throw new AssertionError("Nam vong sai: " + lying + " / " + up);
        }
    }

    /** Ông đồ, ông bán hàng (sạp hàng, đi dạo) và đoàn múa lân (đứng rồi múa). */
    private static void npcs(ClientGameTestContext context, TestServerContext server) {
        for (String c : new String[] {"vn4 donsach", "time of minecraft:overworld set day",
                "fill -10 100 -10 14 106 10 minecraft:air", "tp @a 1.5 101 8.5 180 14"}) {
            server.runCommand(c);
        }
        for (String k : new String[] {"odo", "thuong", "lan"}) {
            server.runCommand("execute as @p at @s run " + k + " ve");
        }
        context.waitTicks(20);
        String[] names = {"odo", "thuong", "lan"};
        for (int i = 0; i < names.length; i++) {
            server.runCommand("execute positioned 1.5 100 2.5 run vn4test npc " + (i + 1));
            context.waitTicks(60);
            context.takeScreenshot("1" + i + "_" + names[i] + "_a");
            if (i < 2) {
                // hết 15 giây ngồi sạp thì đứng dậy đi dạo
                context.waitTicks(300);
                context.takeScreenshot("1" + i + "_" + names[i] + "_b_di_dao");
            } else {
                server.runCommand("execute positioned 1.5 100 2.5 run vn4test dance");
                context.waitTicks(70);
                context.takeScreenshot("12_lan_b_mua");
                context.waitTicks(50);
                context.takeScreenshot("12_lan_c_mua");
            }
            server.runCommand("vn4test leave " + (i + 1));
            context.waitTicks(10);
        }
    }

    private static void noiThat(ClientGameTestContext context, TestServerContext server) {
        for (String c : new String[] {
                "fill -10 100 -10 14 106 10 minecraft:air",
                "time of minecraft:overworld set day",
                "kill @e[type=!minecraft:player]",
                "setblock -6 100 0 vn4:ban_tre", "setblock -5 100 0 vn4:ban_tre",
                "setblock -6 100 1 vn4:ban_tre", "setblock -5 100 1 vn4:ban_tre",
                "setblock -6 101 0 vn4:pho_dat[drop=4]",
                "setblock -3 100 0 vn4:ghe_tre[facing=south]",
                "setblock -8 100 -2 vn4:ban_tho[facing=south,part=foot,lit=true] strict",
                "setblock -9 100 -2 vn4:ban_tho[facing=south,part=head,lit=true] strict",
                "setblock -1 100 1 vn4:choung_tre[facing=south,part=foot] strict",
                "setblock -1 100 0 vn4:choung_tre[facing=south,part=head] strict",
                "setblock 1 100 1 vn4:phan_go[facing=south,part=foot] strict",
                "setblock 1 100 0 vn4:phan_go[facing=south,part=head] strict",
                "setblock 3 100 0 vn4:bo_ban_ghe[facing=south,part=head] strict",
                "setblock 3 100 1 vn4:bo_ban_ghe[facing=south,part=foot] strict",
                "setblock 5 100 1 vn4:ro_tre",
                "vn4test use 5 100 1 apple", "vn4test use 5 100 1 apple", "vn4test use 5 100 1 apple",
                "vn4test use 5 100 1 apple", "vn4test use 5 100 1 apple", "vn4test use 5 100 1 apple",
                "vn4test use 5 100 1 apple", "vn4test use 5 100 1 apple", "vn4test use 5 100 1 apple",
                "setblock 6 100 0 vn4:trong_ech[facing=south]",
                "setblock 4 100 1 vn4:bat_dua[facing=south]",
                "setblock 4 100 0 vn4:pho_dat[bites=3]",
                "tp @a -4.5 101.2 4.6 180 30"}) {
            server.runCommand(c);
        }
        context.waitTicks(60);
        context.takeScreenshot("20_noi_that_trai");
        server.runCommand("tp @a 0.5 101.2 4.6 180 32");
        context.waitTicks(30);
        context.takeScreenshot("21_noi_that_giua");
        server.runCommand("tp @a 5.0 100.6 3.6 180 38");
        context.waitTicks(30);
        context.takeScreenshot("22_ro_trong_bat");
    }

    /** Đôi đũa gắp món lên bát cơm rồi ăn: bấm chuột thật, chụp tay cầm và kiểm dữ liệu trên máy chủ. */
    private static void comBat(ClientGameTestContext context, TestServerContext server) {
        for (String c : new String[] {
                "fill -10 100 -10 14 106 10 minecraft:air",
                "kill @e[type=!minecraft:player]",
                "setblock 0 100 2 vn4:ban_tre",
                "setblock 0 101 2 vn4:gio_cha_dat[drop=4]",
                "gamemode survival @a",
                "item replace entity @p hotbar.0 with vn4:doi_dua",
                "item replace entity @p hotbar.1 with vn4:dia_su",
                "item replace entity @p weapon.offhand with vn4:bat_com",
                "tp @a 0.5 100 4.4 180 20"}) {
            server.runCommand(c);
        }
        context.getInput().pressKey(KEY_F1);
        context.runOnClient(mc -> mc.player.getInventory().setSelectedSlot(0));
        context.waitTicks(40);
        context.takeScreenshot("30_dua_va_bat");
        context.getInput().pressKey(options -> options.keyUse);
        context.waitTicks(5);
        context.takeScreenshot("31_gap");
        for (int i = 0; i < 2; i++) {
            context.waitTicks(16);
            context.getInput().pressKey(options -> options.keyUse);
        }
        context.waitTicks(30);
        context.takeScreenshot("32_bat_ba_mieng");
        context.runOnClient(mc -> mc.options.setCameraType(CameraType.THIRD_PERSON_FRONT));
        context.waitTicks(10);
        context.takeScreenshot("33_ngoi_thu_ba");
        context.runOnClient(mc -> mc.options.setCameraType(CameraType.FIRST_PERSON));
        String pieces = server.computeOnServer(s -> String.valueOf(
                BatComItem.pieces(s.getPlayerList().getPlayers().get(0).getOffhandItem())));
        System.out.println("CLIENT_TEST_BOWL " + pieces);

        // chuyển bát sang tay chính, nhìn lên trời rồi giữ chuột phải để ăn
        server.runOnServer(s -> {
            ServerPlayer p = s.getPlayerList().getPlayers().get(0);
            ItemStack bowl = p.getOffhandItem().copy();
            p.setItemInHand(InteractionHand.OFF_HAND, ItemStack.EMPTY);
            p.getInventory().setItem(0, bowl);
        });
        server.runCommand("tp @a 0.5 100 4.4 180 -5");
        context.waitTicks(20);
        context.takeScreenshot("34_cam_bat");
        context.getInput().holdKey(options -> options.keyUse);
        context.waitTicks(8);
        context.takeScreenshot("35_dang_an_dau");
        context.waitTicks(40);
        context.takeScreenshot("36_dang_an_giua");
        context.waitTicks(45);
        context.getInput().releaseKey(options -> options.keyUse);
        context.waitTicks(10);
        context.takeScreenshot("37_an_xong");
        String after = server.computeOnServer(s -> String.valueOf(
                s.getPlayerList().getPlayers().get(0).getInventory().getItem(0).getItem()));
        System.out.println("CLIENT_TEST_BOWL_AFTER " + after);
        context.getInput().pressKey(KEY_F1);
        server.runCommand("gamemode creative @a");
        if (!pieces.equals("[gio_cha, gio_cha, gio_cha]") || !after.equals("minecraft:bowl")) {
            throw new AssertionError("Bat com sai: " + pieces + " / " + after);
        }
    }

    /** Ly thủy tinh trong suốt trên bàn: đầy, vơi, cạn và phin đang nhỏ giọt. */
    private static void doUong(ClientGameTestContext context, TestServerContext server) {
        server.runCommand("fill -10 100 -10 14 106 10 minecraft:air");
        String[] drinks = {"nuoc_mia", "ca_phe", "che_ba_mau", "suong_sao", "ruou_nep"};
        for (int i = 0; i < drinks.length; i++) {
            server.runCommand("setblock " + (i - 2) + " 100 1 vn4:ban_tre");
            server.runCommand("setblock " + (i - 2) + " 100 2 vn4:ban_tre");
            server.runCommand("setblock " + (i - 2) + " 101 1 vn4:" + drinks[i] + "_dat[drop=4,bites=2]");
            server.runCommand("setblock " + (i - 2) + " 101 2 vn4:" + drinks[i] + "_dat[drop=4]");
        }
        server.runCommand("setblock 3 100 2 vn4:ban_tre");
        server.runCommand("setblock 3 101 2 vn4:ca_phe_dat[drop=4,bites=4]");
        server.runCommand("tp @a 0.5 101 4.9 180 24");
        context.waitTicks(40);
        context.takeScreenshot("40_do_uong_phin_nho_giot");
        context.waitTicks(200);
        context.takeScreenshot("41_do_uong_nho_xong");
    }

    private static void decor(ClientGameTestContext context, TestServerContext server) {
        for (String c : new String[] {
                "fill -10 100 -10 14 106 10 minecraft:air",
                "setblock -3 103 0 minecraft:oak_planks",
                "setblock -3 102 0 vn4:long_den[mount=ceiling,dong=true]",
                "setblock -1 101 -1 minecraft:oak_planks",
                "setblock -1 101 0 vn4:long_den[mount=wall,facing=south,dong=true]",
                "setblock 1 100 0 vn4:long_den[mount=floor,facing=south,dong=true]",
                "setblock 3 100 0 vn4:chu_phuc[facing=south,dong=true]",
                "setblock 5 100 0 vn4:cau_doi[facing=south,dong=true]",
                "setblock 7 100 0 vn4:co_dat[facing=south,bay=true]",
                "weather rain",
                "tp @a 1.5 101 5.0 180 12"}) {
            server.runCommand(c);
        }
        context.waitTicks(80);
        context.takeScreenshot("06_long_den_cau_doi_1");
        context.waitTicks(17);
        context.takeScreenshot("07_long_den_cau_doi_2");
        server.runCommand("weather clear");
        server.runCommand("time of minecraft:overworld set 14000");
        server.runCommand("tp @a -0.8 101 3.2 180 0");
        context.waitTicks(40);
        context.takeScreenshot("08_long_den_ban_dem");
    }
}
