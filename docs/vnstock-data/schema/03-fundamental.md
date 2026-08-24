## Phiên bản 3.2.8

Định dạng dữ liệu bảng dài (long format) với cột giá trị luôn là số `float`. Dưới đây là mẫu minh hoạ (15 tiêu chí đầu tiên) cho cấu trúc dữ liệu mới của từng loại báo cáo:

**Lưu ý:** Tên cột của DataFrame trả về là dạng viết thường snake\_case.

### Fundamental().equity('TCB').balance\_sheet() (v3.2.8)

| period | id    | name                           | order | level | off\_balance | unit | value            |
| :----- | :---- | :----------------------------- | :---- | :---- | :----------- | :--- | :--------------- |
| 2018   | bsa2  | Tiền mặt, vàng bạc, đá quý     | 1     | 1     | False        | VNĐ  | 2606467000000.0  |
| 2018   | bsa29 | Tài sản cố định                | 2     | 1     | False        | VNĐ  | 1718596000000.0  |
| 2018   | bsa30 | Tài sản cố định hữu hình       | 3     | 2     | False        | VNĐ  | 788016000000.0   |
| 2018   | bsa31 | Nguyên giá TSCĐ hữu hình       | 4     | 3     | False        | VNĐ  | 1835272000000.0  |
| 2018   | bsa32 | Hao mòn TSCĐ hữu hình          | 5     | 3     | False        | VNĐ  | -1047256000000.0 |
| 2018   | bsa33 | Tài sản cố định thuê tài chính | 6     | 2     | False        | VNĐ  | 0.0              |
| 2018   | bsa34 | Nguyên giá TSCĐ thuê tài chính | 7     | 3     | False        | VNĐ  | 0.0              |
| 2018   | bsa35 | Hao mòn TSCĐ thuê tài chính    | 8     | 3     | False        | VNĐ  | 0.0              |
| 2018   | bsa36 | Tài sản cố định vô hình        | 9     | 2     | False        | VNĐ  | 930580000000.0   |
| 2018   | bsa37 | Nguyên giá TSCĐ vô hình        | 10    | 3     | False        | VNĐ  | 1540037000000.0  |
| 2018   | bsa38 | Hao mòn TSCĐ vô hình           | 11    | 3     | False        | VNĐ  | -609457000000.0  |
| 2018   | bsa40 | Bất động sản đầu tư            | 12    | 1     | False        | VNĐ  | 1196324000000.0  |
| 2018   | bsa41 | Nguyên giá bất động sản đầu tư | 13    | 2     | False        | VNĐ  | 1435699000000.0  |
| 2018   | bsa42 | Hao mòn bất động sản đầu tư    | 14    | 2     | False        | VNĐ  | -239375000000.0  |
| 2018   | bsa43 | Góp vốn, đầu tư dài hạn        | 15    | 1     | False        | VNĐ  | 12223000000.0    |

### Fundamental().equity('TCB').cash\_flow() (v3.2.8)

| period | id    | name                                                                                          | order | level | off\_balance | unit | value            |
| :----- | :---- | :-------------------------------------------------------------------------------------------- | :---- | :---- | :----------- | :--- | :--------------- |
| 2018   | cfa9  | Lưu chuyển tiền thuần từ hoạt động kinh doanh trước những thay đổi về tài sản và vốn lưu động | 1     | 1     | False        | VNĐ  | 9926403000000.0  |
| 2018   | cfa15 | Thuế thu nhập doanh nghiệp đã trả                                                             | 2     | 2     | False        | VNĐ  | 0.0              |
| 2018   | cfa18 | Lưu chuyển tiền thuần từ các hoạt động sản xuất kinh doanh                                    | 3     | 1     | False        | VNĐ  | 298932000000.0   |
| 2018   | cfa19 | Mua sắm TSCĐ                                                                                  | 4     | 2     | False        | VNĐ  | -401574000000.0  |
| 2018   | cfa20 | Tiền thu được từ thanh lý, nhượng bán tài sản cố định                                         | 5     | 2     | False        | VNĐ  | 6097000000.0     |
| 2018   | cfa23 | Tiền chi đầu tư, góp vốn vào các đơn vị khác                                                  | 6     | 2     | False        | VNĐ  | -799000000.0     |
| 2018   | cfa24 | Tiền thu từ đầu tư, góp vốn vào các đơn vị khác                                               | 7     | 2     | False        | VNĐ  | 915560000000.0   |
| 2018   | cfa25 | Tiền thu cổ tức và lợi nhuận được chia từ các khoản đầu tư góp vốn dài hạn                    | 8     | 2     | False        | VNĐ  | 275000000.0      |
| 2018   | cfa26 | Lưu chuyển tiền thuần từ hoạt động đầu tư                                                     | 9     | 1     | False        | VNĐ  | 519470000000.0   |
| 2018   | cfa27 | Tăng vốn cổ phần từ góp vốn và/hoặc phát hành cổ phiếu                                        | 10    | 2     | False        | VNĐ  | 0.0              |
| 2018   | cfa32 | Cổ tức trả cho cổ đông, lợi nhuận đã chia                                                     | 11    | 2     | False        | VNĐ  | 0.0              |
| 2018   | cfa34 | Lưu chuyển tiền thuần trong kỳ                                                                | 12    | 1     | False        | VNĐ  | 13699378000000.0 |
| 2018   | cfa36 | Tiền và các khoản tương đương tiền tài thời điểm đầu kỳ                                       | 13    | 1     | False        | VNĐ  | 22681199000000.0 |
| 2018   | cfa37 | Điều chỉnh ảnh hưởng của thay đổi tỷ giá                                                      | 14    | 1     | False        | VNĐ  | 0.0              |
| 2018   | cfa38 | Tiền và các khoản tương đương tiền tại thời điểm cuối kỳ                                      | 15    | 1     | False        | VNĐ  | 37198979000000.0 |

### Fundamental().equity('TCB').income\_statement() (v3.2.8)

