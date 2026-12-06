package vn.vietnam4;

/** Danh sach khoi trang tri that. File nay do tools/gen_decor.py sinh ra, dung sua tay. */
final class Decor {
    record Entry(String id, double x0, double y0, double z0, double x1, double y1, double z1, boolean bridge) {}

    static final Entry[] LIST = {
        new Entry("cay_dao", 0.382, 0.0, 1.8, 15.484, 21.971, 14.2, false),
        new Entry("cay_mai", 0.38, 0.0, 1.8, 15.884, 23.941, 14.2, false),
        new Entry("chu_phuc", 2.6, 0.0, 6.2, 13.4, 17.0, 9.8, false),
        new Entry("chu_loc", 2.6, 0.0, 6.2, 13.4, 17.0, 9.8, false),
        new Entry("chu_tho", 2.6, 0.0, 6.2, 13.4, 17.0, 9.8, false),
        new Entry("cau_doi", 1.5, 0.0, 6.2, 14.5, 16.4, 9.8, false),
        new Entry("ro_tre", 0.8, 0.0, 0.8, 15.2, 13.4, 15.2, false),
        new Entry("ghe_dau", 0.98, 0.0, 0.98, 15.02, 11.44, 15.02, true),
        new Entry("ghe_tua", 0.2, 0.0, 0.46, 15.8, 16.0, 15.54, true),
        new Entry("ban_tra", 0.0, 0.0, 0.0, 16.0, 13.68, 16.0, true),
        new Entry("mam_com", 0.0, 0.0, 0.0, 16.0, 5.439, 16.0, true),
        new Entry("bo_ban_ghe", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, true)
    };

    private Decor() {}
}
