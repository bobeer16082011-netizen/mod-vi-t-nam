scoreboard players operation #v vn4 = @s chetao
scoreboard players set @s chetao 0
scoreboard players enable @s chetao
scoreboard players set #chat vn4 0
execute if score #v vn4 matches 701..799 run scoreboard players set #chat vn4 1
execute if score #v vn4 matches 701..799 run scoreboard players remove #v vn4 100
execute if score #v vn4 matches 301..399 run scoreboard players set #chat vn4 1
execute if score #v vn4 matches 301..399 run scoreboard players remove #v vn4 100
execute if score #v vn4 matches 501..599 run scoreboard players set #chat vn4 1
execute if score #v vn4 matches 501..599 run scoreboard players remove #v vn4 100
execute if score #v vn4 matches 1 run return run function vn4:menu/fresh
execute if score #v vn4 matches 90 run return run function vn4:item/ban_che_tao
execute if score #v vn4 matches 91 run return run function vn4:table/place_cmd
execute if score #v vn4 matches 92 run return run function vn4:odo/summon_test
execute if score #v vn4 matches 93 run return run function vn4:odo/dismiss
execute if score #v vn4 matches 94 run return run function vn4:thuong/summon_test
execute if score #v vn4 matches 95 run return run function vn4:thuong/dismiss
execute if score #v vn4 matches 601 run function vn4:cook/gao_nep
execute if score #v vn4 matches 602 run function vn4:cook/bot_gao
execute if score #v vn4 matches 603 run function vn4:cook/soi_bun
execute if score #v vn4 matches 604 run function vn4:cook/banh_trang
execute if score #v vn4 matches 605 run function vn4:cook/nuoc_mam
execute if score #v vn4 matches 606 run function vn4:cook/rau_thom
execute if score #v vn4 matches 607 run function vn4:cook/la_dong
execute if score #v vn4 matches 608 run function vn4:cook/dau_xanh
execute if score #v vn4 matches 609 run function vn4:cook/pho
execute if score #v vn4 matches 610 run function vn4:cook/banh_mi
execute if score #v vn4 matches 611 run function vn4:cook/banh_chung
execute if score #v vn4 matches 612 run function vn4:cook/banh_tro
execute if score #v vn4 matches 613 run function vn4:cook/banh_trung_thu
execute if score #v vn4 matches 614 run function vn4:cook/ca_phe
execute if score #v vn4 matches 615 run function vn4:cook/ruou_nep
execute if score #v vn4 matches 616 run function vn4:cook/nem_ran
execute if score #v vn4 matches 617 run function vn4:cook/com_tam
execute if score #v vn4 matches 618 run function vn4:cook/nuoc_mia
execute if score #v vn4 matches 619 run function vn4:cook/banh_xeo
execute if score #v vn4 matches 620 run function vn4:cook/bun_cha
execute if score #v vn4 matches 621 run function vn4:cook/xoi
execute if score #v vn4 matches 622 run function vn4:cook/goi_cuon
execute if score #v vn4 matches 623 run function vn4:cook/thit_dong
execute if score #v vn4 matches 624 run function vn4:cook/gio_cha
execute if score #v vn4 matches 625 run function vn4:cook/mut_tet
execute if score #v vn4 matches 626 run function vn4:cook/bun_bo_hue
execute if score #v vn4 matches 627 run function vn4:cook/banh_cuon
execute if score #v vn4 matches 628 run function vn4:cook/cao_lau
execute if score #v vn4 matches 629 run function vn4:cook/che_ba_mau
execute if score #v vn4 matches 630 run function vn4:cook/banh_flan
execute if score #v vn4 matches 631 run function vn4:cook/banh_day
execute if score #v vn4 matches 632 run function vn4:cook/suong_sao
execute if score #v vn4 matches 633 run function vn4:cook/com_xanh
execute if score #v vn4 matches 634 run function vn4:cook/khoai_nuong
execute if score #v vn4 matches 635 run function vn4:cook/non_la
execute if score #v vn4 matches 636 run function vn4:cook/co
execute if score #v vn4 matches 637 run function vn4:cook/phao_hoa
execute if score #v vn4 matches 638 run function vn4:cook/long_den
execute if score #v vn4 matches 639 run function vn4:cook/cui
execute if score #v vn4 matches 640 run function vn4:cook/noi_dat
execute if score #v vn4 matches 641 run function vn4:cook/noi_nau
execute if score #v vn4 matches 642 run function vn4:cook/ban_tra
execute if score #v vn4 matches 643 run function vn4:cook/ghe_dau
execute if score #v vn4 matches 644 run function vn4:cook/ghe_tua
execute if score #v vn4 matches 645 run function vn4:cook/bo_ban_ghe
execute if score #v vn4 matches 646 run function vn4:cook/mam_com
execute if score #v vn4 matches 647 run function vn4:cook/vong
execute if score #v vn4 matches 648 run function vn4:cook/vong_xanh
execute if score #v vn4 matches 649 run function vn4:cook/vong_hoa
execute if score #v vn4 matches 650 run function vn4:cook/vong_la
execute if score #v vn4 matches 651 run function vn4:cook/vong_luoi
execute if score #v vn4 matches 652 run function vn4:cook/ro_tre
execute if score #v vn4 matches 653 run function vn4:cook/ban_tho
execute if score #v vn4 matches 654 run function vn4:cook/trong_ech
execute if score #v vn4 matches 655 run function vn4:cook/am_chen
execute if score #v vn4 matches 656 run function vn4:cook/den_dau
execute if score #v vn4 matches 657 run function vn4:cook/mam_ngu_qua
execute if score #v vn4 matches 658 run function vn4:cook/tho_ngoc
execute if score #v vn4 matches 659 run function vn4:cook/canh_dao
execute if score #v vn4 matches 660 run function vn4:cook/canh_mai
execute if score #v vn4 matches 661 run function vn4:cook/cay_dao
execute if score #v vn4 matches 662 run function vn4:cook/cay_mai
execute if score #v vn4 matches 663 run function vn4:cook/cau_doi
execute if score #v vn4 matches 664 run function vn4:cook/chu_phuc
execute if score #v vn4 matches 665 run function vn4:cook/chu_loc
execute if score #v vn4 matches 666 run function vn4:cook/chu_tho
execute if score #v vn4 matches 667 run function vn4:cook/lich
execute if score #v vn4 matches 668 run function vn4:cook/co_dat
execute if score #v vn4 matches 669 run function vn4:cook/pho_dat
execute if score #v vn4 matches 670 run function vn4:cook/banh_chung_dat
execute if score #v vn4 matches 671 run function vn4:cook/banh_trung_thu_dat
execute if score #v vn4 matches 672 run function vn4:cook/banh_mi_dat
execute if score #v vn4 matches 673 run function vn4:cook/banh_tro_dat
execute if score #v vn4 matches 674 run function vn4:cook/nem_ran_dat
execute if score #v vn4 matches 675 run function vn4:cook/com_tam_dat
execute if score #v vn4 matches 676 run function vn4:cook/banh_xeo_dat
execute if score #v vn4 matches 677 run function vn4:cook/ca_phe_dat
execute if score #v vn4 matches 678 run function vn4:cook/ruou_nep_dat
execute if score #v vn4 matches 679 run function vn4:cook/nuoc_mia_dat
execute if score #v vn4 matches 680 run function vn4:cook/ca_kho_dat
execute if score #v vn4 matches 681 run function vn4:cook/bun_cha_dat
execute if score #v vn4 matches 682 run function vn4:cook/xoi_dat
execute if score #v vn4 matches 683 run function vn4:cook/goi_cuon_dat
execute if score #v vn4 matches 684 run function vn4:cook/thit_dong_dat
execute if score #v vn4 matches 685 run function vn4:cook/gio_cha_dat
execute if score #v vn4 matches 686 run function vn4:cook/mut_tet_dat
execute if score #v vn4 matches 687 run function vn4:cook/bun_bo_hue_dat
execute if score #v vn4 matches 688 run function vn4:cook/banh_cuon_dat
execute if score #v vn4 matches 689 run function vn4:cook/cao_lau_dat
execute if score #v vn4 matches 690 run function vn4:cook/che_ba_mau_dat
execute if score #v vn4 matches 691 run function vn4:cook/banh_flan_dat
execute if score #v vn4 matches 692 run function vn4:cook/banh_day_dat
execute if score #v vn4 matches 693 run function vn4:cook/suong_sao_dat
execute if score #v vn4 matches 694 run function vn4:cook/com_xanh_dat
execute if score #v vn4 matches 695 run function vn4:cook/khoai_nuong_dat
execute if score #v vn4 matches 601..695 if score #chat vn4 matches 0 run function vn4:menu/open
execute if score #v vn4 matches 201 run function vn4:shop/odo_1
execute if score #v vn4 matches 202 run function vn4:shop/odo_2
execute if score #v vn4 matches 203 run function vn4:shop/odo_3
execute if score #v vn4 matches 204 run function vn4:shop/odo_4
execute if score #v vn4 matches 205 run function vn4:shop/odo_5
execute if score #v vn4 matches 206 run function vn4:shop/odo_6
execute if score #v vn4 matches 207 run function vn4:shop/odo_7
execute if score #v vn4 matches 208 run function vn4:shop/odo_8
execute if score #v vn4 matches 209 run function vn4:shop/odo_9
execute if score #v vn4 matches 210 run function vn4:shop/odo_10
execute if score #v vn4 matches 211 run function vn4:shop/odo_11
execute if score #v vn4 matches 201..211 if score #chat vn4 matches 0 run function vn4:shop/open_odo
execute if score #v vn4 matches 231 run function vn4:shop/thuong_1
execute if score #v vn4 matches 232 run function vn4:shop/thuong_2
execute if score #v vn4 matches 233 run function vn4:shop/thuong_3
execute if score #v vn4 matches 234 run function vn4:shop/thuong_4
execute if score #v vn4 matches 235 run function vn4:shop/thuong_5
execute if score #v vn4 matches 236 run function vn4:shop/thuong_6
execute if score #v vn4 matches 237 run function vn4:shop/thuong_7
execute if score #v vn4 matches 238 run function vn4:shop/thuong_8
execute if score #v vn4 matches 239 run function vn4:shop/thuong_9
execute if score #v vn4 matches 240 run function vn4:shop/thuong_10
execute if score #v vn4 matches 241 run function vn4:shop/thuong_11
execute if score #v vn4 matches 242 run function vn4:shop/thuong_12
execute if score #v vn4 matches 243 run function vn4:shop/thuong_13
execute if score #v vn4 matches 244 run function vn4:shop/thuong_14
execute if score #v vn4 matches 231..244 if score #chat vn4 matches 0 run function vn4:shop/open_thuong
execute if score #v vn4 matches 401 run function vn4:pot/start_pho
execute if score #v vn4 matches 402 run function vn4:pot/start_banh_mi
execute if score #v vn4 matches 403 run function vn4:pot/start_banh_chung
execute if score #v vn4 matches 404 run function vn4:pot/start_banh_tro
execute if score #v vn4 matches 405 run function vn4:pot/start_banh_trung_thu
execute if score #v vn4 matches 406 run function vn4:pot/start_ca_phe
execute if score #v vn4 matches 407 run function vn4:pot/start_ruou_nep
execute if score #v vn4 matches 408 run function vn4:pot/start_nem_ran
execute if score #v vn4 matches 409 run function vn4:pot/start_com_tam
execute if score #v vn4 matches 410 run function vn4:pot/start_nuoc_mia
execute if score #v vn4 matches 411 run function vn4:pot/start_banh_xeo
execute if score #v vn4 matches 412 run function vn4:pot/start_bun_cha
execute if score #v vn4 matches 413 run function vn4:pot/start_xoi
execute if score #v vn4 matches 414 run function vn4:pot/start_goi_cuon
execute if score #v vn4 matches 415 run function vn4:pot/start_thit_dong
execute if score #v vn4 matches 416 run function vn4:pot/start_gio_cha
execute if score #v vn4 matches 417 run function vn4:pot/start_mut_tet
execute if score #v vn4 matches 418 run function vn4:pot/start_bun_bo_hue
execute if score #v vn4 matches 419 run function vn4:pot/start_banh_cuon
execute if score #v vn4 matches 420 run function vn4:pot/start_cao_lau
execute if score #v vn4 matches 421 run function vn4:pot/start_che_ba_mau
execute if score #v vn4 matches 422 run function vn4:pot/start_banh_flan
execute if score #v vn4 matches 423 run function vn4:pot/start_banh_day
execute if score #v vn4 matches 424 run function vn4:pot/start_suong_sao
execute if score #v vn4 matches 425 run function vn4:pot/start_com_xanh
execute if score #v vn4 matches 426 run function vn4:pot/start_khoai_nuong
execute if score #v vn4 matches 401..426 if score #chat vn4 matches 0 run function vn4:pot/open
execute if score #v vn4 matches 96 run return run function vn4:lan/summon_test
execute if score #v vn4 matches 97 run return run function vn4:lan/dismiss