| period | id    | name                                        | order | level | off\_balance | unit | value             |
| :----- | :---- | :------------------------------------------ | :---- | :---- | :----------- | :--- | :---------------- |
| 2018   | isa16 | Tổng lợi nhuận/lỗ trước thuế                | 1     | 1     | False        | VNĐ  | 10661016000000.0  |
| 2018   | isa17 | Chi phí thuế TNDN hiện hành                 | 2     | 2     | False        | VNĐ  | -2185246000000.0  |
| 2018   | isa18 | Chi phí thuế TNDN hoãn lại                  | 3     | 2     | False        | VNĐ  | -1773000000.0     |
| 2018   | isa19 | Chi phí thuế thu nhập doanh nghiệp          | 4     | 1     | False        | VNĐ  | -2187019000000.0  |
| 2018   | isa20 | Lợi nhuận sau thuế                          | 5     | 1     | False        | VNĐ  | 8473997000000.0   |
| 2018   | isa21 | Lợi ích của cổ đông thiểu số                | 6     | 2     | False        | VNĐ  | -11222000000.0    |
| 2018   | isa22 | Cổ đông của Công ty mẹ                      | 7     | 2     | False        | VNĐ  | 8462775000000.0   |
| 2018   | isa23 | Lãi cơ bản trên cổ phiếu (VND)              | 8     | 1     | False        | VNĐ  | 3816.0            |
| 2018   | isa24 | Lãi trên cổ phiếu pha loãng (VND)           | 9     | 1     | False        | VNĐ  | 0.0               |
| 2018   | isb25 | Thu nhập lãi và các khoản thu nhập tương tự | 10    | 1     | False        | VNĐ  | 21413626000000.0  |
| 2018   | isb26 | Chi phí lãi và các chi phí tương tự         | 11    | 1     | False        | VNĐ  | -10023687000000.0 |
| 2018   | isb27 | Thu nhập lãi thuần                          | 12    | 1     | False        | VNĐ  | 11389939000000.0  |
| 2018   | isb28 | Thu nhập từ dịch vụ                         | 13    | 1     | False        | VNĐ  | 4188317000000.0   |
| 2018   | isb29 | Chi phí dịch vụ                             | 14    | 1     | False        | VNĐ  | -915737000000.0   |
| 2018   | isb30 | Lãi/Lỗ thuần từ hoạt động dịch vụ           | 15    | 1     | False        | VNĐ  | 3272580000000.0   |

### Fundamental().equity('TCB').ratio() (v3.2.8)

| period | id              | name                       | order | level | off\_balance | unit | value          |
| :----- | :-------------- | :------------------------- | :---- | :---- | :----------- | :--- | :------------- |
| 2018   | pe              | P/E                        | 1     | 1     | False        | VNĐ  | 20.4833705014  |
| 2018   | pb              | P/B                        | 2     | 1     | False        | VNĐ  | 3.340172852    |
| 2018   | ps              | P/S                        | 3     | 1     | False        | VNĐ  | 9.4132882051   |
| 2018   | priceToCashFlow | Giá trên dòng tiền         | 4     | 1     | False        | VNĐ  | 577.8292544124 |
| 2018   | evToEbitda      | EV/EBITDA                  | 5     | 1     | False        | VNĐ  | 0.0            |
| 2018   | cashRatio       | Tỷ lệ tiền mặt             | 6     | 1     | False        | %    | 0.0            |
| 2018   | quickRatio      | Tỷ lệ thanh toán nhanh     | 7     | 1     | False        | %    | 0.0            |
| 2018   | currentRatio    | Tỷ lệ thanh toán hiện hành | 8     | 1     | False        | %    | 0.0            |
| 2018   | debtToEquity    | Nợ/Vốn chủ sở hữu          | 9     | 1     | False        | %    | 14.15          |
| 2018   | debtToAsset     | Nợ/Tổng tài sản            | 10    | 1     | False        | %    | 5.0            |
| 2018   | roe             | ROE                        | 11    | 1     | False        | %    | 18.5           |
| 2018   | roa             | ROA                        | 12    | 1     | False        | %    | 2.5            |
| 2018   | roic            | ROIC                       | 13    | 1     | False        | %    | 16.5           |
| 2018   | grossMargin     | Biên lợi nhuận gộp         | 14    | 1     | False        | %    | 0.0            |
| 2018   | netMargin       | Biên lợi nhuận ròng        | 15    | 1     | False        | %    | 25.1           |

### Fundamental().equity('TCB').note() (v3.2.8)

| period | id    | name                                             | order | level | off\_balance | unit | value             |
| :----- | :---- | :----------------------------------------------- | :---- | :---- | :----------- | :--- | :---------------- |
| 2018   | nob1  | Các khoản cho vay phân theo đối tượng khách hàng | 1     | 1     | False        | VNĐ  | 159939217000000.0 |
| 2018   | nob2  | Cho vay các tổ chức kinh tế, cá nhân trong nước  | 2     | 2     | False        | VNĐ  | 158971627000000.0 |
| 2018   | nob3  | Chiết khấu thương phiếu và giấy tờ có giá        | 3     | 2     | False        | VNĐ  | 361280000000.0    |
| 2018   | nob4  | Cho thuê tài chính                               | 4     | 2     | False        | VNĐ  | 0.0               |
| 2018   | nob5  | Các khoản trả thay khách hàng                    | 5     | 2     | False        | VNĐ  | 94473000000.0     |
| 2018   | nob6  | Cho vay bằng vốn tài trợ, uỷ thác đầu tư         | 6     | 2     | False        | VNĐ  | 472609000000.0    |
| 2018   | nob7  | Cho vay đối với các tổ chức, cá nhân nước ngoài  | 7     | 2     | False        | VNĐ  | 39228000000.0     |
| 2018   | nob8  | Cho vay theo chỉ định của Chính phủ              | 8     | 2     | False        | VNĐ  | 0.0               |
| 2018   | nob9  | Nợ cho vay được khoanh và nợ chờ xử lý           | 9     | 2     | False        | VNĐ  | 0.0               |
| 2018   | nob10 | Các khoản cho vay khác                           | 10    | 2     | False        | VNĐ  | 0.0               |
| 2018   | nob11 | Các khoản cho vay phân theo ngành                | 11    | 1     | False        | VNĐ  | 159939217000000.0 |
| 2018   | nob12 | Thương mại                                       | 12    | 2     | False        | VNĐ  | 21171980000000.0  |
| 2018   | nob13 | Nông nghiệp và lâm nghiệp                        | 13    | 2     | False        | VNĐ  | 260998000000.0    |
| 2018   | nob14 | Sản xuất                                         | 14    | 2     | False        | VNĐ  | 23099727000000.0  |
| 2018   | nob15 | Công nghiệp chế biến, chế tạo                    | 15    | 2     | False        | VNĐ  | 19076386000000.0  |

## Phiên bản trước 3.2.8

### Fundamental().equity('TCB').balance\_sheet()

