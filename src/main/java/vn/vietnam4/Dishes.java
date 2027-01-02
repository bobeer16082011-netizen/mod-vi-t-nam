package vn.vietnam4;

/** Cac mon nau o noi. File nay do tools/gen_decor.py sinh ra tu tools/dishes.json, dung sua tay. */
final class Dishes {
    record Dish(int idx, String id, String name, int secs) {}

    static final Dish[] ALL = {
        new Dish(1, "pho", "Phở bò", 15),
        new Dish(2, "banh_mi", "Bánh mì", 10),
        new Dish(3, "banh_chung", "Bánh chưng", 30),
        new Dish(4, "banh_tro", "Bánh tro", 15),
        new Dish(5, "banh_trung_thu", "Bánh Trung Thu", 15),
        new Dish(6, "ca_phe", "Cà phê sữa đá", 10),
        new Dish(7, "ruou_nep", "Rượu nếp", 20),
        new Dish(8, "nem_ran", "Nem rán", 12),
        new Dish(9, "com_tam", "Cơm tấm sườn", 12),
        new Dish(10, "nuoc_mia", "Nước mía", 8),
        new Dish(11, "banh_xeo", "Bánh xèo", 12),
        new Dish(12, "bun_cha", "Bún chả", 12),
        new Dish(13, "xoi", "Xôi", 15),
        new Dish(14, "goi_cuon", "Gỏi cuốn", 10),
        new Dish(15, "thit_dong", "Thịt đông", 15),
        new Dish(16, "gio_cha", "Giò chả", 15),
        new Dish(17, "mut_tet", "Mứt Tết", 10),
        new Dish(18, "bun_bo_hue", "Bún bò Huế", 20),
        new Dish(19, "banh_cuon", "Bánh cuốn", 12),
        new Dish(20, "cao_lau", "Cao lầu", 15),
        new Dish(21, "canh_kho_qua", "Canh khổ qua", 12),
        new Dish(22, "bun_dau", "Bún đậu mắm tôm", 10),
        new Dish(23, "banh_day", "Bánh dày giò", 15),
        new Dish(24, "suong_sao", "Chè sương sáo", 8),
        new Dish(25, "com_xanh", "Cốm xanh", 12),
        new Dish(26, "khoai_nuong", "Khoai nướng", 10),
        new Dish(27, "ca_kho", "Cá kho tộ", 10),
        new Dish(28, "banh_tet", "Bánh tét", 30)
    };

    private Dishes() {}

    static Dish byIdx(int idx) {
        for (Dish d : ALL) {
            if (d.idx() == idx) {
                return d;
            }
        }
        return null;
    }

    /** Mùa duy nhất làm được món này (0 xuân, 1 hạ, 2 thu, 3 đông), hoặc -1 nếu làm quanh năm. */
    static int seasonOf(String id) {
        return switch (id) {
            case "banh_day" -> 0;
            case "suong_sao" -> 1;
            case "com_xanh" -> 2;
            case "khoai_nuong" -> 3;
            default -> -1;
        };
    }

    static Dish byId(String id) {
        for (Dish d : ALL) {
            if (d.id().equals(id)) {
                return d;
            }
        }
        return null;
    }
}
