package vn.vietnam4;

/** Danh sach khoi trang tri that. File nay do tools/gen_decor.py sinh ra, dung sua tay. */
final class Decor {
    record Entry(String id, double x0, double y0, double z0, double x1, double y1, double z1) {}

    static final Entry[] LIST = {
        new Entry("cay_dao", 0.382, 0.0, 1.8, 15.484, 21.971, 14.2),
        new Entry("cay_mai", 0.38, 0.0, 1.8, 15.884, 23.941, 14.2),
        new Entry("chu_phuc", 2.6, 0.0, 6.2, 13.4, 17.0, 9.8),
        new Entry("chu_loc", 2.6, 0.0, 6.2, 13.4, 17.0, 9.8),
        new Entry("chu_tho", 2.6, 0.0, 6.2, 13.4, 17.0, 9.8),
        new Entry("cau_doi", 1.5, 0.0, 6.2, 14.5, 16.4, 9.8),
        new Entry("ro_tre", 0.8, 0.0, 0.8, 15.2, 13.4, 15.2)
    };

    private Decor() {}
}