| Tên Cột                                                                         | Kiểu Dữ Liệu | Ý Nghĩa             | Giá Trị Mẫu        |
| ------------------------------------------------------------------------------- | ------------ | ------------------- | ------------------ |
| **`period`**                                                                    | `object`     | Kỳ                  | `2026-Q2`          |
| **`a_tai_san`**                                                                 | `object`     | <br />              | None               |
| **`i_tien_mat_vang_bac_da_quy`**                                                | `object`     | <br />              | `3909425000000`    |
| **`ii_tien_gui_tai_nhnn`**                                                      | `object`     | <br />              | `95127975000000`   |
| **`iii_tien_vang_gui_tai_cac_tctd_khac_va_cho_vay_cac_tctd_khac`**              | `object`     | <br />              | `85416520000000`   |
| **`1_tien_vang_gui_tai_cac_tctd_khac`**                                         | `object`     | <br />              | `72701055000000`   |
| **`2_cho_vay_cac_tctd_khac`**                                                   | `object`     | <br />              | `12896615000000`   |
| **`3_du_phong_rui_ro_cho_vay_cac_tctd_khac`**                                   | `object`     | <br />              | `-181150000000`    |
| **`iv_chung_khoan_kinh_doanh`**                                                 | `object`     | <br />              | `342780000000`     |
| **`1_chung_khoan_kinh_doanh`**                                                  | `object`     | <br />              | `348048000000`     |
| **`2_du_phong_giam_gia_chung_khoan_kinh_doanh`**                                | `object`     | <br />              | `-5268000000`      |
| **`v_cac_cong_cu_tai_chinh_phai_sinh_va_cac_tai_san_tai_chinh_khac`**           | `object`     | <br />              | None               |
| **`vi_cho_vay_khach_hang`**                                                     | `object`     | <br />              | `835813283000000`  |
| **`1_cho_vay_va_cho_thue_tai_chinh_khach_hang`**                                | `object`     | <br />              | `847335568000000`  |
| **`2_du_phong_rui_ro_cho_vay_va_cho_thue_tai_chinh_khach_hang`**                | `object`     | <br />              | `-11522285000000`  |
| **`vii_hoat_dong_mua_no`**                                                      | `object`     | <br />              | `17800000000`      |
| **`1_mua_no`**                                                                  | `object`     | <br />              | `19617000000`      |
| **`2_du_phong_rui_ro_hoat_dong_mua_no`**                                        | `object`     | <br />              | `-1817000000`      |
| **`viii_chung_khoan_dau_tu`**                                                   | `object`     | <br />              | `179944154000000`  |
| **`1_chung_khoan_dau_tu_san_sang_de_ban`**                                      | `object`     | <br />              | `180698281000000`  |
| **`2_chung_khoan_dau_tu_giu_den_ngay_dao_han`**                                 | `object`     | <br />              | None               |
| **`3_du_phong_giam_gia_chung_khoan_dau_tu`**                                    | `object`     | <br />              | `-754127000000`    |
| **`ix_gop_von_dau_tu_dai_han`**                                                 | `object`     | <br />              | `3076756000000`    |
| **`1_dau_tu_vao_cong_ty_con`**                                                  | `object`     | <br />              | None               |
| **`2_dau_tu_vao_cong_ty_lien_doanh_lien_ket`**                                  | `object`     | <br />              | `27397000000`      |
| **`3_dau_tu_dai_han_khac`**                                                     | `object`     | <br />              | `3050508000000`    |
| **`4_du_phong_giam_gia_dau_tu_dai_han`**                                        | `object`     | <br />              | `-1149000000`      |
| **`x_tai_san_co_dinh`**                                                         | `object`     | <br />              | `12324755000000`   |
| **`1_tai_san_co_dinh_huu_hinh`**                                                | `object`     | <br />              | `6185743000000`    |
| **`nguyen_gia_tscd`**                                                           | `object`     | <br />              | `10546242000000`   |
| **`hao_mon_tscd`**                                                              | `object`     | <br />              | `-4407230000000`   |
| **`2_tai_san_co_dinh_thue_tai_chinh`**                                          | `object`     | <br />              | None               |
| **`3_tai_san_co_dinh_vo_hinh`**                                                 | `object`     | <br />              | `6139012000000`    |
| **`a_nguyen_gia_bdsdt`**                                                        | `object`     | <br />              | None               |
| **`b_hao_mon_bdsdt`**                                                           | `object`     | <br />              | None               |
| **`xii_tai_san_co_khac`**                                                       | `object`     | <br />              | `57103475000000`   |
| **`1_cac_khoan_phai_thu`**                                                      | `object`     | <br />              | `43068933000000`   |
| **`2_cac_khoan_lai_phi_phai_thu`**                                              | `object`     | <br />              | `11375555000000`   |
| **`3_tai_san_thue_tndn_hoan_lai`**                                              | `object`     | <br />              | `45870000000`      |
| **`4_tai_san_co_khac`**                                                         | `object`     | <br />              | `2623560000000`    |
| **`trong_do_loi_the_thuong_mai`**                                               | `object`     | <br />              | None               |
| **`5_cac_khoan_du_phong_rui_ro_cho_cac_tai_san_co_noi_bang_khac`**              | `object`     | <br />              | `-10443000000`     |
| **`total_assets`**                                                              | `object`     | Tổng tài sản        | `1273076923000000` |
| **`b_no_phai_tra_va_von_chu_so_huu`**                                           | `object`     | <br />              | None               |
| **`i_cac_khoan_no_chinh_phu_va_nhnn`**                                          | `object`     | <br />              | `8245783000000`    |
| **`ii_tien_gui_va_vay_cac_tctd_khac`**                                          | `object`     | <br />              | `164019459000000`  |
| **`1_tien_gui_cua_cac_tctd_khac`**                                              | `object`     | <br />              | `90685022000000`   |
| **`2_vay_cac_tctd_khac`**                                                       | `object`     | <br />              | `73334437000000`   |
| **`iii_tien_gui_cua_khach_hang`**                                               | `object`     | <br />              | `662447730000000`  |
| **`iv_cac_cong_cu_tai_chinh_phai_sinh_va_cac_khoan_no_tai_chinh_khac`**         | `object`     | <br />              | `2214942000000`    |
| **`v_von_tai_tro_uy_thac_dau_tu_cho_vay_ma_tctd_chiu_rui_ro`**                  | `object`     | <br />              | None               |
| **`vi_phat_hanh_giay_to_co_gia`**                                               | `object`     | <br />              | `212079904000000`  |
| **`vii_cac_khoan_no_khac`**                                                     | `object`     | <br />              | `35071955000000`   |
| **`1_cac_khoan_lai_phi_phai_tra`**                                              | `object`     | <br />              | `13509983000000`   |
| **`2_thue_tndn_hoan_lai_phai_tra`**                                             | `object`     | <br />              | None               |
| **`3_cac_khoan_phai_tra_va_cong_no_khac`**                                      | `object`     | <br />              | `21561972000000`   |
| **`4_du_phong_rui_ro_khac_du_phong_cho_cong_no_tiem_an_va_cam_ket_ngoai_bang`** | `object`     | <br />              | None               |
| **`liabilities`**                                                               | `object`     | Nợ phải trả         | `1084079773000000` |
| **`viii_von_va_cac_quy`**                                                       | `object`     | <br />              | `188997150000000`  |
| **`1_von_cua_tctd`**                                                            | `object`     | <br />              | `82324295000000`   |
| **`a_von_dieu_le`**                                                             | `object`     | <br />              | `70862404000000`   |
| **`b_von_dau_tu_xdcb`**                                                         | `object`     | <br />              | None               |
| **`c_thang_du_von_co_phan`**                                                    | `object`     | <br />              | `-124000000`       |
| **`d_co_phieu_quy`**                                                            | `object`     | <br />              | None               |
| **`e_co_phieu_uu_dai`**                                                         | `object`     | <br />              | None               |
| **`g_von_khac`**                                                                | `object`     | <br />              | `11462015000000`   |
| **`2_quy_cua_tctd`**                                                            | `object`     | <br />              | `28659714000000`   |
| **`3_chenh_lech_ty_gia_hoi_doai`**                                              | `object`     | <br />              | None               |
| **`4_chenh_lech_danh_gia_lai_tai_san`**                                         | `object`     | <br />              | None               |
| **`5_loi_nhuan_chua_phan_phoi_lo_luy_ke`**                                      | `object`     | <br />              | `68178258000000`   |
| **`6_loi_ich_co_dong_khong_kiem_soat`**                                         | `object`     | <br />              | `9834883000000`    |
| **`ix_loi_ich_cua_co_dong_thieu_so`**                                           | `object`     | <br />              | None               |
| **`total_liabilities_equity`**                                                  | `object`     | Tổng cộng Nguồn vốn | `1273076923000000` |
| **`vii_chung_khoan_dau_tu`**                                                    | `object`     | <br />              | None               |
| **`viii_gop_von_dau_tu_dai_han`**                                               | `object`     | <br />              | None               |
| **`ix_tai_san_co_dinh`**                                                        | `object`     | <br />              | None               |
| **`x_bat_dong_san_dau_tu`**                                                     | `object`     | <br />              | None               |
| **`xi_tai_san_co_khac`**                                                        | `object`     | <br />              | None               |

