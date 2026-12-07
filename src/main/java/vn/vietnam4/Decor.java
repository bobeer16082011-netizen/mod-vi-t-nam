package vn.vietnam4;

/** Danh sach khoi trang tri that. File nay do tools/gen_decor.py sinh ra, dung sua tay. */
final class Decor {
    /** mode 1: mo hinh khoi that; mode 2: khoi trong suot, datapack van ve item_display. */
    record Entry(String id, double x0, double y0, double z0, double x1, double y1, double z1, int mode) {}

    static final Entry[] LIST = {
        new Entry("cay_dao", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 1),
        new Entry("cay_mai", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 1),
        new Entry("chu_phuc", 0.0, 0.0, 5.12, 16.0, 16.0, 10.88, 1),
        new Entry("chu_loc", 0.0, 0.0, 5.12, 16.0, 16.0, 10.88, 1),
        new Entry("chu_tho", 0.0, 0.0, 5.12, 16.0, 16.0, 10.88, 1),
        new Entry("cau_doi", 0.0, 0.0, 5.12, 16.0, 16.0, 10.88, 1),
        new Entry("ro_tre", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 1),
        new Entry("ghe_dau", 0.98, 0.0, 0.98, 15.02, 11.44, 15.02, 1),
        new Entry("ghe_tua", 0.2, 0.0, 0.46, 15.8, 16.0, 15.54, 1),
        new Entry("ban_tra", 0.0, 0.0, 0.0, 16.0, 13.68, 16.0, 1),
        new Entry("mam_com", 0.0, 0.0, 0.0, 16.0, 5.439, 16.0, 1),
        new Entry("bo_ban_ghe", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 1),
        new Entry("am_chen", 0.0, 0.0, 0.0, 16.0, 12.8, 16.0, 1),
        new Entry("banh_chung_dat", 0.062, 0.0, 0.062, 15.938, 11.319, 15.938, 1),
        new Entry("banh_trung_thu_dat", 0.0, 0.0, 0.0, 16.0, 9.349, 16.0, 1),
        new Entry("canh_dao", 1.76, 0.0, 1.92, 15.52, 16.0, 14.08, 1),
        new Entry("canh_mai", 1.76, 0.0, 1.92, 15.52, 16.0, 14.08, 1),
        new Entry("co_dat", 6.88, 0.0, 6.56, 16.0, 16.0, 9.44, 1),
        new Entry("den_dau", 3.328, 0.0, 3.766, 13.183, 11.972, 12.234, 2),
        new Entry("mam_ngu_qua", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 1),
        new Entry("noi_dat", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 2),
        new Entry("pho_dat", 0.0, 0.0, 0.0, 16.0, 12.789, 16.0, 1),
        new Entry("trong_ech", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 1),
        new Entry("ban_tho", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 2),
        new Entry("vong", 0.0, 0.0, 0.96, 16.0, 16.0, 15.04, 1),
        new Entry("vong_xanh", 0.0, 0.0, 0.96, 16.0, 16.0, 15.04, 1),
        new Entry("vong_hoa", 0.0, 0.0, 0.96, 16.0, 16.0, 15.04, 1),
        new Entry("vong_la", 0.0, 0.0, 0.96, 16.0, 16.0, 15.04, 1),
        new Entry("vong_luoi", 0.0, 0.0, 0.96, 16.0, 16.0, 15.04, 1),
        new Entry("tho_ngoc", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 1),
        new Entry("banh_mi_dat", 0.0, 0.0, 4.325, 16.0, 14.994, 11.675, 1),
        new Entry("banh_tro_dat", 0.65, 0.0, 0.65, 15.35, 16.0, 15.35, 1),
        new Entry("nem_ran_dat", 0.0, 0.0, 0.0, 16.0, 7.35, 16.0, 1),
        new Entry("com_tam_dat", 0.0, 0.0, 0.0, 16.0, 5.292, 16.0, 1),
        new Entry("banh_xeo_dat", 0.0, 0.0, 0.0, 16.0, 5.292, 16.0, 1),
        new Entry("ca_phe_dat", 0.65, 0.0, 0.65, 15.35, 16.0, 15.35, 1),
        new Entry("ruou_nep_dat", 0.474, 0.0, 0.474, 15.526, 16.0, 15.526, 1),
        new Entry("nuoc_mia_dat", 1.385, 0.0, 3.59, 12.41, 16.0, 12.41, 1),
        new Entry("ca_kho_dat", 0.0, 0.0, 0.0, 16.0, 10.878, 16.0, 1),
        new Entry("bun_cha_dat", 1.679, 0.0, 0.0, 14.321, 6.762, 16.0, 1),
        new Entry("xoi_dat", 0.0, 0.0, 0.65, 16.0, 7.35, 15.35, 1),
        new Entry("goi_cuon_dat", 0.0, 0.0, 0.0, 16.0, 5.145, 16.0, 1),
        new Entry("thit_dong_dat", 0.0, 0.0, 0.0, 16.0, 8.232, 16.0, 1),
        new Entry("gio_cha_dat", 0.0, 0.0, 0.062, 16.0, 7.056, 15.938, 1),
        new Entry("mut_tet_dat", 0.0, 0.0, 0.0, 16.0, 4.704, 16.0, 1),
        new Entry("bun_bo_hue_dat", 0.0, 0.0, 0.0, 16.0, 10.29, 16.0, 1),
        new Entry("banh_cuon_dat", 0.0, 0.0, 0.0, 16.0, 4.116, 16.0, 1),
        new Entry("cao_lau_dat", 0.0, 0.0, 0.0, 16.0, 9.555, 16.0, 1),
        new Entry("che_ba_mau_dat", 2.267, 0.0, 2.267, 13.733, 16.0, 13.733, 1),
        new Entry("banh_flan_dat", 0.0, 0.0, 0.0, 16.0, 8.82, 16.0, 1),
        new Entry("banh_day_dat", 0.0, 0.0, 0.062, 16.0, 5.88, 15.938, 1),
        new Entry("suong_sao_dat", 0.0, 0.0, 0.0, 16.0, 10.878, 16.0, 1),
        new Entry("com_xanh_dat", 0.0, 0.0, 0.0, 16.0, 7.056, 16.0, 1),
        new Entry("khoai_nuong_dat", 0.0, 0.0, 0.65, 16.0, 6.321, 15.35, 1),
        new Entry("noi_nau", 0.0, 0.0, 0.0, 16.0, 16.0, 16.0, 2),
        new Entry("noi_lau", 0.0, 0.0, 0.0, 16.0, 14.88, 16.0, 2)
    };

    private Decor() {}
}