### Fundamental().equity('TCB').cash\_flow()

| Tên Cột                                                                     | Kiểu Dữ Liệu | Ý Nghĩa                                                           | Giá Trị Mẫu |
| --------------------------------------------------------------------------- | ------------ | ----------------------------------------------------------------- | ----------- |
| **`adjustment_for_exchange_rate_changes`**                                  | `object`     | Adjustment For Exchange Tỷ lệ/Lãi suất Changes                    | None        |
| **`cash_and_cash_equivalents_at_beginning_of_period`**                      | `object`     | Tiền và tương đương tiền đầu kỳ                                   | None        |
| **`cash_and_cash_equivalents_at_end_of_period`**                            | `object`     | Tiền và tương đương tiền cuối kỳ                                  | None        |
| **`cash_from_debt_write_offs`**                                             | `object`     | Tiền From Debt Write Offs                                         | None        |
| **`corporate_income_tax_paid`**                                             | `object`     | Corporate Thu nhập Tax Paid                                       | None        |
| **`decrease_in_provisions_for_loss`**                                       | `object`     | Decrease in provisions for loss                                   | None        |
| **`dividends_and_profit_from_long_term_investments`**                       | `object`     | Dividends And Lợi nhuận From Long Term Đầu tư                     | None        |
| **`dividends_paid_to_shareholders`**                                        | `object`     | Dividends paid to shareholders                                    | None        |
| **`increase_decrease_in_customer_deposits`**                                | `object`     | Tăng/giảm customer deposits                                       | None        |
| **`increase_decrease_in_debts_to_government_and_sbv`**                      | `object`     | Tăng/giảm debts to government and sbv                             | None        |
| **`increase_decrease_in_deposits_and_borrowings_from_credit_institutions`** | `object`     | Tăng/giảm deposits and borrowings from credit institutions        | None        |
| **`increase_decrease_in_deposits_and_loans_to_other_credit_institutions`**  | `object`     | Tăng/giảm deposits and loans to other credit institutions         | None        |
| **`increase_decrease_in_derivatives_and_other_financial_instruments`**      | `object`     | Tăng/giảm derivatives and other financial instruments             | None        |
| **`increase_decrease_in_derivatives_and_other_financial_liabilities`**      | `object`     | Tăng/giảm derivatives and other financial liabilities             | None        |
| **`increase_decrease_in_issued_valuable_papers`**                           | `object`     | Tăng/giảm issued valuable papers                                  | None        |
| **`increase_decrease_in_loans_to_customers`**                               | `object`     | Tăng/giảm loans to customers                                      | None        |
| **`increase_decrease_in_sponsored_capital`**                                | `object`     | Tăng/giảm sponsored capital                                       | None        |
| **`increase_decrease_in_trading_securities`**                               | `object`     | Tăng/giảm trading securities                                      | None        |
| **`increase_in_capital_from_contribution_and_or_share_issuance`**           | `object`     | Increase in capital from contribution and or share issuance       | None        |
| **`interest_and_similar_expenses_paid`**                                    | `object`     | Interest and similar expenses paid                                | None        |
| **`interest_and_similar_income_received`**                                  | `object`     | Interest And Similar Thu nhập Received                            | None        |
| **`net_cash_flow_for_the_period`**                                          | `object`     | Lưu chuyển tiền thuần trong kỳ                                    | None        |
| **`net_cash_flows_from_financing_activities`**                              | `object`     | Lưu chuyển tiền thuần từ HĐTC                                     | None        |
| **`net_cash_flows_from_investing_activities`**                              | `object`     | Lưu chuyển tiền thuần từ HĐĐT                                     | None        |
| **`net_cash_flows_from_operating_activities`**                              | `object`     | Lưu chuyển tiền thuần từ HĐKD                                     | None        |
| **`net_cash_from_operating_activities_before_working_capital_changes`**     | `object`     | Net Tiền From Operating Activities Before Working Capital Changes | None        |
| **`net_cash_from_trading_activities`**                                      | `object`     | Net Tiền From Trading Activities                                  | None        |
| **`other_changes_in_operating_assets`**                                     | `object`     | Other Changes In Operating Tài sản                                | None        |
| **`other_changes_in_operating_liabilities`**                                | `object`     | Other Changes In Operating Nợ                                     | None        |
| **`other_income`**                                                          | `object`     | Other Thu nhập                                                    | None        |
| **`payments_for_employees_and_management`**                                 | `object`     | Payments for employees and management                             | None        |
| **`payments_for_investment_in_other_entities`**                             | `object`     | Payments for investment in other entities                         | None        |
| **`payments_for_long_term_valuable_papers_and_long_term_borrowings`**       | `object`     | Payments for long term valuable papers and long term borrowings   | None        |
| **`payments_from_credit_institution_funds`**                                | `object`     | Payments from credit institution funds                            | None        |
| **`payments_from_disposal_of_fixed_assets`**                                | `object`     | Payments From Disposal Of Fixed Tài sản                           | None        |
| **`period`**                                                                | `object`     | Kỳ                                                                | `2026-Q2`   |
| **`purchase_of_fixed_assets`**                                              | `object`     | Purchase Of Fixed Tài sản                                         | None        |
| **`purchase_of_investment_properties`**                                     | `object`     | Purchase of investment properties                                 | None        |
| **`receipts_from_disposal_of_fixed_assets`**                                | `object`     | Receipts From Disposal Of Fixed Tài sản                           | None        |
| **`receipts_from_investment_in_other_entities`**                            | `object`     | Receipts from investment in other entities                        | None        |
| **`receipts_from_long_term_valuable_papers_and_long_term_borrowings`**      | `object`     | Receipts from long term valuable papers and long term borrowings  | None        |
| **`receipts_from_sale_of_investment_properties`**                           | `object`     | Receipts from sale of investment properties                       | None        |
| **`receipts_from_treasury_shares`**                                         | `object`     | Receipts from treasury shares                                     | None        |
| **`service_income_received`**                                               | `object`     | Service Thu nhập Received                                         | None        |

### Fundamental().equity('TCB').income\_statement()

| Tên Cột                                                                                                           | Kiểu Dữ Liệu | Ý Nghĩa | Giá Trị Mẫu      |
| ----------------------------------------------------------------------------------------------------------------- | ------------ | ------- | ---------------- |
| **`period`**                                                                                                      | `object`     | Kỳ      | `2026-Q2`        |
| **`1_thu_nhap_lai_va_cac_khoan_thu_nhap_tuong_tu`**                                                               | `object`     | <br />  | `22861342000000` |
| **`2_chi_phi_lai_va_cac_chi_phi_tuong_tu`**                                                                       | `object`     | <br />  | `12098340000000` |
| **`i_thu_nhap_lai_thuan`**                                                                                        | `object`     | <br />  | `10763002000000` |
| **`3_thu_nhap_tu_hoat_dong_dich_vu`**                                                                             | `object`     | <br />  | `5004364000000`  |
| **`4_chi_phi_hoat_dong_dich_vu`**                                                                                 | `object`     | <br />  | `1342166000000`  |
| **`ii_lai_lo_thuan_tu_hoat_dong_dich_vu`**                                                                        | `object`     | <br />  | `3662198000000`  |
| **`iii_lai_lo_thuan_tu_hoat_dong_kinh_doanh_ngoai_hoi_va_vang`**                                                  | `object`     | <br />  | `-68527000000`   |
| **`iv_lai_lo_thuan_tu_mua_ban_chung_khoan_kinh_doanh`**                                                           | `object`     | <br />  | `28494000000`    |
| **`v_lai_lo_thuan_tu_mua_ban_chung_khoan_dau_tu`**                                                                | `object`     | <br />  | `81770000000`    |
| **`5_thu_nhap_tu_hoat_dong_khac`**                                                                                | `object`     | <br />  | `2105280000000`  |
| **`6_chi_phi_hoat_dong_khac`**                                                                                    | `object`     | <br />  | `1635335000000`  |
| **`vi_lai_lo_thuan_tu_hoat_dong_khac`**                                                                           | `object`     | <br />  | `469945000000`   |
| **`vii_thu_nhap_tu_gop_von_mua_co_phan`**                                                                         | `object`     | <br />  | `4899000000`     |
| **`viii_chi_phi_hoat_dong`**                                                                                      | `object`     | <br />  | `4620127000000`  |
| **`ix_loi_nhuan_thuan_tu_hoat_dong_kinh_doanh_truoc_chi_phi_du_phong_rui_ro_tin_dung_i_ii_iii_iv_v_vi_vii_viii`** | `object`     | <br />  | `10321654000000` |
| **`x_chi_phi_du_phong_rui_ro_tin_dung`**                                                                          | `object`     | <br />  | `651638000000`   |
| **`xi_tong_loi_nhuan_truoc_thue_ix_x`**                                                                           | `object`     | <br />  | `9670016000000`  |
| **`7_chi_phi_thue_tndn_hien_hanh`**                                                                               | `object`     | <br />  | `1948060000000`  |
| **`8_chi_phi_thue_tndn_hoan_lai`**                                                                                | `object`     | <br />  | `-4686000000`    |
| **`xii_chi_phi_thue_tndn`**                                                                                       | `object`     | <br />  | `1943374000000`  |
| **`xiii_loi_nhuan_sau_thue_xi_xii`**                                                                              | `object`     | <br />  | `7726642000000`  |
| **`xiv_loi_ich_cua_co_dong_thieu_so`**                                                                            | `object`     | <br />  | `376583000000`   |
| **`xv_loi_nhuan_sau_thue_cua_co_dong_cua_ngan_hang_me_xiii_xiv`**                                                 | `object`     | <br />  | `7350059000000`  |

### Fundamental().equity('TCB').note()

| Tên Cột                                                                         | Kiểu Dữ Liệu | Ý Nghĩa                                   | Giá Trị Mẫu         |
| ------------------------------------------------------------------------------- | ------------ | ----------------------------------------- | ------------------- |
| **`period`**                                                                    | `object`     | Kỳ                                        | `2018`              |
| **`administration_activities_and_supportive_services`**                         | `object`     | <br />                                    | `201007000000.0`    |
| **`agriculture_and_forestry`**                                                  | `object`     | <br />                                    | `260998000000.0`    |
| **`allowances_for_available_for_sale_securities`**                              | `object`     | <br />                                    | `-189691000000.0`   |
| **`allowances_for_decline_in_value_of_available_for_sale_securities`**          | `object`     | <br />                                    | `-3797000000.0`     |
| **`allowances_for_decline_in_value_of_held_to_maturity_investment_securities`** | `object`     | <br />                                    | `0.0`               |
| **`allowances_for_decline_in_value_of_trading_securities`**                     | `object`     | <br />                                    | `-317000000.0`      |
| **`allowances_for_held_to_maturity_investment_securities`**                     | `object`     | <br />                                    | `-159422000000.0`   |
| **`allowances_for_special_bonds`**                                              | `object`     | <br />                                    | `0.0`               |
| **`allowances_for_trading_securities`**                                         | `object`     | <br />                                    | `-10861000000.0`    |
| **`arts_and_entertainment`**                                                    | `object`     | <br />                                    | `127065000000.0`    |
| **`asset_expenses`**                                                            | `object`     | <br />                                    | `1020053000000.0`   |
| **`available_for_sale_investment_securities`**                                  | `object`     | Available For Sale Investment Chứng khoán | `66435570000000.0`  |
| **`bad`**                                                                       | `object`     | <br />                                    | `1703181000000.0`   |
| **`car`**                                                                       | `object`     | <br />                                    | `0.143`             |
| **`central`**                                                                   | `object`     | <br />                                    | `0.0`               |
| **`community_activities`**                                                      | `object`     | <br />                                    | `0.0`               |
| **`construction`**                                                              | `object`     | <br />                                    | `8095573000000.0`   |
| **`current`**                                                                   | `object`     | <br />                                    | `154548122000000.0` |
| **`current_deposits`**                                                          | `object`     | <br />                                    | `54612613000000.0`  |
| **`debt_securities`**                                                           | `object`     | <br />                                    | `408110548000000.0` |
| **`debt_securities_issued_by_other_local_credit_institutions`**                 | `object`     | <br />                                    | `0.0`               |
| **`debt_securities_issued_by_other_local_economic_entities`**                   | `object`     | <br />                                    | `20206200000000.0`  |
| **`denominated_in_fc`**                                                         | `object`     | <br />                                    | `13572795000000.0`  |
| **`denominated_in_fc_and_gold`**                                                | `object`     | <br />                                    | `9352730000000.0`   |
| **`denominated_in_vnd`**                                                        | `object`     | <br />                                    | `676856448000000.0` |
| **`deposit_interest_expenses`**                                                 | `object`     | <br />                                    | `8233723000000.0`   |
| **`deposits_by_currency`**                                                      | `object`     | <br />                                    | `201414532000000.0` |
| **`deposits_by_type_of_customers`**                                             | `object`     | <br />                                    | `201414532000000.0` |
| **`deposits_by_type_of_deposits`**                                              | `object`     | <br />                                    | `201414532000000.0` |
| **`deposits_for_special_purposes`**                                             | `object`     | <br />                                    | `0.0`               |
| **`depreciation`**                                                              | `object`     | <br />                                    | `259603000000.0`    |
| **`discounted_notes_and_valuable_papers`**                                      | `object`     | <br />                                    | `361280000000.0`    |
| **`domestic_businesses_and_individuals`**                                       | `object`     | <br />                                    | `158971627000000.0` |
| **`doubtful`**                                                                  | `object`     | <br />                                    | `862510000000.0`    |
| **`education_and_training`**                                                    | `object`     | <br />                                    | `154973000000.0`    |
| **`electricity_fuel_and_hot_water_generation_and_distribution`**                | `object`     | <br />                                    | `2409681000000.0`   |
| **`equity_securities`**                                                         | `object`     | <br />                                    | `12000000.0`        |
| **`equity_securities_issued_by_other_local_credit_institutions`**               | `object`     | <br />                                    | `0.0`               |
| **`equity_securities_issued_by_other_local_economic_entities`**                 | `object`     | <br />                                    | `8000000.0`         |
| **`estate_agents_and_consultants`**                                             | `object`     | <br />                                    | `13554781000000.0`  |
| **`expenses_for_derivative_financial_instruments`**                             | `object`     | <br />                                    | `-1491146000000.0`  |
| **`expenses_for_foreign_exchange_spot_transactions`**                           | `object`     | <br />                                    | `-154420000000.0`   |
| **`expenses_for_gold_trading`**                                                 | `object`     | <br />                                    | `0.0`               |
| **`expenses_for_interest_rate_swap`**                                           | `object`     | <br />                                    | `0.0`               |
| **`expenses_for_other_credit_activities`**                                      | `object`     | <br />                                    | `0.0`               |
| **`expenses_for_other_derivative_financial_instruments`**                       | `object`     | <br />                                    | `-1228491000000.0`  |
| **`expenses_for_trading_securities`**                                           | `object`     | <br />                                    | `-187865000000.0`   |
| **`expenses_from_trading_investment_securities`**                               | `object`     | <br />                                    | `-389655000000.0`   |
| **`expenses_on_agency_services`**                                               | `object`     | <br />                                    | `0.0`               |
| **`expenses_on_brokerage_service`**                                             | `object`     | <br />                                    | `-30526000000.0`    |
| **`expenses_on_guarantee_activities`**                                          | `object`     | <br />                                    | `0.0`               |
| **`expenses_on_insurance_activities`**                                          | `object`     | <br />                                    | `0.0`               |
| **`expenses_on_other_services`**                                                | `object`     | <br />                                    | `-309329000000.0`   |
| **`expenses_on_settlement_services`**                                           | `object`     | <br />                                    | `-517780000000.0`   |
| **`expenses_on_treasury_activities`**                                           | `object`     | <br />                                    | `-58102000000.0`    |
| **`finance_lease`**                                                             | `object`     | <br />                                    | `0.0`               |
| **`financial_reserve_fund`**                                                    | `object`     | <br />                                    | `2975083000000.0`   |
| **`financial_services`**                                                        | `object`     | <br />                                    | `9468647000000.0`   |
| **`foreign_companies`**                                                         | `object`     | <br />                                    | `9876622000000.0`   |
| **`foreign_debt_securities`**                                                   | `object`     | <br />                                    | `0.0`               |
| **`foreign_equity_securities`**                                                 | `object`     | <br />                                    | `0.0`               |
| **`frozen_and_awaiting_resolution_loans`**                                      | `object`     | <br />                                    | `0.0`               |
| **`gain_from_foreign_currency_revaluation`**                                    | `object`     | <br />                                    | `0.0`               |
| **`gain_from_realization_of_other_long_term_investment`**                       | `object`     | <br />                                    | `0.0`               |
| **`general_allowance`**                                                         | `object`     | <br />                                    | `-1067580000000.0`  |
| **`government_bonds`**                                                          | `object`     | <br />                                    | `37550592000000.0`  |
| **`government_guaranteed_bonds`**                                               | `object`     | <br />                                    | `38568198000000.0`  |
| **`hanoi`**                                                                     | `object`     | <br />                                    | `0.0`               |
| **`hcm_city`**                                                                  | `object`     | <br />                                    | `0.0`               |
| **`healthcare_and_social_work`**                                                | `object`     | <br />                                    | `37304000000.0`     |
| **`held_to_maturity_investment_securities`**                                    | `object`     | Held To Maturity Investment Chứng khoán   | `20076778000000.0`  |
| **`hotels_and_restaurants`**                                                    | `object`     | <br />                                    | `927745000000.0`    |
| **`household_supporting_activities`**                                           | `object`     | <br />                                    | `95172000000.0`     |
| **`income_from_agency_services`**                                               | `object`     | <br />                                    | `212520000000.0`    |
| **`income_from_brokerage_service`**                                             | `object`     | <br />                                    | `118572000000.0`    |
| **`income_from_derivative_financial_instruments`**                              | `object`     | <br />                                    | `848966000000.0`    |
| **`income_from_foreign_exchange_spot_transactions`**                            | `object`     | <br />                                    | `1030351000000.0`   |
| **`income_from_gold_trading`**                                                  | `object`     | <br />                                    | `0.0`               |
| **`income_from_guarantee_activities`**                                          | `object`     | <br />                                    | `1160413000000.0`   |
| **`income_from_insurance_activities`**                                          | `object`     | <br />                                    | `722481000000.0`    |
| **`income_from_loans_disbursed_by_the_risk_reserve_fund`**                      | `object`     | <br />                                    | `1422895000000.0`   |
| **`income_from_other_services`**                                                | `object`     | <br />                                    | `208754000000.0`    |
| **`income_from_settlement_services`**                                           | `object`     | <br />                                    | `1763054000000.0`   |
| **`income_from_trading_investment_securities`**                                 | `object`     | <br />                                    | `1303955000000.0`   |
| **`income_from_trading_securities`**                                            | `object`     | <br />                                    | `350135000000.0`    |
| **`income_from_treasury_activities`**                                           | `object`     | <br />                                    | `2523000000.0`      |
| **`individuals`**                                                               | `object`     | <br />                                    | `428880278000000.0` |
| **`information_and_communications`**                                            | `object`     | <br />                                    | `147061000000.0`    |
| **`insurance_and_deposit_insurance_fees`**                                      | `object`     | <br />                                    | `193813000000.0`    |
| **`interest_and_seminal_income`**                                               | `object`     | <br />                                    | `21413626000000.0`  |
| **`interest_and_similar_expenses`**                                             | `object`     | <br />                                    | `10023687000000.0`  |
| **`interest_bearing_liabilities`**                                              | `object`     | <br />                                    | `0.0`               |
| **`interest_earning_assets`**                                                   | `object`     | <br />                                    | `0.0`               |
| **`interest_expense_for_issuance_of_valuable_papers`**                          | `object`     | <br />                                    | `1353122000000.0`   |
| **`interest_income_from_debt_securities`**                                      | `object`     | <br />                                    | `4140607000000.0`   |
| **`interest_income_from_deposits`**                                             | `object`     | <br />                                    | `606159000000.0`    |
| **`interest_income_from_finance_leases`**                                       | `object`     | <br />                                    | `0.0`               |
| **`interest_income_from_investments_securities`**                               | `object`     | <br />                                    | `4140607000000.0`   |
| **`interest_income_from_loans_to_customers`**                                   | `object`     | <br />                                    | `15460433000000.0`  |
| **`interest_income_from_trading_securities`**                                   | `object`     | <br />                                    | `0.0`               |
| **`international_organization_activities`**                                     | `object`     | <br />                                    | `0.0`               |
| **`investment_and_development_fund`**                                           | `object`     | <br />                                    | `0.0`               |
| **`investment_securities`**                                                     | `object`     | Investment Chứng khoán                    | `86512348000000.0`  |
| **`limited_and_joint_stock_companies`**                                         | `object`     | <br />                                    | `77809083000000.0`  |
| **`listed`**                                                                    | `object`     | <br />                                    | `16305525000000.0`  |
| **`listing_status_of_trading_securities`**                                      | `object`     | <br />                                    | `7583090000000.0`   |
| **`loan_interest_expenses`**                                                    | `object`     | <br />                                    | `436842000000.0`    |
| **`loans_and_advances_by_currency`**                                            | `object`     | <br />                                    | `159939217000000.0` |
| **`loans_and_advances_by_geography`**                                           | `object`     | <br />                                    | `0.0`               |
| **`loans_and_advances_by_grading`**                                             | `object`     | <br />                                    | `159939217000000.0` |
| **`loans_and_advances_by_industry`**                                            | `object`     | <br />                                    | `159939217000000.0` |
| **`loans_and_advances_by_maturity`**                                            | `object`     | <br />                                    | `159939217000000.0` |
| **`loans_and_advances_by_type_of_customers`**                                   | `object`     | <br />                                    | `159939217000000.0` |
| **`loans_and_advances_by_types_of_customers`**                                  | `object`     | <br />                                    | `159939217000000.0` |
| **`loans_funded_by_gov_and_int_l_institutions`**                                | `object`     | <br />                                    | `472609000000.0`    |
| **`loans_instructed_by_the_gov`**                                               | `object`     | <br />                                    | `0.0`               |
| **`loans_to_foreign_businesses_and_individuals`**                               | `object`     | <br />                                    | `39228000000.0`     |
| **`local_and_private_companies`**                                               | `object`     | <br />                                    | `804018000000.0`    |
| **`long_term_loans`**                                                           | `object`     | <br />                                    | `62782363000000.0`  |
| **`loss_from_foreign_currency_revaluation`**                                    | `object`     | <br />                                    | `0.0`               |
| **`loss_from_realization_of_other_long_term_investment`**                       | `object`     | <br />                                    | `0.0`               |
| **`manufacturing`**                                                             | `object`     | <br />                                    | `23099727000000.0`  |
| **`manufacturing_and_processing`**                                              | `object`     | <br />                                    | `19076386000000.0`  |
| **`margin_deposits`**                                                           | `object`     | <br />                                    | `3188540000000.0`   |
| **`medium_term_loans`**                                                         | `object`     | <br />                                    | `36774904000000.0`  |
| **`mekong_delta`**                                                              | `object`     | <br />                                    | `0.0`               |
| **`mining`**                                                                    | `object`     | <br />                                    | `1590134000000.0`   |
| **`net_gain_from_gold_trading_and_foreign_currencies`**                         | `object`     | <br />                                    | `233751000000.0`    |
| **`net_gain_from_investment_securities`**                                       | `object`     | <br />                                    | `756585000000.0`    |
| **`net_gain_from_trading_securities`**                                          | `object`     | <br />                                    | `168433000000.0`    |
| **`net_profit_from_services`**                                                  | `object`     | <br />                                    | `3272580000000.0`   |
| **`net_profits_from_other_activities`**                                         | `object`     | <br />                                    | `1633777000000.0`   |
| **`operating_expenses`**                                                        | `object`     | Chi phí hoạt động                         | `5842507000000.0`   |
| **`other_asset_payment`**                                                       | `object`     | <br />                                    | `760450000000.0`    |
| **`other_expenses`**                                                            | `object`     | <br />                                    | `-284901000000.0`   |
| **`other_incomes`**                                                             | `object`     | <br />                                    | `180185000000.0`    |
| **`other_incomes_from_credit_activities`**                                      | `object`     | <br />                                    | `1206427000000.0`   |
| **`other_loans`**                                                               | `object`     | <br />                                    | `0.0`               |
| **`other_operating_expenses`**                                                  | `object`     | <br />                                    | `519142000000.0`    |
| **`other_services`**                                                            | `object`     | <br />                                    | `6568616000000.0`   |
| **`other_trading_securities`**                                                  | `object`     | <br />                                    | `0.0`               |
| **`others`**                                                                    | `object`     | <br />                                    | `626615195000000.0` |
| **`others_fund`**                                                               | `object`     | <br />                                    | `474000000.0`       |
| **`party_unions_compulsory_social_security`**                                   | `object`     | <br />                                    | `0.0`               |
| **`payment_for_company_affairs`**                                               | `object`     | <br />                                    | `770133000000.0`    |
| **`payment_on_behalf_of_customers`**                                            | `object`     | <br />                                    | `94473000000.0`     |
| **`payments_for_debt_selling`**                                                 | `object`     | <br />                                    | `0.0`               |
| **`payments_for_disposals_of_assets`**                                          | `object`     | <br />                                    | `0.0`               |
| **`personal_and_commodity_activities`**                                         | `object`     | <br />                                    | `0.0`               |
| **`personal_and_public_services`**                                              | `object`     | <br />                                    | `7029164000000.0`   |
| **`proceeds_from_debt_trading_activities`**                                     | `object`     | <br />                                    | `0.0`               |
| **`proceeds_from_disposals_of_fixed_assets`**                                   | `object`     | <br />                                    | `0.0`               |
| **`proceeds_from_liquidation_of_vamc_bonds`**                                   | `object`     | <br />                                    | `0.0`               |
| **`proceeds_from_other_derivative_financial_instruments`**                      | `object`     | <br />                                    | `1544089000000.0`   |
| **`profession_science_and_technology`**                                         | `object`     | <br />                                    | `791378000000.0`    |
| **`provision_for_diminution_in_long_term_investment_and_bad_debts`**            | `object`     | <br />                                    | `-3195000000.0`     |
| **`report_period`**                                                             | `object`     | Kỳ báo cáo tài chính                      | `2018.0`            |
| **`reserves`**                                                                  | `object`     | <br />                                    | `3867846000000.0`   |
| **`reversal_of_provision_for_impairment_of_available_for_sale_securities`**     | `object`     | <br />                                    | `-169734000000.0`   |
| **`reversal_of_provision_for_impairment_of_held_to_maturity_securities`**       | `object`     | <br />                                    | `12019000000.0`     |
| **`reversal_of_provision_for_impairment_of_trading_securities`**                | `object`     | <br />                                    | `6163000000.0`      |
| **`salary_and_allowances`**                                                     | `object`     | <br />                                    | `3239958000000.0`   |
| **`saving_deposits`**                                                           | `object`     | <br />                                    | `0.0`               |
| **`securities_issued_by_other_local_credit_institutions`**                      | `object`     | <br />                                    | `18831082000000.0`  |
| **`securities_issued_by_other_local_economic_entities`**                        | `object`     | <br />                                    | `78899752000000.0`  |
| **`severance_allowance`**                                                       | `object`     | <br />                                    | `0.0`               |
| **`short_term_loans`**                                                          | `object`     | <br />                                    | `60381950000000.0`  |
| **`social_insurance_and_security`**                                             | `object`     | <br />                                    | `0.0`               |
| **`special_bonds_issued_by_vamc`**                                              | `object`     | <br />                                    | `0.0`               |
| **`special_mentioned`**                                                         | `object`     | <br />                                    | `2587646000000.0`   |
| **`specific_allowance`**                                                        | `object`     | <br />                                    | `0.0`               |
| **`spending_on_social_works`**                                                  | `object`     | <br />                                    | `0.0`               |
| **`staff_costs`**                                                               | `object`     | <br />                                    | `3239958000000.0`   |
| **`staff_subsidies`**                                                           | `object`     | <br />                                    | `0.0`               |
| **`state_owned_companies`**                                                     | `object`     | <br />                                    | `21649694000000.0`  |
| **`substandard`**                                                               | `object`     | <br />                                    | `237758000000.0`    |
| **`supplement_capital_reserves`**                                               | `object`     | <br />                                    | `892289000000.0`    |
| **`taxes_and_fees`**                                                            | `object`     | <br />                                    | `102603000000.0`    |
| **`term_deposits`**                                                             | `object`     | <br />                                    | `143613379000000.0` |
| **`ticker`**                                                                    | `object`     | Mã định danh chứng khoán / tổ chức        | `TCB`               |
| **`trading`**                                                                   | `object`     | <br />                                    | `21171980000000.0`  |
| **`trading_securities`**                                                        | `object`     | Trading Chứng khoán                       | `7572229000000.0`   |
| **`training_and_education`**                                                    | `object`     | <br />                                    | `946351000000.0`    |
| **`transport_and_warehouse`**                                                   | `object`     | <br />                                    | `2853511000000.0`   |
| **`unlisted`**                                                                  | `object`     | <br />                                    | `6443745000000.0`   |
| **`warehousing_transportation_and_communication`**                              | `object`     | <br />                                    | `3000572000000.0`   |
| **`water_supply_waste_and_wastewater_treatments`**                              | `object`     | <br />                                    | `23526000000.0`     |

### Fundamental().equity('TCB').ratio()

| Tên Cột                    | Kiểu Dữ Liệu | Ý Nghĩa                             | Giá Trị Mẫu |
| -------------------------- | ------------ | ----------------------------------- | ----------- |
| **`period`**               | `object`     | Kỳ                                  | `2026-Q2`   |
| **`trailing_eps`**         | `object`     | Trailing eps                        | `3828`      |
| **`book_value_per_share`** | `object`     | Giá trị sổ sách trên cổ phần (BVPS) | `26671`     |
| **`pe`**                   | `object`     | Hệ số Giá / Lợi nhuận (P/E)         | `8.75`      |
| **`pb`**                   | `object`     | Hệ số Giá / Giá trị sổ sách (P/B)   | `1.26`      |
| **`dividend_yield`**       | `object`     | Tỷ suất cổ tức                      | `0.05`      |
| **`beta`**                 | `object`     | Hệ số Beta                          | `1.16`      |
